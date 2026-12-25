# Changelog

All notable changes to `vietlott-data` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.4.0] - 2026-12-25

### Breaking / Upstream API Changes (Vietlott Website Redesign)

Vietlott migrated off its legacy ASP.NET WebForms + AjaxPro API to a redesigned ASP.NET Core MVC site with server-rendered HTML pagination and static JSON feeds on `media.vietlott.vn`.

#### Request & Endpoint Changes

| Aspect | Legacy API (`<= 0.3.0`) | New Site (`>= 0.4.0`) |
| --- | --- | --- |
| Method & URL | `POST https://vietlott.vn/ajaxpro/Vietlott.PlugIn.WebParts.*CompareWebPart,Vietlott.PlugIn.WebParts.ashx` | `GET https://vietlott.vn/vi/san-pham/{slug}/ket-qua.html?page=N` |
| Auth / Special Headers | `X-AjaxPro-Method: ServerSideDrawResult`, `Content-Type: text/plain; charset=utf-8`, `Origin: https://vietlott.vn` | Standard browser-like `GET` headers (no `X-AjaxPro-Method`, no AjaxPro cookie required) |
| Request Body | JSON payload (`ORenderInfo`, `Key`, `GameDrawId`, `ArrayNumbers`, `CheckMulti`, `PageIndex`) | None (`GET` query parameter only) |
| Response Format | JSON envelope `{"value":{"HtmlContent":"<table>..."}}` | Full HTML page (`text/html; charset=utf-8`, `cache-control: public, s-maxage=60`) |
| Pagination | `0`-indexed `PageIndex` (`0` = newest) | `1`-indexed `?page=N` (omitted on page 1 = newest) |

#### Per-Product Endpoint & Page Size Changes

| Product Key (Go / Python) | Legacy WebPart | New Listing URL | Old Page Size | New Page Size | Table Selector |
| --- | --- | --- | --- | --- | --- |
| `power655` / `power_655` | `Game655CompareWebPart` | `/vi/san-pham/power-6-55/ket-qua.html` | 8 | 15 | `div.mg-kq__table table tbody tr` |
| `power645` / `power_645` | `Game645CompareWebPart` | `/vi/san-pham/mega-6-45/ket-qua.html` | 8 | 15 | `div.mg-kq__table table tbody tr` |
| `power535` / `power_535` | `Game535CompareWebPart` | `/vi/san-pham/lotto-5-35/ket-qua.html` | 8 | 15 | `div.mg-kq__table table tbody tr` |
| `keno` / `keno` | `GameKenoCompareWebPart` | `/vi/san-pham/keno/ket-qua.html` | 6 | 10 | `div.kn-kq__table table tbody tr` |
| `bingo18` / `bingo18` | `GameBingoCompareWebPart` | `/vi/san-pham/bingo-18/ket-qua.html` | 6 | 10 | `div.kn-kq__table table tbody tr` |
| `3d` / `3d` | `GameMax3DCompareWebPart` | `/vi/san-pham/max-3d/ket-qua.html` | 5 | 15 | `div.m3-kq__table table tbody tr` (first table; listing shows Special Prize only) |
| `3d_pro` / `3d_pro` | `GameMax3DProCompareWebPart` | `/vi/san-pham/max-3d-pro/ket-qua.html` | 5 | 15 | `div.m3-kq__table table tbody tr` (listing shows Special & Sub-Special only) |

#### HTML Markup & Field Format Changes

- **Draw ID cell**: Moved from `<td>` to `<th scope="row">`.
  - Power 6/55, Mega 6/45, Lotto 5/35 wrap the ID in `<span class="mg-kq__id"><span class="mg-kq__lbl">Kỳ QSMT: </span>#01441</span>`.
  - Keno, Bingo18, Max 3D, Max 3D Pro render `#<id>` directly inside `<th scope="row">`.
  - All products now include a `#` prefix in HTML; crawlers keep `#` only for `keno` and strip it for all other products to preserve existing `data/*.jsonl` schemas.
