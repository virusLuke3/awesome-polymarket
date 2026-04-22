from __future__ import annotations

import argparse

from _catalog import load_catalog
from _links import check_urls, format_summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check resource URLs.")
    parser.add_argument("--timeout", type=int, default=5, help="Request timeout in seconds.")
    parser.add_argument("--retries", type=int, default=2, help="Number of retries after the first attempt.")
    parser.add_argument(
        "--ignore",
        action="append",
        default=[],
        help="fnmatch pattern for URLs to skip, for example '*x.com*'.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    catalog = load_catalog()
    urls = [record.data["url"] for record in catalog.resources if isinstance(record.data.get("url"), str)]
    summary = check_urls(
        urls,
        timeout=args.timeout,
        retries=args.retries,
        ignore_patterns=args.ignore,
    )
    print(format_summary(summary))
    return 1 if summary.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
