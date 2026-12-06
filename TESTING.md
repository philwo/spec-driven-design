# Testing Playbook

Offline checks validate plugin metadata, YAML frontmatter, Antigravity skill
body size limits, relative Markdown links, Markdown tables, scenario coverage,
and zero-metaphor / zero-emoji invariants without network access or API keys.

## Python Environment Setup

Create and activate a Python 3.10+ virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade "pip>=25.1"
python -m pip install --group test --group lint
```

## Unit Tests

```sh
pytest tests/unit -v
```

## Linting

```sh
ruff check .
actionlint
```

## Antigravity Plugin Validation

Verify that Antigravity's plugin loader accepts the manifest, skills, and
reviewer personas with zero errors or warnings:

```sh
agy plugin validate --strict .
```