- **Date format**: Changed from `DD/MM/YYYY` (slashes) to `DD.MM.YYYY` (dots), e.g., `Thứ 5, Ngày 24.12.2026`. Keno and Bingo18 append draw time (`- 21:04` / `21h:05`); Lotto 5/35 appends draw time (`21h00`).
- **Ball selectors**:
  - Power 6/55 (7 balls: 6 main + 1 special), Mega 6/45 (6 balls), Lotto 5/35 (6 balls: 5 main + 1 special): `td:eq(1)` → `span.mg-balls span.mg-ball` (Lotto 5/35 also has a sibling `span.lt-kq__jp` jackpot element that must be ignored).
  - Keno (20 balls): `td:eq(1)` → `div.kn-kq__balls span.kn-ball`.
  - Bingo18 (3 dice): `td:eq(1)` → `div.bg-kqp__balls span.bgs-ball`. **Note**: `bingo-18.html` returns the 3 dice sorted ascending, whereas the homepage summary (`home.html`) preserves draw order. Totals and `large_small` classifications are unaffected.
- **Derived summary fields**:
  - Keno replaces separate Big/Small and Odd/Even columns with `<p class="kn-kq__sum"><span>Lớn <b>N</b></span><span>Nhỏ <b>N</b></span><span>Chẵn <b>N</b></span><span>Lẻ <b>N</b></span></p>`. Crawlers compute `big_small` (`Chẵn (N)` / `Lẻ (N)` / `Hòa`) and `odd_even` (`Lớn (N)` / `Nhỏ (N)` / `Hòa`) directly from the 20 drawn numbers to preserve the historical column convention in `data/keno.jsonl` (and fix previously blank `big_small` values on extreme draws).
  - Bingo18 replaces separate total and large/small columns with `<p class="bg-kqp__sum"><span>HÒA</span><span>TỔNG 10</span>...</p>`. Crawlers compute `total` and `large_small` (`Nhỏ` ≤ 9, `Hòa` 10–11, `Lớn` ≥ 12) directly from the 3 dice.
- **Max 3D & Max 3D Pro full prize tiers**:
  - The listing pages (`max-3d/ket-qua.html`, `max-3d-pro/ket-qua.html`) contain **two** tables on Max 3D (MAX 3D+ and MAX 3D) and omit `Giải Nhất` (4), `Giải Nhì` (6), and `Giải ba` (8).
  - Complete 20-triplet draws are now fetched from the new JSON feeds (`media.vietlott.vn/vlp-results/draws/results/max3d.json` and `max3dpro.json`), with fallback to the server-rendered homepage results block (`https://vietlott.vn/vi/#ket-qua`, `[data-vl-results-loading]`).
  - Older missing draws fall back to `/vi/Max3D/DrawPop?drawCode=<id>` / `/vi/Max3DPro/DrawPop?drawCode=<id>` and strictly validate all 4 tiers (`2/4/6/8` = 20 triplets) so incomplete rows are never written.

#### New Static JSON Endpoints (`media.vietlott.vn`)

- `GET https://media.vietlott.vn/vlp-results/draws/results/results-version.json` — latest draw `ky` and `date` for all 7 products in a single response.
- `GET https://media.vietlott.vn/vlp-results/draws/results/product-config.json` — product schedules, live/next draw metadata, jackpot figures.
- `GET https://media.vietlott.vn/vlp-results/draws/results/{game}.json` — latest draw JSON for each game (`power655.json`, `mega645.json`, `lotto535.json`, `keno.json`, `bingo18.json`, `max3d.json`, `max3dpro.json`). For Max 3D / Max 3D Pro, `kq` contains `giai1` (2), `giai2` (4), `giai3` (6), and `giai4` (8).
- Server-rendered homepage fallback: `GET https://vietlott.vn/vi/` contains `<div data-vl-results-loading><ul><li>...</li></ul></div>` with the latest draw for all 7 products including all 20 triplets for Max 3D and Max 3D Pro.

#### Draw Detail Popup Endpoints

