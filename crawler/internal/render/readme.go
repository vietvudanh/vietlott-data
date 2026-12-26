package render

import (
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"time"
)

// products lists every dataset in Python-config order with the Go file name.
var products = []struct {
	key  string
	file string
}{
	{"power_655", "power655.jsonl"},
	{"power_645", "power645.jsonl"},
	{"power_535", "power535.jsonl"},
	{"keno", "keno.jsonl"},
	{"3d", "3d.jsonl"},
	{"3d_pro", "3d_pro.jsonl"},
	{"bingo18", "bingo18.jsonl"},
}

const readmeHeader = `# Vietlott Data

[![Go](https://img.shields.io/badge/go-1.27%2B-00ADD8.svg)](https://go.dev/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Data Updated](https://img.shields.io/badge/data-daily%20updated-brightgreen.svg)](https://github.com/vietvudanh/vietlott-data/commits/main)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Deployed-blue)](https://vietvudanh.github.io/vietlott-data/)

> **Open Historical Vietlott Lottery Dataset — Free NDJSON Downloads, Daily Updates, Statistics & Go/Python Tools**
>
> Complete draw history crawled daily from [vietlott.vn](https://vietlott.vn/) for all seven official Vietlott games: Power 6/55, Mega 6/45, Power 5/35, Keno, Max 3D, Max 3D Pro, and Bingo18.

**Dữ liệu kết quả xổ số Vietlott đầy đủ, miễn phí, cập nhật hàng ngày** (Power 6/55, Mega 6/45, Power 5/35, Keno, Max 3D, Max 3D Pro, Bingo18) - open historical Vietlott draw results in NDJSON, from the first draw, MIT licensed. Raw files live in [data/](data/); see [llms.txt](https://vietvudanh.github.io/vietlott-data/llms.txt) and [Data Schema](https://vietvudanh.github.io/vietlott-data/data-schema/) for machine-readable and developer references.

## Links

- [Website (Vietnamese)](https://vietvudanh.github.io/vietlott-data/) & [English Portal (/en/)](https://vietvudanh.github.io/vietlott-data/en/) - Interactive dataset portal & statistics
- [Data Schema Reference](https://vietvudanh.github.io/vietlott-data/data-schema/) & [Python/Polars Examples](https://vietvudanh.github.io/vietlott-data/python-examples/)
- [Blog Post](https://open.substack.com/pub/vietvudanh/p/minh-a-tao-repo-vietlott-data-the) - About this project
- [Crawler Performance Benchmark](docs/BENCHMARK.md) - Speed & resource comparison: Go vs Python crawler

## Supported Lottery Products & Data Schema

| Product | Raw NDJSON File | Dedicated Page | Official Results | ` + "`result`" + ` Field Structure |
|---------|-----------------|----------------|------------------|--------------------------|
| **Power 6/55** | [data/power655.jsonl](data/power655.jsonl) | [/power-6-55/](https://vietvudanh.github.io/vietlott-data/power-6-55/) | [Vietlott 6/55](https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html) | ` + "`int[7]`" + `: 6 main numbers (1–55) + **1 bonus number** (` + "`result[6]`" + `) |
| **Mega 6/45** | [data/power645.jsonl](data/power645.jsonl) | [/mega-6-45/](https://vietvudanh.github.io/vietlott-data/mega-6-45/) | [Vietlott 6/45](https://vietlott.vn/vi/san-pham/mega-6-45/ket-qua.html) | ` + "`int[6]`" + `: 6 winning numbers (1–45), **NO bonus number** |
| **Power 5/35** | [data/power535.jsonl](data/power535.jsonl) | [/power-5-35/](https://vietvudanh.github.io/vietlott-data/power-5-35/) | [Vietlott 5/35](https://vietlott.vn/vi/san-pham/lotto-5-35/ket-qua.html) | ` + "`int[6]`" + `: 5 main numbers (1–35) + **1 special number** (` + "`result[5]`" + `) |
| **Keno** | [data/keno.jsonl](data/keno.jsonl) | [/keno/](https://vietvudanh.github.io/vietlott-data/keno/) | [Vietlott Keno](https://vietlott.vn/vi/san-pham/keno/ket-qua.html) | ` + "`int[20]`" + `: 20 numbers (1–80), plus ` + "`big_small`" + ` & ` + "`odd_even`" + ` |
| **Max 3D** | [data/3d.jsonl](data/3d.jsonl) | [/max-3d/](https://vietvudanh.github.io/vietlott-data/max-3d/) | [Vietlott Max 3D](https://vietlott.vn/vi/san-pham/max-3d/ket-qua.html) | ` + "`object`" + `: 4 prize tiers (` + "`Giải Đặc biệt`" + `, ` + "`Nhất`" + `, ` + "`Nhì`" + `, ` + "`ba`" + `) -> 20 3-digit strings |
| **Max 3D Pro** | [data/3d_pro.jsonl](data/3d_pro.jsonl) | [/max-3d-pro/](https://vietvudanh.github.io/vietlott-data/max-3d-pro/) | [Vietlott Max 3D Pro](https://vietlott.vn/vi/san-pham/max-3d-pro/ket-qua.html) | ` + "`object`" + `: 4 prize tiers -> 20 3-digit strings |
| **Bingo18** | [data/bingo18.jsonl](data/bingo18.jsonl) | [/bingo18/](https://vietvudanh.github.io/vietlott-data/bingo18/) | [Vietlott Bingo18](https://vietlott.vn/vi/san-pham/bingo-18/ket-qua.html) | ` + "`int[3]`" + `: 3 numbers (1–6), plus ` + "`total`" + ` (3–18) & ` + "`large_small`" + ` |
`

