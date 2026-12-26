#!/usr/bin/env python
"""
Docs HTML Generator for Vietlott Data Project

This script updates the docs/index.html file with current data statistics
from the data folder, keeping the HTML structure and styling intact.
"""

import re
from pathlib import Path

import polars as pl
from loguru import logger

from vietlott.config.products import get_config

BLOG_POST_URL = "https://open.substack.com/pub/vietvudanh/p/minh-a-tao-repo-vietlott-data-the"
BLOG_POST_BADGE = f"""
                    <a
                        href="{BLOG_POST_URL}"
                        class="badge"
                        target="_blank"
                    >
                        <span
                            data-vi="Bài viết Blog"
                            data-en="Blog Post"
                            >Bài viết Blog</span
                        >
                    </a>"""

ML_README_URL = "https://github.com/vietvudanh/vietlott-data/blob/main/src/machine_learning"
BENCHMARK_URL = "https://github.com/vietvudanh/vietlott-data/blob/main/docs/BENCHMARK.md"


class DocsRenderer:
    """Main class for updating the docs/index.html file with current data."""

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

    def _get_data_stats(self):
        """Generate overview statistics for all products."""
        products = ["power_655", "power_645", "power_535", "keno", "3d", "3d_pro", "bingo18"]
        data_stats = []

        for product in products:
            try:
                df = self._load_lottery_data(product)
                if not df.is_empty():
                    data_stats.append(
                        {
                            "product": product,
                            "name": product.replace("_", " ").title(),
                            "total_draws": df["date"].n_unique(),
                            "start_date": str(df["date"].min()),
                            "end_date": str(df["date"].max()),
                            "total_records": df["id"].n_unique(),
                        }
                    )
            except Exception as e:
                logger.warning(f"Could not load stats for {product}: {e}")

        return data_stats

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

    def _format_number(self, num: int) -> str:
        """Format number with thousand separators."""
        return f"{num:,}"

    @staticmethod
    def _heat_class(days: int) -> str:
        """Classify absence days into heatmap intensity tiers."""
        if days == 0:
            return "heat-fresh"
        if days <= 14:
            return "heat-recent"
        if days <= 29:
            return "heat-warm"
        return "heat-cold"

    @staticmethod
    def _short_date(date_str: str) -> str:
        """Return MM-DD from YYYY-MM-DD."""
        return date_str[5:] if len(date_str) == 10 else date_str

    def _generate_table_rows(self, stats_list) -> str:
        """Generate HTML table rows from stats."""
        rows = []
        product_name_map = {
            "Power 655": "Power 655",
            "Power 645": "Power 645",
            "Power 535": "Power 535",
            "Keno": "Keno",
            "3D": "3D",
            "3D Pro": "3D Pro",
            "Bingo18": "Bingo18",
        }

        for stat in stats_list:
            name = product_name_map.get(stat["name"], stat["name"])
            row = f"""                                <tr>
                                    <td><strong>{name}</strong></td>
                                    <td>{self._format_number(stat["total_draws"])}</td>
                                    <td>{stat["start_date"]}</td>
                                    <td>{stat["end_date"]}</td>
                                    <td>{self._format_number(stat["total_records"])}</td>
                                </tr>"""
            rows.append(row)

        return "\n".join(rows)

    def _generate_cold_rank_items(self, top10_df: pl.DataFrame, max_days: int) -> str:
        """Generate compact ranked bar rows for Top 10 longest-absent numbers."""
        denom = max(max_days, 1)
        items = []
        for i, row in enumerate(top10_df.iter_rows(named=True)):
            days = int(row["days_since"])
            num = int(row["result"])
            last_date = str(row["last_date"])
            pct = (days * 100 + denom // 2) // denom
            top_class = " is-top3" if i < 3 else ""
            items.append(
                f"""                            <div class="cold-rank-item{top_class}">
                                <span class="rank-idx">{i + 1:02d}</span>
                                <span class="ball-badge">{num:02d}</span>
                                <div class="cold-bar-col">
                                    <div class="cold-bar-track"><div class="cold-bar-fill" style="width: {pct}%"></div></div>
                                    <span class="cold-date">{last_date}</span>
                                </div>
                                <span class="cold-days-val">{days}d</span>
                            </div>"""
            )
        return "\n".join(items)

    def _generate_number_matrix_tiles(self, all_numbers_df: pl.DataFrame) -> str:
        """Generate compact heatmap tiles for all lottery numbers."""
        tiles = []
        for row in all_numbers_df.iter_rows(named=True):
            days = int(row["days_since"])
            num = int(row["result"])
            last_date = str(row["last_date"])
            heat = self._heat_class(days)
            short = self._short_date(last_date)
            tiles.append(
                f"""                            <div class="num-tile {heat}" data-num="{num}" data-days="{days}" title="#{num:02d} · {last_date} · {days}d">
                                <span class="num-tile-id">{num:02d}</span>
                                <span class="num-tile-days">{days}d</span>
                                <span class="num-tile-date">{short}</span>
                            </div>"""
            )
        return "\n".join(tiles)

    def _generate_days_since_section(self, df: pl.DataFrame) -> str:
        """Generate the full HTML section for days-since-last-appearance analysis."""
        if df.is_empty():
            return ""

        days_since = self._calculate_days_since_last_appearance(df)
        top10 = days_since.head(10)
        all_numbers = days_since.sort("result")

        max_days = int(top10["days_since"][0]) if not top10.is_empty() else 0
        top10_html = self._generate_cold_rank_items(top10, max_days)
        matrix_html = self._generate_number_matrix_tiles(all_numbers)

        return f"""<!-- BEGIN_DAYS_SINCE_SECTION -->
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
                            <span class="analysis-card-meta">Max {max_days}d</span>
                        </div>
                        <div class="cold-rank-list">
{top10_html}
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
{matrix_html}
                        </div>
                    </div>
                </div>
            </section>
            <!-- END_DAYS_SINCE_SECTION -->"""

    def update_docs_html(self, html_path: Path = None) -> None:
        """Update the docs/index.html file with current data."""
        if html_path is None:
            html_path = Path("./docs/index.html")

        try:
            logger.info(f"Reading HTML from {html_path}")
            with html_path.open("r", encoding="utf-8") as f:
                html_content = f.read()

            # Get current stats
            logger.info("Fetching current data statistics...")
            stats = self._get_data_stats()

            # Generate new table rows
            new_rows = self._generate_table_rows(stats)

            # Find and replace the first tbody content (statistics overview table)
            # Look for <tbody> ... </tbody> pattern (not <tbody class="static-rows">)
            pattern = r"(<tbody>).*?(</tbody>)"
            replacement = f"\\1\n{new_rows}\n                            \\2"

            updated_html = re.sub(pattern, replacement, html_content, count=1, flags=re.DOTALL)

            # Update freshness badge, dateModified, and temporalCoverage with latest draw date
            latest_date = max((s["end_date"] for s in stats), default="")
            if latest_date:
                freshness_block = f"""<!-- BEGIN_DATA_FRESHNESS -->
                    <span class="badge" id="data-freshness-badge">
                        <span data-vi="Dữ liệu mới nhất: {latest_date}" data-en="Data last updated: {latest_date}">Dữ liệu mới nhất: {latest_date}</span>
                    </span>
                    <!-- END_DATA_FRESHNESS -->"""
                updated_html = re.sub(
                    r"<!-- BEGIN_DATA_FRESHNESS -->.*?<!-- END_DATA_FRESHNESS -->",
                    freshness_block,
                    updated_html,
                    flags=re.DOTALL,
                )
                updated_html = re.sub(
                    r'"dateModified":\s*"[^"]*"',
                    f'"dateModified": "{latest_date}"',
                    updated_html,
                )
                updated_html = re.sub(
                    r'"temporalCoverage":\s*"2017-08-01/[^"]*"',
                    f'"temporalCoverage": "2017-08-01/{latest_date}"',
                    updated_html,
                )

            # Update days-since-last-appearance section for Power 6/55
            logger.info("Generating days-since-last-appearance analysis for Power 6/55...")
            df_power655 = self._load_lottery_data("power_655")
            days_since_section = self._generate_days_since_section(df_power655)
            days_since_pattern = r"<!-- BEGIN_DAYS_SINCE_SECTION -->.*?<!-- END_DAYS_SINCE_SECTION -->"
            updated_html = re.sub(days_since_pattern, days_since_section, updated_html, flags=re.DOTALL)

            # Ensure blog post badge is present in the badges section
            if BLOG_POST_URL not in updated_html:
                badges_pattern = r'(<div class="badges">.*?)(</div>)'
                updated_html = re.sub(
                    badges_pattern,
                    f"\\1{BLOG_POST_BADGE}\n                \\2",
                    updated_html,
                    flags=re.DOTALL,
                )

            ml_section = f"""<!-- BEGIN_MACHINE_LEARNING_SECTION -->
            <section class="section">
                <div class="banner-grid">
                    <a
                        href="{ML_README_URL}"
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
                        href="{BENCHMARK_URL}"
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
            <!-- END_MACHINE_LEARNING_SECTION -->"""
            ml_pattern = r"<!-- BEGIN_MACHINE_LEARNING_SECTION -->.*?<!-- END_MACHINE_LEARNING_SECTION -->"
            if re.search(ml_pattern, updated_html, flags=re.DOTALL):
                updated_html = re.sub(ml_pattern, ml_section, updated_html, flags=re.DOTALL)

            # Save the updated HTML
            with html_path.open("w", encoding="utf-8") as f:
                f.write(updated_html)

            logger.info(f"Successfully updated {html_path}")
            logger.info("Data statistics updated:")
            for stat in stats:
                logger.info(
                    f"  {stat['name']}: {stat['total_draws']} draws, "
                    f"{stat['start_date']} to {stat['end_date']}, "
                    f"{stat['total_records']} records"
                )

        except Exception as e:
            logger.error(f"Error updating docs HTML: {e}")
            raise


def main():
    """Main entry point for docs HTML generation."""
    try:
        renderer = DocsRenderer()
        renderer.update_docs_html()
        logger.info("Docs HTML update completed successfully!")
    except Exception as e:
        logger.error(f"Failed to update docs HTML: {e}")
        raise


if __name__ == "__main__":
    main()
