"""
fetch data utilities
"""

import json
import re
import time
from typing import Callable, Optional, Tuple

import requests
from loguru import logger

from vietlott.crawler.requests_helper.config import MAX_ATTEMPTS, TIMEOUT, get_headers

TRANSIENT_STATUS_CODES = {408, 425, 429}


def _is_transient_status(status_code: int) -> bool:
    return status_code in TRANSIENT_STATUS_CODES or status_code >= 500


def page_url(endpoint: str, page_index: int) -> str:
    """Convert a 0-indexed page number into the site's 1-indexed ?page=N URL."""
    if page_index <= 0:
        return endpoint
    return f"{endpoint}?page={page_index + 1}"


def get_vietlott_cookie() -> Tuple[str, dict]:
    """Legacy AjaxPro cookie helper kept for backward compatibility."""
    res = requests.get("https://vietlott.vn/ajaxpro/", timeout=TIMEOUT)
    match = re.search(r'document.cookie="(.*?)"', res.text)
    if match is None:
        raise ValueError(f"cookie is None, text={res.text}")
    cookie = match.group(1)
    cookies = {cookie.split("=")[0]: cookie.split("=")[1]}
    return cookie, cookies


def fetch_text(
    url: str,
    headers: Optional[dict] = None,
    cookies: Optional[dict] = None,
    timeout: int = TIMEOUT,
    max_attempts: int = MAX_ATTEMPTS,
) -> str:
    """Fetch a URL with HTTP GET, retrying transient failures with exponential backoff."""
    _headers = headers.copy() if headers is not None else get_headers.copy()
    last_error: Optional[Exception] = None

    for attempt in range(1, max_attempts + 1):
        try:
            res = requests.get(url, headers=_headers, cookies=cookies, timeout=timeout)
            if res.ok:
                return res.text
            last_error = RuntimeError(f"HTTP status {res.status_code} for {url}: {res.text[:200]}")
            if not _is_transient_status(res.status_code):
                raise last_error
        except requests.RequestException as exc:
            last_error = exc

        if attempt < max_attempts:
            time.sleep(0.25 * (2 ** (attempt - 1)))

    raise RuntimeError(f"request {url} failed after {max_attempts} attempts: {last_error}") from last_error


def fetch_get_wrapper(
    url: str,
    headers: Optional[dict],
    process_result_fn: Callable,
    cookies: Optional[dict] = None,
) -> Callable:
    """Return a worker function that GETs paginated HTML pages and parses them."""

    def fetch(tasks):
        tasks_str = ",".join(str(t["task_id"]) for t in tasks)
        logger.debug(f"worker start, tasks_ids={tasks_str}")
        _headers = headers.copy() if headers is not None else get_headers.copy()

        results = []
        for task in tasks:
            task_id, task_data = task["task_id"], task["task_data"]
            params = task_data.get("params", {})
            body = task_data.get("body", {})
            page_index = int(body.get("PageIndex", 0))
            target_url = page_url(url, page_index)

            try:
                text = fetch_text(target_url, headers=_headers, cookies=cookies, timeout=TIMEOUT)
            except RuntimeError as exc:
                logger.error(f"req fail, args={task_data}, url={target_url}, err={exc}")
                continue

            result = process_result_fn(params, body, text, task_data)
            results.append(result)
            logger.debug(f"task {task_id} done")

        logger.debug(f"worker done, tasks={tasks_str}")
        return results

    return fetch


def fetch_wrapper(
    url: str,
    headers: Optional[dict],
    org_params: Optional[dict],
    org_body: dict,
    process_result_fn: Callable,
    cookies: Optional[dict],
):
    """
    Legacy POST wrapper kept for backward compatibility.
    return a fn to fetch data for a set of params and body
    """

    def fetch(tasks):
        """
        perform fetching on multiple requests
        replace: org_params, org_body
        :param tasks: list of dict(task_id, task_data{params, body})
        :return:
        """
        tasks_str = ",".join(str(t["task_id"]) for t in tasks)
        logger.debug(f"worker start, tasks_ids={tasks_str}")
        _headers = headers.copy() if headers is not None else {}

        results = []
        for task in tasks:
            task_id, task_data = task["task_id"], task["task_data"]
            params = org_params.copy() if org_params is not None else {}
            body = org_body.copy()

            params.update(task_data["params"])
            body.update(task_data["body"])

            res = requests.post(
                url,
                data=json.dumps(body),
                params=params,
                headers=_headers,
                cookies=cookies,
                timeout=TIMEOUT,
            )

            if not res.ok:
                logger.error(
                    f"req fail, args={task_data}, code={res.status_code}, text={res.text[:200]}, headers={_headers}, body={body}, params={params}"
                )
                continue
            try:
                result = process_result_fn(params, body, res.json(), task_data)
                results.append(result)
                logger.debug(f"task {task_id} done")
            except json.JSONDecodeError as e:
                logger.error(
                    f"json decode error, args={task_data}, text={res.text[:200]}, headers={headers}, cookies={cookies}, body={body}, params={params}"
                )
                raise e
        logger.debug(f"worker done, tasks={tasks_str}")
        return results

    return fetch
