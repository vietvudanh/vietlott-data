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
| Power 655 | 1440 | 2017-08-01 | 2026-12-22 | 1440 | 00001 | 01440 |
| Power 645 | 1408 | 2017-10-25 | 2026-12-23 | 1408 | 00198 | 01605 |
| Power 535 | 544 | 2025-06-29 | 2026-12-24 | 1087 | 00001 | 01087 |
| Keno | 777 | 2022-12-04 | 2026-12-24 | 96716 | #0110271 | #0307733 |
| 3D | 1175 | 2019-04-22 | 2026-12-23 | 1175 | 00001 | 01175 |
| 3D Pro | 822 | 2021-09-14 | 2026-12-24 | 822 | 00001 | 00822 |
| Bingo18 | 750 | 2024-12-03 | 2026-12-24 | 106702 | 0083123 | 0202546 |

## Power 6/55 Analysis

### Recent Results (Last 10 draws)
| date | id | result | process_time |
| --- | --- | --- | --- |
| 2026-12-22 | 01440 | [5, 18, 19, 21, 44, 45, 34] | 2026-12-22T12:00:06Z |
| 2026-12-19 | 01439 | [2, 6, 9, 10, 27, 51, 14] | 2026-12-19T12:00:06Z |
| 2026-12-17 | 01438 | [14, 23, 39, 44, 53, 55, 24] | 2026-12-17T12:00:07Z |
| 2026-12-15 | 01437 | [4, 7, 12, 20, 34, 40, 39] | 2026-12-15T12:00:06Z |
| 2026-12-12 | 01436 | [3, 17, 39, 41, 42, 43, 49] | 2026-12-12T12:00:05Z |
| 2026-12-10 | 01435 | [3, 16, 37, 41, 43, 54, 9] | 2026-12-10T12:00:05Z |
| 2026-12-08 | 01434 | [2, 3, 5, 15, 34, 44, 29] | 2026-12-08T12:00:05Z |
| 2026-12-05 | 01433 | [8, 11, 17, 21, 25, 50, 38] | 2026-12-05T12:00:06Z |
| 2026-12-03 | 01432 | [2, 8, 9, 11, 28, 37, 19] | 2026-12-04T00:00:04Z |
| 2026-12-01 | 01431 | [13, 16, 38, 40, 49, 52, 30] | 2026-12-01T12:00:06Z |

### Number Frequency (All Time)
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | 1.92 |  | 21 | 181 | 1.8 |  | 41 | 213 | 2.11 |
| 2 | 168 | 1.67 |  | 22 | 210 | 2.08 |  | 42 | 186 | 1.85 |
| 3 | 194 | 1.92 |  | 23 | 195 | 1.93 |  | 43 | 204 | 2.02 |
| 4 | 150 | 1.49 |  | 24 | 185 | 1.84 |  | 44 | 188 | 1.87 |
| 5 | 188 | 1.87 |  | 25 | 166 | 1.65 |  | 45 | 188 | 1.87 |
| 6 | 150 | 1.49 |  | 26 | 170 | 1.69 |  | 46 | 185 | 1.84 |
| 7 | 166 | 1.65 |  | 27 | 171 | 1.7 |  | 47 | 181 | 1.8 |
| 8 | 198 | 1.96 |  | 28 | 165 | 1.64 |  | 48 | 193 | 1.91 |
| 9 | 201 | 1.99 |  | 29 | 194 | 1.92 |  | 49 | 180 | 1.79 |
| 10 | 170 | 1.69 |  | 30 | 165 | 1.64 |  | 50 | 186 | 1.85 |
| 11 | 192 | 1.9 |  | 31 | 192 | 1.9 |  | 51 | 202 | 2.0 |
| 12 | 185 | 1.84 |  | 32 | 189 | 1.88 |  | 52 | 184 | 1.83 |
| 13 | 180 | 1.79 |  | 33 | 182 | 1.81 |  | 53 | 193 | 1.91 |
| 14 | 187 | 1.86 |  | 34 | 205 | 2.03 |  | 54 | 173 | 1.72 |
| 15 | 170 | 1.69 |  | 35 | 173 | 1.72 |  | 55 | 185 | 1.84 |
| 16 | 180 | 1.79 |  | 36 | 174 | 1.73 |  |  |  |  |
| 17 | 166 | 1.65 |  | 37 | 164 | 1.63 |  |  |  |  |
| 18 | 187 | 1.86 |  | 38 | 179 | 1.78 |  |  |  |  |
| 19 | 178 | 1.77 |  | 39 | 181 | 1.8 |  |  |  |  |
| 20 | 195 | 1.93 |  | 40 | 198 | 1.96 |  |  |  |  |

### Frequency Analysis by Period

