# AGENTS.md - pi-package-template

This repo is a member of the amp-rh pi family: a personal collection of
packages, templates, and workspaces built on the pi coding agent harness
(earendil-works/pi), maintained under the amp-rh account, with no
affiliation with upstream pi. This member distributes the family: it
scaffolds pi packages and projects (`bin/pi-template`), carries the agent
roster (`templates/agents/`, 19 definitions), and holds the family docs.

## When asked to install the family packages

Follow `docs/runbooks/agent-install-protocol.md`: probe what is available on
this machine (prerequisites, current installs, per-package access), then
present the questionnaire it describes, or apply its recorded sane defaults
when the user skips the questions. The protocol document is the single
source; no skill mirrors it.

## When maintaining this repo

- `bin/pi-template` is Python, stdlib only; run it from the clone.
  `check` and `manifest` are retired verbs that print a notice and exit 0.
- `templates/project/` and `templates/agents/` are the copy sources. `bin/`
  and `templates/` are scaffolder implementation details, never
  pi-package resources; they ship only via this repo.
- `docs/runbooks/pi-package-fresh-install.md` is the verified mechanics
  walkthrough; `docs/runbooks/agent-install-protocol.md` is the canonical
  agent protocol, single-sourced here (the pi-conventions skill mirror was
  removed at that package's 0.70.0).
- `docs/repo-placement-guide.md` is the canonical placement guide: where a
  bug or feature request goes, when to propose a new repo instead of using
  an existing one, and the family definition (membership, positioning,
  derived terms). The offload-issue skill (ships in the private
  git:github.com/amp-rh/pi-opp-interop package) applies it mechanically; its
  catalog table and this guide change together in the same change.
- Bugs and feature requests for any family repo are offloaded per that
  skill (or the /offload-issue slash command) without interrupting work in
  progress. The propose-promotion skill (same package, or
  /propose-promotion) harvests promotion candidates from the current
  session and workspace and files them through the same routing.
- Prose rules for anything published from this repo: no em or en dashes, no
  "we" unless naming two or more people, shortest sound form.
