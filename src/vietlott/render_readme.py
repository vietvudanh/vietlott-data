#!/usr/bin/env python
"""
README Generator for Vietlott Data Project

This script generates a comprehensive README.md file for the GitHub repository
frontpage, including data statistics and project information.
"""

from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

import polars as pl
from loguru import logger

from vietlott.config.products import get_config


class ReadmeTemplates:
    """Container for README template strings and formatting."""

    @staticmethod
    def get_header() -> str:
        """Get the main header with badges and description."""
        return """# Vietlott Data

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
| **Power 6/55** | [data/power655.jsonl](data/power655.jsonl) | [/power-6-55/](https://vietvudanh.github.io/vietlott-data/power-6-55/) | [Vietlott 6/55](https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html) | `int[7]`: 6 main numbers (1–55) + **1 bonus number** (`result[6]`) |
| **Mega 6/45** | [data/power645.jsonl](data/power645.jsonl) | [/mega-6-45/](https://vietvudanh.github.io/vietlott-data/mega-6-45/) | [Vietlott 6/45](https://vietlott.vn/vi/san-pham/mega-6-45/ket-qua.html) | `int[6]`: 6 winning numbers (1–45), **NO bonus number** |
| **Power 5/35** | [data/power535.jsonl](data/power535.jsonl) | [/power-5-35/](https://vietvudanh.github.io/vietlott-data/power-5-35/) | [Vietlott 5/35](https://vietlott.vn/vi/san-pham/lotto-5-35/ket-qua.html) | `int[6]`: 5 main numbers (1–35) + **1 special number** (`result[5]`) |
| **Keno** | [data/keno.jsonl](data/keno.jsonl) | [/keno/](https://vietvudanh.github.io/vietlott-data/keno/) | [Vietlott Keno](https://vietlott.vn/vi/san-pham/keno/ket-qua.html) | `int[20]`: 20 numbers (1–80), plus `big_small` & `odd_even` |
| **Max 3D** | [data/3d.jsonl](data/3d.jsonl) | [/max-3d/](https://vietvudanh.github.io/vietlott-data/max-3d/) | [Vietlott Max 3D](https://vietlott.vn/vi/san-pham/max-3d/ket-qua.html) | `object`: 4 prize tiers (`Giải Đặc biệt`, `Nhất`, `Nhì`, `ba`) -> 20 3-digit strings |
| **Max 3D Pro** | [data/3d_pro.jsonl](data/3d_pro.jsonl) | [/max-3d-pro/](https://vietvudanh.github.io/vietlott-data/max-3d-pro/) | [Vietlott Max 3D Pro](https://vietlott.vn/vi/san-pham/max-3d-pro/ket-qua.html) | `object`: 4 prize tiers -> 20 3-digit strings |
| **Bingo18** | [data/bingo18.jsonl](data/bingo18.jsonl) | [/bingo18/](https://vietvudanh.github.io/vietlott-data/bingo18/) | [Vietlott Bingo18](https://vietlott.vn/vi/san-pham/bingo-18/ket-qua.html) | `int[3]`: 3 numbers (1–6), plus `total` (3–18) & `large_small` |
"""

    @staticmethod
    def get_toc() -> str:
        """Get table of contents."""
        return """## Table of Contents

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
"""

    @staticmethod
    def get_how_it_works() -> str:
        """Get how it works section."""
        return """## How It Works

Vietlott blocks non-Vietnam IPs ([issue #13](https://github.com/vietvudanh/vietlott-data/issues/13)), so crawling runs on a scheduled local runner (`bin/github_data.sh`) and commits updated data back to GitHub.

For architecture and runner setup, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md). For performance and speed metrics comparing Go vs Python, see [docs/BENCHMARK.md](docs/BENCHMARK.md).
"""

    @staticmethod
    def get_install_section() -> str:
        """Get installation section."""
        return """## Installation & Usage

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
"""


def df_to_markdown(df: pl.DataFrame) -> str:
    """Convert Polars DataFrame to Markdown table format."""
    if df.is_empty():
        return "No data available"

    # Get column names
    columns = df.columns

    # Build header
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join(["---"] * len(columns)) + " |"

    # Build rows
    rows = []
    for row in df.iter_rows(named=False):
        row_str = "| " + " | ".join(str(val) if val is not None else "" for val in row) + " |"
        rows.append(row_str)

    return "\n".join([header, separator] + rows)


