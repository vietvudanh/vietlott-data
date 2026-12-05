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
| Power 655 | 1433 | 2017-08-01 | 2026-12-05 | 1433 | 00001 | 01433 |
| Power 645 | 1400 | 2017-10-25 | 2026-12-04 | 1400 | 00198 | 01597 |
| Power 535 | 525 | 2025-06-29 | 2026-12-05 | 1049 | 00001 | 01049 |
| Keno | 758 | 2022-12-04 | 2026-12-05 | 94461 | #0110271 | #0305472 |
| 3D | 1167 | 2019-04-22 | 2026-12-04 | 1167 | 00001 | 01167 |
| 3D Pro | 814 | 2021-09-14 | 2026-12-05 | 814 | 00001 | 00814 |
| Bingo18 | 731 | 2024-12-03 | 2026-12-05 | 103689 | 0083123 | 0199525 |

## Power 6/55 Analysis

### Recent Results (Last 10 draws)
| date | id | result | process_time |
| --- | --- | --- | --- |
| 2026-12-05 | 01433 | [8, 11, 17, 21, 25, 50, 38] | 2026-12-05T12:00:06Z |
| 2026-12-03 | 01432 | [2, 8, 9, 11, 28, 37, 19] | 2026-12-04T00:00:04Z |
| 2026-12-01 | 01431 | [13, 16, 38, 40, 49, 52, 30] | 2026-12-01T12:00:06Z |
| 2026-11-28 | 01430 | [4, 27, 37, 39, 42, 49, 23] | 2026-11-28T12:00:15Z |
| 2026-11-26 | 01429 | [14, 18, 24, 28, 34, 55, 32] | 2026-11-26T12:00:05Z |
| 2026-11-24 | 01428 | [36, 40, 43, 46, 50, 55, 15] | 2026-11-24T12:00:05Z |
| 2026-11-21 | 01427 | [7, 29, 44, 45, 50, 54, 39] | 2026-11-21T12:00:05Z |
| 2026-11-19 | 01426 | [3, 13, 21, 23, 38, 43, 16] | 2026-11-19T12:00:05Z |
| 2026-11-17 | 01425 | [6, 20, 36, 41, 49, 52, 34] | 2026-11-18T00:00:05Z |
| 2026-11-14 | 01424 | [5, 28, 36, 42, 45, 47, 51] | 2026-11-14T12:00:05Z |

### Number Frequency (All Time)
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | 1.93 |  | 21 | 180 | 1.79 |  | 41 | 211 | 2.1 |
| 2 | 166 | 1.66 |  | 22 | 210 | 2.09 |  | 42 | 185 | 1.84 |
| 3 | 191 | 1.9 |  | 23 | 194 | 1.93 |  | 43 | 202 | 2.01 |
| 4 | 149 | 1.49 |  | 24 | 184 | 1.83 |  | 44 | 185 | 1.84 |
| 5 | 186 | 1.85 |  | 25 | 166 | 1.66 |  | 45 | 187 | 1.86 |
| 6 | 149 | 1.49 |  | 26 | 170 | 1.69 |  | 46 | 185 | 1.84 |
| 7 | 165 | 1.65 |  | 27 | 170 | 1.69 |  | 47 | 181 | 1.8 |
| 8 | 198 | 1.97 |  | 28 | 165 | 1.65 |  | 48 | 193 | 1.92 |
| 9 | 199 | 1.98 |  | 29 | 193 | 1.92 |  | 49 | 179 | 1.78 |
| 10 | 169 | 1.68 |  | 30 | 165 | 1.65 |  | 50 | 186 | 1.85 |
| 11 | 192 | 1.91 |  | 31 | 192 | 1.91 |  | 51 | 201 | 2.0 |
| 12 | 184 | 1.83 |  | 32 | 189 | 1.88 |  | 52 | 184 | 1.83 |
| 13 | 180 | 1.79 |  | 33 | 182 | 1.81 |  | 53 | 192 | 1.91 |
| 14 | 185 | 1.84 |  | 34 | 202 | 2.01 |  | 54 | 172 | 1.71 |
| 15 | 169 | 1.68 |  | 35 | 173 | 1.72 |  | 55 | 184 | 1.83 |
| 16 | 179 | 1.78 |  | 36 | 174 | 1.73 |  |  |  |  |
| 17 | 165 | 1.65 |  | 37 | 163 | 1.63 |  |  |  |  |
| 18 | 186 | 1.85 |  | 38 | 179 | 1.78 |  |  |  |  |
| 19 | 177 | 1.76 |  | 39 | 178 | 1.77 |  |  |  |  |
| 20 | 194 | 1.93 |  | 40 | 197 | 1.96 |  |  |  |  |

### Frequency Analysis by Period

