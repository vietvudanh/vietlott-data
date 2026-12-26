package render

import (
	"fmt"
	"os"
	"path/filepath"
	"regexp"
	"strings"
)

const blogPostURL = "https://open.substack.com/pub/vietvudanh/p/minh-a-tao-repo-vietlott-data-the"

const blogPostBadge = `
                    <a
                        href="` + blogPostURL + `"
                        class="badge"
                        target="_blank"
                    >
                        <span
                            data-vi="Bài viết Blog"
                            data-en="Blog Post"
                            >Bài viết Blog</span
                        >
                    </a>`

const mlReadmeURL = "https://github.com/vietvudanh/vietlott-data/blob/main/src/machine_learning"
const benchmarkURL = "https://github.com/vietvudanh/vietlott-data/blob/main/docs/BENCHMARK.md"

const mlSection = `<!-- BEGIN_MACHINE_LEARNING_SECTION -->
            <section class="section">
                <div class="banner-grid">
                    <a
                        href="` + mlReadmeURL + `"
                        target="_blank"
                        rel="noreferrer"
                        class="ml-card-banner"
                    >
                        <div class="ml-card-content">
                            <div class="ml-card-icon">
                                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/></svg>
                            </div>
                            <div class="ml-card-text">
                                <h3 data-vi="Phân tích Machine Learning" data-en="Machine Learning Analysis">Phân tích Machine Learning</h3>
                                <p data-vi="Khám phá các mô hình dự đoán và backtest dữ liệu xổ số Vietlott" data-en="Explore prediction models and backtesting for Vietlott lottery data">Khám phá các mô hình dự đoán và backtest dữ liệu xổ số Vietlott</p>
                            </div>
                        </div>
                        <div class="ml-card-arrow">
                            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
                        </div>
                    </a>

                    <a
                        href="` + benchmarkURL + `"
                        target="_blank"
                        rel="noreferrer"
                        class="ml-card-banner banner-emerald"
                    >
                        <div class="ml-card-content">
                            <div class="ml-card-icon" style="background-color: #059669;">
                                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
                            </div>
                            <div class="ml-card-text">
                                <h3 data-vi="So sánh Tốc độ Crawler (Go vs Python)" data-en="Crawler Benchmark (Go vs Python)">So sánh Tốc độ Crawler (Go vs Python)</h3>
                                <p data-vi="Hiệu năng, độ trễ và tài nguyên RAM giữa bộ cào Go và Python legacy" data-en="Latency, throughput, and memory comparison between Go and legacy Python crawlers">Hiệu năng, độ trễ và tài nguyên RAM giữa bộ cào Go và Python legacy</p>
                            </div>
                        </div>
                        <div class="ml-card-arrow">
                            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
                        </div>
                    </a>
                </div>
            </section>
            <!-- END_MACHINE_LEARNING_SECTION -->`

