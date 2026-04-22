# Contribution Guide

## Adding a Resource

1. Copy `templates/resource-template.yaml`.
2. Save the new file under one of:
   - `data/resources/official/`
   - `data/resources/community/`
   - `data/resources/third-party/`
3. Fill in the required fields.
4. Choose taxonomy values only from `data/taxonomy/*.yaml`.
5. Keep the description short and concrete.

Each resource should exist in exactly one YAML file. Do not duplicate the same resource across categories.

## Local Validation

Run validation before opening a pull request:

```bash
python scripts/validate.py
pytest
```

Optional link checking:

```bash
python scripts/check_links.py --ignore "*x.com*"
```

## Generated Files

`README.md`, `docs/by-topic.md`, `docs/by-audience.md`, and `docs/featured.md` are derived artifacts. Update them with:

```bash
python scripts/generate_readme.py
python scripts/generate_indexes.py
```

Do not hand-edit generated lists unless you are also updating the generator.

## Pull Request Expectations

Please include:

- the resource being added or updated
- why it belongs in the repository
- the taxonomy values you chose
- confirmation that validation was run locally
