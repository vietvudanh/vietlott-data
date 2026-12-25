import math
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Dict, List, Optional, Tuple

import polars as pl
from bs4 import BeautifulSoup
from loguru import logger

from vietlott.config.products import get_config
from vietlott.crawler import collections_helper
from vietlott.crawler.requests_helper import config as requests_config
from vietlott.crawler.requests_helper import fetch
from vietlott.crawler.requests_helper.fetch import get_vietlott_cookie
from vietlott.crawler.schema.requests import ORenderInfoCls

HOME_URL = "https://vietlott.vn/vi/"
MEDIA_BASE_URL = "https://media.vietlott.vn/vlp-results/draws/results/"

DATE_RE = re.compile(r"(\d{1,2})[./-](\d{1,2})[./-](\d{4})")
ISO_DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
DRAW_ID_RE = re.compile(r"#(\d+)")
TRIPLET_RE = re.compile(r"\b\d{3}\b")
HOME_DRAW_RE = re.compile(r"kỳ\s*#(\d+)")
HOME_DATE_RE = re.compile(r"ngày\s*(\d{1,2})[./-](\d{1,2})[./-](\d{4})")
HOME_NUMS_RE = re.compile(r"bộ\s*số\s*([\d-]+)")
HOME_SPECIAL_RE = re.compile(r"Số\s*đặc\s*biệt\s*:\s*(\d+)", re.IGNORECASE)

THREE_D_EXPECTED_COUNTS = {
    "Giải Đặc biệt": 2,
    "Giải Nhất": 4,
    "Giải Nhì": 6,
    "Giải ba": 8,
}


