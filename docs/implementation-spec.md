# Implementation Specification

## Purpose

`awesome-polymarket` is a structured awesome-style repository for Polymarket resources. The repository is meant to be maintainable as the ecosystem changes, so the source of truth is structured YAML data rather than hand-edited Markdown lists.

## Architecture

The repository is organized into four layers:

1. `data/` contains the canonical source of truth.
2. `schemas/` defines the expected structure of taxonomy files and resource records.
3. `scripts/` validates data and generates derived Markdown outputs.
4. `docs/` and `README.md` are human-readable artifacts generated from the data layer or maintained as contributor guidance.

The key modeling decision is that each resource is stored exactly once as a single YAML file. Categorization is expressed through metadata fields such as `type`, `topics`, `audiences`, `source_kind`, and `status`.

## Data Flow

Taxonomy files in `data/taxonomy/` define the controlled vocabulary for resource metadata. Resource files in `data/resources/` reference those controlled values. `data/featured.yaml` stores a small curated list of resource ids for the top-level README and dedicated featured page.

The loader reads taxonomy files first, then resource files recursively, then the featured list. Validation happens before any Markdown is written so generated outputs are deterministic and internally consistent.

## Generation Flow

`scripts/generate_readme.py` renders a concise awesome-style `README.md` from the source data. It builds:

- a short project intro
- featured resources
- browse-by-topic links
- browse-by-audience links
- main display sections derived from metadata
- contributing and license links

`scripts/generate_indexes.py` renders additional browsing pages:

- `docs/by-topic.md`
- `docs/by-audience.md`
- `docs/featured.md`

These pages all come from the same catalog loader, so contributors never need to maintain separate lists manually.

## Validation Flow

`scripts/validate.py` performs both schema checks and repository-specific business rules.

Schema checks enforce:

- required fields
- field types
- URL formats
- list constraints
- additional property rejection

Business-rule checks enforce:

- unique resource ids
- duplicate URL detection
- non-empty descriptions
- controlled taxonomy references
- featured ids that actually exist
- source-kind consistency with directory placement

Validation fails fast with readable file-based error messages so contributors can fix problems locally before opening a pull request.

## Design Tradeoffs

The project intentionally uses plain Python scripts instead of a larger application framework. This keeps the repository easy to understand and easy to run in CI.

There is a small amount of shared logic inside `scripts/_*.py` helper modules. That is a deliberate compromise: it keeps entrypoint scripts thin and low-coupled without introducing a full package or extra tooling complexity.

The current sample dataset is intentionally small. The scaffold is designed for future growth, but the initial implementation optimizes for correctness, clarity, and contributor ergonomics rather than exhaustive coverage on day one.
