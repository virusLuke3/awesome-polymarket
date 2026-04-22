# Taxonomy Guide

This repository uses controlled taxonomy values so resources can be filtered and rendered consistently.

## Type

`type` answers the question: what kind of artifact is this?

- `documentation`: reference docs, guides, or help pages
- `repository`: codebases, SDKs, bots, and developer tooling
- `blog`: long-form commentary or analysis
- `paper`: academic or formal research
- `dashboard`: live analytics or monitoring pages
- `dataset`: downloadable or queryable datasets
- `tutorial`: examples, notebooks, and step-by-step guides
- `video`: recorded talks, demos, or explainers
- `community`: wikis, directories, and community-maintained hubs
- `report`: structured market or research reports

Choose the type that best describes the resource itself, not the audience for it.

## Topics

`topics` answers the question: what does this resource cover?

Use at least one topic and prefer two or three focused topics over broad tagging. Examples:

- use `api` or `clob` for integration and endpoint references
- use `oracle` or `resolution` for settlement and dispute flows
- use `data` or `analytics` for datasets and dashboards
- use `automation` for bots, agents, and auto-trading workflows
- use `market-mechanism` for fees, matching, and design details

## Audiences

`audiences` answers the question: who benefits most from this resource?

- `beginner`: orientation and first steps
- `developer`: direct implementation value
- `trader`: execution and trading value
- `researcher`: analysis, data, or evidence gathering
- `builder`: product, infrastructure, and application builders

It is normal for one resource to target multiple audiences.

## Status

`status` captures maintenance confidence.

- `active`: currently maintained or clearly usable
- `archived`: historically useful but no longer maintained
- `experimental`: early-stage or unstable
- `unverified`: not yet sufficiently vetted

Use `unverified` instead of guessing when confidence is low.

## Source Kind

`source_kind` captures provenance.

- `official`: directly published by Polymarket
- `community`: maintained by independent community members
- `third-party`: external company, publisher, or ecosystem partner

The `source_kind` value must match the directory the resource lives in under `data/resources/`.
