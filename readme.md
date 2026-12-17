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
| Power 655 | 1438 | 2017-08-01 | 2026-12-17 | 1438 | 00001 | 01438 |
| Power 645 | 1405 | 2017-10-25 | 2026-12-16 | 1405 | 00198 | 01602 |
| Power 535 | 537 | 2025-06-29 | 2026-12-17 | 1073 | 00001 | 01073 |
| Keno | 770 | 2022-12-04 | 2026-12-17 | 95883 | #0110271 | #0306900 |
| 3D | 1172 | 2019-04-22 | 2026-12-16 | 1172 | 00001 | 01172 |
| 3D Pro | 819 | 2021-09-14 | 2026-12-17 | 819 | 00001 | 00819 |
| Bingo18 | 743 | 2024-12-03 | 2026-12-17 | 105588 | 0083123 | 0201432 |

## Power 6/55 Analysis

### Recent Results (Last 10 draws)
| date | id | result | process_time |
| --- | --- | --- | --- |
| 2026-12-17 | 01438 | [14, 23, 39, 44, 53, 55, 24] | 2026-12-17T12:00:07Z |
| 2026-12-15 | 01437 | [4, 7, 12, 20, 34, 40, 39] | 2026-12-15T12:00:06Z |
| 2026-12-12 | 01436 | [3, 17, 39, 41, 42, 43, 49] | 2026-12-12T12:00:05Z |
| 2026-12-10 | 01435 | [3, 16, 37, 41, 43, 54, 9] | 2026-12-10T12:00:05Z |
| 2026-12-08 | 01434 | [2, 3, 5, 15, 34, 44, 29] | 2026-12-08T12:00:05Z |
| 2026-12-05 | 01433 | [8, 11, 17, 21, 25, 50, 38] | 2026-12-05T12:00:06Z |
| 2026-12-03 | 01432 | [2, 8, 9, 11, 28, 37, 19] | 2026-12-04T00:00:04Z |
| 2026-12-01 | 01431 | [13, 16, 38, 40, 49, 52, 30] | 2026-12-01T12:00:06Z |
| 2026-11-28 | 01430 | [4, 27, 37, 39, 42, 49, 23] | 2026-11-28T12:00:15Z |
| 2026-11-26 | 01429 | [14, 18, 24, 28, 34, 55, 32] | 2026-11-26T12:00:05Z |

### Number Frequency (All Time)
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | 1.93 |  | 21 | 180 | 1.79 |  | 41 | 213 | 2.12 |
| 2 | 167 | 1.66 |  | 22 | 210 | 2.09 |  | 42 | 186 | 1.85 |
| 3 | 194 | 1.93 |  | 23 | 195 | 1.94 |  | 43 | 204 | 2.03 |
| 4 | 150 | 1.49 |  | 24 | 185 | 1.84 |  | 44 | 187 | 1.86 |
| 5 | 187 | 1.86 |  | 25 | 166 | 1.65 |  | 45 | 187 | 1.86 |
| 6 | 149 | 1.48 |  | 26 | 170 | 1.69 |  | 46 | 185 | 1.84 |
| 7 | 166 | 1.65 |  | 27 | 170 | 1.69 |  | 47 | 181 | 1.8 |
| 8 | 198 | 1.97 |  | 28 | 165 | 1.64 |  | 48 | 193 | 1.92 |
| 9 | 200 | 1.99 |  | 29 | 194 | 1.93 |  | 49 | 180 | 1.79 |
| 10 | 169 | 1.68 |  | 30 | 165 | 1.64 |  | 50 | 186 | 1.85 |
| 11 | 192 | 1.91 |  | 31 | 192 | 1.91 |  | 51 | 201 | 2.0 |
| 12 | 185 | 1.84 |  | 32 | 189 | 1.88 |  | 52 | 184 | 1.83 |
| 13 | 180 | 1.79 |  | 33 | 182 | 1.81 |  | 53 | 193 | 1.92 |
| 14 | 186 | 1.85 |  | 34 | 204 | 2.03 |  | 54 | 173 | 1.72 |
| 15 | 170 | 1.69 |  | 35 | 173 | 1.72 |  | 55 | 185 | 1.84 |
| 16 | 180 | 1.79 |  | 36 | 174 | 1.73 |  |  |  |  |
| 17 | 166 | 1.65 |  | 37 | 164 | 1.63 |  |  |  |  |
| 18 | 186 | 1.85 |  | 38 | 179 | 1.78 |  |  |  |  |
| 19 | 177 | 1.76 |  | 39 | 181 | 1.8 |  |  |  |  |
| 20 | 195 | 1.94 |  | 40 | 198 | 1.97 |  |  |  |  |

### Frequency Analysis by Period

