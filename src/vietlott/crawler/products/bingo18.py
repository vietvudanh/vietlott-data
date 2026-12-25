from typing import Dict, List

import pendulum
from bs4 import BeautifulSoup
from loguru import logger

from vietlott.crawler.products.base import BaseProduct, bingo18_summary, extract_html_content, parse_date, parse_id
from vietlott.crawler.schema.requests import RequestBingo18


class ProductBingo18(BaseProduct):
    name = "bingo18"
    url = "https://vietlott.vn/vi/san-pham/bingo-18/ket-qua.html"
    home_slug = "/bingo-18/"
    media_file = "bingo18.json"

    stored_data_dtype = {
        "date": str,
        "id": str,
        "result": List[int],
        "total": int,
        "large_small": str,
        "process_time": str,
    }

    org_body = RequestBingo18(
        ORenderInfo=BaseProduct.orender_info_default,
        GameId="8",
        GameDrawNo="",
        number="",
        DrawDate="",
        PageIndex=0,
        TotalRow=43569,
    )

    def process_result(self, params: dict, body: dict, res_data, task_data: dict) -> List[Dict]:
        """Parse Bingo18 results from the redesigned div.kn-kq__table HTML layout."""
        html_content = extract_html_content(res_data)
        if not html_content:
            logger.warning("No HTML content found in Bingo18 response")
            return []

        soup = BeautifulSoup(html_content, "lxml")
        table = soup.select_one("div.kn-kq__table table") or soup.select_one("table")
        if table is None:
            return []
        rows = table.select("tbody tr") or table.select("tr")

        data: List[Dict] = []
        process_time = pendulum.now().to_iso8601_string()
        for tr in rows:
            th = tr.find("th")
            tds = tr.find_all("td")
            if th is None or len(tds) < 2:
                continue

            draw_id = parse_id(th.get_text(), keep_hash=False)
            draw_date = parse_date(tds[0].get_text(" ", strip=True))
            if not draw_id or not draw_date:
                continue

            ball_spans = tds[1].select("div.bg-kqp__balls span.bgs-ball") or tds[1].select("span.bgs-ball")
            nums = [int(span.get_text(strip=True)) for span in ball_spans if span.get_text(strip=True).isdigit()]
            if len(nums) != 3:
                logger.warning(f"Invalid Bingo18 result length for {draw_id}: {nums}")
                continue

            total, large_small = bingo18_summary(nums)
            data.append(
                {
                    "date": draw_date,
                    "id": draw_id,
                    "result": nums,
                    "total": total,
                    "large_small": large_small,
                    "process_time": process_time,
                }
            )

        logger.info(f"Processed {len(data)} Bingo18 records")
        return data
