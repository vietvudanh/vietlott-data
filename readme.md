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
| Power 655 | 1436 | 2017-08-01 | 2026-12-12 | 1436 | 00001 | 01436 |
| Power 645 | 1403 | 2017-10-25 | 2026-12-11 | 1403 | 00198 | 01600 |
| Power 535 | 532 | 2025-06-29 | 2026-12-12 | 1063 | 00001 | 01063 |
| Keno | 765 | 2022-12-04 | 2026-12-12 | 95294 | #0110271 | #0306305 |
| 3D | 1170 | 2019-04-22 | 2026-12-11 | 1170 | 00001 | 01170 |
| 3D Pro | 817 | 2021-09-14 | 2026-12-12 | 817 | 00001 | 00817 |
| Bingo18 | 738 | 2024-12-03 | 2026-12-12 | 104802 | 0083123 | 0200638 |

## Power 6/55 Analysis

### Recent Results (Last 10 draws)
| date | id | result | process_time |
| --- | --- | --- | --- |
| 2026-12-12 | 01436 | [3, 17, 39, 41, 42, 43, 49] | 2026-12-12T12:00:05Z |
| 2026-12-10 | 01435 | [3, 16, 37, 41, 43, 54, 9] | 2026-12-10T12:00:05Z |
| 2026-12-08 | 01434 | [2, 3, 5, 15, 34, 44, 29] | 2026-12-08T12:00:05Z |
| 2026-12-05 | 01433 | [8, 11, 17, 21, 25, 50, 38] | 2026-12-05T12:00:06Z |
| 2026-12-03 | 01432 | [2, 8, 9, 11, 28, 37, 19] | 2026-12-04T00:00:04Z |
| 2026-12-01 | 01431 | [13, 16, 38, 40, 49, 52, 30] | 2026-12-01T12:00:06Z |
| 2026-11-28 | 01430 | [4, 27, 37, 39, 42, 49, 23] | 2026-11-28T12:00:15Z |
| 2026-11-26 | 01429 | [14, 18, 24, 28, 34, 55, 32] | 2026-11-26T12:00:05Z |
| 2026-11-24 | 01428 | [36, 40, 43, 46, 50, 55, 15] | 2026-11-24T12:00:05Z |
| 2026-11-21 | 01427 | [7, 29, 44, 45, 50, 54, 39] | 2026-11-21T12:00:05Z |

### Number Frequency (All Time)
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | 1.93 |  | 21 | 180 | 1.79 |  | 41 | 213 | 2.12 |
| 2 | 167 | 1.66 |  | 22 | 210 | 2.09 |  | 42 | 186 | 1.85 |
| 3 | 194 | 1.93 |  | 23 | 194 | 1.93 |  | 43 | 204 | 2.03 |
| 4 | 149 | 1.48 |  | 24 | 184 | 1.83 |  | 44 | 186 | 1.85 |
| 5 | 187 | 1.86 |  | 25 | 166 | 1.65 |  | 45 | 187 | 1.86 |
| 6 | 149 | 1.48 |  | 26 | 170 | 1.69 |  | 46 | 185 | 1.84 |
| 7 | 165 | 1.64 |  | 27 | 170 | 1.69 |  | 47 | 181 | 1.8 |
| 8 | 198 | 1.97 |  | 28 | 165 | 1.64 |  | 48 | 193 | 1.92 |
| 9 | 200 | 1.99 |  | 29 | 194 | 1.93 |  | 49 | 180 | 1.79 |
| 10 | 169 | 1.68 |  | 30 | 165 | 1.64 |  | 50 | 186 | 1.85 |
| 11 | 192 | 1.91 |  | 31 | 192 | 1.91 |  | 51 | 201 | 2.0 |
| 12 | 184 | 1.83 |  | 32 | 189 | 1.88 |  | 52 | 184 | 1.83 |
| 13 | 180 | 1.79 |  | 33 | 182 | 1.81 |  | 53 | 192 | 1.91 |
| 14 | 185 | 1.84 |  | 34 | 203 | 2.02 |  | 54 | 173 | 1.72 |
| 15 | 170 | 1.69 |  | 35 | 173 | 1.72 |  | 55 | 184 | 1.83 |
| 16 | 180 | 1.79 |  | 36 | 174 | 1.73 |  |  |  |  |
| 17 | 166 | 1.65 |  | 37 | 164 | 1.63 |  |  |  |  |
| 18 | 186 | 1.85 |  | 38 | 179 | 1.78 |  |  |  |  |
| 19 | 177 | 1.76 |  | 39 | 179 | 1.78 |  |  |  |  |
| 20 | 194 | 1.93 |  | 40 | 197 | 1.96 |  |  |  |  |

### Frequency Analysis by Period

