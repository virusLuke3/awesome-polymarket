from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from _catalog import load_catalog
from _validation import validate_catalog


def test_seed_catalog_passes_validation() -> None:
    issues = validate_catalog(load_catalog())
    assert issues == []


def test_unknown_taxonomy_value_fails_validation(tmp_path: Path) -> None:
    taxonomy_dir = tmp_path / "taxonomy"
    resources_dir = tmp_path / "resources" / "official"
    taxonomy_dir.mkdir(parents=True)
    resources_dir.mkdir(parents=True)

    (taxonomy_dir / "types.yaml").write_text(
        "items:\n  - id: documentation\n    name: Documentation\n    description: Docs.\n",
        encoding="utf-8",
    )
    (taxonomy_dir / "topics.yaml").write_text(
        "items:\n  - id: api\n    name: API\n    description: API docs.\n",
        encoding="utf-8",
    )
    (taxonomy_dir / "audiences.yaml").write_text(
        "items:\n  - id: developer\n    name: Developer\n    description: Developers.\n",
        encoding="utf-8",
    )
    (taxonomy_dir / "statuses.yaml").write_text(
        "items:\n  - id: active\n    name: Active\n    description: Active.\n",
        encoding="utf-8",
    )
    (taxonomy_dir / "source-kinds.yaml").write_text(
        "items:\n  - id: official\n    name: Official\n    description: Official.\n",
        encoding="utf-8",
    )
    (resources_dir / "bad.yaml").write_text(
        "\n".join(
            [
                "id: bad-resource",
                "name: Bad Resource",
                "url: https://example.com",
                "type: documentation",
                "topics:",
                "  - unknown-topic",
                "audiences:",
                "  - developer",
                "source_kind: official",
                "status: active",
                "description: Broken taxonomy reference.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    (tmp_path / "featured.yaml").write_text("items:\n  - bad-resource\n", encoding="utf-8")

    catalog = load_catalog(
        taxonomy_dir=taxonomy_dir,
        resources_dir=tmp_path / "resources",
        featured_path=tmp_path / "featured.yaml",
    )
    issues = validate_catalog(catalog)

    assert any("Unknown topic 'unknown-topic'" in issue.message for issue in issues)
