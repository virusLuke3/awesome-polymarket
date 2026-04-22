from __future__ import annotations

from _catalog import load_catalog
from _validation import validate_catalog


def main() -> int:
    catalog = load_catalog()
    issues = validate_catalog(catalog)
    if not issues:
        print(
            "Validation passed for "
            f"{len(catalog.taxonomies)} taxonomy files, "
            f"{len(catalog.resources)} resources, and "
            f"{len(catalog.featured)} featured entries."
        )
        return 0

    for issue in issues:
        print(f"ERROR {issue.location}: {issue.message}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