class ReadmeGenerator:
    """Main class for generating the README.md file."""

    def __init__(self):
        self.templates = ReadmeTemplates()

    def _balance_long_df(self, df_: pl.DataFrame, n_splits: int = 20) -> pl.DataFrame:
        """Convert long dataframe to multiple columns for better display."""
        if df_.is_empty():
            return df_

        # Convert all columns to string for display
        df_ = df_.with_columns([pl.col(c).cast(pl.Utf8) for c in df_.columns])

        total_rows = df_.height
        num_chunks = (total_rows // n_splits) + (1 if total_rows % n_splits else 0)

        if num_chunks <= 1:
            return df_

        # Create chunks
        result_frames = []

        for i in range(num_chunks):
            start_idx = i * n_splits
            end_idx = min((i + 1) * n_splits, total_rows)
            chunk = df_.slice(start_idx, end_idx - start_idx)

            if i == 0:
                result_frames.append(chunk)
            else:
                # Add separator column
                separator = pl.DataFrame({f"-{i}": [""] * chunk.height})
                # Rename chunk columns to add prefix
                chunk_renamed = chunk.select([pl.col(c).alias(f"{i}{c}") for c in chunk.columns])
                result_frames.extend([separator, chunk_renamed])

        # Combine horizontally - pad shorter frames with empty strings
        max_height = max(frame.height for frame in result_frames)

        padded_frames = []
        for frame in result_frames:
            if frame.height < max_height:
                # Create padding rows
                padding_rows = max_height - frame.height
                padding_data = {col: [""] * padding_rows for col in frame.columns}
                padding_df = pl.DataFrame(padding_data)
                frame = pl.concat([frame, padding_df])
            padded_frames.append(frame)

        # Concatenate horizontally
        result = pl.concat(padded_frames, how="horizontal")

        return result

    def _load_lottery_data(self, product: str) -> pl.DataFrame:
        """Load and prepare lottery data for analysis."""
        try:
            df = pl.read_ndjson(get_config(product).raw_path)

            # Normalize/parse date column which can be in multiple formats
            if "date" in df.columns:
                # Try to parse the date column
                try:
                    # Check if it's already a date type
                    if df["date"].dtype in [pl.Date, pl.Datetime]:
                        df = df.with_columns(pl.col("date").cast(pl.Date))
                    # Check if it's numeric (epoch time)
                    elif df["date"].dtype in [pl.Int64, pl.Int32, pl.Float64]:
                        # Check if values are in milliseconds or seconds
                        max_val = df["date"].max()
                        if max_val > 1_000_000_000_000:
                            # milliseconds
                            df = df.with_columns(
                                (pl.col("date").cast(pl.Int64) / 1000).cast(pl.Datetime("ms")).cast(pl.Date)
                            )
                        else:
                            # seconds
                            df = df.with_columns(pl.col("date").cast(pl.Int64).cast(pl.Datetime("s")).cast(pl.Date))
                    else:
                        # String date - try to parse
                        df = df.with_columns(pl.col("date").str.to_date(strict=False))
                except Exception as e:
                    logger.warning(f"Could not parse date column: {e}")
                    # Fallback: try string parsing
                    df = df.with_columns(pl.col("date").str.to_date(strict=False))

            df = df.sort(["date", "id"], descending=True)
            return df
        except Exception as e:
            logger.error(f"Error loading data for {product}: {e}")
            return pl.DataFrame()

    def _calculate_stats(self, df: pl.DataFrame) -> pl.DataFrame:
        """Calculate number frequency statistics."""
        if df.is_empty():
            return pl.DataFrame()

        df_explode = df.explode("result")
        stats = df_explode.group_by("result").agg(pl.count("id").alias("count"))
        total_count = df_explode.height
        stats = stats.with_columns(((pl.col("count") / total_count * 100).round(2)).alias("%"))
        stats = stats.sort("result")
        return stats

    def _calculate_days_since_last_appearance(self, df: pl.DataFrame) -> pl.DataFrame:
        """Calculate days since last appearance for each number."""
        if df.is_empty():
            return pl.DataFrame()

        latest_date = df["date"].max()
        df_explode = df.explode("result")
        last_appearance = df_explode.group_by("result").agg(pl.col("date").max().alias("last_date"))
        last_appearance = last_appearance.with_columns(
            (pl.lit(latest_date) - pl.col("last_date")).dt.total_days().alias("days_since")
        )
        last_appearance = last_appearance.sort(["days_since", "result"], descending=[True, False])
        return last_appearance

    def _get_data_overview(self) -> str:
        """Generate overview statistics for all products."""
        products = ["power_655", "power_645", "power_535", "keno", "3d", "3d_pro", "bingo18"]
        data_stats = []

        for product in products:
            try:
                df = self._load_lottery_data(product)
                if not df.is_empty():
                    data_stats.append(
                        {
                            "Product": product.replace("_", " ").title(),
                            "Total Draws": df["date"].n_unique(),
                            "Start Date": str(df["date"].min()),
                            "End Date": str(df["date"].max()),
                            "Total Records": df["id"].n_unique(),
                            "First ID": str(df["id"].min()),
                            "Latest ID": str(df["id"].max()),
                        }
                    )
            except Exception as e:
                logger.warning(f"Could not load stats for {product}: {e}")

        if data_stats:
            df_stats = pl.DataFrame(data_stats)
            return df_to_markdown(df_stats)
        return "No data available"

    def _generate_power655_analysis(self, df: pl.DataFrame, now: Optional[datetime] = None) -> str:
        """Generate detailed Power 6/55 analysis section."""
        if df.is_empty():
            return "## Power 6/55 Analysis\n\n> No data available for analysis."

        try:
            # Calculate stats for different periods
            stats_all = self._balance_long_df(self._calculate_stats(df))

            current_date = (now or datetime.now()).date()
            stats_30d = self._balance_long_df(
                self._calculate_stats(df.filter(pl.col("date") >= (current_date - timedelta(days=30))))
            )
            stats_60d = self._balance_long_df(
                self._calculate_stats(df.filter(pl.col("date") >= (current_date - timedelta(days=60))))
            )
            stats_90d = self._balance_long_df(
                self._calculate_stats(df.filter(pl.col("date") >= (current_date - timedelta(days=90))))
            )

            recent_cols = ["date", "id", "result", "process_time"]
            recent_results = (
                df.head(10)
                .with_columns([pl.lit("").alias(c) for c in recent_cols if c not in df.columns])
                .select(recent_cols)
            )

            # Days since last appearance
            days_since_all = self._calculate_days_since_last_appearance(df)
            top10_days_since = days_since_all.head(10)
            days_since_balanced = self._balance_long_df(days_since_all.sort("result"))

            # Convert to markdown
            recent_results_md = df_to_markdown(recent_results)
            stats_all_md = df_to_markdown(stats_all)
            stats_30d_md = df_to_markdown(stats_30d)
            stats_60d_md = df_to_markdown(stats_60d)
            stats_90d_md = df_to_markdown(stats_90d)
            top10_days_since_md = df_to_markdown(top10_days_since)
            days_since_all_md = df_to_markdown(days_since_balanced)

            return f"""## Power 6/55 Analysis

### Recent Results (Last 10 draws)
{recent_results_md}

### Number Frequency (All Time)
{stats_all_md}

### Frequency Analysis by Period

#### Last 30 Days
{stats_30d_md}

#### Last 60 Days
{stats_60d_md}

#### Last 90 Days
{stats_90d_md}

### Top 10 Numbers by Days Since Last Appearance
{top10_days_since_md}

### Days Since Last Appearance - All Numbers
{days_since_all_md}"""
        except Exception as e:
            logger.exception(f"Error generating Power 6/55 analysis: {e}")
            return "## Power 6/55 Analysis\n\n> Error generating analysis."

    def generate_readme(self, now: Optional[datetime] = None) -> str:
        """Generate the complete README content."""
        logger.info("Starting README generation...")

        # Load Power 6/55 data (main focus)
        df_power655 = self._load_lottery_data("power_655")

        # Generate all sections
        header = self.templates.get_header()
        toc = self.templates.get_toc()
        data_overview = self._get_data_overview()
        power655_analysis = self._generate_power655_analysis(df_power655, now=now)
        how_it_works = self.templates.get_how_it_works()
        install_section = self.templates.get_install_section()

        sections = [
            header.strip(),
            toc.strip(),
            "## Predictions\n\n"
            "Prediction models are at [/src/machine_learning](./src/machine_learning/).\n\n"
            "For background on these models, see the [Machine Learning README](./src/machine_learning/).",
            f"## Data Statistics\n\n{data_overview}",
            power655_analysis.strip(),
            how_it_works.strip(),
            install_section.strip(),
        ]
        return "\n\n".join(sections) + "\n"

    def save_readme(self, output_path: Optional[Path] = None) -> None:
        """Generate and save README to file."""
        if output_path is None:
            output_path = Path("./readme.md")

        try:
            readme_content = self.generate_readme()

            with output_path.open("w", encoding="utf-8") as ofile:
                ofile.write(readme_content)

            logger.info(f"README successfully written to {output_path.absolute()}")
        except Exception as e:
            logger.error(f"Error saving README: {e}")
            raise


def main():
    """Main entry point for README generation."""
    try:
        generator = ReadmeGenerator()
        generator.save_readme()
        logger.info("README generation completed successfully!")
    except Exception as e:
        logger.error(f"Failed to generate README: {e}")
        raise


if __name__ == "__main__":
    main()
