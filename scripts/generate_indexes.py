from __future__ import annotations

from _catalog import load_catalog
from _constants import DOCS_DIR
from _render import generate_audience_page, generate_featured_page, generate_topic_page
from _validation import validate_catalog


def main() -> int:
    catalog = load_catalog()
    issues = validate_catalog(catalog)
    if issues:
        for issue in issues:
            print(f"ERROR {issue.location}: {issue.message}")
        return 1

    outputs = {
        DOCS_DIR / "by-topic.md": generate_topic_page(catalog),
        DOCS_DIR / "by-audience.md": generate_audience_page(catalog),
        DOCS_DIR / "featured.md": generate_featured_page(catalog),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
