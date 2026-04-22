from __future__ import annotations

from _catalog import load_catalog
from _constants import README_PATH
from _render import generate_readme
from _validation import validate_catalog


def main() -> int:
    catalog = load_catalog()
    issues = validate_catalog(catalog)
    if issues:
        for issue in issues:
            print(f"ERROR {issue.location}: {issue.message}")
        return 1

    README_PATH.write_text(generate_readme(catalog), encoding="utf-8")
    print(f"Wrote {README_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