- Power 6/55: `/vi/Power655/DrawPop`
- Mega 6/45: `/vi/Mega645/DrawPop`
- Lotto 5/35: `/vi/Lotto535/DrawPop`
- Max 3D: `/vi/Max3D/DrawPop`
- Max 3D Pro: `/vi/Max3DPro/DrawPop`
- Keno: `/vi/Keno/DrawPopup?drawCode=<id>`
- Bingo18: `/vi/Bingo18/DrawPopup?drawCode=<id>`

### Added
- **Go crawler**:
  - `Client.Get` / `getBytes` sharing retry, timeout, and rate-limit logic via `doBytes`.
  - Optional `crawler.DrawFetcher` interface invoked only for missing draw IDs not returned in full by `FetchPage`.
  - `parseMax3DJSON`, `parseHomeHTML`, and `parseMax3DDrawPop` with strict 4-tier validation.
  - `bin/github_data.sh`: Auto-builds `./bin/vietlott-crawler` via `make build-crawler` when missing and `go` is installed.
- **Python crawler**:
  - `get_headers`, `page_url()`, `fetch_text()` (GET with exponential backoff retry), and `fetch_get_wrapper()` in `vietlott.crawler.requests_helper`.
  - Shared parsing helpers (`parse_date`, `parse_id`, `keno_labels`, `bingo18_summary`, `validate_three_d_result`, `parse_home_html`) and schema-safe `_save_rows()` in `BaseProduct`.
  - `P3D` / `P3DPro` `fetch_latest()` and `fetch_draw()` using `media.vietlott.vn` JSON, `home.html` fallback, and validated `DrawPop`.
- **Tests**: Converted `src/vietlott/tests/test_crawler/test_fetch.py` from live HTTP calls to deterministic mocked tests covering all 7 products, and updated Go & Python unit tests for the new HTML/JSON formats.

### Changed
- Bumped package version from `0.3.0` to `0.4.0` across `pyproject.toml`, `crawler/internal/render/pages.go`, and rendered `docs/` pages (fixing stale `v0.2.0` on `docs/index.html`).
- Fixed `pyproject.toml` packaging warnings (`license = "MIT"` SPDX string and `readme = "readme.md"` case).
- Upgraded Go dependencies (`crawler/go.mod`): `goquery` `v1.9.2` → `v1.14.0`, `cascadia` `v1.3.3` → `v1.3.5`, `golang.org/x/net` `v0.35.0` → `v0.65.0`.
- Upgraded Python dependencies (`uv.lock`, `requirements.txt`, `requirements-dev.txt`): `polars` `1.39.3` → `2.2.0`, `pyarrow` `23.0.1` → `27.0.0`, `beautifulsoup4` `4.14.3` → `4.15.0`, `requests` `2.33.1` → `2.34.2`, `pytest` `9.0.3` → `9.2.0`, `ruff` `0.15.11` → `0.17.8`, `pendulum` `3.2.0` → `3.3.0`, `loguru` `0.7.3` → `0.8.0`, `twine` `6.2.0` → `7.0.0`, and transitive dependencies.
- Upgraded `ruff-pre-commit` in `.pre-commit-config.yaml` from `v0.3.5` to `v0.17.8`.
- Upgraded GitHub Actions workflows: `actions/checkout@v7`, `actions/setup-python@v7`, `actions/setup-go@v7`, `astral-sh/setup-uv@v10.4.2`, `actions/configure-pages@v6`, `actions/upload-pages-artifact@v5`, `actions/deploy-pages@v5`, `actions/upload-artifact@v7`, `actions/download-artifact@v8`.
- Updated `docs/` and `readme.md` against the live `2026-12-25` crawl (`8912e68`).

## [0.3.0] - 2026-10-26

- Standalone Go downloader CLI (`#62`).
- Redesigned GitHub Pages with Astryx design system (`#59`).
- Removed legacy GitHub Actions crawler references and streamlined docs (`#58`).
- Added `MarkovChainStrategy`, date-range backtest, and ML tests (`#52`).
- Reworked GitHub Pages layout and ML links (`#51`).
- Removed pandas conversion from `vietlott-missing` CLI output (`#49`).
- Updated machine learning prediction summary (`#43`).

[0.4.0]: https://github.com/vietvudanh/vietlott-data/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/vietvudanh/vietlott-data/compare/v0.2.6...v0.3.0
