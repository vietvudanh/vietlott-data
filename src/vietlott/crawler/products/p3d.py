import json
import re
from typing import Dict, List, Optional

from bs4 import BeautifulSoup
from loguru import logger

from vietlott.crawler.products.base import (
    DRAW_ID_RE,
    HOME_URL,
    MEDIA_BASE_URL,
    TRIPLET_RE,
    BaseProduct,
    extract_html_content,
    parse_date,
    parse_home_html,
    parse_id,
    validate_three_d_result,
)
from vietlott.crawler.requests_helper import fetch
from vietlott.crawler.schema.requests import RequestP3D

_TIER_PATTERNS = [
    (
        "Giải Đặc biệt",
        re.compile(
            r"Giải\s*Đặc\s*biệt(.{0,400}?)(?:Giải\s*(?:phụ\s*Đặc\s*biệt|nhất|Nhất)|$)", re.IGNORECASE | re.DOTALL
        ),
        2,
    ),
    ("Giải Nhất", re.compile(r"Giải\s*nhất(.{0,400}?)(?:Giải\s*(?:nhì|Nhì)|$)", re.IGNORECASE | re.DOTALL), 4),
    ("Giải Nhì", re.compile(r"Giải\s*nhì(.{0,400}?)(?:Giải\s*(?:ba|Ba)|$)", re.IGNORECASE | re.DOTALL), 6),
    ("Giải ba", re.compile(r"Giải\s*ba(.{0,400}?)(?:SỐ\s*LƯỢNG|Giải\s*(?:tư|Tư)|$)", re.IGNORECASE | re.DOTALL), 8),
]


