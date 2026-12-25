package client

import (
	"context"
	"encoding/json"
	"io"
	"net/http"
	"strings"
	"testing"

	"github.com/vietvudanh/vietlott-data/crawler/internal/model"
)

const sampleMax3DJSON = `{"schemaVersion":2,"live_ky":"01176","live_date":"2026-12-25 18:00:00","kq":{"giai1":["713","943"],"giai2":["215","931","171","111"],"giai3":["021","972","460","414","382","085"],"giai4":["380","837","087","131","955","722","627","127"]}}`

const sampleHomeHTML = `
<div data-vl-results-loading>
  <ul>
    <li><a href="/vi/san-pham/mega-6-45/ket-qua.html">Mega 6/45</a>: kỳ #01606, ngày 25/12/2026, bộ số 08-14-17-24-27-39</li>
    <li><a href="/vi/san-pham/power-6-55/ket-qua.html">Power 6/55</a>: kỳ #01441, ngày 24/12/2026, bộ số 04-07-14-19-21-45; Số Đặc biệt: 18</li>
    <li><a href="/vi/san-pham/bingo-18/ket-qua.html">Bingo18</a>: kỳ #0202726, ngày 25/12/2026, bộ số 2-6-2</li>
    <li><a href="/vi/san-pham/max-3d-pro/ket-qua.html">Max 3D Pro</a>: kỳ #00822, ngày 24/12/2026, bộ số Giải ba: 397-299-599-029-224-759-781-648; Giải nhì: 074-024-346-150-406-304; Giải nhất: 018-880-743-268; Giải Đặc biệt: 493-284</li>
    <li><a href="/vi/san-pham/lotto-5-35/ket-qua.html">Lotto 5/35</a>: kỳ #01090, ngày 25/12/2026, bộ số 07-28-05-12-34; Số đặc biệt: 12</li>
    <li><a href="/vi/san-pham/keno/ket-qua.html">Keno</a>: kỳ #0307868, ngày 25/12/2026, bộ số 01-02-06-10-13-19-22-24-26-28-35-42-43-51-52-57-67-70-74-80</li>
    <li><a href="/vi/san-pham/max-3d/ket-qua.html">Max 3D</a>: kỳ #01176, ngày 25/12/2026, bộ số Giải ba: 380-837-087-131-955-722-627-127; Giải nhì: 021-972-460-414-382-085; Giải nhất: 215-931-171-111; Giải Đặc biệt: 713-943</li>
  </ul>
</div>`

func TestPageURLUsesOneIndexedQueryParam(t *testing.T) {
	base := "https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html"
	if got := pageURL(base, 0); got != base {
		t.Fatalf("page 0 = %q, want %q", got, base)
	}
	if got := pageURL(base, 1); got != base+"?page=2" {
		t.Fatalf("page 1 = %q, want %q", got, base+"?page=2")
	}
	if got := pageURL(base, 2); got != base+"?page=3" {
		t.Fatalf("page 2 = %q, want %q", got, base+"?page=3")
	}
}