#### Last 30 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | 2.04 |  | 24 | 2 | 2.04 |  | 50 | 3 | 3.06 |
| 3 | 4 | 4.08 |  | 25 | 1 | 1.02 |  | 52 | 2 | 2.04 |
| 4 | 2 | 2.04 |  | 27 | 1 | 1.02 |  | 53 | 1 | 1.02 |
| 5 | 1 | 1.02 |  | 28 | 2 | 2.04 |  | 54 | 2 | 2.04 |
| 6 | 1 | 1.02 |  | 29 | 2 | 2.04 |  | 55 | 3 | 3.06 |
| 7 | 2 | 2.04 |  | 30 | 1 | 1.02 |  |  |  |  |
| 8 | 2 | 2.04 |  | 32 | 1 | 1.02 |  |  |  |  |
| 9 | 2 | 2.04 |  | 34 | 4 | 4.08 |  |  |  |  |
| 11 | 2 | 2.04 |  | 36 | 2 | 2.04 |  |  |  |  |
| 12 | 1 | 1.02 |  | 37 | 3 | 3.06 |  |  |  |  |
| 13 | 2 | 2.04 |  | 38 | 3 | 3.06 |  |  |  |  |
| 14 | 2 | 2.04 |  | 39 | 5 | 5.1 |  |  |  |  |
| 15 | 2 | 2.04 |  | 40 | 3 | 3.06 |  |  |  |  |
| 16 | 3 | 3.06 |  | 41 | 3 | 3.06 |  |  |  |  |
| 17 | 2 | 2.04 |  | 42 | 2 | 2.04 |  |  |  |  |
| 18 | 1 | 1.02 |  | 43 | 4 | 4.08 |  |  |  |  |
| 19 | 1 | 1.02 |  | 44 | 3 | 3.06 |  |  |  |  |
| 20 | 2 | 2.04 |  | 45 | 1 | 1.02 |  |  |  |  |
| 21 | 2 | 2.04 |  | 46 | 1 | 1.02 |  |  |  |  |
| 23 | 3 | 3.06 |  | 49 | 4 | 4.08 |  |  |  |  |

#### Last 60 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0.55 |  | 21 | 3 | 1.65 |  | 41 | 5 | 2.75 |
| 2 | 3 | 1.65 |  | 22 | 2 | 1.1 |  | 42 | 4 | 2.2 |
| 3 | 4 | 2.2 |  | 23 | 4 | 2.2 |  | 43 | 5 | 2.75 |
| 4 | 2 | 1.1 |  | 24 | 3 | 1.65 |  | 44 | 5 | 2.75 |
| 5 | 3 | 1.65 |  | 25 | 2 | 1.1 |  | 45 | 4 | 2.2 |
| 6 | 3 | 1.65 |  | 26 | 2 | 1.1 |  | 46 | 2 | 1.1 |
| 7 | 3 | 1.65 |  | 27 | 2 | 1.1 |  | 47 | 1 | 0.55 |
| 8 | 2 | 1.1 |  | 28 | 5 | 2.75 |  | 48 | 1 | 0.55 |
| 9 | 4 | 2.2 |  | 29 | 3 | 1.65 |  | 49 | 5 | 2.75 |
| 10 | 1 | 0.55 |  | 30 | 2 | 1.1 |  | 50 | 6 | 3.3 |
| 11 | 3 | 1.65 |  | 31 | 3 | 1.65 |  | 51 | 2 | 1.1 |
| 12 | 3 | 1.65 |  | 32 | 1 | 0.55 |  | 52 | 3 | 1.65 |
| 13 | 3 | 1.65 |  | 33 | 2 | 1.1 |  | 53 | 4 | 2.2 |
| 14 | 4 | 2.2 |  | 34 | 7 | 3.85 |  | 54 | 3 | 1.65 |
| 15 | 2 | 1.1 |  | 35 | 2 | 1.1 |  | 55 | 5 | 2.75 |
| 16 | 3 | 1.65 |  | 36 | 5 | 2.75 |  |  |  |  |
| 17 | 3 | 1.65 |  | 37 | 4 | 2.2 |  |  |  |  |
| 18 | 4 | 2.2 |  | 38 | 5 | 2.75 |  |  |  |  |
| 19 | 3 | 1.65 |  | 39 | 8 | 4.4 |  |  |  |  |
| 20 | 5 | 2.75 |  | 40 | 3 | 1.65 |  |  |  |  |