#### Last 30 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1.02 |  | 23 | 2 | 2.04 |  | 44 | 2 | 2.04 |
| 2 | 2 | 2.04 |  | 24 | 1 | 1.02 |  | 45 | 2 | 2.04 |
| 3 | 1 | 1.02 |  | 25 | 2 | 2.04 |  | 46 | 1 | 1.02 |
| 4 | 1 | 1.02 |  | 26 | 1 | 1.02 |  | 47 | 1 | 1.02 |
| 5 | 2 | 2.04 |  | 27 | 1 | 1.02 |  | 48 | 1 | 1.02 |
| 6 | 2 | 2.04 |  | 28 | 3 | 3.06 |  | 49 | 4 | 4.08 |
| 7 | 1 | 1.02 |  | 29 | 1 | 1.02 |  | 50 | 3 | 3.06 |
| 8 | 2 | 2.04 |  | 30 | 1 | 1.02 |  | 51 | 2 | 2.04 |
| 9 | 1 | 1.02 |  | 32 | 1 | 1.02 |  | 52 | 3 | 3.06 |
| 11 | 2 | 2.04 |  | 33 | 1 | 1.02 |  | 53 | 1 | 1.02 |
| 12 | 1 | 1.02 |  | 34 | 4 | 4.08 |  | 54 | 1 | 1.02 |
| 13 | 2 | 2.04 |  | 35 | 1 | 1.02 |  | 55 | 2 | 2.04 |
| 14 | 1 | 1.02 |  | 36 | 5 | 5.1 |  |  |  |  |
| 15 | 1 | 1.02 |  | 37 | 2 | 2.04 |  |  |  |  |
| 16 | 2 | 2.04 |  | 38 | 4 | 4.08 |  |  |  |  |
| 17 | 2 | 2.04 |  | 39 | 4 | 4.08 |  |  |  |  |
| 18 | 1 | 1.02 |  | 40 | 2 | 2.04 |  |  |  |  |
| 19 | 2 | 2.04 |  | 41 | 2 | 2.04 |  |  |  |  |
| 20 | 3 | 3.06 |  | 42 | 2 | 2.04 |  |  |  |  |
| 21 | 3 | 3.06 |  | 43 | 2 | 2.04 |  |  |  |  |

#### Last 60 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 | 2.12 |  | 21 | 4 | 2.12 |  | 41 | 3 | 1.59 |
| 2 | 3 | 1.59 |  | 22 | 2 | 1.06 |  | 42 | 4 | 2.12 |
| 3 | 1 | 0.53 |  | 23 | 5 | 2.65 |  | 43 | 3 | 1.59 |
| 4 | 2 | 1.06 |  | 24 | 4 | 2.12 |  | 44 | 3 | 1.59 |
| 5 | 2 | 1.06 |  | 25 | 3 | 1.59 |  | 45 | 5 | 2.65 |
| 6 | 5 | 2.65 |  | 26 | 3 | 1.59 |  | 46 | 2 | 1.06 |
| 7 | 5 | 2.65 |  | 27 | 5 | 2.65 |  | 47 | 1 | 0.53 |
| 8 | 2 | 1.06 |  | 28 | 5 | 2.65 |  | 48 | 2 | 1.06 |
| 9 | 3 | 1.59 |  | 29 | 2 | 1.06 |  | 49 | 4 | 2.12 |
| 10 | 2 | 1.06 |  | 30 | 3 | 1.59 |  | 50 | 7 | 3.7 |
| 11 | 4 | 2.12 |  | 31 | 4 | 2.12 |  | 51 | 3 | 1.59 |
| 12 | 4 | 2.12 |  | 32 | 1 | 0.53 |  | 52 | 4 | 2.12 |
| 13 | 3 | 1.59 |  | 33 | 2 | 1.06 |  | 53 | 4 | 2.12 |
| 14 | 5 | 2.65 |  | 34 | 5 | 2.65 |  | 54 | 2 | 1.06 |
| 15 | 1 | 0.53 |  | 35 | 2 | 1.06 |  | 55 | 4 | 2.12 |
| 16 | 3 | 1.59 |  | 36 | 5 | 2.65 |  |  |  |  |
| 17 | 3 | 1.59 |  | 37 | 4 | 2.12 |  |  |  |  |
| 18 | 5 | 2.65 |  | 38 | 5 | 2.65 |  |  |  |  |
| 19 | 3 | 1.59 |  | 39 | 6 | 3.17 |  |  |  |  |
| 20 | 5 | 2.65 |  | 40 | 3 | 1.59 |  |  |  |  |