#### Last 30 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | 2.04 |  | 25 | 2 | 2.04 |  | 47 | 1 | 1.02 |
| 3 | 4 | 4.08 |  | 27 | 1 | 1.02 |  | 48 | 1 | 1.02 |
| 4 | 1 | 1.02 |  | 28 | 3 | 3.06 |  | 49 | 4 | 4.08 |
| 5 | 2 | 2.04 |  | 29 | 2 | 2.04 |  | 50 | 3 | 3.06 |
| 6 | 1 | 1.02 |  | 30 | 1 | 1.02 |  | 51 | 1 | 1.02 |
| 7 | 1 | 1.02 |  | 32 | 1 | 1.02 |  | 52 | 2 | 2.04 |
| 8 | 2 | 2.04 |  | 33 | 1 | 1.02 |  | 54 | 2 | 2.04 |
| 9 | 2 | 2.04 |  | 34 | 4 | 4.08 |  | 55 | 2 | 2.04 |
| 11 | 2 | 2.04 |  | 35 | 1 | 1.02 |  |  |  |  |
| 13 | 2 | 2.04 |  | 36 | 4 | 4.08 |  |  |  |  |
| 14 | 1 | 1.02 |  | 37 | 3 | 3.06 |  |  |  |  |
| 15 | 2 | 2.04 |  | 38 | 3 | 3.06 |  |  |  |  |
| 16 | 3 | 3.06 |  | 39 | 3 | 3.06 |  |  |  |  |
| 17 | 3 | 3.06 |  | 40 | 2 | 2.04 |  |  |  |  |
| 18 | 1 | 1.02 |  | 41 | 3 | 3.06 |  |  |  |  |
| 19 | 1 | 1.02 |  | 42 | 3 | 3.06 |  |  |  |  |
| 20 | 1 | 1.02 |  | 43 | 4 | 4.08 |  |  |  |  |
| 21 | 2 | 2.04 |  | 44 | 2 | 2.04 |  |  |  |  |
| 23 | 2 | 2.04 |  | 45 | 2 | 2.04 |  |  |  |  |
| 24 | 1 | 1.02 |  | 46 | 1 | 1.02 |  |  |  |  |

#### Last 60 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1.06 |  | 21 | 3 | 1.59 |  | 41 | 5 | 2.65 |
| 2 | 4 | 2.12 |  | 22 | 2 | 1.06 |  | 42 | 5 | 2.65 |
| 3 | 4 | 2.12 |  | 23 | 4 | 2.12 |  | 43 | 5 | 2.65 |
| 4 | 2 | 1.06 |  | 24 | 2 | 1.06 |  | 44 | 4 | 2.12 |
| 5 | 3 | 1.59 |  | 25 | 3 | 1.59 |  | 45 | 5 | 2.65 |
| 6 | 3 | 1.59 |  | 26 | 3 | 1.59 |  | 46 | 2 | 1.06 |
| 7 | 3 | 1.59 |  | 27 | 3 | 1.59 |  | 47 | 1 | 0.53 |
| 8 | 2 | 1.06 |  | 28 | 5 | 2.65 |  | 48 | 2 | 1.06 |
| 9 | 4 | 2.12 |  | 29 | 3 | 1.59 |  | 49 | 5 | 2.65 |
| 10 | 2 | 1.06 |  | 30 | 2 | 1.06 |  | 50 | 7 | 3.7 |
| 11 | 4 | 2.12 |  | 31 | 3 | 1.59 |  | 51 | 3 | 1.59 |
| 12 | 3 | 1.59 |  | 32 | 1 | 0.53 |  | 52 | 3 | 1.59 |
| 13 | 3 | 1.59 |  | 33 | 2 | 1.06 |  | 53 | 4 | 2.12 |
| 14 | 4 | 2.12 |  | 34 | 6 | 3.17 |  | 54 | 3 | 1.59 |
| 15 | 2 | 1.06 |  | 35 | 2 | 1.06 |  | 55 | 4 | 2.12 |
| 16 | 4 | 2.12 |  | 36 | 5 | 2.65 |  |  |  |  |
| 17 | 3 | 1.59 |  | 37 | 5 | 2.65 |  |  |  |  |
| 18 | 4 | 2.12 |  | 38 | 5 | 2.65 |  |  |  |  |
| 19 | 3 | 1.59 |  | 39 | 6 | 3.17 |  |  |  |  |
| 20 | 4 | 2.12 |  | 40 | 3 | 1.59 |  |  |  |  |