func TestParseHTMLAllListingProducts(t *testing.T) {
	p655 := `<div class="mg-kq__table"><table><tbody>
		<tr>
			<th scope="row"><span class="mg-kq__id"><span class="mg-kq__lbl">Kỳ QSMT: </span>#01441</span></th>
			<td>Thứ 5, Ngày 24.12.2026</td>
			<td><span class="mg-balls"><span class="mg-ball">04</span><span class="mg-ball">07</span><span class="mg-ball">14</span><span class="mg-ball">19</span><span class="mg-ball">21</span><span class="mg-ball">45</span><span class="mg-ball mg-ball--sp">18</span></span></td>
		</tr>
	</tbody></table></div>`
	draws, err := parseHTML(model.Power655, p655)
	if err != nil || len(draws) != 1 {
		t.Fatalf("power655: draws=%v err=%v", draws, err)
	}
	d655 := draws[0].(*model.NumberDraw)
	if d655.ID != "01441" || d655.Date != "2026-12-24" || len(d655.Result) != 7 || d655.Result[6] != 18 {
		t.Fatalf("unexpected power655 draw: %#v", d655)
	}

	p645 := `<div class="mg-kq__table"><table><tbody>
		<tr>
			<th scope="row"><span class="mg-kq__id"><span class="mg-kq__lbl">Kỳ QSMT: </span>#01606</span></th>
			<td>Thứ 6, Ngày 25.12.2026</td>
			<td><span class="mg-balls"><span class="mg-ball">08</span><span class="mg-ball">14</span><span class="mg-ball">17</span><span class="mg-ball">24</span><span class="mg-ball">27</span><span class="mg-ball">39</span></span></td>
		</tr>
	</tbody></table></div>`
	draws, err = parseHTML(model.Power645, p645)
	if err != nil || len(draws) != 1 || draws[0].GetID() != "01606" || draws[0].GetDate() != "2026-12-25" {
		t.Fatalf("power645: draws=%#v err=%v", draws, err)
	}

	p535 := `<div class="mg-kq__table"><table><tbody>
		<tr>
			<th scope="row"><span class="mg-kq__id"><span class="mg-kq__lbl">Kỳ QSMT: </span>#01090</span></th>
			<td>Thứ 6, Ngày 25.12.2026 21h00</td>
			<td><span class="mg-balls"><span class="mg-ball">05</span><span class="mg-ball">07</span><span class="mg-ball">12</span><span class="mg-ball">28</span><span class="mg-ball">34</span><span class="mg-ball mg-ball--sp">12</span></span><span class="lt-kq__jp">6.546.552.500</span></td>
		</tr>
	</tbody></table></div>`
	draws, err = parseHTML(model.Power535, p535)
	if err != nil || len(draws) != 1 || draws[0].GetID() != "01090" {
		t.Fatalf("power535: draws=%#v err=%v", draws, err)
	}
	if got := draws[0].(*model.NumberDraw).Result; len(got) != 6 || got[0] != 5 || got[5] != 12 {
		t.Fatalf("power535 result = %v", got)
	}

	keno := `<div class="kn-kq__table"><table><tbody>
		<tr>
			<th scope="row">#0307868</th>
			<td>Thứ 6<br />Ngày 25.12.2026 - 21:04</td>
			<td><div class="kn-kq__balls">` +
		strings.Join([]string{
			`<span class="kn-ball">01</span>`, `<span class="kn-ball">02</span>`, `<span class="kn-ball">06</span>`, `<span class="kn-ball">10</span>`, `<span class="kn-ball">13</span>`,
			`<span class="kn-ball">19</span>`, `<span class="kn-ball">22</span>`, `<span class="kn-ball">24</span>`, `<span class="kn-ball">26</span>`, `<span class="kn-ball">28</span>`,
			`<span class="kn-ball">35</span>`, `<span class="kn-ball">42</span>`, `<span class="kn-ball">43</span>`, `<span class="kn-ball">51</span>`, `<span class="kn-ball">52</span>`,
			`<span class="kn-ball">57</span>`, `<span class="kn-ball">67</span>`, `<span class="kn-ball">70</span>`, `<span class="kn-ball">74</span>`, `<span class="kn-ball">80</span>`,
		}, "") +
		`</div><p class="kn-kq__sum"><span>Lớn <b>9</b></span><span>Nhỏ <b>11</b></span><span>Chẵn <b>12</b></span><span>Lẻ <b>8</b></span></p></td>
		</tr>
	</tbody></table></div>`
	draws, err = parseHTML(model.Keno, keno)
	if err != nil || len(draws) != 1 {
		t.Fatalf("keno: draws=%#v err=%v", draws, err)
	}
	dk := draws[0].(*model.KenoDraw)
	if dk.ID != "#0307868" || dk.Date != "2026-12-25" || dk.BigSmall != "Chẵn (12)" || dk.OddEven != "Nhỏ (11)" {
		t.Fatalf("unexpected keno draw: %#v", dk)
	}

	bingo := `<div class="kn-kq__table"><table><tbody>
		<tr>
			<th scope="row">#0202726</th>
			<td>Thứ 6<br />Ngày 25.12.2026 21h:05</td>
			<td><div class="bg-kqp__balls"><span class="bgs-ball">2</span><span class="bgs-ball">2</span><span class="bgs-ball">6</span></div><p class="bg-kqp__sum"><span>HÒA</span><span>TỔNG 10</span></p></td>
		</tr>
	</tbody></table></div>`
	draws, err = parseHTML(model.Bingo18, bingo)
	if err != nil || len(draws) != 1 {
		t.Fatalf("bingo18: draws=%#v err=%v", draws, err)
	}
	db := draws[0].(*model.Bingo18Draw)
	if db.ID != "0202726" || db.Date != "2026-12-25" || db.Total != 10 || db.LargeSmall != "Hòa" {
		t.Fatalf("unexpected bingo18 draw: %#v", db)
	}
}

