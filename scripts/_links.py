from __future__ import annotations

from dataclasses import dataclass
from fnmatch import fnmatch
from typing import Iterable

import requests

from _constants import DEFAULT_RETRIES, DEFAULT_TIMEOUT, DEFAULT_USER_AGENT
from _models import LinkCheckResult


@dataclass(frozen=True)
class LinkCheckSummary:
    results: list[LinkCheckResult]

    @property
    def checked(self) -> int:
        return len([item for item in self.results if not item.skipped])

    @property
    def skipped(self) -> int:
        return len([item for item in self.results if item.skipped])

    @property
    def passed(self) -> int:
        return len([item for item in self.results if item.ok and not item.skipped])

    @property
    def failed(self) -> int:
        return len([item for item in self.results if not item.ok and not item.skipped])


def should_ignore(url: str, ignore_patterns: Iterable[str]) -> bool:
    return any(fnmatch(url, pattern) for pattern in ignore_patterns)


def _request_url(
    session: requests.Session,
    url: str,
    timeout: int,
    user_agent: str,
) -> LinkCheckResult:
    headers = {"User-Agent": user_agent}
    try:
        head_response = session.request(
            "HEAD",
            url,
            allow_redirects=True,
            timeout=timeout,
            headers=headers,
        )
        if head_response.status_code < 400:
            return LinkCheckResult(url=url, ok=True, status_code=head_response.status_code, error=None)
    except requests.RequestException as exc:
        head_error = str(exc)
    else:
        head_error = f"HEAD returned {head_response.status_code}"

    try:
        get_response = session.request(
            "GET",
            url,
            allow_redirects=True,
            timeout=timeout,
            headers=headers,
            stream=True,
        )
        if get_response.status_code < 400:
            return LinkCheckResult(url=url, ok=True, status_code=get_response.status_code, error=None)
        return LinkCheckResult(
            url=url,
            ok=False,
            status_code=get_response.status_code,
            error=f"GET returned {get_response.status_code}",
        )
    except requests.RequestException as exc:
        return LinkCheckResult(url=url, ok=False, status_code=None, error=f"{head_error}; GET failed: {exc}")


def check_urls(
    urls: Iterable[str],
    timeout: int = DEFAULT_TIMEOUT,
    retries: int = DEFAULT_RETRIES,
    user_agent: str = DEFAULT_USER_AGENT,
    ignore_patterns: Iterable[str] | None = None,
    session: requests.Session | None = None,
) -> LinkCheckSummary:
    ignore_patterns = list(ignore_patterns or [])
    session = session or requests.Session()
    results: list[LinkCheckResult] = []

    for url in sorted(set(urls)):
        if should_ignore(url, ignore_patterns):
            results.append(LinkCheckResult(url=url, ok=True, status_code=None, error=None, skipped=True))
            continue

        last_result: LinkCheckResult | None = None
        for _ in range(retries + 1):
            last_result = _request_url(session, url, timeout, user_agent)
            if last_result.ok:
                break
        if last_result is not None:
            results.append(last_result)

    return LinkCheckSummary(results=results)


def format_summary(summary: LinkCheckSummary) -> str:
    lines = [
        f"Checked: {summary.checked}",
        f"Passed: {summary.passed}",
        f"Failed: {summary.failed}",
        f"Skipped: {summary.skipped}",
    ]
    failures = [result for result in summary.results if not result.ok and not result.skipped]
    if failures:
        lines.append("")
        lines.append("Failures:")
        lines.extend(
            f"- {result.url}: {result.error or 'Unknown error'}"
            for result in failures
        )
    return "\n".join(lines)

