package client

import (
	"context"
	"encoding/json"
	"fmt"
	"html"
	"regexp"
	"sort"
	"strconv"
	"strings"
	"time"

	"github.com/PuerkitoBio/goquery"
	"github.com/vietvudanh/vietlott-data/crawler/internal/model"
)

const (
	homeURL      = "https://vietlott.vn/vi/"
	mediaBaseURL = "https://media.vietlott.vn/vlp-results/draws/results/"
)

// ProductAdapter retrieves pages of draws for one product. The redesigned
// Vietlott pages serve newest-first HTML result tables (1-indexed ?page=N)
// alongside latest-draw JSON feeds on media.vietlott.vn.
type ProductAdapter interface {
	Latest(context.Context) (int, error)
	FetchPage(context.Context, int) ([]model.Draw, error)
}

type productAdapter struct {
	c       *Client
	product model.Product
}

type productSpec struct {
	mediaFile  string
	drawPopURL string
	homeSlug   string
}

var specs = map[model.ProductName]productSpec{
	model.Power655: {mediaFile: "power655.json", homeSlug: "/power-6-55/"},
	model.Power645: {mediaFile: "mega645.json", homeSlug: "/mega-6-45/"},
	model.Power535: {mediaFile: "lotto535.json", homeSlug: "/lotto-5-35/"},
	model.Keno:     {mediaFile: "keno.json", homeSlug: "/keno/"},
	model.Bingo18:  {mediaFile: "bingo18.json", homeSlug: "/bingo-18/"},
	model.Max3D:    {mediaFile: "max3d.json", drawPopURL: "https://vietlott.vn/vi/Max3D/DrawPop", homeSlug: "/max-3d/"},
	model.Max3DPro: {mediaFile: "max3dpro.json", drawPopURL: "https://vietlott.vn/vi/Max3DPro/DrawPop", homeSlug: "/max-3d-pro/"},
}

// Products returns adapters for all supported products.
func (c *Client) Products() map[model.ProductName]ProductAdapter {
	out := map[model.ProductName]ProductAdapter{}
	for _, name := range []model.ProductName{model.Power655, model.Power645, model.Power535, model.Keno, model.Bingo18, model.Max3D, model.Max3DPro} {
		product, _ := model.Lookup(string(name))
		out[name] = &productAdapter{c: c, product: product}
	}

	return out
}

// NewProductAdapter creates an adapter for a named product.
func NewProductAdapter(c *Client, name model.ProductName) (ProductAdapter, error) {
	if c == nil {
		c = NewClient()
	}
	product, err := model.Lookup(string(name))
	if err != nil {
		return nil, err
	}
	if _, ok := specs[name]; !ok {
		return nil, fmt.Errorf("unsupported product %q", name)
	}
	return &productAdapter{c: c, product: product}, nil
}

// pageURL converts a 0-indexed page number into the site's 1-indexed ?page=N URL.
func pageURL(endpoint string, page int) string {
	if page <= 0 {
		return endpoint
	}
	return endpoint + "?page=" + strconv.Itoa(page+1)
}

func (a *productAdapter) Latest(ctx context.Context) (int, error) {
	if a.isThreeD() {
		if draw, err := a.fetchLatestThreeD(ctx); err == nil {
			if id, idErr := model.NormalizeID(draw.GetID()); idErr == nil {
				return id.Number, nil
			}
		}
		raw, err := a.c.get(ctx, pageURL(a.product.Endpoint, 0))
		if err != nil {
			return 0, fmt.Errorf("%s latest: %w", a.product.Name, err)
		}
		ids, err := parseMax3DListingIDs(raw)
		if err != nil {
			return 0, fmt.Errorf("%s latest: %w", a.product.Name, err)
		}
		return maxID(a.product.Name, ids)
	}
	draws, err := a.FetchPage(ctx, 0)
	if err != nil {
		return 0, err
	}
	if len(draws) == 0 {
		return 0, fmt.Errorf("%s latest: no result rows", a.product.Name)
	}
	ids := make([]string, 0, len(draws))
	for _, draw := range draws {
		ids = append(ids, draw.GetID())
	}
	return maxID(a.product.Name, ids)
}

