from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from _catalog import load_catalog
from _render import generate_audience_page, generate_featured_page, generate_readme, generate_topic_page


def test_readme_contains_expected_sections() -> None:
    readme = generate_readme(load_catalog())

    assert "# Awesome Polymarket" in readme
    assert "## Featured Resources" in readme
    assert "## Official Resources" in readme
    assert "## Community & Media" in readme
    assert "Polymarket Documentation" in readme
    assert "docs/by-topic.md#api" in readme


def test_index_pages_include_seed_resources() -> None:
    catalog = load_catalog()

    topic_page = generate_topic_page(catalog)
    audience_page = generate_audience_page(catalog)
    featured_page = generate_featured_page(catalog)

    assert "## API" in topic_page
    assert "## Developer" in audience_page
    assert "How Are Prediction Markets Resolved?" in featured_page
    assert "Building a Polymarket Copy Trading Bot" in featured_page