const daysSinceSectionTemplate = `<!-- BEGIN_DAYS_SINCE_SECTION -->
            <section class="section" id="analysis">
                <div class="section-header-row">
                    <div class="section-header">
                        <span class="section-eyebrow" data-vi="Phân tích Thống kê" data-en="Statistical Analysis">Phân tích Thống kê</span>
                        <h2
                            class="section-title"
                            data-vi="Power 6/55 — Số ngày vắng mặt"
                            data-en="Power 6/55 — Days Since Last Appearance"
                        >
                            Power 6/55 — Số ngày vắng mặt
                        </h2>
                    </div>
                    <div class="heatmap-legend" aria-label="Days absent legend">
                        <span class="legend-item"><span class="legend-swatch heat-fresh"></span>0d</span>
                        <span class="legend-item"><span class="legend-swatch heat-recent"></span>1–14d</span>
                        <span class="legend-item"><span class="legend-swatch heat-warm"></span>15–29d</span>
                        <span class="legend-item"><span class="legend-swatch heat-cold"></span>30+d</span>
                    </div>
                </div>
                <div class="analysis-grid">
                    <div class="card analysis-card">
                        <div class="analysis-card-header">
                            <h3
                                data-vi="Top 10 lâu chưa ra"
                                data-en="Top 10 Longest Absent"
                            >
                                Top 10 lâu chưa ra
                            </h3>
                            <span class="analysis-card-meta">Max %dd</span>
                        </div>
                        <div class="cold-rank-list">
%s
                        </div>
                    </div>
                    <div class="card analysis-card">
                        <div class="analysis-card-header">
                            <h3
                                data-vi="Ma trận tất cả 55 số (01–55)"
                                data-en="All 55 Numbers Matrix (01–55)"
                            >
                                Ma trận tất cả 55 số (01–55)
                            </h3>
                            <div class="heatmap-toolbar">
                                <div class="segmented-control" role="group" aria-label="Sort numbers">
                                    <button type="button" class="segmented-btn matrix-sort-btn active" data-sort="num">01→55</button>
                                    <button type="button" class="segmented-btn matrix-sort-btn" data-sort="days" data-vi="Lâu nhất" data-en="Longest">Lâu nhất</button>
                                </div>
                            </div>
                        </div>
                        <div class="number-matrix">
%s
                        </div>
                    </div>
                </div>
            </section>
            <!-- END_DAYS_SINCE_SECTION -->`

var productNameMap = map[string]string{
	"Power 655": "Power 655",
	"Power 645": "Power 645",
	"Power 535": "Power 535",
	"Keno":      "Keno",
	"3D":        "3D",
	"3D Pro":    "3D Pro",
	"Bingo18":   "Bingo18",
}

type productStat struct {
	name         string
	totalDraws   int
	startDate    string
	endDate      string
	totalRecords int
}

func dataStats(dataDir string) []productStat {
	var stats []productStat
	for _, p := range products {
		draws, err := LoadDraws(filepath.Join(dataDir, p.file))
		if err != nil || len(draws) == 0 {
			continue
		}
		dates := map[string]struct{}{}
		ids := map[string]struct{}{}
		var loDate, hiDate string
		first := true
		for _, d := range draws {
			if ds := formatDate(d.Date); ds != "" {
				dates[ds] = struct{}{}
				if first || ds < loDate {
					loDate = ds
				}
				if first || ds > hiDate {
					hiDate = ds
				}
			}
			ids[d.ID] = struct{}{}
			first = false
		}
		stats = append(stats, productStat{
			name:         pythonTitle(p.key),
			totalDraws:   len(dates),
			startDate:    loDate,
			endDate:      hiDate,
			totalRecords: len(ids),
		})
	}
	return stats
}

func statsTableRows(stats []productStat) string {
	rows := make([]string, 0, len(stats))
	for _, s := range stats {
		name := s.name
		if mapped, ok := productNameMap[name]; ok {
			name = mapped
		}
		rows = append(rows, fmt.Sprintf(`                                <tr>
                                    <td><strong>%s</strong></td>
                                    <td>%s</td>
                                    <td>%s</td>
                                    <td>%s</td>
                                    <td>%s</td>
                                </tr>`, name, formatThousands(s.totalDraws), s.startDate, s.endDate, formatThousands(s.totalRecords)))
	}
	return strings.Join(rows, "\n")
}

func heatClass(days int) string {
	switch {
	case days == 0:
		return "heat-fresh"
	case days <= 14:
		return "heat-recent"
	case days <= 29:
		return "heat-warm"
	default:
		return "heat-cold"
	}
}

func shortDate(dateStr string) string {
	if len(dateStr) == 10 {
		return dateStr[5:]
	}
	return dateStr
}

func coldRankItems(rows []DaysRow, maxDays int) string {
	if maxDays < 1 {
		maxDays = 1
	}
	out := make([]string, 0, len(rows))
	for i, r := range rows {
		pct := (r.Days*100 + maxDays/2) / maxDays
		topClass := ""
		if i < 3 {
			topClass = " is-top3"
		}
		out = append(out, fmt.Sprintf(`                            <div class="cold-rank-item%s">
                                <span class="rank-idx">%02d</span>
                                <span class="ball-badge">%02d</span>
                                <div class="cold-bar-col">
                                    <div class="cold-bar-track"><div class="cold-bar-fill" style="width: %d%%"></div></div>
                                    <span class="cold-date">%s</span>
                                </div>
                                <span class="cold-days-val">%dd</span>
                            </div>`, topClass, i+1, r.Result, pct, formatDate(r.LastDate), r.Days))
	}
	return strings.Join(out, "\n")
}