#### Last 90 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | 2.2 |  | 21 | 5 | 1.83 |  | 41 | 7 | 2.56 |
| 2 | 5 | 1.83 |  | 22 | 3 | 1.1 |  | 42 | 5 | 1.83 |
| 3 | 5 | 1.83 |  | 23 | 7 | 2.56 |  | 43 | 5 | 1.83 |
| 4 | 6 | 2.2 |  | 24 | 5 | 1.83 |  | 44 | 5 | 1.83 |
| 5 | 4 | 1.47 |  | 25 | 5 | 1.83 |  | 45 | 5 | 1.83 |
| 6 | 5 | 1.83 |  | 26 | 4 | 1.47 |  | 46 | 3 | 1.1 |
| 7 | 8 | 2.93 |  | 27 | 6 | 2.2 |  | 47 | 1 | 0.37 |
| 8 | 2 | 0.73 |  | 28 | 6 | 2.2 |  | 48 | 3 | 1.1 |
| 9 | 5 | 1.83 |  | 29 | 3 | 1.1 |  | 49 | 6 | 2.2 |
| 10 | 3 | 1.1 |  | 30 | 3 | 1.1 |  | 50 | 8 | 2.93 |
| 11 | 8 | 2.93 |  | 31 | 4 | 1.47 |  | 51 | 3 | 1.1 |
| 12 | 5 | 1.83 |  | 32 | 1 | 0.37 |  | 52 | 6 | 2.2 |
| 13 | 7 | 2.56 |  | 33 | 2 | 0.73 |  | 53 | 5 | 1.83 |
| 14 | 7 | 2.56 |  | 34 | 8 | 2.93 |  | 54 | 4 | 1.47 |
| 15 | 3 | 1.1 |  | 35 | 3 | 1.1 |  | 55 | 6 | 2.2 |
| 16 | 5 | 1.83 |  | 36 | 6 | 2.2 |  |  |  |  |
| 17 | 5 | 1.83 |  | 37 | 5 | 1.83 |  |  |  |  |
| 18 | 8 | 2.93 |  | 38 | 6 | 2.2 |  |  |  |  |
| 19 | 3 | 1.1 |  | 39 | 9 | 3.3 |  |  |  |  |
| 20 | 6 | 2.2 |  | 40 | 4 | 1.47 |  |  |  |  |

### Top 10 Numbers by Days Since Last Appearance
| result | last_date | days_since |
| --- | --- | --- |
| 10 | 2026-11-03 | 44 |
| 22 | 2026-11-03 | 44 |
| 31 | 2026-11-03 | 44 |
| 26 | 2026-11-07 | 40 |
| 1 | 2026-11-10 | 37 |
| 33 | 2026-11-12 | 35 |
| 35 | 2026-11-12 | 35 |
| 48 | 2026-11-12 | 35 |
| 47 | 2026-11-14 | 33 |
| 51 | 2026-11-14 | 33 |

### Days Since Last Appearance - All Numbers
| result | last_date | days_since |
| --- | --- | --- |
| 1 | 2026-11-10 | 37 |
| 2 | 2026-12-08 | 9 |
| 3 | 2026-12-12 | 5 |
| 4 | 2026-12-15 | 2 |
| 5 | 2026-12-08 | 9 |
| 6 | 2026-11-17 | 30 |
| 7 | 2026-12-15 | 2 |
| 8 | 2026-12-05 | 12 |
| 9 | 2026-12-10 | 7 |
| 10 | 2026-11-03 | 44 |
| 11 | 2026-12-05 | 12 |
| 12 | 2026-12-15 | 2 |
| 13 | 2026-12-01 | 16 |
| 14 | 2026-12-17 | 0 |
| 15 | 2026-12-08 | 9 |
| 16 | 2026-12-10 | 7 |
| 17 | 2026-12-12 | 5 |
| 18 | 2026-11-26 | 21 |
| 19 | 2026-12-03 | 14 |
| 20 | 2026-12-15 | 2 |
| 21 | 2026-12-05 | 12 |
| 22 | 2026-11-03 | 44 |
| 23 | 2026-12-17 | 0 |
| 24 | 2026-12-17 | 0 |
| 25 | 2026-12-05 | 12 |
| 26 | 2026-11-07 | 40 |
| 27 | 2026-11-28 | 19 |
| 28 | 2026-12-03 | 14 |
| 29 | 2026-12-08 | 9 |
| 30 | 2026-12-01 | 16 |
| 31 | 2026-11-03 | 44 |
| 32 | 2026-11-26 | 21 |
| 33 | 2026-11-12 | 35 |
| 34 | 2026-12-15 | 2 |
| 35 | 2026-11-12 | 35 |
| 36 | 2026-11-24 | 23 |
| 37 | 2026-12-10 | 7 |
| 38 | 2026-12-05 | 12 |
| 39 | 2026-12-17 | 0 |
| 40 | 2026-12-15 | 2 |
| 41 | 2026-12-12 | 5 |
| 42 | 2026-12-12 | 5 |
| 43 | 2026-12-12 | 5 |
| 44 | 2026-12-17 | 0 |
| 45 | 2026-11-21 | 26 |
| 46 | 2026-11-24 | 23 |
| 47 | 2026-11-14 | 33 |
| 48 | 2026-11-12 | 35 |
| 49 | 2026-12-12 | 5 |
| 50 | 2026-12-05 | 12 |
| 51 | 2026-11-14 | 33 |
| 52 | 2026-12-01 | 16 |
| 53 | 2026-12-17 | 0 |
| 54 | 2026-12-10 | 7 |
| 55 | 2026-12-17 | 0 |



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

