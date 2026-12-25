from typing import Dict, List

from bs4 import BeautifulSoup

from vietlott.crawler.products.base import BaseProduct, extract_html_content, keno_labels, parse_date, parse_id
from vietlott.crawler.schema.requests import RequestKeno


class ProductKeno(BaseProduct):
    name = "keno"
    url = "https://vietlott.vn/vi/san-pham/keno/ket-qua.html"
    home_slug = "/keno/"
    media_file = "keno.json"

    org_body = RequestKeno(
        DrawDate="",
        GameDrawNo="",
        GameId="6",
        ORenderInfo=BaseProduct.orender_info_default,
        OddEven=2,
        PageIndex=0,
        ProcessType=0,
        TotalRow=112453,
        UpperLower=2,
        number="",
    )

    def process_result(self, params, body: dict, res_data, task_data: dict) -> List[Dict]:
        """Parse Keno results from the redesigned div.kn-kq__table HTML layout."""
        html_content = extract_html_content(res_data)
        if not html_content:
            return []

        soup = BeautifulSoup(html_content, "lxml")
        table = soup.select_one("div.kn-kq__table table") or soup.select_one("table")
        if table is None:
            return []
        rows = table.select("tbody tr") or table.select("tr")

        data: List[Dict] = []
        for tr in rows:
            th = tr.find("th")
            tds = tr.find_all("td")
            if th is None or len(tds) < 2:
                continue

            draw_id = parse_id(th.get_text(), keep_hash=True)
            draw_date = parse_date(tds[0].get_text(" ", strip=True))
            if not draw_id or not draw_date:
                continue

            ball_spans = tds[1].select("div.kn-kq__balls span.kn-ball") or tds[1].select("span.kn-ball")
            nums = [int(span.get_text(strip=True)) for span in ball_spans if span.get_text(strip=True).isdigit()]
            if len(nums) != 20:
                continue

            big_small, odd_even = keno_labels(nums)
            data.append(
                {
                    "date": draw_date,
                    "id": draw_id,
                    "result": nums,
                    "big_small": big_small,
                    "odd_even": odd_even,
                }
            )
        return data