func maxID(name model.ProductName, rawIDs []string) (int, error) {
	if len(rawIDs) == 0 {
		return 0, fmt.Errorf("%s latest: no result rows", name)
	}
	max := 0
	for _, raw := range rawIDs {
		id, e := model.NormalizeID(raw)
		if e != nil {
			return 0, fmt.Errorf("%s latest: %w", name, e)
		}
		if id.Number > max {
			max = id.Number
		}
	}
	return max, nil
}

// FetchPage returns the parsed draws from one newest-first result page.
// Page 0 holds the most recent draws and maps to the canonical page 1 URL.
// For Max 3D / Max 3D Pro, the listing table only includes the Special Prize,
// so page 0 returns the full latest draw from media.vietlott.vn (falling back
// to home.html); older missing draws are fetched individually via FetchDraw.
func (a *productAdapter) FetchPage(ctx context.Context, page int) ([]model.Draw, error) {
	if a.isThreeD() {
		if page > 0 {
			return nil, nil
		}
		draw, err := a.fetchLatestThreeD(ctx)
		if err != nil {
			return nil, fmt.Errorf("%s page %d: %w", a.product.Name, page, err)
		}
		return []model.Draw{draw}, nil
	}
	raw, err := a.c.get(ctx, pageURL(a.product.Endpoint, page))
	if err != nil {
		return nil, fmt.Errorf("%s page %d: %w", a.product.Name, page, err)
	}
	draws, err := parseHTML(a.product.Name, raw)
	if err != nil {
		return nil, fmt.Errorf("%s parse: %w", a.product.Name, err)
	}
	return draws, nil
}

// FetchDraw fetches a single full draw record. For Max 3D / Max 3D Pro it checks
// the latest-draw JSON (and home.html fallback) first, then tries DrawPop.
func (a *productAdapter) FetchDraw(ctx context.Context, id int) (model.Draw, error) {
	if !a.isThreeD() {
		return nil, fmt.Errorf("%s: single-draw fetch is not supported", a.product.Name)
	}
	if latest, err := a.fetchLatestThreeD(ctx); err == nil {
		if norm, normErr := model.NormalizeID(latest.GetID()); normErr == nil && norm.Number == id {
			return latest, nil
		}
	}
	spec := specs[a.product.Name]
	code := fmt.Sprintf("%0*d", a.product.IDWidth, id)
	popURL := spec.drawPopURL + "?drawCode=" + code
	raw, err := a.c.get(ctx, popURL)
	if err != nil {
		return nil, fmt.Errorf("%s draw %s: %w", a.product.Name, code, err)
	}
	draw, err := parseMax3DDrawPop(a.product.Name, raw, code)
	if err != nil {
		return nil, fmt.Errorf("%s draw %s: %w", a.product.Name, code, err)
	}
	return draw, nil
}

func (a *productAdapter) isThreeD() bool {
	return a.product.Name == model.Max3D || a.product.Name == model.Max3DPro
}

func (a *productAdapter) fetchLatestThreeD(ctx context.Context) (model.Draw, error) {
	spec := specs[a.product.Name]
	var mediaErr error
	if spec.mediaFile != "" {
		raw, err := a.c.get(ctx, mediaBaseURL+spec.mediaFile)
		if err != nil {
			mediaErr = err
		} else if draw, parseErr := parseMax3DJSON(a.product.Name, raw); parseErr == nil {
			return draw, nil
		} else {
			mediaErr = parseErr
		}
	}
	raw, err := a.c.get(ctx, homeURL)
	if err != nil {
		if mediaErr != nil {
			return nil, fmt.Errorf("media JSON (%v) and home fallback (%w) both failed", mediaErr, err)
		}
		return nil, err
	}
	draw, err := parseHomeHTML(a.product.Name, raw)
	if err != nil && mediaErr != nil {
		return nil, fmt.Errorf("media JSON (%v) and home fallback (%w) both failed", mediaErr, err)
	}
	return draw, err
}

