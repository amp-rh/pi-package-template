# AGENTS.md - pi-package-template

This repo distributes the amp-rh pi workspace: it scaffolds pi packages and
projects (`bin/pi-template`), carries the agent roster
(`templates/agents/`, 17 definitions), and holds the install documentation.

## When asked to install the pi workspace

Follow `docs/runbooks/agent-install-protocol.md`: probe what is available on
this machine (prerequisites, current installs, per-package access), then
present the questionnaire it describes, or apply its recorded sane defaults
when the user skips the questions. On a machine that already has the
`git:github.com/amp-rh/pi-conventions` package installed, the
`install-workspace` skill routes the same protocol.

## When maintaining this repo

- `bin/pi-template` is Python, stdlib only; run it from the clone.
  `check` and `manifest` are retired verbs that print a notice and exit 0.
- `templates/project/` and `templates/agents/` are the copy sources. `bin/`
  and `templates/` are scaffolder implementation details, never
  pi-package resources; they ship only via this repo.
- `docs/runbooks/pi-package-fresh-install.md` is the verified mechanics
  walkthrough; `docs/runbooks/agent-install-protocol.md` is the canonical
  agent protocol, mirrored as the `install-workspace` skill in
  `git:github.com/amp-rh/pi-conventions`. Keep the copies in sync in the
  same change.
- Prose rules for anything published from this repo: no em or en dashes, no
  "we" unless naming two or more people, shortest sound form.
