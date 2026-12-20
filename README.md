# pi-package-template

Scaffolder for pi packages and projects. This repo provides `bin/pi-template` which creates either a pi package (publishable via npm with keyword `pi-package`) or a pi project (AGENTS.md, ADR system, scope-gated hooks) from templates.

This repo is the distribution source for the scaffolder itself. Clone it locally and run `bin/pi-template` from the clone.

## Usage

### New package

Create a pi package named `demo-pkg` in the current directory:

```sh
bin/pi-template new package --name demo-pkg
```

Result in `demo-pkg/`:

- `package.json` with `keywords: ["pi-package"]` and `pi` manifest pointing at sample dirs (`pi.extensions`, `pi.skills`, `pi.prompts`, `pi.themes`)
- one sample extension at `extensions/hello/index.ts` registering a trivial command
- one sample skill at `skills/hello/SKILL.md` with frontmatter
- prompt stub at `prompts/hello.md` and theme stub at `themes/hello.json`
- `README.md`, `CHANGELOG.md`, `.gitignore`, `tsconfig.json`

Verify the package:

```sh
cd demo-pkg
npm pack --dry-run
```

### New project

Create a pi project named `demo-proj` in the current directory:

```sh
bin/pi-template new project --name demo-proj
```

Result uses `templates/project/`:

- `AGENTS.md`
- `docs/adr/0001-record-architecture-decisions.md` and `docs/adr/gen_index.py` plus generated `docs/adr/INDEX.md`
- `docs/research/README.md`
- `.githooks/prepare-commit-msg` and `.githooks/scope-policy.json` (tracked mode sets `core.hooksPath`)
- `.pi/settings.json` derived from `templates/project/pi-settings.json` with relative `../skills` entries
- plus other template pieces as in the original pi-harness `new` verb

With explicit path:

```sh
bin/pi-template new project --name my-proj --path /tmp/my-proj
```

Mode option: `--mode tracked` (default) or `--mode overlay`.

## Note: bin and templates are not pi-package resources

`bin/` and `templates/` in this repo are scaffolder implementation details. They ship only via this repo, never through a package manifest. A scaffolded pi package's `package.json` `pi` manifest points only at its own `extensions/`, `skills/`, `prompts/`, `themes/` directories. The template repo itself is not installed as a pi package; it is cloned and its `bin/pi-template` is executed directly.

## Agent install

This repo carries 19 agent definitions under `templates/agents/` assembled from the pi-harness base set and the review-loop pair.

User scope (global) install via symlink:

```sh
mkdir -p ~/.pi/agent/agents
ln -s ~/agents/pi-package-template/templates/agents/<name>.md ~/.pi/agent/agents/<name>.md
```

Example:

```sh
ln -s ~/agents/pi-package-template/templates/agents/worker.md ~/.pi/agent/agents/worker.md
```

Project local install via copy:

```sh
mkdir -p .pi/agents
cp ~/agents/pi-package-template/templates/agents/<name>.md .pi/agents/<name>.md
```

Or copy all:

```sh
mkdir -p .pi/agents
cp ~/agents/pi-package-template/templates/agents/*.md .pi/agents/
```

Pi discovers agents from those locations; a broken symlink is dropped silently, so keep the link target valid.

## Retired verbs

`bin/pi-harness` provided `check` and `manifest` verbs for the pi-harness base (read-only registry, harness.json generation). Those verbs do not apply to the template repo layout and are retired in `bin/pi-template`:

- `pi-template check` prints a retired notice and exits 0
- `pi-template manifest` prints a retired notice and exits 0

See `docs/adr/` and `AGENTS.md` in scaffolded projects for project checks.

## Layout

- `bin/pi-template` - Python CLI, stdlib only, runs from anywhere
- `templates/project/` - 8 items copied from pi-harness templates (AGENTS.md, docs-adr, docs-research, githooks, pi-settings.json, settings.fragment.json, tooling-python, user-AGENTS-block.md)
- `templates/agents/` - 19 agent definitions

## Docs

- [Repo placement guide](docs/repo-placement-guide.md) - where a bug or feature request goes across the family repos, when to propose a new repo instead of using an existing one, and the canonical definition of the amp-rh pi family (personal collection, not official pi extensions). Applied mechanically by the offload-issue skill in the pi-opp-interop package.
- [Agent install protocol](docs/runbooks/agent-install-protocol.md) - the canonical agent-driven install flow: probe availability, questionnaire or sane defaults, execute, verify. Entry point when an agent is asked to install the family packages.
- [Fresh-machine pi package install walkthrough](docs/runbooks/pi-package-fresh-install.md) - reproduce a healthy install from a clean directory, prerequisites, clone, scaffold, install, verify, offline flag, and maintainer version-bump protocol.

## Version

Current version: 0.1.0
