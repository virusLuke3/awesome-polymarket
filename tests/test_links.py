from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from _links import check_urls


class DummyResponse:
    def __init__(self, status_code: int) -> None:
        self.status_code = status_code


class DummySession:
    def __init__(self, responses: dict[tuple[str, str], DummyResponse]) -> None:
        self.responses = responses
        self.calls: list[tuple[str, str]] = []

    def request(self, method: str, url: str, **_: object) -> DummyResponse:
        self.calls.append((method, url))
        return self.responses[(method, url)]


def test_link_checker_falls_back_to_get_after_head_failure() -> None:
    session = DummySession(
        responses={
            ("HEAD", "https://example.com"): DummyResponse(405),
            ("GET", "https://example.com"): DummyResponse(200),
        }
    )

    summary = check_urls(["https://example.com"], session=session, retries=0)

    assert summary.failed == 0
    assert summary.passed == 1
    assert session.calls == [("HEAD", "https://example.com"), ("GET", "https://example.com")]


def test_link_checker_respects_ignore_patterns() -> None:
    session = DummySession(responses={})

    summary = check_urls(
        ["https://x.com/polymarket"],
        session=session,
        retries=0,
        ignore_patterns=["*x.com*"],
    )

    assert summary.skipped == 1
    assert summary.checked == 0
    assert session.calls == []
