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
| Power 655 | 1439 | 2017-08-01 | 2026-12-19 | 1439 | 00001 | 01439 |
| Power 645 | 1406 | 2017-10-25 | 2026-12-18 | 1406 | 00198 | 01603 |
| Power 535 | 539 | 2025-06-29 | 2026-12-19 | 1077 | 00001 | 01077 |
| Keno | 772 | 2022-12-04 | 2026-12-19 | 96121 | #0110271 | #0307138 |
| 3D | 1173 | 2019-04-22 | 2026-12-18 | 1173 | 00001 | 01173 |
| 3D Pro | 820 | 2021-09-14 | 2026-12-19 | 820 | 00001 | 00820 |
| Bingo18 | 745 | 2024-12-03 | 2026-12-19 | 105907 | 0083123 | 0201751 |

## Power 6/55 Analysis

### Recent Results (Last 10 draws)
| date | id | result | process_time |
| --- | --- | --- | --- |
| 2026-12-19 | 01439 | [2, 6, 9, 10, 27, 51, 14] | 2026-12-19T12:00:06Z |
| 2026-12-17 | 01438 | [14, 23, 39, 44, 53, 55, 24] | 2026-12-17T12:00:07Z |
| 2026-12-15 | 01437 | [4, 7, 12, 20, 34, 40, 39] | 2026-12-15T12:00:06Z |
| 2026-12-12 | 01436 | [3, 17, 39, 41, 42, 43, 49] | 2026-12-12T12:00:05Z |
| 2026-12-10 | 01435 | [3, 16, 37, 41, 43, 54, 9] | 2026-12-10T12:00:05Z |
| 2026-12-08 | 01434 | [2, 3, 5, 15, 34, 44, 29] | 2026-12-08T12:00:05Z |
| 2026-12-05 | 01433 | [8, 11, 17, 21, 25, 50, 38] | 2026-12-05T12:00:06Z |
| 2026-12-03 | 01432 | [2, 8, 9, 11, 28, 37, 19] | 2026-12-04T00:00:04Z |
| 2026-12-01 | 01431 | [13, 16, 38, 40, 49, 52, 30] | 2026-12-01T12:00:06Z |
| 2026-11-28 | 01430 | [4, 27, 37, 39, 42, 49, 23] | 2026-11-28T12:00:15Z |

### Number Frequency (All Time)
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | 1.93 |  | 21 | 180 | 1.79 |  | 41 | 213 | 2.11 |
| 2 | 168 | 1.67 |  | 22 | 210 | 2.08 |  | 42 | 186 | 1.85 |
| 3 | 194 | 1.93 |  | 23 | 195 | 1.94 |  | 43 | 204 | 2.03 |
| 4 | 150 | 1.49 |  | 24 | 185 | 1.84 |  | 44 | 187 | 1.86 |
| 5 | 187 | 1.86 |  | 25 | 166 | 1.65 |  | 45 | 187 | 1.86 |
| 6 | 150 | 1.49 |  | 26 | 170 | 1.69 |  | 46 | 185 | 1.84 |
| 7 | 166 | 1.65 |  | 27 | 171 | 1.7 |  | 47 | 181 | 1.8 |
| 8 | 198 | 1.97 |  | 28 | 165 | 1.64 |  | 48 | 193 | 1.92 |
| 9 | 201 | 2.0 |  | 29 | 194 | 1.93 |  | 49 | 180 | 1.79 |
| 10 | 170 | 1.69 |  | 30 | 165 | 1.64 |  | 50 | 186 | 1.85 |
| 11 | 192 | 1.91 |  | 31 | 192 | 1.91 |  | 51 | 202 | 2.01 |
| 12 | 185 | 1.84 |  | 32 | 189 | 1.88 |  | 52 | 184 | 1.83 |
| 13 | 180 | 1.79 |  | 33 | 182 | 1.81 |  | 53 | 193 | 1.92 |
| 14 | 187 | 1.86 |  | 34 | 204 | 2.03 |  | 54 | 173 | 1.72 |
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
| 2 | 3 | 3.06 |  | 23 | 3 | 3.06 |  | 49 | 3 | 3.06 |
| 3 | 4 | 4.08 |  | 24 | 2 | 2.04 |  | 50 | 3 | 3.06 |
| 4 | 2 | 2.04 |  | 25 | 1 | 1.02 |  | 51 | 1 | 1.02 |
| 5 | 1 | 1.02 |  | 27 | 2 | 2.04 |  | 52 | 1 | 1.02 |
| 6 | 1 | 1.02 |  | 28 | 2 | 2.04 |  | 53 | 1 | 1.02 |
| 7 | 2 | 2.04 |  | 29 | 2 | 2.04 |  | 54 | 2 | 2.04 |
| 8 | 2 | 2.04 |  | 30 | 1 | 1.02 |  | 55 | 3 | 3.06 |
| 9 | 3 | 3.06 |  | 32 | 1 | 1.02 |  |  |  |  |
| 10 | 1 | 1.02 |  | 34 | 3 | 3.06 |  |  |  |  |
| 11 | 2 | 2.04 |  | 36 | 1 | 1.02 |  |  |  |  |
| 12 | 1 | 1.02 |  | 37 | 3 | 3.06 |  |  |  |  |
| 13 | 2 | 2.04 |  | 38 | 3 | 3.06 |  |  |  |  |
| 14 | 3 | 3.06 |  | 39 | 5 | 5.1 |  |  |  |  |
| 15 | 2 | 2.04 |  | 40 | 3 | 3.06 |  |  |  |  |
| 16 | 3 | 3.06 |  | 41 | 2 | 2.04 |  |  |  |  |
| 17 | 2 | 2.04 |  | 42 | 2 | 2.04 |  |  |  |  |
| 18 | 1 | 1.02 |  | 43 | 4 | 4.08 |  |  |  |  |
| 19 | 1 | 1.02 |  | 44 | 3 | 3.06 |  |  |  |  |
| 20 | 1 | 1.02 |  | 45 | 1 | 1.02 |  |  |  |  |
| 21 | 2 | 2.04 |  | 46 | 1 | 1.02 |  |  |  |  |

