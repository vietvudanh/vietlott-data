from vietlott.crawler.products.power535 import ProductPower535


def make_sample_html():
    return (
        '<div class="mg-kq__table"><table><tbody>'
        "<tr>"
        '<th scope="row"><span class="mg-kq__id"><span class="mg-kq__lbl">Kỳ QSMT: </span>#01090</span></th>'
        "<td>Thứ 6, Ngày 25.12.2026 21h00</td>"
        '<td><span class="mg-balls mg-balls--lg">'
        '<span class="mg-ball">05</span><span class="mg-ball">07</span>'
        '<span class="mg-ball">12</span><span class="mg-ball">28</span>'
        '<span class="mg-ball">34</span><i class="mg-balls__sep"></i>'
        '<span class="mg-ball mg-ball--sp">12</span>'
        '</span><span class="lt-kq__jp">6.546.552.500</span></td>'
        "</tr>"
        "</tbody></table></div>"
    )


def test_power535_process_result_parses_sample():
    prod = ProductPower535()
    sample_html = make_sample_html()
    results = prod.process_result({}, {"PageIndex": 0}, sample_html, {})

    assert isinstance(results, list)
    assert len(results) == 1
    row = results[0]
    assert row["date"] == "2026-12-25"
    assert row["id"] == "01090"
    assert row["result"] == [5, 7, 12, 28, 34, 12]
