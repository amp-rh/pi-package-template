<!-- managed-by: pi-harness v{{PI_HARNESS_VERSION}} -->
# {{PROJECT_NAME}}

One-paragraph purpose: what this repository is for, in project nouns only.

## First reads (in order)

1. This file.
2. The `harness-discipline` skill (loaded from the pi-harness base; cited,
   never restated): the eleven portable working rules - scoped git adds, no
   shared-tree mutation, one commit-hook authority, mechanically derived
   paths, generated-and-gated indexes, evidence over summary.
3. `docs/adr/INDEX.md` - architecture decision records; new decisions follow
   `docs/adr/0001-record-architecture-decisions.md` as the template and are
   registered by running `python3 docs/adr/gen_index.py`.

## Working rules

- Conventional commits (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`).
- Multi-writer files (see `.githooks/scope-policy.json`) commit only with
  `GIT_SCOPE_CONFIRM=1` and `GIT_SCOPE_CONFIRM_REASON='<one line>'`.
- Gate before merge: `pi-harness check --cwd .` exits 0.
- Session retrospectives land in `docs/research/` (dated files, see its
  README); nothing in them is normative.

## Project nouns

(Repository-specific commands, services, and vocabulary. Keep this section
short; push detail into docs/ and reference it.)