func numberMatrixTiles(rows []DaysRow) string {
	out := make([]string, 0, len(rows))
	for _, r := range rows {
		ds := formatDate(r.LastDate)
		out = append(out, fmt.Sprintf(`                            <div class="num-tile %s" data-num="%d" data-days="%d" title="#%02d · %s · %dd">
                                <span class="num-tile-id">%02d</span>
                                <span class="num-tile-days">%dd</span>
                                <span class="num-tile-date">%s</span>
                            </div>`, heatClass(r.Days), r.Result, r.Days, r.Result, ds, r.Days, r.Result, r.Days, shortDate(ds)))
	}
	return strings.Join(out, "\n")
}

func daysSinceSection(draws []Draw) string {
	if len(draws) == 0 {
		return ""
	}
	days := DaysSince(draws)
	top10 := days
	if len(top10) > 10 {
		top10 = top10[:10]
	}
	maxDays := 0
	if len(top10) > 0 {
		maxDays = top10[0].Days
	}
	byResult := append([]DaysRow{}, days...)
	sortByResult(byResult)
	return fmt.Sprintf(daysSinceSectionTemplate, maxDays, coldRankItems(top10, maxDays), numberMatrixTiles(byResult))
}

// replaceInner substitutes every match of pattern (which must wrap the
// replaceable region in its second capture group) with newContent,
// preserving the surrounding markers. It mirrors the Python re.sub calls
// that keep surrounding markers via backreferences.
func replaceInner(html, pattern, newContent string) string {
	re := regexp.MustCompile(pattern)
	var b strings.Builder
	prev := 0
	for _, loc := range re.FindAllStringSubmatchIndex(html, -1) {
		b.WriteString(html[prev:loc[4]])
		b.WriteString(newContent)
		prev = loc[5]
	}
	b.WriteString(html[prev:])
	return b.String()
}

// replaceWhole substitutes whole matches of pattern with newContent.
func replaceWhole(html, pattern, newContent string) string {
	return regexp.MustCompile(pattern).ReplaceAllString(html, newContent)
}

func renderSitemap(latestDate string) string {
	pages := []struct {
		loc      string
		priority string
	}{
		{"https://vietvudanh.github.io/vietlott-data/", "1.0"},
		{"https://vietvudanh.github.io/vietlott-data/en/", "0.9"},
		{"https://vietvudanh.github.io/vietlott-data/power-6-55/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/mega-6-45/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/power-5-35/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/keno/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/max-3d/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/max-3d-pro/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/bingo18/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/data-schema/", "0.8"},
		{"https://vietvudanh.github.io/vietlott-data/python-examples/", "0.8"},
	}
	var b strings.Builder
	b.WriteString(`<?xml version="1.0" encoding="UTF-8"?>` + "\n")
	b.WriteString(`<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">` + "\n")
	for _, p := range pages {
		if latestDate != "" {
			b.WriteString(fmt.Sprintf("  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>daily</changefreq><priority>%s</priority></url>\n", p.loc, latestDate, p.priority))
		} else {
			b.WriteString(fmt.Sprintf("  <url><loc>%s</loc><changefreq>daily</changefreq><priority>%s</priority></url>\n", p.loc, p.priority))
		}
	}
	b.WriteString(`</urlset>` + "\n")
	return b.String()
}

