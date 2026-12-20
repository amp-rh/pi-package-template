# Python tooling (default scope)

One-command setup: `uv sync --extra dev` (or `python -m venv && pip install
pytest pytest-cov ruff black isort mypy`). This is the **default** cargo - a
plain, well-known stack:

- `pytest` with coverage (`--cov`, branch mode)
- `ruff` (lint), `black` + `isort` (format before committing), `mypy`
- conventional commits, enforced by convention (not tooling)

## Add-when checklist (triggers, not defaults)

Add a tool only when its trigger fires; each addition is one ADR:

| Add | When | Trigger |
|---|---|---|
| `import-linter` | the package grows layers that must not import each other | a first cross-layer import bug |
| coverage gate (fail-under) | the suite is trusted enough to block on it | two consecutive green full runs |
| `lint-imports` in CI | CI exists | a second machine clones the repo |
| type stubs / `strict = true` | the public API stabilizes | first external consumer |

Rationale: default cargo stays small and portable (plan §2 - the scope table
and import-linter are add-when, not default). The pi-harness base itself is
stdlib-only and does not use this template.
