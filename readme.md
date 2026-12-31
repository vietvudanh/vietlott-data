# Vietlott Data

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

| Product | Raw NDJSON File | Dedicated Page | Official Results | `result` Field Structure |
|---------|-----------------|----------------|------------------|--------------------------|
| **Power 6/55** | [data/power655.jsonl](data/power655.jsonl) | [/power-6-55/](https://vietvudanh.github.io/vietlott-data/power-6-55/) | [Vietlott 6/55](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/655) | `int[7]`: 6 main numbers (1–55) + **1 bonus number** (`result[6]`) |
| **Mega 6/45** | [data/power645.jsonl](data/power645.jsonl) | [/mega-6-45/](https://vietvudanh.github.io/vietlott-data/mega-6-45/) | [Vietlott 6/45](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/645) | `int[6]`: 6 winning numbers (1–45), **NO bonus number** |
| **Power 5/35** | [data/power535.jsonl](data/power535.jsonl) | [/power-5-35/](https://vietvudanh.github.io/vietlott-data/power-5-35/) | [Vietlott 5/35](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/535) | `int[6]`: 5 main numbers (1–35) + **1 special number** (`result[5]`) |
| **Keno** | [data/keno.jsonl](data/keno.jsonl) | [/keno/](https://vietvudanh.github.io/vietlott-data/keno/) | [Vietlott Keno](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/winning-number-keno) | `int[20]`: 20 numbers (1–80), plus `big_small` & `odd_even` |
| **Max 3D** | [data/3d.jsonl](data/3d.jsonl) | [/max-3d/](https://vietvudanh.github.io/vietlott-data/max-3d/) | [Vietlott Max 3D](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/max-3d) | `object`: 4 prize tiers (`Giải Đặc biệt`, `Nhất`, `Nhì`, `ba`) -> 20 3-digit strings |
| **Max 3D Pro** | [data/3d_pro.jsonl](data/3d_pro.jsonl) | [/max-3d-pro/](https://vietvudanh.github.io/vietlott-data/max-3d-pro/) | [Vietlott Max 3D Pro](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/max-3dpro) | `object`: 4 prize tiers -> 20 3-digit strings |
| **Bingo18** | [data/bingo18.jsonl](data/bingo18.jsonl) | [/bingo18/](https://vietvudanh.github.io/vietlott-data/bingo18/) | [Vietlott Bingo18](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/winning-number-bingo18) | `int[3]`: 3 numbers (1–6), plus `total` (3–18) & `large_small` |


## Table of Contents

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

```python
import polars as pl

# Load Power 6/55 directly from raw NDJSON
df = pl.read_ndjson("https://raw.githubusercontent.com/vietvudanh/vietlott-data/main/data/power655.jsonl")
df = df.with_columns([
    pl.col("date").str.to_date(),
    pl.col("result").list.slice(0, 6).alias("main_numbers"),
    pl.col("result").list.get(6).alias("bonus_number"),
])
print(df.head(5))
```


## Predictions

Prediction models are at [/src/machine_learning](./src/machine_learning/).

For background on these models, see the [Machine Learning README](./src/machine_learning/).

## Data Statistics

| Product | Total Draws | Start Date | End Date | Total Records | First ID | Latest ID |
| --- | --- | --- | --- | --- | --- | --- |
| Power 655 | 1443 | 2017-08-01 | 2026-12-29 | 1443 | 00001 | 01443 |
| Power 645 | 1411 | 2017-10-25 | 2026-12-30 | 1411 | 00198 | 01608 |
| Power 535 | 550 | 2025-06-29 | 2026-12-30 | 1100 | 00001 | 01100 |
| Keno | 784 | 2022-12-04 | 2026-12-31 | 97465 | #0110271 | #0308476 |
| 3D | 1178 | 2019-04-22 | 2026-12-30 | 1178 | 00001 | 01178 |
| 3D Pro | 824 | 2021-09-14 | 2026-12-29 | 824 | 00001 | 00824 |
| Bingo18 | 757 | 2024-12-03 | 2026-12-31 | 107703 | 0083123 | 0203539 |

## Power 6/55 Analysis

### Recent Results (Last 10 draws)
| date | id | result | process_time |
| --- | --- | --- | --- |
| 2026-12-29 | 01443 | [14, 17, 25, 44, 46, 49, 34] | 2026-12-29T12:00:06Z |
| 2026-12-26 | 01442 | [7, 20, 21, 44, 45, 51, 46] | 2026-12-26T12:00:07Z |
| 2026-12-24 | 01441 | [4, 7, 14, 19, 21, 45, 18] | 2026-12-25T21:36:09+07:00 |
| 2026-12-22 | 01440 | [5, 18, 19, 21, 44, 45, 34] | 2026-12-22T12:00:06Z |
| 2026-12-19 | 01439 | [2, 6, 9, 10, 27, 51, 14] | 2026-12-19T12:00:06Z |
| 2026-12-17 | 01438 | [14, 23, 39, 44, 53, 55, 24] | 2026-12-17T12:00:07Z |
| 2026-12-15 | 01437 | [4, 7, 12, 20, 34, 40, 39] | 2026-12-15T12:00:06Z |
| 2026-12-12 | 01436 | [3, 17, 39, 41, 42, 43, 49] | 2026-12-12T12:00:05Z |
| 2026-12-10 | 01435 | [3, 16, 37, 41, 43, 54, 9] | 2026-12-10T12:00:05Z |
| 2026-12-08 | 01434 | [2, 3, 5, 15, 34, 44, 29] | 2026-12-08T12:00:05Z |

### Number Frequency (All Time)
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | 1.92 |  | 21 | 183 | 1.81 |  | 41 | 213 | 2.11 |
| 2 | 168 | 1.66 |  | 22 | 210 | 2.08 |  | 42 | 186 | 1.84 |
| 3 | 194 | 1.92 |  | 23 | 195 | 1.93 |  | 43 | 204 | 2.02 |
| 4 | 151 | 1.5 |  | 24 | 185 | 1.83 |  | 44 | 190 | 1.88 |
| 5 | 188 | 1.86 |  | 25 | 167 | 1.65 |  | 45 | 190 | 1.88 |
| 6 | 150 | 1.49 |  | 26 | 170 | 1.68 |  | 46 | 187 | 1.85 |
| 7 | 168 | 1.66 |  | 27 | 171 | 1.69 |  | 47 | 181 | 1.79 |
| 8 | 198 | 1.96 |  | 28 | 165 | 1.63 |  | 48 | 193 | 1.91 |
| 9 | 201 | 1.99 |  | 29 | 194 | 1.92 |  | 49 | 181 | 1.79 |
| 10 | 170 | 1.68 |  | 30 | 165 | 1.63 |  | 50 | 186 | 1.84 |
| 11 | 192 | 1.9 |  | 31 | 192 | 1.9 |  | 51 | 203 | 2.01 |
| 12 | 185 | 1.83 |  | 32 | 189 | 1.87 |  | 52 | 184 | 1.82 |
| 13 | 180 | 1.78 |  | 33 | 182 | 1.8 |  | 53 | 193 | 1.91 |
| 14 | 189 | 1.87 |  | 34 | 206 | 2.04 |  | 54 | 173 | 1.71 |
| 15 | 170 | 1.68 |  | 35 | 173 | 1.71 |  | 55 | 185 | 1.83 |
| 16 | 180 | 1.78 |  | 36 | 174 | 1.72 |  |  |  |  |
| 17 | 167 | 1.65 |  | 37 | 164 | 1.62 |  |  |  |  |
| 18 | 188 | 1.86 |  | 38 | 179 | 1.77 |  |  |  |  |
| 19 | 179 | 1.77 |  | 39 | 181 | 1.79 |  |  |  |  |
| 20 | 196 | 1.94 |  | 40 | 198 | 1.96 |  |  |  |  |

### Frequency Analysis by Period

#### Last 30 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 3 | 3.3 |  | 23 | 1 | 1.1 |  | 51 | 2 | 2.2 |
| 3 | 3 | 3.3 |  | 24 | 1 | 1.1 |  | 52 | 1 | 1.1 |
| 4 | 2 | 2.2 |  | 25 | 2 | 2.2 |  | 53 | 1 | 1.1 |
| 5 | 2 | 2.2 |  | 27 | 1 | 1.1 |  | 54 | 1 | 1.1 |
| 6 | 1 | 1.1 |  | 28 | 1 | 1.1 |  | 55 | 1 | 1.1 |
| 7 | 3 | 3.3 |  | 29 | 1 | 1.1 |  |  |  |  |
| 8 | 2 | 2.2 |  | 30 | 1 | 1.1 |  |  |  |  |
| 9 | 3 | 3.3 |  | 34 | 4 | 4.4 |  |  |  |  |
| 10 | 1 | 1.1 |  | 37 | 2 | 2.2 |  |  |  |  |
| 11 | 2 | 2.2 |  | 38 | 2 | 2.2 |  |  |  |  |
| 12 | 1 | 1.1 |  | 39 | 3 | 3.3 |  |  |  |  |
| 13 | 1 | 1.1 |  | 40 | 2 | 2.2 |  |  |  |  |
| 14 | 4 | 4.4 |  | 41 | 2 | 2.2 |  |  |  |  |
| 15 | 1 | 1.1 |  | 42 | 1 | 1.1 |  |  |  |  |
| 16 | 2 | 2.2 |  | 43 | 2 | 2.2 |  |  |  |  |
| 17 | 3 | 3.3 |  | 44 | 5 | 5.49 |  |  |  |  |
| 18 | 2 | 2.2 |  | 45 | 3 | 3.3 |  |  |  |  |
| 19 | 3 | 3.3 |  | 46 | 2 | 2.2 |  |  |  |  |
| 20 | 2 | 2.2 |  | 49 | 3 | 3.3 |  |  |  |  |
| 21 | 4 | 4.4 |  | 50 | 1 | 1.1 |  |  |  |  |

#### Last 60 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0.57 |  | 21 | 6 | 3.43 |  | 41 | 4 | 2.29 |
| 2 | 4 | 2.29 |  | 22 | 1 | 0.57 |  | 42 | 3 | 1.71 |
| 3 | 4 | 2.29 |  | 23 | 3 | 1.71 |  | 43 | 5 | 2.86 |
| 4 | 3 | 1.71 |  | 24 | 2 | 1.14 |  | 44 | 7 | 4.0 |
| 5 | 4 | 2.29 |  | 25 | 3 | 1.71 |  | 45 | 5 | 2.86 |
| 6 | 3 | 1.71 |  | 26 | 1 | 0.57 |  | 46 | 3 | 1.71 |
| 7 | 4 | 2.29 |  | 27 | 2 | 1.14 |  | 47 | 1 | 0.57 |
| 8 | 2 | 1.14 |  | 28 | 3 | 1.71 |  | 48 | 1 | 0.57 |
| 9 | 3 | 1.71 |  | 29 | 2 | 1.14 |  | 49 | 6 | 3.43 |
| 10 | 2 | 1.14 |  | 30 | 1 | 0.57 |  | 50 | 3 | 1.71 |
| 11 | 2 | 1.14 |  | 31 | 1 | 0.57 |  | 51 | 4 | 2.29 |
| 12 | 2 | 1.14 |  | 32 | 1 | 0.57 |  | 52 | 3 | 1.71 |
| 13 | 2 | 1.14 |  | 33 | 1 | 0.57 |  | 53 | 2 | 1.14 |
| 14 | 6 | 3.43 |  | 34 | 8 | 4.57 |  | 54 | 3 | 1.71 |
| 15 | 2 | 1.14 |  | 35 | 1 | 0.57 |  | 55 | 3 | 1.71 |
| 16 | 3 | 1.71 |  | 36 | 5 | 2.86 |  |  |  |  |
| 17 | 4 | 2.29 |  | 37 | 3 | 1.71 |  |  |  |  |
| 18 | 3 | 1.71 |  | 38 | 4 | 2.29 |  |  |  |  |
| 19 | 4 | 2.29 |  | 39 | 8 | 4.57 |  |  |  |  |
| 20 | 5 | 2.86 |  | 40 | 3 | 1.71 |  |  |  |  |

#### Last 90 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 | 1.5 |  | 21 | 7 | 2.63 |  | 41 | 6 | 2.26 |
| 2 | 5 | 1.88 |  | 22 | 2 | 0.75 |  | 42 | 5 | 1.88 |
| 3 | 4 | 1.5 |  | 23 | 6 | 2.26 |  | 43 | 5 | 1.88 |
| 4 | 4 | 1.5 |  | 24 | 5 | 1.88 |  | 44 | 8 | 3.01 |
| 5 | 4 | 1.5 |  | 25 | 4 | 1.5 |  | 45 | 8 | 3.01 |
| 6 | 6 | 2.26 |  | 26 | 3 | 1.13 |  | 46 | 4 | 1.5 |
| 7 | 9 | 3.38 |  | 27 | 6 | 2.26 |  | 47 | 1 | 0.38 |
| 8 | 2 | 0.75 |  | 28 | 5 | 1.88 |  | 48 | 2 | 0.75 |
| 9 | 5 | 1.88 |  | 29 | 3 | 1.13 |  | 49 | 6 | 2.26 |
| 10 | 3 | 1.13 |  | 30 | 3 | 1.13 |  | 50 | 7 | 2.63 |
| 11 | 5 | 1.88 |  | 31 | 4 | 1.5 |  | 51 | 5 | 1.88 |
| 12 | 5 | 1.88 |  | 32 | 1 | 0.38 |  | 52 | 4 | 1.5 |
| 13 | 4 | 1.5 |  | 33 | 2 | 0.75 |  | 53 | 5 | 1.88 |
| 14 | 9 | 3.38 |  | 34 | 9 | 3.38 |  | 54 | 4 | 1.5 |
| 15 | 2 | 0.75 |  | 35 | 2 | 0.75 |  | 55 | 5 | 1.88 |
| 16 | 5 | 1.88 |  | 36 | 5 | 1.88 |  |  |  |  |
| 17 | 5 | 1.88 |  | 37 | 5 | 1.88 |  |  |  |  |
| 18 | 8 | 3.01 |  | 38 | 5 | 1.88 |  |  |  |  |
| 19 | 5 | 1.88 |  | 39 | 9 | 3.38 |  |  |  |  |
| 20 | 7 | 2.63 |  | 40 | 4 | 1.5 |  |  |  |  |

### Top 10 Numbers by Days Since Last Appearance
| result | last_date | days_since |
| --- | --- | --- |
| 22 | 2026-11-03 | 56 |
| 31 | 2026-11-03 | 56 |
| 26 | 2026-11-07 | 52 |
| 1 | 2026-11-10 | 49 |
| 33 | 2026-11-12 | 47 |
| 35 | 2026-11-12 | 47 |
| 48 | 2026-11-12 | 47 |
| 47 | 2026-11-14 | 45 |
| 36 | 2026-11-24 | 35 |
| 32 | 2026-11-26 | 33 |

### Days Since Last Appearance - All Numbers
| result | last_date | days_since |
| --- | --- | --- |
| 1 | 2026-11-10 | 49 |
| 2 | 2026-12-19 | 10 |
| 3 | 2026-12-12 | 17 |
| 4 | 2026-12-24 | 5 |
| 5 | 2026-12-22 | 7 |
| 6 | 2026-12-19 | 10 |
| 7 | 2026-12-26 | 3 |
| 8 | 2026-12-05 | 24 |
| 9 | 2026-12-19 | 10 |
| 10 | 2026-12-19 | 10 |
| 11 | 2026-12-05 | 24 |
| 12 | 2026-12-15 | 14 |
| 13 | 2026-12-01 | 28 |
| 14 | 2026-12-29 | 0 |
| 15 | 2026-12-08 | 21 |
| 16 | 2026-12-10 | 19 |
| 17 | 2026-12-29 | 0 |
| 18 | 2026-12-24 | 5 |
| 19 | 2026-12-24 | 5 |
| 20 | 2026-12-26 | 3 |
| 21 | 2026-12-26 | 3 |
| 22 | 2026-11-03 | 56 |
| 23 | 2026-12-17 | 12 |
| 24 | 2026-12-17 | 12 |
| 25 | 2026-12-29 | 0 |
| 26 | 2026-11-07 | 52 |
| 27 | 2026-12-19 | 10 |
| 28 | 2026-12-03 | 26 |
| 29 | 2026-12-08 | 21 |
| 30 | 2026-12-01 | 28 |
| 31 | 2026-11-03 | 56 |
| 32 | 2026-11-26 | 33 |
| 33 | 2026-11-12 | 47 |
| 34 | 2026-12-29 | 0 |
| 35 | 2026-11-12 | 47 |
| 36 | 2026-11-24 | 35 |
| 37 | 2026-12-10 | 19 |
| 38 | 2026-12-05 | 24 |
| 39 | 2026-12-17 | 12 |
| 40 | 2026-12-15 | 14 |
| 41 | 2026-12-12 | 17 |
| 42 | 2026-12-12 | 17 |
| 43 | 2026-12-12 | 17 |
| 44 | 2026-12-29 | 0 |
| 45 | 2026-12-26 | 3 |
| 46 | 2026-12-29 | 0 |
| 47 | 2026-11-14 | 45 |
| 48 | 2026-11-12 | 47 |
| 49 | 2026-12-29 | 0 |
| 50 | 2026-12-05 | 24 |
| 51 | 2026-12-26 | 3 |
| 52 | 2026-12-01 | 28 |
| 53 | 2026-12-17 | 12 |
| 54 | 2026-12-10 | 19 |
| 55 | 2026-12-17 | 12 |



## How It Works

Vietlott blocks non-Vietnam IPs ([issue #13](https://github.com/vietvudanh/vietlott-data/issues/13)), so crawling runs on a scheduled local runner (`bin/github_data.sh`) and commits updated data back to GitHub.

For architecture and runner setup, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md). For performance and speed metrics comparing Go vs Python, see [docs/BENCHMARK.md](docs/BENCHMARK.md).


## Installation & Usage

### Go crawler (recommended)

Requires Go 1.27+. Vietlott only answers Vietnamese IPs, so run it from Vietnam.

```bash
make build-crawler                       # builds bin/vietlott-crawler
./bin/vietlott-crawler status            # existing vs latest draw per product
./bin/vietlott-crawler sync --all        # fetch latest draws and backfill gaps
./bin/vietlott-crawler sync --product keno --max-draws 100
./bin/vietlott-crawler render-readme     # regenerate readme.md
./bin/vietlott-crawler render-docs       # regenerate docs/index.html

# Products: power655, power645, power535, keno, bingo18, 3d, 3d_pro
```

### Python CLI (legacy, deprecated)

The Python crawler stays available through the PyPI package and will be removed in a future release.

```bash
# Crawl latest data
uv run vietlott-crawl keno

# Backfill missing data
uv run vietlott-missing power_655

# Available products: power_655, power_645, power_535, keno, 3d, 3d_pro, bingo18
```

### Development Setup

```bash
git clone https://github.com/vietvudanh/vietlott-data.git
cd vietlott-data
uv sync --dev
uv run pytest
```

## Citation & Attribution

If you use this dataset in research, articles, or applications, please cite it as:

```bibtex
@misc{vietlott_data,
  author       = {Viet Vu Danh},
  title        = {Vietlott Data: Open Historical Vietnamese Lottery Dataset (NDJSON)},
  year         = {2026},
  url          = {https://github.com/vietvudanh/vietlott-data},
  note         = {MIT License. Source data from vietlott.vn, updated daily.}
}
```

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE).

---

<div align="center">
  <strong>If you find this project useful, please consider giving it a star!</strong>
</div>

