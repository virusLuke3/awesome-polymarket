from __future__ import annotations

from collections import defaultdict

from _models import Catalog, ResourceRecord


RESEARCH_TYPES = {"blog", "paper", "report"}
API_TYPES = {"documentation", "repository"}
COMMUNITY_TYPES = {"community", "video"}
TUTORIAL_TYPES = {"tutorial", "video"}


def taxonomy_items(catalog: Catalog, taxonomy_name: str) -> list[dict[str, str]]:
    items = catalog.taxonomies[taxonomy_name].data.get("items", [])
    return [item for item in items if isinstance(item, dict)]


def resource_id_map(catalog: Catalog) -> dict[str, ResourceRecord]:
    mapping: dict[str, ResourceRecord] = {}
    for record in catalog.resources:
        resource_id = record.data.get("id")
        if isinstance(resource_id, str):
            mapping[resource_id] = record
    return mapping


def featured_resources(catalog: Catalog) -> list[ResourceRecord]:
    id_map = resource_id_map(catalog)
    return [id_map[resource_id] for resource_id in catalog.featured if resource_id in id_map]


def has_any_topic(resource: dict, expected: set[str]) -> bool:
    topics = resource.get("topics", [])
    return isinstance(topics, list) and any(topic in expected for topic in topics)


def anchor_for(title: str) -> str:
    return (
        title.lower()
        .replace("&", "")
        .replace(",", "")
        .replace("/", "")
        .replace("  ", " ")
        .replace(" ", "-")
    )


def display_section_for(resource: dict) -> str:
    if resource.get("type") == "dashboard":
        return "Dashboards & Analytics"
    if resource.get("type") == "dataset":
        return "Market Data & Datasets"
    if resource.get("type") in RESEARCH_TYPES:
        return "Research & Blogs"
    if has_any_topic(resource, {"oracle", "resolution", "market-mechanism"}):
        return "Oracle, Resolution & Market Mechanism"
    if resource.get("type") in TUTORIAL_TYPES:
        return "Tutorials & Examples"
    if resource.get("type") in COMMUNITY_TYPES or resource.get("source_kind") == "community":
        return "Community & Media"
    if resource.get("source_kind") == "official":
        return "Official Resources"
    if resource.get("type") in API_TYPES and has_any_topic(resource, {"api", "clob", "automation"}):
        return "APIs & SDKs"
    if has_any_topic(resource, {"analytics"}):
        return "Dashboards & Analytics"
    if has_any_topic(resource, {"data"}):
        return "Market Data & Datasets"
    return "Related Projects"


def grouped_sections(catalog: Catalog) -> list[tuple[str, list[ResourceRecord]]]:
    buckets: dict[str, list[ResourceRecord]] = defaultdict(list)
    for record in sorted(catalog.resources, key=lambda item: item.data.get("name", "").lower()):
        buckets[display_section_for(record.data)].append(record)

    ordered_titles = [
        "Official Resources",
        "APIs & SDKs",
        "Tutorials & Examples",
        "Market Data & Datasets",
        "Dashboards & Analytics",
        "Research & Blogs",
        "Oracle, Resolution & Market Mechanism",
        "Community & Media",
        "Related Prediction Markets",
    ]
    related_records = buckets.pop("Related Projects", [])
    if related_records:
        buckets["Related Prediction Markets"].extend(related_records)
    return [(title, buckets[title]) for title in ordered_titles if buckets.get(title)]


def group_by_taxonomy(catalog: Catalog, field: str) -> list[tuple[dict[str, str], list[ResourceRecord]]]:
    resources_by_id: dict[str, list[ResourceRecord]] = defaultdict(list)
    for record in sorted(catalog.resources, key=lambda item: item.data.get("name", "").lower()):
        values = record.data.get(field, [])
        if isinstance(values, list):
            for value in values:
                if isinstance(value, str):
                    resources_by_id[value].append(record)

    grouped: list[tuple[dict[str, str], list[ResourceRecord]]] = []
    taxonomy_name = "source-kinds" if field == "source_kind" else f"{field}"
    for item in taxonomy_items(catalog, taxonomy_name):
        item_id = item["id"]
        records = resources_by_id.get(item_id, [])
        if records:
            grouped.append((item, records))
    return grouped


