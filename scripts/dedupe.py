from __future__ import annotations

import re
from collections import defaultdict

from _catalog import load_catalog


NORMALIZE_PATTERN = re.compile(r"[^a-z0-9]+")


def normalize_name(value: str) -> str:
    return NORMALIZE_PATTERN.sub("", value.lower())


def main() -> int:
    catalog = load_catalog()
    ids: dict[str, list[str]] = defaultdict(list)
    urls: dict[str, list[str]] = defaultdict(list)
    names: dict[str, list[str]] = defaultdict(list)

    for record in catalog.resources:
        name = str(record.data.get("name", ""))
        record_id = str(record.data.get("id", ""))
        url = str(record.data.get("url", ""))
        ids[record_id].append(str(record.path))
        urls[url].append(str(record.path))
        names[normalize_name(name)].append(name)

    duplicate_ids = {key: value for key, value in ids.items() if key and len(value) > 1}
    duplicate_urls = {key: value for key, value in urls.items() if key and len(value) > 1}
    near_duplicate_names = {
        key: sorted(set(value))
        for key, value in names.items()
        if key and len(set(value)) > 1
    }

    if duplicate_ids:
        print("Duplicated ids:")
        for item_id, locations in sorted(duplicate_ids.items()):
            print(f"- {item_id}: {', '.join(locations)}")

    if duplicate_urls:
        print("Duplicated URLs:")
        for url, locations in sorted(duplicate_urls.items()):
            print(f"- {url}: {', '.join(locations)}")

    if near_duplicate_names:
        print("Near-duplicate names:")
        for normalized, values in sorted(near_duplicate_names.items()):
            print(f"- {normalized}: {', '.join(values)}")

    if not any([duplicate_ids, duplicate_urls, near_duplicate_names]):
        print("No duplicate ids, URLs, or near-duplicate names found.")

    return 1 if duplicate_ids or duplicate_urls else 0


if __name__ == "__main__":
    raise SystemExit(main())