func text(s *goquery.Selection) string { return strings.TrimSpace(html.UnescapeString(s.Text())) }

var (
	dateRE     = regexp.MustCompile(`(\d{1,2})[./-](\d{1,2})[./-](\d{4})`)
	isoDateRE  = regexp.MustCompile(`(\d{4})-(\d{2})-(\d{2})`)
	drawIDRE   = regexp.MustCompile(`#(\d+)`)
	tripletRE  = regexp.MustCompile(`\b\d{3}\b`)
	homeDrawRE = regexp.MustCompile(`kỳ\s*#(\d+)`)
	homeDateRE = regexp.MustCompile(`ngày\s*(\d{1,2})[./-](\d{1,2})[./-](\d{4})`)
	homeNumsRE = regexp.MustCompile(`bộ\s*số\s*([\d-]+)`)
	homeSpecRE = regexp.MustCompile(`(?i)Số\s*đặc\s*biệt\s*:\s*(\d+)`)
)

func parseDate(s string) (string, error) {
	if m := isoDateRE.FindStringSubmatch(s); m != nil {
		t, err := time.Parse("2006-01-02", m[0])
		if err != nil {
			return "", err
		}
		return t.Format("2006-01-02"), nil
	}
	m := dateRE.FindStringSubmatch(s)
	if m == nil {
		return "", fmt.Errorf("invalid date %q", s)
	}
	t, err := time.Parse("2/1/2006", fmt.Sprintf("%s/%s/%s", m[1], m[2], m[3]))
	if err != nil {
		return "", err
	}
	return t.Format("2006-01-02"), nil
}

func parseID(s string) string {
	if m := drawIDRE.FindStringSubmatch(s); m != nil {
		return m[1]
	}
	return strings.TrimSpace(strings.TrimPrefix(s, "#"))
}

func ints(s *goquery.Selection, sel string) []int {
	out := []int{}
	s.Find(sel).Each(func(_ int, x *goquery.Selection) {
		n, e := strconv.Atoi(strings.TrimSpace(x.Text()))
		if e == nil {
			out = append(out, n)
		}
	})
	return out
}

func kenoLabels(nums []int) (bigSmall, oddEven string) {
	even := 0
	big := 0
	for _, n := range nums {
		if n%2 == 0 {
			even++
		}
		if n >= 41 {
			big++
		}
	}
	odd := len(nums) - even
	small := len(nums) - big
	// Preserve the historical column naming in data/keno.jsonl:
	// big_small stores even/odd and odd_even stores big/small.
	switch {
	case even > odd:
		bigSmall = fmt.Sprintf("Chẵn (%d)", even)
	case odd > even:
		bigSmall = fmt.Sprintf("Lẻ (%d)", odd)
	default:
		bigSmall = "Hòa"
	}
	switch {
	case big > small:
		oddEven = fmt.Sprintf("Lớn (%d)", big)
	case small > big:
		oddEven = fmt.Sprintf("Nhỏ (%d)", small)
	default:
		oddEven = "Hòa"
	}
	return bigSmall, oddEven
}

func bingo18Summary(nums []int) (total int, largeSmall string) {
	for _, n := range nums {
		total += n
	}
	switch {
	case total >= 12:
		largeSmall = "Lớn"
	case total <= 9:
		largeSmall = "Nhỏ"
	default:
		largeSmall = "Hòa"
	}
	return total, largeSmall
}

func parseMax3DListingIDs(content string) ([]string, error) {
	doc, err := goquery.NewDocumentFromReader(strings.NewReader(content))
	if err != nil {
		return nil, err
	}
	table := doc.Find("div.m3-kq__table table").First()
	if table.Length() == 0 {
		table = doc.Find("table").First()
	}
	var ids []string
	table.Find("tbody tr").Each(func(_ int, tr *goquery.Selection) {
		id := parseID(text(tr.Find("th").First()))
		if id != "" {
			ids = append(ids, id)
		}
	})
	return ids, nil
}

