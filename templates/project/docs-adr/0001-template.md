---
status: accepted
applies_to: repo
date: {{DATE}}
---

# 0001. Record architecture decisions

## Context

{{PROJECT_NAME}} needs a durable record for decisions that outlive sessions
and contributors: why a structure exists, what was rejected, and what would
have to change for a decision to be revisited. Unrecorded decisions get
re-litigated or silently reversed.

## Decision

Keep lightweight ADRs in `docs/adr/`, numbered `NNNN-<slug>.md`, one
decision per file, with `status` and `applies_to` frontmatter. `INDEX.md` is
**generated** by `python3 docs/adr/gen_index.py` (run from the repo root or
with `--adr-dir docs/adr`) and is never hand-edited - the regenerate-and-diff
is gated by `pi-harness check` (rule 9: generated-and-gated indexes).

Status vocabulary: `proposed`, `accepted`, `superseded` (name the successor),
`deprecated`.

## Consequences

- Adding a decision: copy this file's shape, pick the next free number, fill
  the frontmatter, run the generator, commit both together.
- ADRs are capped at 8KB (check:budgets); long detail is promoted to
  `docs/design/<topic>.md` and cited.
- Superseding an ADR edits its status and names the successor in the same
  commit that lands the change.