func TestParseMax3DJSON(t *testing.T) {
	draw, err := parseMax3DJSON(model.Max3D, sampleMax3DJSON)
	if err != nil {
		t.Fatalf("parseMax3DJSON: %v", err)
	}
	d := draw.(*model.ThreeDDraw)
	if d.ID != "01176" || d.Date != "2026-12-25" {
		t.Fatalf("metadata = %s %s", d.ID, d.Date)
	}
	if len(d.Result["Giải Đặc biệt"]) != 2 || len(d.Result["Giải Nhất"]) != 4 || len(d.Result["Giải Nhì"]) != 6 || len(d.Result["Giải ba"]) != 8 {
		t.Fatalf("unexpected result tiers: %#v", d.Result)
	}
}

func TestParseHomeHTMLAllProducts(t *testing.T) {
	for _, name := range []model.ProductName{model.Power655, model.Power645, model.Power535, model.Keno, model.Bingo18, model.Max3D, model.Max3DPro} {
		draw, err := parseHomeHTML(name, sampleHomeHTML)
		if err != nil {
			t.Fatalf("parseHomeHTML(%s): %v", name, err)
		}
		if draw.GetID() == "" || draw.GetDate() == "" {
			t.Fatalf("parseHomeHTML(%s) empty metadata: %#v", name, draw)
		}
	}
	m3p, _ := parseHomeHTML(model.Max3DPro, sampleHomeHTML)
	if got := m3p.(*model.ThreeDDraw); got.ID != "00822" || got.Result["Giải Đặc biệt"][0] != "493" {
		t.Fatalf("unexpected Max3DPro from home: %#v", got)
	}
	p535, _ := parseHomeHTML(model.Power535, sampleHomeHTML)
	if got := p535.(*model.NumberDraw).Result; len(got) != 6 || got[0] != 5 || got[4] != 34 || got[5] != 12 {
		t.Fatalf("unexpected Power535 from home (should sort main 5 + keep special last): %v", got)
	}
	bg, _ := parseHomeHTML(model.Bingo18, sampleHomeHTML)
	if got := bg.(*model.Bingo18Draw); got.ID != "0202726" || got.Total != 10 || got.LargeSmall != "Hòa" {
		t.Fatalf("unexpected Bingo18 from home: %#v", got)
	}
}

func TestThreeDFallsBackToHomeHTMLWhenMediaJSONFails(t *testing.T) {
	var requested []string
	h := &http.Client{Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
		requested = append(requested, r.URL.String())
		if strings.Contains(r.URL.Host, "media.vietlott.vn") {
			return &http.Response{StatusCode: 500, Body: io.NopCloser(strings.NewReader("error")), Header: make(http.Header)}, nil
		}
		return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(sampleHomeHTML)), Header: make(http.Header)}, nil
	})}
	a, _ := NewProductAdapter(NewClientWithHTTPClient(h), model.Max3D)
	draws, err := a.FetchPage(context.Background(), 0)
	if err != nil || len(draws) != 1 || draws[0].GetID() != "01176" {
		t.Fatalf("draws=%#v err=%v requested=%v", draws, err, requested)
	}
}

