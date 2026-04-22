from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from _constants import FEATURED_PATH, RESOURCES_DIR, TAXONOMY_DIR
from _models import Catalog, ResourceRecord, TaxonomyFile


def load_yaml_file(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_taxonomies(taxonomy_dir: Path = TAXONOMY_DIR) -> dict[str, TaxonomyFile]:
    taxonomies: dict[str, TaxonomyFile] = {}
    for path in sorted(taxonomy_dir.glob("*.yaml")):
        payload = load_yaml_file(path)
        if payload is None:
            payload = {}
        if not isinstance(payload, dict):
            raise TypeError(f"{path} must contain a YAML object.")
        taxonomies[path.stem] = TaxonomyFile(path=path, data=payload)
    return taxonomies


def load_resources(resources_dir: Path = RESOURCES_DIR) -> list[ResourceRecord]:
    resources: list[ResourceRecord] = []
    for path in sorted(resources_dir.rglob("*.yaml")):
        payload = load_yaml_file(path)
        if payload is None:
            payload = {}
        if not isinstance(payload, dict):
            raise TypeError(f"{path} must contain a single resource object.")
        resources.append(ResourceRecord(path=path, data=payload))
    return resources


def load_featured(featured_path: Path = FEATURED_PATH) -> list[str]:
    payload = load_yaml_file(featured_path)
    if payload is None:
        return []
    if not isinstance(payload, dict):
        raise TypeError(f"{featured_path} must contain a YAML object.")
    items = payload.get("items", [])
    if items is None:
        return []
    if not isinstance(items, list):
        raise TypeError(f"{featured_path} field 'items' must be a list.")
    return [str(item) for item in items]


def load_catalog(
    taxonomy_dir: Path = TAXONOMY_DIR,
    resources_dir: Path = RESOURCES_DIR,
    featured_path: Path = FEATURED_PATH,
) -> Catalog:
    return Catalog(
        taxonomies=load_taxonomies(taxonomy_dir),
        resources=load_resources(resources_dir),
        featured=load_featured(featured_path),
    )

