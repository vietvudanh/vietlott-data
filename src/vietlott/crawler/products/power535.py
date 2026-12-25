from vietlott.crawler.products.base import BaseProduct
from vietlott.crawler.products.power655 import ProductPower655
from vietlott.crawler.schema.requests import RequestPower535


class ProductPower535(ProductPower655):
    """Lotto 5/35 product. Reuses ProductPower655 parsing for div.mg-kq__table;
    the 6 balls include 5 main numbers plus the special number (ignoring jackpot text).
    """

    name = "power_535"
    url = "https://vietlott.vn/vi/san-pham/lotto-5-35/ket-qua.html"
    home_slug = "/lotto-5-35/"
    media_file = "lotto535.json"
    expected_numbers = 6

    stored_data_dtype = {
        "date": str,
        "id": str,
        "result": "list",
        "process_time": str,
    }

    org_body = RequestPower535(
        ORenderInfo=BaseProduct.orender_info_default,
        Key="d0ea794f",
        GameDrawId="",
        ArrayNumbers=[["" for _ in range(35)] for _ in range(5)],
        CheckMulti=False,
        PageIndex=0,
    )