const readmeTOC = `## Table of Contents

- [Links](#links)
- [Supported Lottery Products & Data Schema](#supported-lottery-products--data-schema)
- [Quick Python Usage Example](#quick-python-usage-example)
- [Predictions](#predictions)
- [Data Statistics](#data-statistics)
- [Power 6/55 Analysis](#power-655-analysis)
  - [Recent Results](#recent-results-last-10-draws)
  - [Number Frequency (All Time)](#number-frequency-all-time)
  - [Frequency Analysis by Period](#frequency-analysis-by-period)
  - [Top 10 Numbers by Days Since Last Appearance](#top-10-numbers-by-days-since-last-appearance)
  - [Days Since Last Appearance - All Numbers](#days-since-last-appearance---all-numbers)
- [How It Works](#how-it-works)
- [Installation & Usage](#installation--usage)
- [Citation & Attribution](#citation--attribution)
- [License](#license)

## Quick Python Usage Example

` + "```python" + `
import polars as pl

# Load Power 6/55 directly from raw NDJSON
df = pl.read_ndjson("https://raw.githubusercontent.com/vietvudanh/vietlott-data/main/data/power655.jsonl")
df = df.with_columns([
    pl.col("date").str.to_date(),
    pl.col("result").list.slice(0, 6).alias("main_numbers"),
    pl.col("result").list.get(6).alias("bonus_number"),
])
print(df.head(5))
` + "```" + `
`

const readmeHowItWorks = `## How It Works

Vietlott blocks non-Vietnam IPs ([issue #13](https://github.com/vietvudanh/vietlott-data/issues/13)), so crawling runs on a scheduled local runner (` + "`bin/github_data.sh`" + `) and commits updated data back to GitHub.

For architecture and runner setup, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md). For performance and speed metrics comparing Go vs Python, see [docs/BENCHMARK.md](docs/BENCHMARK.md).
`

const readmeInstall = `## Installation & Usage

### Go crawler (recommended)

Requires Go 1.27+. Vietlott only answers Vietnamese IPs, so run it from Vietnam.

` + "```bash" + `
make build-crawler                       # builds bin/vietlott-crawler
./bin/vietlott-crawler status            # existing vs latest draw per product
./bin/vietlott-crawler sync --all        # fetch latest draws and backfill gaps
./bin/vietlott-crawler sync --product keno --max-draws 100
./bin/vietlott-crawler render-readme     # regenerate readme.md
./bin/vietlott-crawler render-docs       # regenerate docs/index.html

# Products: power655, power645, power535, keno, bingo18, 3d, 3d_pro
` + "```" + `

### Python CLI (legacy, deprecated)

The Python crawler stays available through the PyPI package and will be removed in a future release.

` + "```bash" + `
# Crawl latest data
uv run vietlott-crawl keno

# Backfill missing data
uv run vietlott-missing power_655

# Available products: power_655, power_645, power_535, keno, 3d, 3d_pro, bingo18
` + "```" + `

### Development Setup

` + "```bash" + `
git clone https://github.com/vietvudanh/vietlott-data.git
cd vietlott-data
uv sync --dev
uv run pytest
` + "```" + `

## Citation & Attribution

If you use this dataset in research, articles, or applications, please cite it as:

` + "```bibtex" + `
@misc{vietlott_data,
  author       = {Viet Vu Danh},
  title        = {Vietlott Data: Open Historical Vietnamese Lottery Dataset (NDJSON)},
  year         = {2026},
  url          = {https://github.com/vietvudanh/vietlott-data},
  note         = {MIT License. Source data from vietlott.vn, updated daily.}
}
` + "```" + `

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE).

---

<div align="center">
  <strong>If you find this project useful, please consider giving it a star!</strong>
</div>
`

func freqTable(freq []FreqRow) string {
	cols := []string{"result", "count", "%"}
	rows := make([][]string, 0, len(freq))
	for _, r := range freq {
		rows = append(rows, []string{strconv.Itoa(r.Result), strconv.Itoa(r.Count), formatFloat(r.Pct)})
	}
	cols, rows = BalanceColumns(cols, rows, 20)
	return MarkdownTable(cols, rows)
}

func daysTable(rows []DaysRow) string {
	out := make([][]string, 0, len(rows))
	for _, r := range rows {
		out = append(out, []string{strconv.Itoa(r.Result), formatDate(r.LastDate), strconv.Itoa(r.Days)})
	}
	return MarkdownTable([]string{"result", "last_date", "days_since"}, out)
}