#### Last 90 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | 2.2 |  | 21 | 5 | 1.83 |  | 41 | 5 | 1.83 |
| 2 | 5 | 1.83 |  | 22 | 4 | 1.47 |  | 42 | 4 | 1.47 |
| 3 | 2 | 0.73 |  | 23 | 7 | 2.56 |  | 43 | 4 | 1.47 |
| 4 | 5 | 1.83 |  | 24 | 6 | 2.2 |  | 44 | 3 | 1.1 |
| 5 | 4 | 1.47 |  | 25 | 7 | 2.56 |  | 45 | 6 | 2.2 |
| 6 | 6 | 2.2 |  | 26 | 4 | 1.47 |  | 46 | 3 | 1.1 |
| 7 | 8 | 2.93 |  | 27 | 8 | 2.93 |  | 47 | 3 | 1.1 |
| 8 | 3 | 1.1 |  | 28 | 7 | 2.56 |  | 48 | 3 | 1.1 |
| 9 | 4 | 1.47 |  | 29 | 2 | 0.73 |  | 49 | 5 | 1.83 |
| 10 | 3 | 1.1 |  | 30 | 3 | 1.1 |  | 50 | 9 | 3.3 |
| 11 | 10 | 3.66 |  | 31 | 5 | 1.83 |  | 51 | 4 | 1.47 |
| 12 | 4 | 1.47 |  | 32 | 3 | 1.1 |  | 52 | 7 | 2.56 |
| 13 | 7 | 2.56 |  | 33 | 2 | 0.73 |  | 53 | 5 | 1.83 |
| 14 | 7 | 2.56 |  | 34 | 6 | 2.2 |  | 54 | 5 | 1.83 |
| 15 | 3 | 1.1 |  | 35 | 3 | 1.1 |  | 55 | 5 | 1.83 |
| 16 | 4 | 1.47 |  | 36 | 7 | 2.56 |  |  |  |  |
| 17 | 5 | 1.83 |  | 37 | 5 | 1.83 |  |  |  |  |
| 18 | 8 | 2.93 |  | 38 | 7 | 2.56 |  |  |  |  |
| 19 | 3 | 1.1 |  | 39 | 6 | 2.2 |  |  |  |  |
| 20 | 5 | 1.83 |  | 40 | 3 | 1.1 |  |  |  |  |

### Top 10 Numbers by Days Since Last Appearance
| result | last_date | days_since |
| --- | --- | --- |
| 10 | 2026-11-03 | 32 |
| 22 | 2026-11-03 | 32 |
| 31 | 2026-11-03 | 32 |
| 26 | 2026-11-07 | 28 |
| 53 | 2026-11-07 | 28 |
| 1 | 2026-11-10 | 25 |
| 12 | 2026-11-10 | 25 |
| 33 | 2026-11-12 | 23 |
| 35 | 2026-11-12 | 23 |
| 48 | 2026-11-12 | 23 |

### Days Since Last Appearance - All Numbers
| result | last_date | days_since |
| --- | --- | --- |
| 1 | 2026-11-10 | 25 |
| 2 | 2026-12-03 | 2 |
| 3 | 2026-11-19 | 16 |
| 4 | 2026-11-28 | 7 |
| 5 | 2026-11-14 | 21 |
| 6 | 2026-11-17 | 18 |
| 7 | 2026-11-21 | 14 |
| 8 | 2026-12-05 | 0 |
| 9 | 2026-12-03 | 2 |
| 10 | 2026-11-03 | 32 |
| 11 | 2026-12-05 | 0 |
| 12 | 2026-11-10 | 25 |
| 13 | 2026-12-01 | 4 |
| 14 | 2026-11-26 | 9 |
| 15 | 2026-11-24 | 11 |
| 16 | 2026-12-01 | 4 |
| 17 | 2026-12-05 | 0 |
| 18 | 2026-11-26 | 9 |
| 19 | 2026-12-03 | 2 |
| 20 | 2026-11-17 | 18 |
| 21 | 2026-12-05 | 0 |
| 22 | 2026-11-03 | 32 |
| 23 | 2026-11-28 | 7 |
| 24 | 2026-11-26 | 9 |
| 25 | 2026-12-05 | 0 |
| 26 | 2026-11-07 | 28 |
| 27 | 2026-11-28 | 7 |
| 28 | 2026-12-03 | 2 |
| 29 | 2026-11-21 | 14 |
| 30 | 2026-12-01 | 4 |
| 31 | 2026-11-03 | 32 |
| 32 | 2026-11-26 | 9 |
| 33 | 2026-11-12 | 23 |
| 34 | 2026-11-26 | 9 |
| 35 | 2026-11-12 | 23 |
| 36 | 2026-11-24 | 11 |
| 37 | 2026-12-03 | 2 |
| 38 | 2026-12-05 | 0 |
| 39 | 2026-11-28 | 7 |
| 40 | 2026-12-01 | 4 |
| 41 | 2026-11-17 | 18 |
| 42 | 2026-11-28 | 7 |
| 43 | 2026-11-24 | 11 |
| 44 | 2026-11-21 | 14 |
| 45 | 2026-11-21 | 14 |
| 46 | 2026-11-24 | 11 |
| 47 | 2026-11-14 | 21 |
| 48 | 2026-11-12 | 23 |
| 49 | 2026-12-01 | 4 |
| 50 | 2026-12-05 | 0 |
| 51 | 2026-11-14 | 21 |
| 52 | 2026-12-01 | 4 |
| 53 | 2026-11-07 | 28 |
| 54 | 2026-11-21 | 14 |
| 55 | 2026-11-26 | 9 |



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

