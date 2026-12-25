from unittest.mock import MagicMock, patch

from vietlott.crawler.products.base import parse_home_html
from vietlott.crawler.products.bingo18 import ProductBingo18
from vietlott.crawler.products.keno import ProductKeno
from vietlott.crawler.products.p3d import P3D
from vietlott.crawler.products.p3d_pro import P3DPro
from vietlott.crawler.products.power535 import ProductPower535
from vietlott.crawler.products.power645 import ProductPower645
from vietlott.crawler.products.power655 import ProductPower655
from vietlott.crawler.requests_helper import config as requests_config
from vietlott.crawler.requests_helper.fetch import fetch_get_wrapper, fetch_text, page_url

SAMPLE_MAX3D_JSON = (
    '{"schemaVersion":2,"live_ky":"01176","live_date":"2026-12-25 18:00:00",'
    '"kq":{"giai1":["713","943"],"giai2":["215","931","171","111"],'
    '"giai3":["021","972","460","414","382","085"],'
    '"giai4":["380","837","087","131","955","722","627","127"]}}'
)

SAMPLE_HOME_HTML = """
<div data-vl-results-loading>
  <ul>
    <li><a href="/vi/san-pham/mega-6-45/ket-qua.html">Mega 6/45</a>: kỳ #01606, ngày 25/12/2026, bộ số 08-14-17-24-27-39</li>
    <li><a href="/vi/san-pham/power-6-55/ket-qua.html">Power 6/55</a>: kỳ #01441, ngày 24/12/2026, bộ số 04-07-14-19-21-45; Số Đặc biệt: 18</li>
    <li><a href="/vi/san-pham/bingo-18/ket-qua.html">Bingo18</a>: kỳ #0202726, ngày 25/12/2026, bộ số 2-6-2</li>
    <li><a href="/vi/san-pham/max-3d-pro/ket-qua.html">Max 3D Pro</a>: kỳ #00822, ngày 24/12/2026, bộ số Giải ba: 397-299-599-029-224-759-781-648; Giải nhì: 074-024-346-150-406-304; Giải nhất: 018-880-743-268; Giải Đặc biệt: 493-284</li>
    <li><a href="/vi/san-pham/lotto-5-35/ket-qua.html">Lotto 5/35</a>: kỳ #01090, ngày 25/12/2026, bộ số 07-28-05-12-34; Số đặc biệt: 12</li>
    <li><a href="/vi/san-pham/keno/ket-qua.html">Keno</a>: kỳ #0307868, ngày 25/12/2026, bộ số 01-02-06-10-13-19-22-24-26-28-35-42-43-51-52-57-67-70-74-80</li>
    <li><a href="/vi/san-pham/max-3d/ket-qua.html">Max 3D</a>: kỳ #01176, ngày 25/12/2026, bộ số Giải ba: 380-837-087-131-955-722-627-127; Giải nhì: 021-972-460-414-382-085; Giải nhất: 215-931-171-111; Giải Đặc biệt: 713-943</li>
  </ul>
</div>
"""


def _mock_response(status_code: int = 200, text: str = ""):
    resp = MagicMock()
    resp.status_code = status_code
    resp.ok = 200 <= status_code < 300
    resp.text = text
    return resp


def test_page_url_uses_one_indexed_pagination():
    base = "https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html"
    assert page_url(base, 0) == base
    assert page_url(base, 1) == f"{base}?page=2"
    assert page_url(base, 2) == f"{base}?page=3"


def test_fetch_text_retries_transient_status():
    responses = [_mock_response(502, "bad gateway"), _mock_response(200, "<html>ok</html>")]
    with (
        patch("vietlott.crawler.requests_helper.fetch.requests.get", side_effect=responses) as mock_get,
        patch("vietlott.crawler.requests_helper.fetch.time.sleep"),
    ):
        got = fetch_text("https://vietlott.vn/vi/", headers=requests_config.get_headers)
    assert got == "<html>ok</html>"
    assert mock_get.call_count == 2


def test_power_655():
    html = (
        '<div class="mg-kq__table"><table><tbody>'
        '<tr><th scope="row"><span class="mg-kq__id">Kỳ QSMT: #01441</span></th>'
        "<td>Thứ 5, Ngày 24.12.2026</td>"
        '<td><span class="mg-balls">'
        + "".join(f'<span class="mg-ball">{n}</span>' for n in ["04", "07", "14", "19", "21", "45", "18"])
        + "</span></td></tr></tbody></table></div>"
    )
    prod = ProductPower655()
    with patch("vietlott.crawler.requests_helper.fetch.requests.get", return_value=_mock_response(200, html)) as mget:
        fn_fetch = fetch_get_wrapper(prod.url, prod.headers, prod.process_result)
        resp = fn_fetch([{"task_id": "1", "task_data": {"params": {}, "body": {"PageIndex": 1}}}])

    assert mget.call_args.args[0] == "https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html?page=2"
    assert len(resp) == 1 and len(resp[0]) == 1
    assert resp[0][0]["id"] == "01441"
    assert resp[0][0]["date"] == "2026-12-24"
    assert resp[0][0]["result"] == [4, 7, 14, 19, 21, 45, 18]


