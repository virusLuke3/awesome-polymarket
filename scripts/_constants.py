from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
TAXONOMY_DIR = DATA_DIR / "taxonomy"
RESOURCES_DIR = DATA_DIR / "resources"
FEATURED_PATH = DATA_DIR / "featured.yaml"
SCHEMAS_DIR = ROOT / "schemas"
DOCS_DIR = ROOT / "docs"
README_PATH = ROOT / "README.md"
LICENSE_PATH = ROOT / "LICENSE"

DEFAULT_TIMEOUT = 5
DEFAULT_RETRIES = 2
DEFAULT_USER_AGENT = "awesome-polymarket-link-checker/1.0"

TAXONOMY_FIELD_MAP = {
    "type": "types",
    "topics": "topics",
    "audiences": "audiences",
    "status": "statuses",
    "source_kind": "source-kinds",
}