func parseMax3DJSON(name model.ProductName, raw string) (model.Draw, error) {
	var payload struct {
		LiveKy   string `json:"live_ky"`
		LiveDate string `json:"live_date"`
		KQ       struct {
			Giai1 []string `json:"giai1"`
			Giai2 []string `json:"giai2"`
			Giai3 []string `json:"giai3"`
			Giai4 []string `json:"giai4"`
		} `json:"kq"`
	}
	if err := json.Unmarshal([]byte(raw), &payload); err != nil {
		return nil, fmt.Errorf("decode %s JSON: %w", name, err)
	}
	id := strings.TrimSpace(strings.TrimPrefix(payload.LiveKy, "#"))
	if id == "" {
		return nil, fmt.Errorf("%s JSON missing live_ky", name)
	}
	date, err := parseDate(payload.LiveDate)
	if err != nil {
		return nil, fmt.Errorf("%s JSON invalid live_date: %w", name, err)
	}
	result := map[string][]string{
		"Giải Đặc biệt": payload.KQ.Giai1,
		"Giải Nhất":     payload.KQ.Giai2,
		"Giải Nhì":      payload.KQ.Giai3,
		"Giải ba":       payload.KQ.Giai4,
	}
	if err := validateThreeDResult(result); err != nil {
		return nil, fmt.Errorf("%s JSON draw %s: %w", name, id, err)
	}
	return buildDraw(name, date, id, map[string]any{"result": result})
}

func validateThreeDResult(m map[string][]string) error {
	expected := map[string]int{
		"Giải Đặc biệt": 2,
		"Giải Nhất":     4,
		"Giải Nhì":      6,
		"Giải ba":       8,
	}
	for tier, want := range expected {
		if got := len(m[tier]); got != want {
			return fmt.Errorf("%s count = %d, want %d", tier, got, want)
		}
	}
	return nil
}

func parseMax3DDrawPop(name model.ProductName, raw, fallbackID string) (model.Draw, error) {
	doc, err := goquery.NewDocumentFromReader(strings.NewReader(raw))
	if err != nil {
		return nil, err
	}
	fullText := text(doc.Selection)
	date, err := parseDate(fullText)
	if err != nil {
		return nil, fmt.Errorf("DrawPop missing valid date: %w", err)
	}
	id := fallbackID
	if m := drawIDRE.FindStringSubmatch(fullText); m != nil {
		id = m[1]
	}
	result := map[string][]string{}
	tierPatterns := []struct {
		key   string
		re    *regexp.Regexp
		count int
	}{
		{"Giải Đặc biệt", regexp.MustCompile(`(?is)Giải\s*Đặc\s*biệt(.{0,400}?)(?:Giải\s*(?:phụ\s*Đặc\s*biệt|nhất|Nhất)|$)`), 2},
		{"Giải Nhất", regexp.MustCompile(`(?is)Giải\s*nhất(.{0,400}?)(?:Giải\s*(?:nhì|Nhì)|$)`), 4},
		{"Giải Nhì", regexp.MustCompile(`(?is)Giải\s*nhì(.{0,400}?)(?:Giải\s*(?:ba|Ba)|$)`), 6},
		{"Giải ba", regexp.MustCompile(`(?is)Giải\s*ba(.{0,400}?)(?:SỐ\s*LƯỢNG|Giải\s*(?:tư|Tư)|$)`), 8},
	}
	for _, tier := range tierPatterns {
		m := tier.re.FindStringSubmatch(fullText)
		if m == nil {
			continue
		}
		vals := tripletRE.FindAllString(m[1], tier.count)
		if len(vals) == tier.count {
			result[tier.key] = vals
		}
	}
	if err := validateThreeDResult(result); err != nil {
		return nil, fmt.Errorf("DrawPop incomplete result: %w", err)
	}
	return buildDraw(name, date, id, map[string]any{"result": result})
}