#### Last 90 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | 2.2 |  | 21 | 5 | 1.83 |  | 41 | 7 | 2.56 |
| 2 | 5 | 1.83 |  | 22 | 3 | 1.1 |  | 42 | 5 | 1.83 |
| 3 | 5 | 1.83 |  | 23 | 6 | 2.2 |  | 43 | 5 | 1.83 |
| 4 | 5 | 1.83 |  | 24 | 5 | 1.83 |  | 44 | 4 | 1.47 |
| 5 | 4 | 1.47 |  | 25 | 6 | 2.2 |  | 45 | 6 | 2.2 |
| 6 | 6 | 2.2 |  | 26 | 4 | 1.47 |  | 46 | 3 | 1.1 |
| 7 | 7 | 2.56 |  | 27 | 8 | 2.93 |  | 47 | 2 | 0.73 |
| 8 | 2 | 0.73 |  | 28 | 6 | 2.2 |  | 48 | 3 | 1.1 |
| 9 | 5 | 1.83 |  | 29 | 3 | 1.1 |  | 49 | 6 | 2.2 |
| 10 | 3 | 1.1 |  | 30 | 3 | 1.1 |  | 50 | 8 | 2.93 |
| 11 | 9 | 3.3 |  | 31 | 4 | 1.47 |  | 51 | 3 | 1.1 |
| 12 | 4 | 1.47 |  | 32 | 2 | 0.73 |  | 52 | 7 | 2.56 |
| 13 | 7 | 2.56 |  | 33 | 2 | 0.73 |  | 53 | 4 | 1.47 |
| 14 | 6 | 2.2 |  | 34 | 7 | 2.56 |  | 54 | 4 | 1.47 |
| 15 | 4 | 1.47 |  | 35 | 3 | 1.1 |  | 55 | 5 | 1.83 |
| 16 | 5 | 1.83 |  | 36 | 7 | 2.56 |  |  |  |  |
| 17 | 5 | 1.83 |  | 37 | 6 | 2.2 |  |  |  |  |
| 18 | 8 | 2.93 |  | 38 | 7 | 2.56 |  |  |  |  |
| 19 | 3 | 1.1 |  | 39 | 7 | 2.56 |  |  |  |  |
| 20 | 5 | 1.83 |  | 40 | 3 | 1.1 |  |  |  |  |

### Top 10 Numbers by Days Since Last Appearance
| result | last_date | days_since |
| --- | --- | --- |
| 10 | 2026-11-03 | 39 |
| 22 | 2026-11-03 | 39 |
| 31 | 2026-11-03 | 39 |
| 26 | 2026-11-07 | 35 |
| 53 | 2026-11-07 | 35 |
| 1 | 2026-11-10 | 32 |
| 12 | 2026-11-10 | 32 |
| 33 | 2026-11-12 | 30 |
| 35 | 2026-11-12 | 30 |
| 48 | 2026-11-12 | 30 |

### Days Since Last Appearance - All Numbers
| result | last_date | days_since |
| --- | --- | --- |
| 1 | 2026-11-10 | 32 |
| 2 | 2026-12-08 | 4 |
| 3 | 2026-12-12 | 0 |
| 4 | 2026-11-28 | 14 |
| 5 | 2026-12-08 | 4 |
| 6 | 2026-11-17 | 25 |
| 7 | 2026-11-21 | 21 |
| 8 | 2026-12-05 | 7 |
| 9 | 2026-12-10 | 2 |
| 10 | 2026-11-03 | 39 |
| 11 | 2026-12-05 | 7 |
| 12 | 2026-11-10 | 32 |
| 13 | 2026-12-01 | 11 |
| 14 | 2026-11-26 | 16 |
| 15 | 2026-12-08 | 4 |
| 16 | 2026-12-10 | 2 |
| 17 | 2026-12-12 | 0 |
| 18 | 2026-11-26 | 16 |
| 19 | 2026-12-03 | 9 |
| 20 | 2026-11-17 | 25 |
| 21 | 2026-12-05 | 7 |
| 22 | 2026-11-03 | 39 |
| 23 | 2026-11-28 | 14 |
| 24 | 2026-11-26 | 16 |
| 25 | 2026-12-05 | 7 |
| 26 | 2026-11-07 | 35 |
| 27 | 2026-11-28 | 14 |
| 28 | 2026-12-03 | 9 |
| 29 | 2026-12-08 | 4 |
| 30 | 2026-12-01 | 11 |
| 31 | 2026-11-03 | 39 |
| 32 | 2026-11-26 | 16 |
| 33 | 2026-11-12 | 30 |
| 34 | 2026-12-08 | 4 |
| 35 | 2026-11-12 | 30 |
| 36 | 2026-11-24 | 18 |
| 37 | 2026-12-10 | 2 |
| 38 | 2026-12-05 | 7 |
| 39 | 2026-12-12 | 0 |
| 40 | 2026-12-01 | 11 |
| 41 | 2026-12-12 | 0 |
| 42 | 2026-12-12 | 0 |
| 43 | 2026-12-12 | 0 |
| 44 | 2026-12-08 | 4 |
| 45 | 2026-11-21 | 21 |
| 46 | 2026-11-24 | 18 |
| 47 | 2026-11-14 | 28 |
| 48 | 2026-11-12 | 30 |
| 49 | 2026-12-12 | 0 |
| 50 | 2026-12-05 | 7 |
| 51 | 2026-11-14 | 28 |
| 52 | 2026-12-01 | 11 |
| 53 | 2026-11-07 | 35 |
| 54 | 2026-12-10 | 2 |
| 55 | 2026-11-26 | 16 |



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