#### Last 60 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0.53 |  | 21 | 3 | 1.59 |  | 41 | 5 | 2.65 |
| 2 | 4 | 2.12 |  | 22 | 2 | 1.06 |  | 42 | 4 | 2.12 |
| 3 | 4 | 2.12 |  | 23 | 4 | 2.12 |  | 43 | 5 | 2.65 |
| 4 | 2 | 1.06 |  | 24 | 3 | 1.59 |  | 44 | 5 | 2.65 |
| 5 | 3 | 1.59 |  | 25 | 2 | 1.06 |  | 45 | 4 | 2.12 |
| 6 | 4 | 2.12 |  | 26 | 2 | 1.06 |  | 46 | 2 | 1.06 |
| 7 | 3 | 1.59 |  | 27 | 3 | 1.59 |  | 47 | 1 | 0.53 |
| 8 | 2 | 1.06 |  | 28 | 5 | 2.65 |  | 48 | 1 | 0.53 |
| 9 | 5 | 2.65 |  | 29 | 3 | 1.59 |  | 49 | 5 | 2.65 |
| 10 | 2 | 1.06 |  | 30 | 2 | 1.06 |  | 50 | 6 | 3.17 |
| 11 | 3 | 1.59 |  | 31 | 3 | 1.59 |  | 51 | 3 | 1.59 |
| 12 | 3 | 1.59 |  | 32 | 1 | 0.53 |  | 52 | 3 | 1.59 |
| 13 | 3 | 1.59 |  | 33 | 2 | 1.06 |  | 53 | 4 | 2.12 |
| 14 | 5 | 2.65 |  | 34 | 7 | 3.7 |  | 54 | 3 | 1.59 |
| 15 | 2 | 1.06 |  | 35 | 2 | 1.06 |  | 55 | 5 | 2.65 |
| 16 | 3 | 1.59 |  | 36 | 5 | 2.65 |  |  |  |  |
| 17 | 3 | 1.59 |  | 37 | 4 | 2.12 |  |  |  |  |
| 18 | 4 | 2.12 |  | 38 | 5 | 2.65 |  |  |  |  |
| 19 | 3 | 1.59 |  | 39 | 8 | 4.23 |  |  |  |  |
| 20 | 5 | 2.65 |  | 40 | 3 | 1.59 |  |  |  |  |

