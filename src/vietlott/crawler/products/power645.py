from vietlott.crawler.products.base import BaseProduct
from vietlott.crawler.products.power655 import ProductPower655
from vietlott.crawler.schema.requests import RequestPower655


class ProductPower645(ProductPower655):
    """Mega 6/45 product. Reuses ProductPower655 parsing since the redesigned
    div.mg-kq__table HTML layout is identical for Power 6/55 and Mega 6/45.
    """

    name = "power_645"
    url = "https://vietlott.vn/vi/san-pham/mega-6-45/ket-qua.html"
    home_slug = "/mega-6-45/"
    media_file = "mega645.json"
    expected_numbers = 6

    org_body = RequestPower655(
        ORenderInfo=BaseProduct.orender_info_default,
        Key="8290fce2",
        GameDrawId="",
        ArrayNumbers=[["" for _ in range(18)] for _ in range(6)],
        CheckMulti=False,
        PageIndex=0,
    )