def parse_date(text: str) -> Optional[str]:
    """Parse ISO, DD.MM.YYYY, DD/MM/YYYY, or DD-MM-YYYY date strings to YYYY-MM-DD."""
    iso_match = ISO_DATE_RE.search(text)
    if iso_match:
        try:
            return datetime.strptime(iso_match.group(0), "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            return None
    match = DATE_RE.search(text)
    if not match:
        return None
    try:
        return datetime.strptime(
            f"{match.group(1)}/{match.group(2)}/{match.group(3)}",
            "%d/%m/%Y",
        ).strftime("%Y-%m-%d")
    except ValueError:
        return None


def parse_id(text: str, keep_hash: bool = False) -> str:
    """Extract a draw ID from text such as 'Kỳ QSMT: #01441' or '#0307868'."""
    match = DRAW_ID_RE.search(text)
    raw = match.group(1) if match else text.strip().lstrip("#")
    if not raw:
        return ""
    return f"#{raw}" if keep_hash else raw


def extract_html_content(res_data) -> str:
    """Return raw HTML string from either a GET response string or legacy AjaxPro dict."""
    if isinstance(res_data, str):
        return res_data
    if isinstance(res_data, dict):
        value = res_data.get("value")
        if isinstance(value, dict):
            return value.get("HtmlContent") or ""
        if isinstance(value, str):
            return value
    return ""


def keno_labels(nums: List[int]) -> Tuple[str, str]:
    """Compute historical Keno labels matching data/keno.jsonl column naming.

    Note: data/keno.jsonl historically stores even/odd under 'big_small' and
    big/small (>= 41 vs <= 40) under 'odd_even'.
    """
    even = sum(1 for n in nums if n % 2 == 0)
    odd = len(nums) - even
    big = sum(1 for n in nums if n >= 41)
    small = len(nums) - big

    if even > odd:
        big_small = f"Chẵn ({even})"
    elif odd > even:
        big_small = f"Lẻ ({odd})"
    else:
        big_small = "Hòa"

    if big > small:
        odd_even = f"Lớn ({big})"
    elif small > big:
        odd_even = f"Nhỏ ({small})"
    else:
        odd_even = "Hòa"

    return big_small, odd_even


def bingo18_summary(nums: List[int]) -> Tuple[int, str]:
    """Compute Bingo18 dice sum and classification (Nhỏ/Hòa/Lớn)."""
    total = sum(nums)
    if total >= 12:
        return total, "Lớn"
    if total <= 9:
        return total, "Nhỏ"
    return total, "Hòa"


def validate_three_d_result(result: Dict[str, List[str]]) -> bool:
    """Return True only when all 4 Max 3D prize tiers contain exact expected triplet counts."""
    return all(len(result.get(tier, [])) == count for tier, count in THREE_D_EXPECTED_COUNTS.items())


def parse_home_html(product_name: str, home_slug: str, html_content: str) -> Optional[Dict]:
    """Extract the latest draw for a product from https://vietlott.vn/vi/#ket-qua."""
    soup = BeautifulSoup(html_content, "lxml")
    line = ""
    for li in soup.select("[data-vl-results-loading] li"):
        link = li.find("a")
        href = link.get("href", "") if link else ""
        if home_slug in href:
            line = " ".join(li.get_text(" ", strip=True).split())
            break
    if not line:
        return None

    id_match = HOME_DRAW_RE.search(line)
    date_match = HOME_DATE_RE.search(line)
    if not id_match or not date_match:
        return None
    draw_id = id_match.group(1)
    date_str = parse_date(f"{date_match.group(1)}/{date_match.group(2)}/{date_match.group(3)}")
    if not date_str:
        return None

    if product_name in ("3d", "3d_pro"):
        patterns = [
            ("Giải Đặc biệt", r"Giải\s*Đặc\s*biệt\s*:\s*([\d-]+)"),
            ("Giải Nhất", r"Giải\s*nhất\s*:\s*([\d-]+)"),
            ("Giải Nhì", r"Giải\s*nhì\s*:\s*([\d-]+)"),
            ("Giải ba", r"Giải\s*ba\s*:\s*([\d-]+)"),
        ]
        result: Dict[str, List[str]] = {}
        for tier_key, pattern in patterns:
            m = re.search(pattern, line, re.IGNORECASE)
            if m:
                result[tier_key] = [p for p in m.group(1).split("-") if p]
        if not validate_three_d_result(result):
            return None
        return {"date": date_str, "id": draw_id, "result": result}

    nums_match = HOME_NUMS_RE.search(line)
    if not nums_match:
        return None
    nums = [int(p) for p in nums_match.group(1).split("-") if p.isdigit()]

    if product_name == "keno":
        if len(nums) != 20:
            return None
        big_small, odd_even = keno_labels(nums)
        return {
            "date": date_str,
            "id": f"#{draw_id}",
            "result": nums,
            "big_small": big_small,
            "odd_even": odd_even,
        }

    if product_name == "bingo18":
        if len(nums) != 3:
            return None
        total, large_small = bingo18_summary(nums)
        return {
            "date": date_str,
            "id": draw_id,
            "result": nums,
            "total": total,
            "large_small": large_small,
            "process_time": datetime.now().isoformat(),
        }

    if product_name in ("power_655", "power_535"):
        special_match = HOME_SPECIAL_RE.search(line)
        if not special_match:
            return None
        nums = sorted(nums) + [int(special_match.group(1))]
    else:
        nums = sorted(nums)

    expected = 7 if product_name == "power_655" else 6
    if len(nums) != expected:
        return None
    return {
        "date": date_str,
        "id": draw_id,
        "result": nums,
        "process_time": datetime.now().isoformat(),
    }


class BaseProduct:
    name = ""
    url = ""
    home_slug = ""
    media_file = ""
    page_to_run: int = 1
    stored_data_dtype = {}

    org_body = None
    org_params = None

    product_config = None

    orender_info_default = ORenderInfoCls(
        SiteId="main.frontend.vi",
        SiteAlias="main.vi",
        UserSessionId="",
        SiteLang="vi",
        IsPageDesign=False,
        ExtraParam1="",
        ExtraParam2="",
        ExtraParam3="",
        SiteURL="",
        WebPage=None,
        SiteName="Vietlott",
        OrgPageAlias=None,
        PageAlias=None,
        RefKey=None,
        FullPageAlias=None,
    )

    def __init__(self):
        self.product_config = get_config(self.name)
        self.headers = requests_config.get_headers.copy()

        if self.product_config.use_cookies:
            self.vietlott_cookie, self.cookies = get_vietlott_cookie()
            self.headers.update({"Cookie": self.vietlott_cookie})
        else:
            self.vietlott_cookie, self.cookies = None, None

    def process_result(self, params, body, res_data, task_data):
        pass

    def _save_rows(self, list_data: List[Dict]) -> bool:
        """Deduplicate, align schema with existing NDJSON, sort, and persist crawled rows."""
        if not list_data:
            logger.info("No results")
            return False

        df_crawled = pl.DataFrame(list_data).unique(subset=["id"], keep="last")
        df_crawled = df_crawled.with_columns(pl.col("id").cast(pl.Utf8), pl.col("date").cast(pl.Utf8))
        logger.info(
            f"crawled data date: min={df_crawled['date'].min()}, max={df_crawled['date'].max()}"
            + f" id min={df_crawled['id'].min()}, max={df_crawled['id'].max()}"
            + f", records={len(df_crawled)}"
        )

        current_data_count = 0
        if self.product_config.raw_path.exists():
            current_data = pl.read_ndjson(self.product_config.raw_path)
            current_data = current_data.with_columns(pl.col("id").cast(pl.Utf8), pl.col("date").cast(pl.Utf8))
            logger.info(
                f"current data date min={current_data['date'].min()}, max={current_data['date'].max()}"
                + f" id min={current_data['id'].min()}, max={current_data['id'].max()}"
                + f", records={len(current_data)}"
            )
            current_data_count = len(current_data)
            existing_ids = set(current_data["id"].to_list())
            df_take = df_crawled.filter(~pl.col("id").is_in(existing_ids))
            if len(df_take) > 0:
                df_take = df_take.select(current_data.columns)
                df_final = pl.concat([current_data, df_take], how="vertical_relaxed").unique(subset=["id"], keep="last")
            else:
                df_final = current_data
        else:
            df_final = df_crawled

        if df_final["date"].dtype != pl.Date:
            df_final = df_final.with_columns(
                pl.col("date").map_elements(
                    lambda x: (
                        datetime.fromisoformat(x).date() if "-" in x else datetime.fromtimestamp(int(x) / 1000).date()
                    ),
                    return_dtype=pl.Date,
                )
            )

        assert isinstance(df_final, pl.DataFrame), "df_final should be a DataFrame"
        df_final = df_final.sort(["date", "id"])
        df_final = df_final.with_columns(pl.col("date").cast(pl.Utf8))

        logger.info(
            f"final data min_date={df_final['date'].min()}, max_date={df_final['date'].max()}"
            + f", records={current_data_count}->{len(df_final)}, diff:{len(df_final) - current_data_count}"
        )
        df_final.write_ndjson(self.product_config.raw_path.absolute())
        logger.info(f"wrote to file {self.product_config.raw_path.absolute()}")
        return True

    def crawl(self, run_date_str: str, index_from: int = 0, index_to: Optional[int] = 1) -> bool:
        """
        Spawn multiple workers to fetch paginated HTML pages from vietlott.vn.

        :param run_date_str: run date string (YYYY-MM-DD)
        :param index_from: latest 0-indexed page to crawl (0 -> page 1)
        :param index_to: earliest 0-indexed page to crawl; if None uses product default
        """
        if index_to is None:
            index_to = self.product_config.default_index_to

        if index_to == index_from:
            index_to += 1

        page_per_task = max(1, math.ceil((index_to - index_from) / self.product_config.num_thread))
        tasks = list(
            collections_helper.chunks_iter(
                [
                    {
                        "task_id": i,
                        "task_data": {
                            "params": {},
                            "body": {"PageIndex": i},
                            "run_date_str": run_date_str,
                        },
                    }
                    for i in range(index_from, index_to + 1)
                ],
                page_per_task,
            )
        )

        logger.info(
            f"there are {index_to - index_from} pages, from {index_from}->{index_to}, {page_per_task} page per task"
        )
        fetch_fn = fetch.fetch_get_wrapper(
            self.url,
            self.headers,
            self.process_result,
            self.cookies,
        )

        with ThreadPoolExecutor(self.product_config.num_thread) as pool:
            results = list(pool.map(fetch_fn, tasks))

        date_dict = defaultdict(list)
        for l1 in results:
            for l2 in l1:
                for row in l2:
                    date_dict[row["date"]].append(row)

        list_data = []
        for date_items in date_dict.values():
            list_data += date_items
        return self._save_rows(list_data)