// UpdateDocsHTML regenerates the statistics inside docs/index.html,
// as well as the English homepage, product pages, developer pages, and sitemap.xml.
func UpdateDocsHTML(root string) error {
	dataDir := filepath.Join(root, "data")
	htmlPath := filepath.Join(root, "docs", "index.html")
	raw, err := os.ReadFile(htmlPath)
	if err != nil {
		return err
	}
	html := string(raw)

	stats := dataStats(dataDir)
	rows := statsTableRows(stats)
	html = replaceInner(html, `(?s)(<tbody>)(.*?)(</tbody>)`, "\n"+rows+"\n                            ")

	statByKey := map[string]productStat{}
	for _, p := range products {
		draws, err := LoadDraws(filepath.Join(dataDir, p.file))
		if err != nil || len(draws) == 0 {
			continue
		}
		for _, s := range stats {
			if s.name == pythonTitle(p.key) {
				statByKey[p.key] = s
				break
			}
		}
	}
	var latestDate string
	for _, s := range stats {
		if s.endDate > latestDate {
			latestDate = s.endDate
		}
	}

	if latestDate != "" {
		freshnessBlock := fmt.Sprintf(`<!-- BEGIN_DATA_FRESHNESS -->
                    <span class="badge" id="data-freshness-badge">
                        <span data-vi="Dữ liệu mới nhất: %s" data-en="Data last updated: %s">Dữ liệu mới nhất: %s</span>
                    </span>
                    <!-- END_DATA_FRESHNESS -->`, latestDate, latestDate, latestDate)
		html = replaceWhole(html, `(?s)<!-- BEGIN_DATA_FRESHNESS -->.*?<!-- END_DATA_FRESHNESS -->`, freshnessBlock)
		html = replaceWhole(html, `"dateModified":\s*"[^"]*"`, fmt.Sprintf(`"dateModified": "%s"`, latestDate))
		html = replaceWhole(html, `"temporalCoverage":\s*"2017-08-01/[^"]*"`, fmt.Sprintf(`"temporalCoverage": "2017-08-01/%s"`, latestDate))
	}

	power655, err := LoadDraws(filepath.Join(dataDir, "power655.jsonl"))
	if err != nil {
		power655 = nil
	}
	section := daysSinceSection(power655)
	html = replaceWhole(html, `(?s)<!-- BEGIN_DAYS_SINCE_SECTION -->.*?<!-- END_DAYS_SINCE_SECTION -->`, section)

	if !strings.Contains(html, blogPostURL) {
		badges := regexp.MustCompile(`(?s)(<div class="badges">.*?)(</div>)`)
		loc := badges.FindStringSubmatchIndex(html)
		if loc != nil {
			html = html[:loc[2]] + blogPostBadge + "\n                " + html[loc[3]:]
		}
	}

	ml := regexp.MustCompile(`(?s)<!-- BEGIN_MACHINE_LEARNING_SECTION -->.*?<!-- END_MACHINE_LEARNING_SECTION -->`)
	if ml.FindString(html) != "" {
		html = replaceWhole(html, `(?s)<!-- BEGIN_MACHINE_LEARNING_SECTION -->.*?<!-- END_MACHINE_LEARNING_SECTION -->`, mlSection)
	}

	if err := os.WriteFile(htmlPath, []byte(html), 0o644); err != nil {
		return err
	}

	// Render dedicated product pages, English version, developer pages, and sitemap
	if err := writePageFile(root, "en", renderEnglishHomePage(stats, latestDate, power655)); err != nil {
		return err
	}
	if err := writePageFile(root, "data-schema", renderDataSchemaPage()); err != nil {
		return err
	}
	if err := writePageFile(root, "python-examples", renderPythonExamplesPage()); err != nil {
		return err
	}
	for _, cfg := range productPageConfigs {
		draws, _ := LoadDraws(filepath.Join(dataDir, cfg.file))
		st := statByKey[cfg.key]
		if st.name == "" {
			st.name = pythonTitle(cfg.key)
		}
		if err := writePageFile(root, cfg.slug, renderProductPage(cfg, draws, st)); err != nil {
			return err
		}
	}
	sitemapPath := filepath.Join(root, "docs", "sitemap.xml")
	return os.WriteFile(sitemapPath, []byte(renderSitemap(latestDate)), 0o644)
}