// parseHomeHTML extracts the latest draw for name from the server-rendered
// #ket-qua list on https://vietlott.vn/vi/.
func parseHomeHTML(name model.ProductName, content string) (model.Draw, error) {
	spec, ok := specs[name]
	if !ok {
		return nil, fmt.Errorf("unsupported product %q", name)
	}
	doc, err := goquery.NewDocumentFromReader(strings.NewReader(content))
	if err != nil {
		return nil, err
	}
	var line string
	doc.Find("[data-vl-results-loading] li").EachWithBreak(func(_ int, li *goquery.Selection) bool {
		href, _ := li.Find("a").First().Attr("href")
		if strings.Contains(href, spec.homeSlug) {
			line = strings.Join(strings.Fields(text(li)), " ")
			return false
		}
		return true
	})
	if line == "" {
		return nil, fmt.Errorf("home page missing latest entry for %s", name)
	}
	idMatch := homeDrawRE.FindStringSubmatch(line)
	if idMatch == nil {
		return nil, fmt.Errorf("home page %s missing draw id: %q", name, line)
	}
	id := idMatch[1]
	dateMatch := homeDateRE.FindStringSubmatch(line)
	if dateMatch == nil {
		return nil, fmt.Errorf("home page %s missing date: %q", name, line)
	}
	date, err := parseDate(fmt.Sprintf("%s/%s/%s", dateMatch[1], dateMatch[2], dateMatch[3]))
	if err != nil {
		return nil, err
	}
	switch name {
	case model.Max3D, model.Max3DPro:
		result := map[string][]string{}
		for _, tier := range []struct {
			key string
			re  *regexp.Regexp
		}{
			{"Giải Đặc biệt", regexp.MustCompile(`(?i)Giải\s*Đặc\s*biệt\s*:\s*([\d-]+)`)},
			{"Giải Nhất", regexp.MustCompile(`(?i)Giải\s*nhất\s*:\s*([\d-]+)`)},
			{"Giải Nhì", regexp.MustCompile(`(?i)Giải\s*nhì\s*:\s*([\d-]+)`)},
			{"Giải ba", regexp.MustCompile(`(?i)Giải\s*ba\s*:\s*([\d-]+)`)},
		} {
			if m := tier.re.FindStringSubmatch(line); m != nil {
				result[tier.key] = splitNonEmpty(m[1], "-")
			}
		}
		if err := validateThreeDResult(result); err != nil {
			return nil, fmt.Errorf("home page %s: %w", name, err)
		}
		return buildDraw(name, date, id, map[string]any{"result": result})
	case model.Keno:
		nums, err := parseDashInts(line)
		if err != nil || len(nums) != 20 {
			return nil, fmt.Errorf("home page keno invalid numbers: %q", line)
		}
		bs, oe := kenoLabels(nums)
		return buildDraw(name, date, "#"+id, map[string]any{"result": nums, "big_small": bs, "odd_even": oe})
	case model.Bingo18:
		nums, err := parseDashInts(line)
		if err != nil || len(nums) != 3 {
			return nil, fmt.Errorf("home page bingo18 invalid numbers: %q", line)
		}
		total, ls := bingo18Summary(nums)
		return buildDraw(name, date, id, map[string]any{"result": nums, "total": total, "large_small": ls, "process_time": time.Now().Format(time.RFC3339)})
	default:
		nums, err := parseDashInts(line)
		if err != nil {
			return nil, fmt.Errorf("home page %s invalid numbers: %q", name, line)
		}
		if name == model.Power535 || name == model.Power655 {
			sm := homeSpecRE.FindStringSubmatch(line)
			if sm == nil {
				return nil, fmt.Errorf("home page %s missing special number: %q", name, line)
			}
			special, err := strconv.Atoi(sm[1])
			if err != nil {
				return nil, err
			}
			sort.Ints(nums)
			nums = append(nums, special)
		} else {
			sort.Ints(nums)
		}
		expected := 6
		if name == model.Power655 {
			expected = 7
		}
		if len(nums) != expected {
			return nil, fmt.Errorf("home page %s number count = %d, want %d", name, len(nums), expected)
		}
		return buildDraw(name, date, id, map[string]any{"result": nums, "process_time": time.Now().Format(time.RFC3339)})
	}
}

