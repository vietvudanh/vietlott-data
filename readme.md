# Vietlott Data

[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Data Updated](https://img.shields.io/badge/data-daily%20updated-brightgreen.svg)](https://github.com/vietvudanh/vietlott-data/commits/main)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Deployed-blue)](https://vietvudanh.github.io/vietlott-data/)

> **Automated Vietnamese Lottery Data Collection & Analysis**
>
> This project crawls and analyzes Vietnamese lottery data from [vietlott.vn](https://vietlott.vn/), providing statistics and insights for all major lottery products.

**Dữ liệu kết quả xổ số Vietlott đầy đủ, miễn phí, cập nhật hàng ngày** (Power 6/55, Mega 6/45, Power 5/35, Keno, Max 3D, Max 3D Pro, Bingo18) - open historical Vietlott draw results in NDJSON, from the first draw, MIT licensed. Raw files live in [data/](data/); each line has the fields date, id, result, process_time. See [llms.txt](https://vietvudanh.github.io/vietlott-data/llms.txt) for a machine-readable summary.

## Links

- [Website](https://vietvudanh.github.io/vietlott-data/) - Interactive data visualization
- [Blog Post](https://open.substack.com/pub/vietvudanh/p/minh-a-tao-repo-vietlott-data-the) - About this project

## Supported Lottery Products

| Product | Link | Description |
|---------|------|-------------|
| **Power 6/55** | [Results](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/655) | Choose 6 numbers from 1-55 |
| **Power 6/45** | [Results](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/645) | Choose 6 numbers from 1-45 |
| **Power 5/35** | [Results](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/535) | Choose 5 numbers from 1-35 |
| **Keno** | [Results](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/winning-number-keno) | Fast-pace number game |
| **Max 3D** | [Results](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/max-3d) | 3-digit lottery game |
| **Max 3D Pro** | [Results](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/max-3dpro) | Enhanced 3D lottery |
| **Bingo18** | [Results](https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/winning-number-bingo18) | 3 numbers from 0-9 game |


## Table of Contents

- [Links](#links)
- [Supported Lottery Products](#supported-lottery-products)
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
- [License](#license)


## Predictions

Prediction models are at [/src/machine_learning](./src/machine_learning/).

For background on these models, see the [Machine Learning README](./src/machine_learning/).

## Data Statistics

| Product | Total Draws | Start Date | End Date | Total Records | First ID | Latest ID |
| --- | --- | --- | --- | --- | --- | --- |
| Power 655 | 1430 | 2017-08-01 | 2026-11-28 | 1430 | 00001 | 01430 |
| Power 645 | 1398 | 2017-10-25 | 2026-11-29 | 1398 | 00198 | 01595 |
| Power 535 | 520 | 2025-06-29 | 2026-11-30 | 1040 | 00001 | 01040 |
| Keno | 754 | 2022-12-04 | 2026-12-01 | 93895 | #0110271 | #0304906 |
| 3D | 1165 | 2019-04-22 | 2026-11-30 | 1165 | 00001 | 01165 |
| 3D Pro | 811 | 2021-09-14 | 2026-11-28 | 811 | 00001 | 00811 |
| Bingo18 | 727 | 2024-12-03 | 2026-12-01 | 102933 | 0083123 | 0198769 |

## Power 6/55 Analysis

### Recent Results (Last 10 draws)
| date | id | result | process_time |
| --- | --- | --- | --- |
| 2026-11-28 | 01430 | [4, 27, 37, 39, 42, 49, 23] | 2026-11-28T12:00:15Z |
| 2026-11-26 | 01429 | [14, 18, 24, 28, 34, 55, 32] | 2026-11-26T12:00:05Z |
| 2026-11-24 | 01428 | [36, 40, 43, 46, 50, 55, 15] | 2026-11-24T12:00:05Z |
| 2026-11-21 | 01427 | [7, 29, 44, 45, 50, 54, 39] | 2026-11-21T12:00:05Z |
| 2026-11-19 | 01426 | [3, 13, 21, 23, 38, 43, 16] | 2026-11-19T12:00:05Z |
| 2026-11-17 | 01425 | [6, 20, 36, 41, 49, 52, 34] | 2026-11-18T00:00:05Z |
| 2026-11-14 | 01424 | [5, 28, 36, 42, 45, 47, 51] | 2026-11-14T12:00:05Z |
| 2026-11-12 | 01423 | [17, 25, 33, 34, 35, 36, 48] | 2026-11-12T12:00:05Z |
| 2026-11-10 | 01422 | [1, 2, 21, 38, 39, 51, 12] | 2026-11-10T12:00:05Z |
| 2026-11-07 | 01421 | [5, 19, 20, 26, 44, 53, 39] | 2026-11-07T12:00:05Z |

### Number Frequency (All Time)
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | 1.94 |  | 21 | 179 | 1.79 |  | 41 | 211 | 2.11 |
| 2 | 165 | 1.65 |  | 22 | 210 | 2.1 |  | 42 | 185 | 1.85 |
| 3 | 191 | 1.91 |  | 23 | 194 | 1.94 |  | 43 | 202 | 2.02 |
| 4 | 149 | 1.49 |  | 24 | 184 | 1.84 |  | 44 | 185 | 1.85 |
| 5 | 186 | 1.86 |  | 25 | 165 | 1.65 |  | 45 | 187 | 1.87 |
| 6 | 149 | 1.49 |  | 26 | 170 | 1.7 |  | 46 | 185 | 1.85 |
| 7 | 165 | 1.65 |  | 27 | 170 | 1.7 |  | 47 | 181 | 1.81 |
| 8 | 196 | 1.96 |  | 28 | 164 | 1.64 |  | 48 | 193 | 1.93 |
| 9 | 198 | 1.98 |  | 29 | 193 | 1.93 |  | 49 | 178 | 1.78 |
| 10 | 169 | 1.69 |  | 30 | 164 | 1.64 |  | 50 | 185 | 1.85 |
| 11 | 190 | 1.9 |  | 31 | 192 | 1.92 |  | 51 | 201 | 2.01 |
| 12 | 184 | 1.84 |  | 32 | 189 | 1.89 |  | 52 | 183 | 1.83 |
| 13 | 179 | 1.79 |  | 33 | 182 | 1.82 |  | 53 | 192 | 1.92 |
| 14 | 185 | 1.85 |  | 34 | 202 | 2.02 |  | 54 | 172 | 1.72 |
| 15 | 169 | 1.69 |  | 35 | 173 | 1.73 |  | 55 | 184 | 1.84 |
| 16 | 178 | 1.78 |  | 36 | 174 | 1.74 |  |  |  |  |
| 17 | 164 | 1.64 |  | 37 | 162 | 1.62 |  |  |  |  |
| 18 | 186 | 1.86 |  | 38 | 177 | 1.77 |  |  |  |  |
| 19 | 176 | 1.76 |  | 39 | 178 | 1.78 |  |  |  |  |
| 20 | 194 | 1.94 |  | 40 | 196 | 1.96 |  |  |  |  |

### Frequency Analysis by Period

#### Last 30 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1.19 |  | 24 | 1 | 1.19 |  | 45 | 2 | 2.38 |
| 2 | 1 | 1.19 |  | 25 | 1 | 1.19 |  | 46 | 1 | 1.19 |
| 3 | 1 | 1.19 |  | 26 | 1 | 1.19 |  | 47 | 1 | 1.19 |
| 4 | 1 | 1.19 |  | 27 | 1 | 1.19 |  | 48 | 1 | 1.19 |
| 5 | 2 | 2.38 |  | 28 | 2 | 2.38 |  | 49 | 3 | 3.57 |
| 6 | 2 | 2.38 |  | 29 | 1 | 1.19 |  | 50 | 2 | 2.38 |
| 7 | 1 | 1.19 |  | 31 | 1 | 1.19 |  | 51 | 2 | 2.38 |
| 10 | 1 | 1.19 |  | 32 | 1 | 1.19 |  | 52 | 2 | 2.38 |
| 12 | 1 | 1.19 |  | 33 | 1 | 1.19 |  | 53 | 1 | 1.19 |
| 13 | 1 | 1.19 |  | 34 | 4 | 4.76 |  | 54 | 2 | 2.38 |
| 14 | 2 | 2.38 |  | 35 | 1 | 1.19 |  | 55 | 2 | 2.38 |
| 15 | 1 | 1.19 |  | 36 | 5 | 5.95 |  |  |  |  |
| 16 | 1 | 1.19 |  | 37 | 1 | 1.19 |  |  |  |  |
| 17 | 1 | 1.19 |  | 38 | 2 | 2.38 |  |  |  |  |
| 18 | 1 | 1.19 |  | 39 | 5 | 5.95 |  |  |  |  |
| 19 | 1 | 1.19 |  | 40 | 1 | 1.19 |  |  |  |  |
| 20 | 3 | 3.57 |  | 41 | 2 | 2.38 |  |  |  |  |
| 21 | 2 | 2.38 |  | 42 | 2 | 2.38 |  |  |  |  |
| 22 | 1 | 1.19 |  | 43 | 3 | 3.57 |  |  |  |  |
| 23 | 2 | 2.38 |  | 44 | 2 | 2.38 |  |  |  |  |

#### Last 60 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 | 2.29 |  | 22 | 2 | 1.14 |  | 42 | 4 | 2.29 |
| 2 | 2 | 1.14 |  | 23 | 5 | 2.86 |  | 43 | 3 | 1.71 |
| 3 | 1 | 0.57 |  | 24 | 4 | 2.29 |  | 44 | 3 | 1.71 |
| 4 | 2 | 1.14 |  | 25 | 2 | 1.14 |  | 45 | 5 | 2.86 |
| 5 | 2 | 1.14 |  | 26 | 3 | 1.71 |  | 46 | 2 | 1.14 |
| 6 | 5 | 2.86 |  | 27 | 5 | 2.86 |  | 47 | 1 | 0.57 |
| 7 | 6 | 3.43 |  | 28 | 4 | 2.29 |  | 48 | 2 | 1.14 |
| 9 | 2 | 1.14 |  | 29 | 2 | 1.14 |  | 49 | 3 | 1.71 |
| 10 | 2 | 1.14 |  | 30 | 2 | 1.14 |  | 50 | 6 | 3.43 |
| 11 | 3 | 1.71 |  | 31 | 4 | 2.29 |  | 51 | 3 | 1.71 |
| 12 | 4 | 2.29 |  | 32 | 1 | 0.57 |  | 52 | 3 | 1.71 |
| 13 | 3 | 1.71 |  | 33 | 2 | 1.14 |  | 53 | 4 | 2.29 |
| 14 | 5 | 2.86 |  | 34 | 5 | 2.86 |  | 54 | 3 | 1.71 |
| 15 | 1 | 0.57 |  | 35 | 2 | 1.14 |  | 55 | 4 | 2.29 |
| 16 | 3 | 1.71 |  | 36 | 5 | 2.86 |  |  |  |  |
| 17 | 2 | 1.14 |  | 37 | 3 | 1.71 |  |  |  |  |
| 18 | 6 | 3.43 |  | 38 | 3 | 1.71 |  |  |  |  |
| 19 | 2 | 1.14 |  | 39 | 6 | 3.43 |  |  |  |  |
| 20 | 5 | 2.86 |  | 40 | 2 | 1.14 |  |  |  |  |
| 21 | 3 | 1.71 |  | 41 | 4 | 2.29 |  |  |  |  |

#### Last 90 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | 2.26 |  | 21 | 5 | 1.88 |  | 41 | 5 | 1.88 |
| 2 | 4 | 1.5 |  | 22 | 4 | 1.5 |  | 42 | 5 | 1.88 |
| 3 | 2 | 0.75 |  | 23 | 7 | 2.63 |  | 43 | 4 | 1.5 |
| 4 | 5 | 1.88 |  | 24 | 7 | 2.63 |  | 44 | 3 | 1.13 |
| 5 | 4 | 1.5 |  | 25 | 6 | 2.26 |  | 45 | 6 | 2.26 |
| 6 | 6 | 2.26 |  | 26 | 4 | 1.5 |  | 46 | 4 | 1.5 |
| 7 | 8 | 3.01 |  | 27 | 8 | 3.01 |  | 47 | 5 | 1.88 |
| 8 | 2 | 0.75 |  | 28 | 6 | 2.26 |  | 48 | 3 | 1.13 |
| 9 | 5 | 1.88 |  | 29 | 2 | 0.75 |  | 49 | 4 | 1.5 |
| 10 | 3 | 1.13 |  | 30 | 2 | 0.75 |  | 50 | 8 | 3.01 |
| 11 | 10 | 3.76 |  | 31 | 6 | 2.26 |  | 51 | 4 | 1.5 |
| 12 | 4 | 1.5 |  | 32 | 3 | 1.13 |  | 52 | 6 | 2.26 |
| 13 | 6 | 2.26 |  | 33 | 3 | 1.13 |  | 53 | 5 | 1.88 |
| 14 | 7 | 2.63 |  | 34 | 6 | 2.26 |  | 54 | 5 | 1.88 |
| 15 | 3 | 1.13 |  | 35 | 3 | 1.13 |  | 55 | 5 | 1.88 |
| 16 | 4 | 1.5 |  | 36 | 7 | 2.63 |  |  |  |  |
| 17 | 4 | 1.5 |  | 37 | 4 | 1.5 |  |  |  |  |
| 18 | 8 | 3.01 |  | 38 | 5 | 1.88 |  |  |  |  |
| 19 | 2 | 0.75 |  | 39 | 6 | 2.26 |  |  |  |  |
| 20 | 5 | 1.88 |  | 40 | 2 | 0.75 |  |  |  |  |

### Top 10 Numbers by Days Since Last Appearance
| result | last_date | days_since |
| --- | --- | --- |
| 8 | 2026-09-08 | 81 |
| 30 | 2026-10-20 | 39 |
| 9 | 2026-10-29 | 30 |
| 11 | 2026-10-31 | 28 |
| 10 | 2026-11-03 | 25 |
| 22 | 2026-11-03 | 25 |
| 31 | 2026-11-03 | 25 |
| 19 | 2026-11-07 | 21 |
| 26 | 2026-11-07 | 21 |
| 53 | 2026-11-07 | 21 |

### Days Since Last Appearance - All Numbers
| result | last_date | days_since |
| --- | --- | --- |
| 1 | 2026-11-10 | 18 |
| 2 | 2026-11-10 | 18 |
| 3 | 2026-11-19 | 9 |
| 4 | 2026-11-28 | 0 |
| 5 | 2026-11-14 | 14 |
| 6 | 2026-11-17 | 11 |
| 7 | 2026-11-21 | 7 |
| 8 | 2026-09-08 | 81 |
| 9 | 2026-10-29 | 30 |
| 10 | 2026-11-03 | 25 |
| 11 | 2026-10-31 | 28 |
| 12 | 2026-11-10 | 18 |
| 13 | 2026-11-19 | 9 |
| 14 | 2026-11-26 | 2 |
| 15 | 2026-11-24 | 4 |
| 16 | 2026-11-19 | 9 |
| 17 | 2026-11-12 | 16 |
| 18 | 2026-11-26 | 2 |
| 19 | 2026-11-07 | 21 |
| 20 | 2026-11-17 | 11 |
| 21 | 2026-11-19 | 9 |
| 22 | 2026-11-03 | 25 |
| 23 | 2026-11-28 | 0 |
| 24 | 2026-11-26 | 2 |
| 25 | 2026-11-12 | 16 |
| 26 | 2026-11-07 | 21 |
| 27 | 2026-11-28 | 0 |
| 28 | 2026-11-26 | 2 |
| 29 | 2026-11-21 | 7 |
| 30 | 2026-10-20 | 39 |
| 31 | 2026-11-03 | 25 |
| 32 | 2026-11-26 | 2 |
| 33 | 2026-11-12 | 16 |
| 34 | 2026-11-26 | 2 |
| 35 | 2026-11-12 | 16 |
| 36 | 2026-11-24 | 4 |
| 37 | 2026-11-28 | 0 |
| 38 | 2026-11-19 | 9 |
| 39 | 2026-11-28 | 0 |
| 40 | 2026-11-24 | 4 |
| 41 | 2026-11-17 | 11 |
| 42 | 2026-11-28 | 0 |
| 43 | 2026-11-24 | 4 |
| 44 | 2026-11-21 | 7 |
| 45 | 2026-11-21 | 7 |
| 46 | 2026-11-24 | 4 |
| 47 | 2026-11-14 | 14 |
| 48 | 2026-11-12 | 16 |
| 49 | 2026-11-28 | 0 |
| 50 | 2026-11-24 | 4 |
| 51 | 2026-11-14 | 14 |
| 52 | 2026-11-17 | 11 |
| 53 | 2026-11-07 | 21 |
| 54 | 2026-11-21 | 7 |
| 55 | 2026-11-26 | 2 |



## How It Works

Vietlott blocks non-Vietnam IPs ([issue #13](https://github.com/vietvudanh/vietlott-data/issues/13)), so crawling runs on a scheduled local runner (`bin/github_data.sh`) and commits updated data back to GitHub.

For architecture and runner setup, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).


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

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE).

---

<div align="center">
  <strong>If you find this project useful, please consider giving it a star!</strong>
</div>

