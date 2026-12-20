# Agent install protocol for the amp-rh pi workspace

Purpose: let an agent install this workspace on any machine, either by
presenting a questionnaire of what to install or by applying recorded sane
defaults when the user skips the questions. Canonical copy of this protocol;
the `install-workspace` skill in `amp-rh/pi-conventions` mirrors it. Keep
both copies in sync in the same change. Verified against pi 1.10.0 on
2026-12-20.

Trigger phrases: "install my pi workspace", "set up my pi tools",
"fresh-machine install", "add the OPP package to this machine".

## Inventory

| Component | Source | Visibility |
| --- | --- | --- |
| Generic conventions package | git:github.com/amp-rh/pi-conventions | public |
| OPP interop package | git:github.com/amp-rh/pi-opp-interop | private |
| Durable bridge package | git:github.com/amp-rh/pi-durable-bridge | private |
| Template repo (agents, scaffolder, runbook) | github.com/amp-rh/pi-package-template | public |

Mechanics, troubleshooting, and the version-bump protocol:
[pi-package-fresh-install.md](pi-package-fresh-install.md).

## Phase 1: probe

Run and record each result. Never guess availability.

1. `pi --version` - require >= 1.10.0; stop and report if older.
2. `node --version` - require >= 22.19.0.
3. `git --version` - required for clones.
4. `pi list` - current packages; anything already installed is refreshed,
   not reinstalled; say so in the report.
5. `git ls-remote https://github.com/amp-rh/pi-conventions.git` - must
   succeed; stop and report if it fails.
6. `git ls-remote https://github.com/amp-rh/pi-opp-interop.git` - success
   offers the option; failure excludes it (no credentials, not a defect).
7. `git ls-remote https://github.com/amp-rh/pi-durable-bridge.git` - same
   rule as above.
8. Project context - does the current directory carry `.pi/settings.json`
   or `AGENTS.md`? This decides whether convention adoption applies.

A failed ls-remote removes an option; it never fails the run. Missing
prerequisites stop the run before any install.

## Phase 2: ask or default

If the user asked for defaults, said to skip the questions, or is
unavailable (headless run): skip to Phase 3 with the recorded sane defaults
below.

Otherwise present five questions (the questionnaire tool in pi; in another
harness, list the options in chat), each with its default listed first:

1. Package selection (multi): the probed-available packages only.
2. Install scope: user scope (default) or project-local (`-l`).
3. Agent roster (multi): the 17 template agents in `templates/agents/`;
   default all; user-scope symlinks or project-local copies.
4. Convention adoption: none, observe (advise mode), or enforce; 001
   (wholesale git mutation fence) and 005 (mandatory session closeout) are
   the common first set; per project via the `pi-conventions` key in the
   project's `.pi/settings.json`, shape per the pi-conventions package
   docs/adoption.md.
5. Scaffold choice: scaffold a new project via `bin/pi-template` or
   configure the current directory.

## Recorded sane defaults (skip path)

- Packages: pi-conventions always; pi-opp-interop and pi-durable-bridge
  only when their ls-remote probe succeeded.
- Scope: user scope (no `-l`).
- Agents: all 17, symlinked at user scope from a clone of this repo at
  `~/agents/pi-package-template`.
- Adoption: dormant (nothing enabled) when there is no project context;
  when configuring a project directory, enable 001 and 005 at mode advise
  (advisory never blocks; enforce is a one-key flip later).
- Scaffold: never scaffold unprompted.

## Phase 3: execute

1. `pi install <source>` for each selected package (add `-l` for project
   scope). Already-installed packages: `pi update --extensions` instead.
2. Clone this repo when any agents were chosen (the agent may already be
   running inside a clone; reuse it):
   `git clone https://github.com/amp-rh/pi-package-template.git
   ~/agents/pi-package-template`. Link each chosen agent:
   `ln -s ~/agents/pi-package-template/templates/agents/<name>.md
   ~/.pi/agent/agents/<name>.md` (project-local alternative: copy into
   `.pi/agents/`). A broken symlink is dropped silently; verify targets.
3. Write the adoption config when chosen or defaulted for a project: the
   `pi-conventions` key in the project's `.pi/settings.json`.
4. Scaffold only when explicitly chosen:
   `bin/pi-template new project --name <name>`.

## Phase 4: verify and report

- `pi list` shows each installed package healthy, no missing-path warnings.
- `pi -p "reply ok" --offline` returns ok.
- Every created agent symlink resolves (`readlink -f`; `test -f`).
- Report: versions installed, what was skipped and why (including any
  access probe that excluded a private package), adoption state, and the
  refresh command for later updates (`pi update --extensions`).

## Keep-in-sync contract

This document is the canonical protocol. The `install-workspace` skill in
the `git:github.com/amp-rh/pi-conventions` package mirrors phases 1 through
4 verbatim so the skill stays self-contained on machines that have the
package installed. Any protocol change edits both copies in the same
change; the skill carries the same note pointing back here.