#### Last 90 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | 2.2 |  | 21 | 5 | 1.83 |  | 41 | 7 | 2.56 |
| 2 | 6 | 2.2 |  | 22 | 2 | 0.73 |  | 42 | 5 | 1.83 |
| 3 | 5 | 1.83 |  | 23 | 7 | 2.56 |  | 43 | 5 | 1.83 |
| 4 | 5 | 1.83 |  | 24 | 5 | 1.83 |  | 44 | 5 | 1.83 |
| 5 | 4 | 1.47 |  | 25 | 4 | 1.47 |  | 45 | 5 | 1.83 |
| 6 | 6 | 2.2 |  | 26 | 4 | 1.47 |  | 46 | 3 | 1.1 |
| 7 | 7 | 2.56 |  | 27 | 7 | 2.56 |  | 47 | 1 | 0.37 |
| 8 | 2 | 0.73 |  | 28 | 6 | 2.2 |  | 48 | 3 | 1.1 |
| 9 | 6 | 2.2 |  | 29 | 3 | 1.1 |  | 49 | 6 | 2.2 |
| 10 | 4 | 1.47 |  | 30 | 3 | 1.1 |  | 50 | 7 | 2.56 |
| 11 | 7 | 2.56 |  | 31 | 4 | 1.47 |  | 51 | 4 | 1.47 |
| 12 | 5 | 1.83 |  | 32 | 1 | 0.37 |  | 52 | 6 | 2.2 |
| 13 | 7 | 2.56 |  | 33 | 2 | 0.73 |  | 53 | 5 | 1.83 |
| 14 | 8 | 2.93 |  | 34 | 8 | 2.93 |  | 54 | 4 | 1.47 |
| 15 | 3 | 1.1 |  | 35 | 3 | 1.1 |  | 55 | 6 | 2.2 |
| 16 | 5 | 1.83 |  | 36 | 6 | 2.2 |  |  |  |  |
| 17 | 5 | 1.83 |  | 37 | 5 | 1.83 |  |  |  |  |
| 18 | 7 | 2.56 |  | 38 | 6 | 2.2 |  |  |  |  |
| 19 | 3 | 1.1 |  | 39 | 9 | 3.3 |  |  |  |  |
| 20 | 6 | 2.2 |  | 40 | 4 | 1.47 |  |  |  |  |

### Top 10 Numbers by Days Since Last Appearance
| result | last_date | days_since |
| --- | --- | --- |
| 22 | 2026-11-03 | 46 |
| 31 | 2026-11-03 | 46 |
| 26 | 2026-11-07 | 42 |
| 1 | 2026-11-10 | 39 |
| 33 | 2026-11-12 | 37 |
| 35 | 2026-11-12 | 37 |
| 48 | 2026-11-12 | 37 |
| 47 | 2026-11-14 | 35 |
| 45 | 2026-11-21 | 28 |
| 36 | 2026-11-24 | 25 |

### Days Since Last Appearance - All Numbers
| result | last_date | days_since |
| --- | --- | --- |
| 1 | 2026-11-10 | 39 |
| 2 | 2026-12-19 | 0 |
| 3 | 2026-12-12 | 7 |
| 4 | 2026-12-15 | 4 |
| 5 | 2026-12-08 | 11 |
| 6 | 2026-12-19 | 0 |
| 7 | 2026-12-15 | 4 |
| 8 | 2026-12-05 | 14 |
| 9 | 2026-12-19 | 0 |
| 10 | 2026-12-19 | 0 |
| 11 | 2026-12-05 | 14 |
| 12 | 2026-12-15 | 4 |
| 13 | 2026-12-01 | 18 |
| 14 | 2026-12-19 | 0 |
| 15 | 2026-12-08 | 11 |
| 16 | 2026-12-10 | 9 |
| 17 | 2026-12-12 | 7 |
| 18 | 2026-11-26 | 23 |
| 19 | 2026-12-03 | 16 |
| 20 | 2026-12-15 | 4 |
| 21 | 2026-12-05 | 14 |
| 22 | 2026-11-03 | 46 |
| 23 | 2026-12-17 | 2 |
| 24 | 2026-12-17 | 2 |
| 25 | 2026-12-05 | 14 |
| 26 | 2026-11-07 | 42 |
| 27 | 2026-12-19 | 0 |
| 28 | 2026-12-03 | 16 |
| 29 | 2026-12-08 | 11 |
| 30 | 2026-12-01 | 18 |
| 31 | 2026-11-03 | 46 |
| 32 | 2026-11-26 | 23 |
| 33 | 2026-11-12 | 37 |
| 34 | 2026-12-15 | 4 |
| 35 | 2026-11-12 | 37 |
| 36 | 2026-11-24 | 25 |
| 37 | 2026-12-10 | 9 |
| 38 | 2026-12-05 | 14 |
| 39 | 2026-12-17 | 2 |
| 40 | 2026-12-15 | 4 |
| 41 | 2026-12-12 | 7 |
| 42 | 2026-12-12 | 7 |
| 43 | 2026-12-12 | 7 |
| 44 | 2026-12-17 | 2 |
| 45 | 2026-11-21 | 28 |
| 46 | 2026-11-24 | 25 |
| 47 | 2026-11-14 | 35 |
| 48 | 2026-11-12 | 37 |
| 49 | 2026-12-12 | 7 |
| 50 | 2026-12-05 | 14 |
| 51 | 2026-12-19 | 0 |
| 52 | 2026-12-01 | 18 |
| 53 | 2026-12-17 | 2 |
| 54 | 2026-12-10 | 9 |
| 55 | 2026-12-17 | 2 |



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

