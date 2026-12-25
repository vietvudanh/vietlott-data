from vietlott.crawler.products.base import BaseProduct
from vietlott.crawler.products.p3d import P3D
from vietlott.crawler.schema.requests import RequestP3DPro


class P3DPro(P3D):
    name = "3d_pro"
    url = "https://vietlott.vn/vi/san-pham/max-3d-pro/ket-qua.html"
    home_slug = "/max-3d-pro/"
    media_file = "max3dpro.json"
    draw_pop_url = "https://vietlott.vn/vi/Max3DPro/DrawPop"

    org_body = RequestP3DPro(
        CheckMulti=0,
        GameDrawId="",
        GameId="7",
        ORenderInfo=BaseProduct.orender_info_default,
        PageIndex=0,
        number01="123",
        number02="321",
    )