def format_resource_line(record: ResourceRecord) -> str:
    data = record.data
    notes = []
    status = data.get("status")
    source_kind = data.get("source_kind")
    if isinstance(status, str) and status != "active":
        notes.append(status)
    if isinstance(source_kind, str):
        notes.append(source_kind)
    suffix = f" ({', '.join(notes)})" if notes else ""
    return f"- [{data['name']}]({data['url']}): {data['description']}{suffix}"


def topic_summary_lines(catalog: Catalog) -> list[str]:
    counts = {item["id"]: 0 for item in taxonomy_items(catalog, "topics")}
    for record in catalog.resources:
        for topic in record.data.get("topics", []):
            if topic in counts:
                counts[topic] += 1

    lines = []
    for item in taxonomy_items(catalog, "topics"):
        count = counts[item["id"]]
        if count:
            lines.append(f"- [{item['name']}](docs/by-topic.md#{item['id']}) ({count})")
    return lines


def audience_summary_lines(catalog: Catalog) -> list[str]:
    counts = {item["id"]: 0 for item in taxonomy_items(catalog, "audiences")}
    for record in catalog.resources:
        for audience in record.data.get("audiences", []):
            if audience in counts:
                counts[audience] += 1

    lines = []
    for item in taxonomy_items(catalog, "audiences"):
        count = counts[item["id"]]
        if count:
            lines.append(f"- [{item['name']}](docs/by-audience.md#{item['id']}) ({count})")
    return lines


def section_summary_lines(catalog: Catalog) -> list[str]:
    lines = []
    for title, records in grouped_sections(catalog):
        lines.append(f"- [{title}](#{anchor_for(title)}) ({len(records)})")
    return lines


def generate_readme(catalog: Catalog) -> str:
    lines = [
        "# Awesome Polymarket",
        "",
        "A curated, structured map of Polymarket resources for builders, traders, and researchers.",
        "",
        "This repository stores each resource exactly once as YAML, validates metadata against controlled taxonomy files, and generates human-readable indexes from the same source of truth.",
        "",
        "## Featured Resources",
        "",
    ]
    lines.extend(format_resource_line(record) for record in featured_resources(catalog))
    lines.extend(
        [
            "",
            "## Browse by Section",
            "",
        ]
    )
    lines.extend(section_summary_lines(catalog))
    lines.extend(
        [
            "",
            "## Browse by Topic",
            "",
        ]
    )
    lines.extend(topic_summary_lines(catalog))
    lines.extend(
        [
            "",
            "## Browse by Audience",
            "",
        ]
    )
    lines.extend(audience_summary_lines(catalog))

    for title, records in grouped_sections(catalog):
        lines.extend(["", f"## {title}", ""])
        lines.extend(format_resource_line(record) for record in records)

    lines.extend(
        [
            "",
            "## Contributing",
            "",
            "See [docs/contribution-guide.md](docs/contribution-guide.md) for how to add resources, run validation, and regenerate derived files.",
            "",
            "## License",
            "",
            "Released under the [MIT License](LICENSE).",
        ]
    )
    return "\n".join(lines).strip() + "\n"


def generate_topic_page(catalog: Catalog) -> str:
    lines = [
        "# Browse by Topic",
        "",
        "Resources grouped by the topics they cover. Topics come from `data/taxonomy/topics.yaml` and are intentionally controlled.",
    ]
    for item, records in group_by_taxonomy(catalog, "topics"):
        lines.extend(["", f"## {item['name']}", "", item["description"], ""])
        lines.extend(format_resource_line(record) for record in records)
    return "\n".join(lines).strip() + "\n"


def generate_audience_page(catalog: Catalog) -> str:
    lines = [
        "# Browse by Audience",
        "",
        "Resources grouped by their primary audience so contributors can keep the list useful for different reader types.",
    ]
    for item, records in group_by_taxonomy(catalog, "audiences"):
        lines.extend(["", f"## {item['name']}", "", item["description"], ""])
        lines.extend(format_resource_line(record) for record in records)
    return "\n".join(lines).strip() + "\n"


def generate_featured_page(catalog: Catalog) -> str:
    lines = [
        "# Featured Resources",
        "",
        "A short hand-picked subset for readers who want a fast starting point.",
        "",
    ]
    lines.extend(format_resource_line(record) for record in featured_resources(catalog))
    return "\n".join(lines).strip() + "\n"