#### Last 30 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 3 | 3.57 |  | 23 | 2 | 2.38 |  | 51 | 1 | 1.19 |
| 3 | 3 | 3.57 |  | 24 | 2 | 2.38 |  | 52 | 1 | 1.19 |
| 4 | 2 | 2.38 |  | 25 | 1 | 1.19 |  | 53 | 1 | 1.19 |
| 5 | 2 | 2.38 |  | 27 | 2 | 2.38 |  | 54 | 1 | 1.19 |
| 6 | 1 | 1.19 |  | 28 | 2 | 2.38 |  | 55 | 2 | 2.38 |
| 7 | 1 | 1.19 |  | 29 | 1 | 1.19 |  |  |  |  |
| 8 | 2 | 2.38 |  | 30 | 1 | 1.19 |  |  |  |  |
| 9 | 3 | 3.57 |  | 32 | 1 | 1.19 |  |  |  |  |
| 10 | 1 | 1.19 |  | 34 | 4 | 4.76 |  |  |  |  |
| 11 | 2 | 2.38 |  | 37 | 3 | 3.57 |  |  |  |  |
| 12 | 1 | 1.19 |  | 38 | 2 | 2.38 |  |  |  |  |
| 13 | 1 | 1.19 |  | 39 | 4 | 4.76 |  |  |  |  |
| 14 | 3 | 3.57 |  | 40 | 2 | 2.38 |  |  |  |  |
| 15 | 1 | 1.19 |  | 41 | 2 | 2.38 |  |  |  |  |
| 16 | 2 | 2.38 |  | 42 | 2 | 2.38 |  |  |  |  |
| 17 | 2 | 2.38 |  | 43 | 2 | 2.38 |  |  |  |  |
| 18 | 2 | 2.38 |  | 44 | 3 | 3.57 |  |  |  |  |
| 19 | 2 | 2.38 |  | 45 | 1 | 1.19 |  |  |  |  |
| 20 | 1 | 1.19 |  | 49 | 3 | 3.57 |  |  |  |  |
| 21 | 2 | 2.38 |  | 50 | 1 | 1.19 |  |  |  |  |

#### Last 60 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0.57 |  | 21 | 4 | 2.29 |  | 41 | 4 | 2.29 |
| 2 | 4 | 2.29 |  | 22 | 2 | 1.14 |  | 42 | 3 | 1.71 |
| 3 | 4 | 2.29 |  | 23 | 3 | 1.71 |  | 43 | 5 | 2.86 |
| 4 | 2 | 1.14 |  | 24 | 2 | 1.14 |  | 44 | 5 | 2.86 |
| 5 | 4 | 2.29 |  | 25 | 2 | 1.14 |  | 45 | 4 | 2.29 |
| 6 | 3 | 1.71 |  | 26 | 2 | 1.14 |  | 46 | 2 | 1.14 |
| 7 | 2 | 1.14 |  | 27 | 3 | 1.71 |  | 47 | 1 | 0.57 |
| 8 | 2 | 1.14 |  | 28 | 5 | 2.86 |  | 48 | 1 | 0.57 |
| 9 | 5 | 2.86 |  | 29 | 3 | 1.71 |  | 49 | 5 | 2.86 |
| 10 | 2 | 1.14 |  | 30 | 1 | 0.57 |  | 50 | 4 | 2.29 |
| 11 | 3 | 1.71 |  | 31 | 2 | 1.14 |  | 51 | 3 | 1.71 |
| 12 | 3 | 1.71 |  | 32 | 1 | 0.57 |  | 52 | 3 | 1.71 |
| 13 | 2 | 1.14 |  | 33 | 2 | 1.14 |  | 53 | 3 | 1.71 |
| 14 | 4 | 2.29 |  | 34 | 7 | 4.0 |  | 54 | 3 | 1.71 |
| 15 | 2 | 1.14 |  | 35 | 2 | 1.14 |  | 55 | 4 | 2.29 |
| 16 | 3 | 1.71 |  | 36 | 5 | 2.86 |  |  |  |  |
| 17 | 3 | 1.71 |  | 37 | 3 | 1.71 |  |  |  |  |
| 18 | 4 | 2.29 |  | 38 | 5 | 2.86 |  |  |  |  |
| 19 | 3 | 1.71 |  | 39 | 8 | 4.57 |  |  |  |  |
| 20 | 4 | 2.29 |  | 40 | 3 | 1.71 |  |  |  |  |

