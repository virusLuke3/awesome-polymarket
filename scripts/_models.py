from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class TaxonomyFile:
    path: Path
    data: dict[str, Any]


@dataclass(frozen=True)
class ResourceRecord:
    path: Path
    data: dict[str, Any]


@dataclass(frozen=True)
class Catalog:
    taxonomies: dict[str, TaxonomyFile]
    resources: list[ResourceRecord]
    featured: list[str]


@dataclass(frozen=True)
class ValidationIssue:
    location: str
    message: str


@dataclass(frozen=True)
class LinkCheckResult:
    url: str
    ok: bool
    status_code: int | None
    error: str | None
    skipped: bool = False

