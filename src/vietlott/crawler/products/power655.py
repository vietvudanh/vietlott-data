from datetime import datetime
from typing import Dict, List

from bs4 import BeautifulSoup

from vietlott.crawler.products.base import BaseProduct, extract_html_content, parse_date, parse_id
from vietlott.crawler.schema.requests import RequestPower655


class ProductPower655(BaseProduct):
    name = "power_655"
    url = "https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html"
    home_slug = "/power-6-55/"
    media_file = "power655.json"
    expected_numbers = 7
    page_to_run = 1  # roll every 2 days

    stored_data_dtype = {
        "date": str,
        "id": str,
        "result": "list",
        "process_time": str,
    }

    org_body = RequestPower655(
        ORenderInfo=BaseProduct.orender_info_default,
        Key="23bbd667",
        GameDrawId="",
        ArrayNumbers=[["" for _ in range(18)] for _ in range(5)],
        CheckMulti=False,
        PageIndex=0,
    )
    org_params = {}

    def __init__(self):
        super(ProductPower655, self).__init__()

    def process_result(self, params, body, res_data, task_data) -> List[Dict]:
        """Parse Power 6/55, Mega 6/45, or Lotto 5/35 results from the new HTML table."""
        html_content = extract_html_content(res_data)
        if not html_content:
            return []

        soup = BeautifulSoup(html_content, "lxml")
        table = soup.select_one("div.mg-kq__table table") or soup.select_one("table")
        if table is None:
            return []
        rows = table.select("tbody tr") or table.select("tr")

        data: List[Dict] = []
        process_time = datetime.now().isoformat()
        for tr in rows:
            th = tr.find("th")
            tds = tr.find_all("td")
            if th is None or len(tds) < 2:
                continue

            id_span = th.select_one("span.mg-kq__id")
            draw_id = parse_id(id_span.get_text() if id_span else th.get_text(), keep_hash=False)
            draw_date = parse_date(tds[0].get_text(" ", strip=True))
            if not draw_id or not draw_date:
                continue

            ball_spans = tds[1].select("span.mg-balls span.mg-ball") or tds[1].select("span.mg-ball")
            numbers = [int(span.get_text(strip=True)) for span in ball_spans if span.get_text(strip=True).isdigit()]
            if len(numbers) != self.expected_numbers:
                continue

            data.append(
                {
                    "date": draw_date,
                    "id": draw_id,
                    "result": numbers,
                    "process_time": process_time,
                }
            )
        return data