#### Last 90 Days
| result | count | % | -1 | 1result | 1count | 1% | -2 | 2result | 2count | 2% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 | 1.5 |  | 21 | 6 | 2.26 |  | 41 | 6 | 2.26 |
| 2 | 6 | 2.26 |  | 22 | 2 | 0.75 |  | 42 | 5 | 1.88 |
| 3 | 4 | 1.5 |  | 23 | 6 | 2.26 |  | 43 | 5 | 1.88 |
| 4 | 5 | 1.88 |  | 24 | 5 | 1.88 |  | 44 | 6 | 2.26 |
| 5 | 5 | 1.88 |  | 25 | 3 | 1.13 |  | 45 | 6 | 2.26 |
| 6 | 6 | 2.26 |  | 26 | 3 | 1.13 |  | 46 | 2 | 0.75 |
| 7 | 7 | 2.63 |  | 27 | 6 | 2.26 |  | 47 | 1 | 0.38 |
| 8 | 2 | 0.75 |  | 28 | 5 | 1.88 |  | 48 | 3 | 1.13 |
| 9 | 5 | 1.88 |  | 29 | 3 | 1.13 |  | 49 | 6 | 2.26 |
| 10 | 3 | 1.13 |  | 30 | 3 | 1.13 |  | 50 | 7 | 2.63 |
| 11 | 6 | 2.26 |  | 31 | 4 | 1.5 |  | 51 | 4 | 1.5 |
| 12 | 5 | 1.88 |  | 32 | 1 | 0.38 |  | 52 | 6 | 2.26 |
| 13 | 6 | 2.26 |  | 33 | 2 | 0.75 |  | 53 | 5 | 1.88 |
| 14 | 8 | 3.01 |  | 34 | 9 | 3.38 |  | 54 | 4 | 1.5 |
| 15 | 3 | 1.13 |  | 35 | 3 | 1.13 |  | 55 | 6 | 2.26 |
| 16 | 5 | 1.88 |  | 36 | 6 | 2.26 |  |  |  |  |
| 17 | 5 | 1.88 |  | 37 | 5 | 1.88 |  |  |  |  |
| 18 | 8 | 3.01 |  | 38 | 6 | 2.26 |  |  |  |  |
| 19 | 4 | 1.5 |  | 39 | 9 | 3.38 |  |  |  |  |
| 20 | 6 | 2.26 |  | 40 | 4 | 1.5 |  |  |  |  |

### Top 10 Numbers by Days Since Last Appearance
| result | last_date | days_since |
| --- | --- | --- |
| 22 | 2026-11-03 | 49 |
| 31 | 2026-11-03 | 49 |
| 26 | 2026-11-07 | 45 |
| 1 | 2026-11-10 | 42 |
| 33 | 2026-11-12 | 40 |
| 35 | 2026-11-12 | 40 |
| 48 | 2026-11-12 | 40 |
| 47 | 2026-11-14 | 38 |
| 36 | 2026-11-24 | 28 |
| 46 | 2026-11-24 | 28 |

### Days Since Last Appearance - All Numbers
| result | last_date | days_since |
| --- | --- | --- |
| 1 | 2026-11-10 | 42 |
| 2 | 2026-12-19 | 3 |
| 3 | 2026-12-12 | 10 |
| 4 | 2026-12-15 | 7 |
| 5 | 2026-12-22 | 0 |
| 6 | 2026-12-19 | 3 |
| 7 | 2026-12-15 | 7 |
| 8 | 2026-12-05 | 17 |
| 9 | 2026-12-19 | 3 |
| 10 | 2026-12-19 | 3 |
| 11 | 2026-12-05 | 17 |
| 12 | 2026-12-15 | 7 |
| 13 | 2026-12-01 | 21 |
| 14 | 2026-12-19 | 3 |
| 15 | 2026-12-08 | 14 |
| 16 | 2026-12-10 | 12 |
| 17 | 2026-12-12 | 10 |
| 18 | 2026-12-22 | 0 |
| 19 | 2026-12-22 | 0 |
| 20 | 2026-12-15 | 7 |
| 21 | 2026-12-22 | 0 |
| 22 | 2026-11-03 | 49 |
| 23 | 2026-12-17 | 5 |
| 24 | 2026-12-17 | 5 |
| 25 | 2026-12-05 | 17 |
| 26 | 2026-11-07 | 45 |
| 27 | 2026-12-19 | 3 |
| 28 | 2026-12-03 | 19 |
| 29 | 2026-12-08 | 14 |
| 30 | 2026-12-01 | 21 |
| 31 | 2026-11-03 | 49 |
| 32 | 2026-11-26 | 26 |
| 33 | 2026-11-12 | 40 |
| 34 | 2026-12-22 | 0 |
| 35 | 2026-11-12 | 40 |
| 36 | 2026-11-24 | 28 |
| 37 | 2026-12-10 | 12 |
| 38 | 2026-12-05 | 17 |
| 39 | 2026-12-17 | 5 |
| 40 | 2026-12-15 | 7 |
| 41 | 2026-12-12 | 10 |
| 42 | 2026-12-12 | 10 |
| 43 | 2026-12-12 | 10 |
| 44 | 2026-12-22 | 0 |
| 45 | 2026-12-22 | 0 |
| 46 | 2026-11-24 | 28 |
| 47 | 2026-11-14 | 38 |
| 48 | 2026-11-12 | 40 |
| 49 | 2026-12-12 | 10 |
| 50 | 2026-12-05 | 17 |
| 51 | 2026-12-19 | 3 |
| 52 | 2026-12-01 | 21 |
| 53 | 2026-12-17 | 5 |
| 54 | 2026-12-10 | 12 |
| 55 | 2026-12-17 | 5 |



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

