# Research notes

Dated, session-scoped notes: retrospectives, incident write-ups, investigation
logs. Files are named `YYYY-MM-DD-<slug>.md`. Nothing here is normative -
decisions that matter are promoted to `docs/adr/`; how-to detail goes to
`docs/design/`. Notes are append-only records, not living documents.

Shared mutable record: every file in this directory is multi-writer (any
session may add one); committing here goes through the scope gate
(`GIT_SCOPE_CONFIRM=1 GIT_SCOPE_CONFIRM_REASON='...'`, rule 2).