def test_power_645():
    html = (
        '<div class="mg-kq__table"><table><tbody>'
        '<tr><th scope="row"><span class="mg-kq__id">#01606</span></th>'
        "<td>Thứ 6, Ngày 25.12.2026</td>"
        '<td><span class="mg-balls">'
        + "".join(f'<span class="mg-ball">{n}</span>' for n in ["08", "14", "17", "24", "27", "39"])
        + "</span></td></tr></tbody></table></div>"
    )
    prod = ProductPower645()
    with patch("vietlott.crawler.requests_helper.fetch.requests.get", return_value=_mock_response(200, html)):
        fn_fetch = fetch_get_wrapper(prod.url, prod.headers, prod.process_result)
        resp = fn_fetch([{"task_id": "0", "task_data": {"params": {}, "body": {"PageIndex": 0}}}])

    assert len(resp) == 1 and len(resp[0]) == 1
    assert resp[0][0]["id"] == "01606"
    assert resp[0][0]["result"] == [8, 14, 17, 24, 27, 39]


def test_keno_and_bingo18_parsing():
    keno_nums = [1, 2, 6, 10, 13, 19, 22, 24, 26, 28, 35, 42, 43, 51, 52, 57, 67, 70, 74, 80]
    keno_html = (
        '<div class="kn-kq__table"><table><tbody>'
        '<tr><th scope="row">#0307868</th><td>Thứ 6<br />Ngày 25.12.2026 - 21:04</td>'
        '<td><div class="kn-kq__balls">'
        + "".join(f'<span class="kn-ball">{n:02d}</span>' for n in keno_nums)
        + "</div></td></tr></tbody></table></div>"
    )
    keno_rows = ProductKeno().process_result({}, {"PageIndex": 0}, keno_html, {})
    assert len(keno_rows) == 1
    assert keno_rows[0]["id"] == "#0307868"
    assert keno_rows[0]["big_small"] == "Chẵn (12)"
    assert keno_rows[0]["odd_even"] == "Nhỏ (11)"

    bingo_html = (
        '<div class="kn-kq__table"><table><tbody>'
        '<tr><th scope="row">#0202726</th><td>Thứ 6<br />Ngày 25.12.2026 21h:05</td>'
        '<td><div class="bg-kqp__balls"><span class="bgs-ball">2</span>'
        '<span class="bgs-ball">2</span><span class="bgs-ball">6</span></div></td>'
        "</tr></tbody></table></div>"
    )
    bingo_rows = ProductBingo18().process_result({}, {"PageIndex": 0}, bingo_html, {})
    assert len(bingo_rows) == 1
    assert bingo_rows[0]["id"] == "0202726"
    assert bingo_rows[0]["total"] == 10
    assert bingo_rows[0]["large_small"] == "Hòa"


def test_power_3d():
    prod = P3D()
    with patch(
        "vietlott.crawler.requests_helper.fetch.requests.get",
        return_value=_mock_response(200, SAMPLE_MAX3D_JSON),
    ):
        latest = prod.fetch_latest()
    assert latest is not None
    assert latest["id"] == "01176"
    assert latest["date"] == "2026-12-25"
    assert sum(len(v) for v in latest["result"].values()) == 20


def test_power_3d_pro_falls_back_to_home_html():
    prod = P3DPro()

    def fake_get(url, **kwargs):
        if "media.vietlott.vn" in url:
            return _mock_response(500, "error")
        return _mock_response(200, SAMPLE_HOME_HTML)

    with (
        patch("vietlott.crawler.requests_helper.fetch.requests.get", side_effect=fake_get),
        patch("vietlott.crawler.requests_helper.fetch.time.sleep"),
    ):
        latest = prod.fetch_latest()

    assert latest is not None
    assert latest["id"] == "00822"
    assert latest["result"]["Giải Đặc biệt"] == ["493", "284"]
    assert sum(len(v) for v in latest["result"].values()) == 20


def test_power_3d_draw_pop_validation():
    prod = P3D()
    valid_pop = (
        "<div><h3>Kỳ #01175 - Ngày 23.12.2026</h3>"
        "<p>Giải Đặc biệt: 538 512</p>"
        "<p>Giải nhất: 217 993 520 951</p>"
        "<p>Giải nhì: 095 243 494 142 236 241</p>"
        "<p>Giải ba: 100 232 609 440 515 595 241 089</p></div>"
    )
    row = prod.parse_draw_pop(valid_pop, "01175")
    assert row is not None and row["id"] == "01175" and row["date"] == "2026-12-23"
    assert prod.parse_draw_pop("<div>Không tìm thấy trang</div>", "01175") is None


def test_parse_home_html_all_products():
    for cls in (ProductPower655, ProductPower645, ProductPower535, ProductKeno, ProductBingo18, P3D, P3DPro):
        prod = cls()
        row = parse_home_html(prod.name, prod.home_slug, SAMPLE_HOME_HTML)
        assert row is not None, f"failed to parse home HTML for {prod.name}"
        assert row["id"] and row["date"]