func daysTableBalanced(rows []DaysRow) string {
	cols := []string{"result", "last_date", "days_since"}
	out := make([][]string, 0, len(rows))
	for _, r := range rows {
		out = append(out, []string{strconv.Itoa(r.Result), formatDate(r.LastDate), strconv.Itoa(r.Days)})
	}
	cols, out = BalanceColumns(cols, out, 20)
	return MarkdownTable(cols, out)
}

func filterSince(draws []Draw, cutoff time.Time) []Draw {
	out := draws[:0:0]
	for _, d := range draws {
		if !d.Date.Before(cutoff) {
			out = append(out, d)
		}
	}
	return out
}

func dataOverview(dataDir string) string {
	header := "| Product | Total Draws | Start Date | End Date | Total Records | First ID | Latest ID |"
	sep := "| --- | --- | --- | --- | --- | --- | --- |"
	body := []string{}
	for _, p := range products {
		draws, err := LoadDraws(filepath.Join(dataDir, p.file))
		if err != nil || len(draws) == 0 {
			continue
		}
		dates := map[string]struct{}{}
		ids := map[string]struct{}{}
		var loDate, hiDate, loID, hiID string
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
			if first || d.ID < loID {
				loID = d.ID
			}
			if first || d.ID > hiID {
				hiID = d.ID
			}
			first = false
		}
		body = append(body, "| "+strings.Join([]string{
			pythonTitle(p.key),
			strconv.Itoa(len(dates)),
			loDate, hiDate,
			strconv.Itoa(len(ids)),
			loID, hiID,
		}, " | ")+" |")
	}
	if len(body) == 0 {
		return "No data available"
	}
	return strings.Join(append([]string{header, sep}, body...), "\n")
}

func power655Analysis(draws []Draw, now time.Time) string {
	if len(draws) == 0 {
		return "## Power 6/55 Analysis\n\n> No data available for analysis."
	}
	today := time.Date(now.Year(), now.Month(), now.Day(), 0, 0, 0, 0, time.UTC)
	statsAll := freqTable(Frequency(draws))
	stats30 := freqTable(Frequency(filterSince(draws, today.AddDate(0, 0, -30))))
	stats60 := freqTable(Frequency(filterSince(draws, today.AddDate(0, 0, -60))))
	stats90 := freqTable(Frequency(filterSince(draws, today.AddDate(0, 0, -90))))

	recent := draws
	if len(recent) > 10 {
		recent = recent[:10]
	}
	recentRows := make([][]string, 0, len(recent))
	for _, d := range recent {
		recentRows = append(recentRows, []string{formatDate(d.Date), d.ID, formatIntList(d.Result), d.ProcessTime})
	}
	recentMD := MarkdownTable([]string{"date", "id", "result", "process_time"}, recentRows)

	days := DaysSince(draws)
	top10 := days
	if len(top10) > 10 {
		top10 = top10[:10]
	}
	byResult := append([]DaysRow{}, days...)
	sortByResult(byResult)

	var b strings.Builder
	b.WriteString("## Power 6/55 Analysis\n\n### Recent Results (Last 10 draws)\n")
	b.WriteString(recentMD)
	b.WriteString("\n\n### Number Frequency (All Time)\n")
	b.WriteString(statsAll)
	b.WriteString("\n\n### Frequency Analysis by Period\n\n#### Last 30 Days\n")
	b.WriteString(stats30)
	b.WriteString("\n\n#### Last 60 Days\n")
	b.WriteString(stats60)
	b.WriteString("\n\n#### Last 90 Days\n")
	b.WriteString(stats90)
	b.WriteString("\n\n### Top 10 Numbers by Days Since Last Appearance\n")
	b.WriteString(daysTable(top10))
	b.WriteString("\n\n### Days Since Last Appearance - All Numbers\n")
	b.WriteString(daysTableBalanced(byResult))
	return b.String()
}

// RenderReadme generates the full readme content from dataDir.
func RenderReadme(dataDir string, now time.Time) (string, error) {
	power655, err := LoadDraws(filepath.Join(dataDir, "power655.jsonl"))
	if err != nil {
		power655 = nil
	}
	sections := []string{
		strings.TrimSpace(readmeHeader),
		strings.TrimSpace(readmeTOC),
		"## Predictions\n\nPrediction models are at [/src/machine_learning](./src/machine_learning/).\n\nFor background on these models, see the [Machine Learning README](./src/machine_learning/).",
		"## Data Statistics\n\n" + dataOverview(dataDir),
		strings.TrimSpace(power655Analysis(power655, now)),
		strings.TrimSpace(readmeHowItWorks),
		strings.TrimSpace(readmeInstall),
	}
	return strings.Join(sections, "\n\n") + "\n", nil
}

// WriteReadme renders and writes readme.md into root.
func WriteReadme(root string, now time.Time) error {
	content, err := RenderReadme(filepath.Join(root, "data"), now)
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(root, "readme.md"), []byte(content), 0o644)
}