class P3D(BaseProduct):
    name = "3d"
    url = "https://vietlott.vn/vi/san-pham/max-3d/ket-qua.html"
    home_slug = "/max-3d/"
    media_file = "max3d.json"
    draw_pop_url = "https://vietlott.vn/vi/Max3D/DrawPop"
    id_width = 5

    org_body = RequestP3D(
        CheckMulti=0,
        GameDrawId="",
        GameId="5",
        ORenderInfo=BaseProduct.orender_info_default,
        PageIndex=0,
        number01="123",
        number02="321",
    )

    def parse_json(self, raw_json: str | dict) -> Optional[Dict]:
        """Parse the full 20-triplet latest draw from media.vietlott.vn JSON."""
        payload = json.loads(raw_json) if isinstance(raw_json, str) else raw_json
        draw_id = str(payload.get("live_ky", "")).strip().lstrip("#")
        draw_date = parse_date(str(payload.get("live_date", "")))
        kq = payload.get("kq") or {}
        result = {
            "Giải Đặc biệt": list(kq.get("giai1") or []),
            "Giải Nhất": list(kq.get("giai2") or []),
            "Giải Nhì": list(kq.get("giai3") or []),
            "Giải ba": list(kq.get("giai4") or []),
        }
        if not draw_id or not draw_date or not validate_three_d_result(result):
            return None
        return {"date": draw_date, "id": draw_id, "result": result}

    def parse_listing_ids(self, html_content: str) -> List[str]:
        """Extract draw IDs from the first div.m3-kq__table on the listing page."""
        soup = BeautifulSoup(html_content, "lxml")
        table = soup.select_one("div.m3-kq__table table") or soup.select_one("table")
        if table is None:
            return []
        ids: List[str] = []
        for tr in table.select("tbody tr"):
            th = tr.find("th")
            if th is None:
                continue
            draw_id = parse_id(th.get_text(), keep_hash=False)
            if draw_id:
                ids.append(draw_id)
        return ids

    def parse_draw_pop(self, html_content: str, fallback_id: str) -> Optional[Dict]:
        """Parse a full 20-triplet draw from the DrawPop HTML dialog, rejecting partial data."""
        soup = BeautifulSoup(html_content, "lxml")
        full_text = " ".join(soup.get_text(" ", strip=True).split())
        draw_date = parse_date(full_text)
        if not draw_date:
            return None
        id_match = DRAW_ID_RE.search(full_text)
        draw_id = id_match.group(1) if id_match else fallback_id

        result: Dict[str, List[str]] = {}
        for tier_key, pattern, expected_count in _TIER_PATTERNS:
            match = pattern.search(full_text)
            if not match:
                continue
            vals = TRIPLET_RE.findall(match.group(1))[:expected_count]
            if len(vals) == expected_count:
                result[tier_key] = vals
        if not validate_three_d_result(result):
            return None
        return {"date": draw_date, "id": draw_id, "result": result}

    def process_result(self, params, body: dict, res_data, task_data: dict) -> List[Dict]:
        """Parse Max 3D / Max 3D Pro results from media JSON, home HTML, or DrawPop HTML."""
        if isinstance(res_data, dict) and "live_ky" in res_data:
            row = self.parse_json(res_data)
            return [row] if row else []

        if isinstance(res_data, str) and res_data.lstrip().startswith("{"):
            try:
                row = self.parse_json(res_data)
                if row:
                    return [row]
            except json.JSONDecodeError:
                pass

        html_content = extract_html_content(res_data)
        if not html_content:
            return []

        if "data-vl-results-loading" in html_content:
            row = parse_home_html(self.name, self.home_slug, html_content)
            return [row] if row else []

        row = self.parse_draw_pop(html_content, str(task_data.get("draw_id", "")))
        return [row] if row else []

    def fetch_latest(self) -> Optional[Dict]:
        """Fetch the full latest 20-triplet draw from media.vietlott.vn, falling back to home.html."""
        if self.media_file:
            try:
                raw = fetch.fetch_text(f"{MEDIA_BASE_URL}{self.media_file}", headers=self.headers, cookies=self.cookies)
                row = self.parse_json(raw)
                if row:
                    return row
            except RuntimeError as exc:
                logger.warning(f"{self.name} media JSON fetch failed: {exc}")

        try:
            home_html = fetch.fetch_text(HOME_URL, headers=self.headers, cookies=self.cookies)
            return parse_home_html(self.name, self.home_slug, home_html)
        except RuntimeError as exc:
            logger.warning(f"{self.name} home fallback fetch failed: {exc}")
            return None

    def fetch_draw(self, draw_id: str | int) -> Optional[Dict]:
        """Fetch a single full 20-triplet draw by ID via latest feed or DrawPop."""
        normalized = str(draw_id).strip().lstrip("#")
        code = normalized.zfill(self.id_width) if normalized.isdigit() else normalized

        latest = self.fetch_latest()
        if latest and latest["id"].lstrip("#") == code:
            return latest

        try:
            raw = fetch.fetch_text(f"{self.draw_pop_url}?drawCode={code}", headers=self.headers, cookies=self.cookies)
        except RuntimeError as exc:
            logger.warning(f"{self.name} DrawPop fetch failed for {code}: {exc}")
            return None
        return self.parse_draw_pop(raw, code)

    def crawl(self, run_date_str: str, index_from: int = 0, index_to: Optional[int] = 1) -> bool:
        """Fetch latest complete Max 3D / Max 3D Pro draws and backfill requested pages via DrawPop."""
        if index_to is None:
            index_to = self.product_config.default_index_to

        rows: List[Dict] = []
        seen_ids = set()

        if index_from <= 0:
            latest = self.fetch_latest()
            if latest:
                rows.append(latest)
                seen_ids.add(latest["id"])

        if index_to > index_from and index_from > 0:
            for page_idx in range(index_from, index_to + 1):
                target_url = fetch.page_url(self.url, page_idx)
                try:
                    html_content = fetch.fetch_text(target_url, headers=self.headers, cookies=self.cookies)
                except RuntimeError as exc:
                    logger.warning(f"{self.name} listing fetch failed for {target_url}: {exc}")
                    continue
                for draw_id in self.parse_listing_ids(html_content):
                    if draw_id in seen_ids:
                        continue
                    draw = self.fetch_draw(draw_id)
                    if draw:
                        rows.append(draw)
                        seen_ids.add(draw["id"])

        return self._save_rows(rows)