func parseDashInts(line string) ([]int, error) {
	m := homeNumsRE.FindStringSubmatch(line)
	if m == nil {
		return nil, fmt.Errorf("missing number list")
	}
	parts := splitNonEmpty(m[1], "-")
	out := make([]int, 0, len(parts))
	for _, p := range parts {
		n, err := strconv.Atoi(p)
		if err != nil {
			return nil, err
		}
		out = append(out, n)
	}
	return out, nil
}

func splitNonEmpty(s, sep string) []string {
	raw := strings.Split(s, sep)
	out := make([]string, 0, len(raw))
	for _, p := range raw {
		p = strings.TrimSpace(p)
		if p != "" {
			out = append(out, p)
		}
	}
	return out
}

func parseHTML(name model.ProductName, content string) ([]model.Draw, error) {
	doc, err := goquery.NewDocumentFromReader(strings.NewReader(content))
	if err != nil {
		return nil, err
	}
	var table *goquery.Selection
	switch name {
	case model.Keno, model.Bingo18:
		table = doc.Find("div.kn-kq__table table").First()
	default:
		table = doc.Find("div.mg-kq__table table").First()
	}
	if table.Length() == 0 {
		table = doc.Find("table").First()
	}
	rows := table.Find("tbody tr")
	if rows.Length() == 0 {
		rows = table.Find("tr")
	}

	var out []model.Draw
	rows.Each(func(_ int, tr *goquery.Selection) {
		th := tr.Find("th").First()
		cells := tr.Find("td")
		if th.Length() == 0 || cells.Length() < 2 {
			return
		}
		idRaw := text(th)
		if span := th.Find("span.mg-kq__id").First(); span.Length() > 0 {
			idRaw = text(span)
		}
		id := parseID(idRaw)
		date, err := parseDate(text(cells.Eq(0)))
		if id == "" || err != nil {
			return
		}
		resCell := cells.Eq(1)
		switch name {
		case model.Keno:
			r := ints(resCell, "div.kn-kq__balls span.kn-ball")
			if len(r) == 0 {
				r = ints(resCell, "span.kn-ball")
			}
			if len(r) != 20 {
				return
			}
			bs, oe := kenoLabels(r)
			out = appendDraw(out, name, date, "#"+id, map[string]any{"result": r, "big_small": bs, "odd_even": oe})
		case model.Bingo18:
			r := ints(resCell, "div.bg-kqp__balls span.bgs-ball")
			if len(r) == 0 {
				r = ints(resCell, "span.bgs-ball")
			}
			if len(r) != 3 {
				return
			}
			total, ls := bingo18Summary(r)
			out = appendDraw(out, name, date, id, map[string]any{"result": r, "total": total, "large_small": ls, "process_time": time.Now().Format(time.RFC3339)})
		case model.Power655, model.Power645, model.Power535:
			r := ints(resCell, "span.mg-balls span.mg-ball")
			if len(r) == 0 {
				r = ints(resCell, "span.mg-ball")
			}
			expected := 6
			if name == model.Power655 {
				expected = 7
			}
			if len(r) != expected {
				return
			}
			out = appendDraw(out, name, date, id, map[string]any{"result": r, "process_time": time.Now().Format(time.RFC3339)})
		}
	})
	return out, nil
}

func buildDraw(name model.ProductName, date, id string, fields map[string]any) (model.Draw, error) {
	fields["date"], fields["id"] = date, id
	raw, err := json.Marshal(fields)
	if err != nil {
		return nil, err
	}
	return model.DecodeDraw(name, raw)
}

func appendDraw(out []model.Draw, name model.ProductName, date, id string, fields map[string]any) []model.Draw {
	draw, err := buildDraw(name, date, id, fields)
	if err == nil {
		out = append(out, draw)
	}
	return out
}
