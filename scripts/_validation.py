from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import yaml
from jsonschema import Draft202012Validator, FormatChecker

from _constants import SCHEMAS_DIR, TAXONOMY_FIELD_MAP
from _models import Catalog, ResourceRecord, ValidationIssue


KEBAB_CASE_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _load_schema(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        payload = yaml.safe_load(handle)
    if not isinstance(payload, dict):
        raise TypeError(f"{path} must contain a YAML object.")
    return payload


def _schema_issues(validator: Draft202012Validator, instance: object, location: str) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    for error in sorted(validator.iter_errors(instance), key=lambda item: list(item.path)):
        path = ".".join(str(part) for part in error.path)
        suffix = f".{path}" if path else ""
        issues.append(ValidationIssue(location=f"{location}{suffix}", message=error.message))
    return issues


def _canonical_url(value: str) -> str:
    split = urlsplit(value.strip())
    path = split.path.rstrip("/") or "/"
    return urlunsplit(
        (
            split.scheme.lower(),
            split.netloc.lower(),
            path,
            split.query,
            split.fragment,
        )
    )


def _taxonomy_index(catalog: Catalog) -> dict[str, set[str]]:
    index: dict[str, set[str]] = {}
    for key, taxonomy in catalog.taxonomies.items():
        items = taxonomy.data.get("items", [])
        if not isinstance(items, list):
            index[key] = set()
            continue
        index[key] = {str(item.get("id")) for item in items if isinstance(item, dict) and "id" in item}
    return index


def validate_taxonomies(catalog: Catalog, schema_dir: Path = SCHEMAS_DIR) -> list[ValidationIssue]:
    schema = _load_schema(schema_dir / "taxonomy.schema.yaml")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    issues: list[ValidationIssue] = []

    for key, taxonomy in catalog.taxonomies.items():
        issues.extend(_schema_issues(validator, taxonomy.data, str(taxonomy.path)))
        items = taxonomy.data.get("items", [])
        ids: list[str] = []
        if isinstance(items, list):
            for index, item in enumerate(items):
                if not isinstance(item, dict):
                    continue
                value = item.get("id")
                if isinstance(value, str):
                    ids.append(value)
                    if not KEBAB_CASE_PATTERN.match(value):
                        issues.append(
                            ValidationIssue(
                                location=f"{taxonomy.path}.items[{index}].id",
                                message="Taxonomy ids must use kebab-case.",
                            )
                        )
        duplicates = [item_id for item_id, count in Counter(ids).items() if count > 1]
        for item_id in duplicates:
            issues.append(
                ValidationIssue(
                    location=str(taxonomy.path),
                    message=f"Duplicate taxonomy id '{item_id}' in {key}.",
                )
            )
    return issues


def validate_resources(catalog: Catalog, schema_dir: Path = SCHEMAS_DIR) -> list[ValidationIssue]:
    schema = _load_schema(schema_dir / "resource.schema.yaml")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    issues: list[ValidationIssue] = []
    ids: dict[str, Path] = {}
    urls: dict[str, Path] = {}
    taxonomy_index = _taxonomy_index(catalog)

    for record in catalog.resources:
        issues.extend(_schema_issues(validator, record.data, str(record.path)))
        issues.extend(_validate_resource_business_rules(record, ids, urls, taxonomy_index))

    return issues


def _validate_resource_business_rules(
    record: ResourceRecord,
    ids: dict[str, Path],
    urls: dict[str, Path],
    taxonomy_index: dict[str, set[str]],
) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    data = record.data

    resource_id = data.get("id")
    if isinstance(resource_id, str):
        if not KEBAB_CASE_PATTERN.match(resource_id):
            issues.append(
                ValidationIssue(
                    location=f"{record.path}.id",
                    message="Resource ids must use kebab-case.",
                )
            )
        previous = ids.get(resource_id)
        if previous is not None:
            issues.append(
                ValidationIssue(
                    location=str(record.path),
                    message=f"Duplicate resource id '{resource_id}' also found in {previous}.",
                )
            )
        else:
            ids[resource_id] = record.path

    url = data.get("url")
    if isinstance(url, str):
        canonical_url = _canonical_url(url)
        previous = urls.get(canonical_url)
        if previous is not None:
            issues.append(
                ValidationIssue(
                    location=str(record.path),
                    message=f"Duplicate resource URL '{url}' also found in {previous}.",
                )
            )
        else:
            urls[canonical_url] = record.path

    description = data.get("description")
    if isinstance(description, str) and not description.strip():
        issues.append(
            ValidationIssue(
                location=f"{record.path}.description",
                message="Description must not be empty.",
            )
        )

    source_kind = data.get("source_kind")
    parent_directory = record.path.parent.name
    if isinstance(source_kind, str) and source_kind != parent_directory:
        issues.append(
            ValidationIssue(
                location=str(record.path),
                message=(
                    f"Resource source_kind '{source_kind}' does not match its directory "
                    f"'{parent_directory}'."
                ),
            )
        )

    for field, taxonomy_name in TAXONOMY_FIELD_MAP.items():
        value = data.get(field)
        valid_values = taxonomy_index.get(taxonomy_name, set())
        if field in {"topics", "audiences"}:
            if isinstance(value, list):
                for item in value:
                    if isinstance(item, str) and item not in valid_values:
                        issues.append(
                            ValidationIssue(
                                location=f"{record.path}.{field}",
                                message=f"Unknown {field[:-1]} '{item}'.",
                            )
                        )
        elif isinstance(value, str) and value not in valid_values:
            issues.append(
                ValidationIssue(
                    location=f"{record.path}.{field}",
                    message=f"Unknown {field} '{value}'.",
                )
            )

    return issues


def validate_featured(catalog: Catalog) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    ids = [record.data.get("id") for record in catalog.resources if isinstance(record.data.get("id"), str)]
    id_set = set(ids)
    seen: set[str] = set()

    for resource_id in catalog.featured:
        if resource_id in seen:
            issues.append(
                ValidationIssue(
                    location="data/featured.yaml",
                    message=f"Duplicate featured id '{resource_id}'.",
                )
            )
            continue
        seen.add(resource_id)
        if resource_id not in id_set:
            issues.append(
                ValidationIssue(
                    location="data/featured.yaml",
                    message=f"Featured resource id '{resource_id}' does not exist.",
                )
            )

    return issues


def validate_catalog(catalog: Catalog, schema_dir: Path = SCHEMAS_DIR) -> list[ValidationIssue]:
    issues = validate_taxonomies(catalog, schema_dir=schema_dir)
    issues.extend(validate_resources(catalog, schema_dir=schema_dir))
    issues.extend(validate_featured(catalog))
    return sorted(issues, key=lambda issue: (issue.location, issue.message))