func TestAdapterFetchPageUsesGETAndOneIndexedPagination(t *testing.T) {
	var gotMethod, gotURL string
	html := `<div class="mg-kq__table"><table><tbody>
		<tr><th scope="row"><span class="mg-kq__id">#01426</span></th><td>Thứ 5, Ngày 19.11.2026</td><td><span class="mg-balls">` + strings.Repeat(`<span class="mg-ball">1</span>`, 7) + `</span></td></tr>
	</tbody></table></div>`
	h := &http.Client{Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
		gotMethod, gotURL = r.Method, r.URL.String()
		return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(html)), Header: make(http.Header)}, nil
	})}
	a, _ := NewProductAdapter(NewClientWithHTTPClient(h), model.Power655)
	draws, err := a.FetchPage(context.Background(), 1)
	if err != nil || len(draws) != 1 {
		t.Fatalf("draws=%#v err=%v", draws, err)
	}
	if gotMethod != http.MethodGet || gotURL != "https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html?page=2" {
		t.Fatalf("request = %s %s", gotMethod, gotURL)
	}
}

func TestLatestReturnsMaximumIDFromFirstPage(t *testing.T) {
	html := `<div class="mg-kq__table"><table><tbody>
		<tr><th scope="row"><span class="mg-kq__id">#01440</span></th><td>Thứ 3, Ngày 22.12.2026</td><td><span class="mg-balls">` + strings.Repeat(`<span class="mg-ball">1</span>`, 7) + `</span></td></tr>
		<tr><th scope="row"><span class="mg-kq__id">#01441</span></th><td>Thứ 5, Ngày 24.12.2026</td><td><span class="mg-balls">` + strings.Repeat(`<span class="mg-ball">2</span>`, 7) + `</span></td></tr>
	</tbody></table></div>`
	h := &http.Client{Transport: roundTripFunc(func(*http.Request) (*http.Response, error) {
		return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(html)), Header: make(http.Header)}, nil
	})}
	a, _ := NewProductAdapter(NewClientWithHTTPClient(h), model.Power655)
	if got, err := a.Latest(context.Background()); err != nil || got != 1441 {
		t.Fatalf("latest = %d, %v", got, err)
	}
}

func TestFetchPageReturnsEmptySliceWhenNoRows(t *testing.T) {
	h := &http.Client{Transport: roundTripFunc(func(*http.Request) (*http.Response, error) {
		return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(`<div class="mg-kq__table"><table><tbody></tbody></table></div>`)), Header: make(http.Header)}, nil
	})}
	a, _ := NewProductAdapter(NewClientWithHTTPClient(h), model.Power655)
	draws, err := a.FetchPage(context.Background(), 9)
	if err != nil || len(draws) != 0 {
		t.Fatalf("draws = %#v, err = %v, want empty page without error", draws, err)
	}
}

func TestFetchDrawMax3DDrawPopRejectsIncompleteHTML(t *testing.T) {
	h := &http.Client{Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
		if strings.Contains(r.URL.Host, "media.vietlott.vn") {
			return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(sampleMax3DJSON)), Header: make(http.Header)}, nil
		}
		return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(`<div>Không tìm thấy trang</div>`)), Header: make(http.Header)}, nil
	})}
	a, _ := NewProductAdapter(NewClientWithHTTPClient(h), model.Max3D)
	df := a.(*productAdapter)
	if _, err := df.FetchDraw(context.Background(), 1175); err == nil {
		t.Fatal("expected error for incomplete DrawPop HTML")
	}
	draw, err := df.FetchDraw(context.Background(), 1176)
	if err != nil || draw.GetID() != "01176" {
		t.Fatalf("FetchDraw(1176) = %#v, err=%v", draw, err)
	}
}

func TestParseMax3DDrawPopValidHTML(t *testing.T) {
	pop := `<div><h3>Kỳ #01175 - Ngày 23.12.2026</h3>
		<p>Giải Đặc biệt: 538 512</p>
		<p>Giải nhất: 217 993 520 951</p>
		<p>Giải nhì: 095 243 494 142 236 241</p>
		<p>Giải ba: 100 232 609 440 515 595 241 089</p>
	</div>`
	draw, err := parseMax3DDrawPop(model.Max3D, pop, "01175")
	if err != nil {
		t.Fatalf("parseMax3DDrawPop: %v", err)
	}
	raw, _ := json.Marshal(draw)
	if !strings.Contains(string(raw), `"01175"`) || !strings.Contains(string(raw), `"2026-12-23"`) || !strings.Contains(string(raw), `"538"`) {
		t.Fatalf("unexpected JSON: %s", raw)
	}
}
