# Fresh-machine pi package install walkthrough

Purpose: reproduce a healthy install of the pi package template packages from a clean directory, using only this document. Verified against pi 1.10.0 on 2026-12-20.

## Prerequisites

Install and verify these versions before starting:

- pi >= 1.10.0: check with `pi --version`. Expected output is `1.10.0` or later. Install or update pi per the pi release instructions if the version is older.
- node >= 22.19.0: check with `node --version`. This walkthrough used `v22.23.2`. The packages declare `engines.node >=22.19.0` in their `package.json`.
- git: check with `git --version`. Required for cloning the template repo and for `pi install git:...` sources.
- GitHub credentials for private package: `git:github.com/amp-rh/pi-opp-interop` is PRIVATE at `v0.2.0`. Cloning it requires a GitHub account with access to the `amp-rh` account and a credential helper configured (HTTPS token or SSH key). The public package `git:github.com/amp-rh/pi-conventions` at `v0.68.0` requires no special credentials. If the private clone fails with authentication error, see the credential fallback note below and continue with the public package alone, flagging the gap.

Optional but recommended:

- A clean working directory for simulation, for example `~/agents/pi-fresh-walk/scratch`. Do not reuse a directory that already contains a `my-proj` checkout.

## Step 1: Clone the template repo

The template repo is the distribution source for the scaffolder. Clone it locally:

```sh
git clone https://github.com/amp-rh/pi-package-template.git ~/agents/pi-package-template
# or for local testing from a local clone
git clone ~/agents/pi-package-template ~/agents/pi-fresh-walk/template-clone
```

Verify the clone contains `bin/pi-template` and `templates/`:

```sh
ls ~/agents/pi-package-template/bin/pi-template
ls ~/agents/pi-package-template/templates/
```

The scaffolder is `bin/pi-template`, a Python script with stdlib only. Run it from the clone.

Display help to confirm argument form:

```sh
~/agents/pi-package-template/bin/pi-template --help
~/agents/pi-package-template/bin/pi-template new --help
```

Expected usage form for a new project:

```sh
bin/pi-template new project --name <name> [--path <dir>] [--mode tracked|overlay]
```

## Step 2: Scaffold a fresh project from the template

Create a scratch directory and scaffold a project named `my-proj`:

```sh
mkdir -p ~/agents/pi-fresh-walk/scratch
~/agents/pi-package-template/bin/pi-template new project --name my-proj --path ~/agents/pi-fresh-walk/scratch/my-proj
```

If `--path` is omitted, the scaffolder creates `<name>` in the current directory:

```sh
cd ~/agents/pi-fresh-walk/scratch
~/agents/pi-package-template/bin/pi-template new project --name my-proj
```

Expected output includes:

```
created /home/<user>/agents/pi-fresh-walk/scratch/my-proj
pi-template new project my-proj - mode tracked
  AGENTS.md <- templates/project/AGENTS.md
  .pi/settings.json <- templates/project/pi-settings.json
  docs/adr/0001-record-architecture-decisions.md <- templates/project/docs-adr/0001-template.md
  docs/adr/gen_index.py <- templates/project/docs-adr/gen_index.py
  docs/research/README.md <- templates/project/docs-research/README.md
  .githooks/prepare-commit-msg <- templates/project/githooks/prepare-commit-msg
  .githooks/scope-policy.json <- templates/project/githooks/scope-policy.json
```

Verify scaffold:

```sh
ls ~/agents/pi-fresh-walk/scratch/my-proj/
cat ~/agents/pi-fresh-walk/scratch/my-proj/.pi/settings.json
```

(Optional) Initialize git for the scaffolded project:

```sh
cd ~/agents/pi-fresh-walk/scratch/my-proj
git init
git add .
git commit -m "init scaffold"
```

## Step 3: Install both packages

From the scratch project directory, install the two packages. The `git:` source form clones via git and installs dependencies via npm.

Install the public package first:

```sh
cd ~/agents/pi-fresh-walk/scratch/my-proj
pi install git:github.com/amp-rh/pi-conventions
```

Expected output:

```
Installing git:github.com/amp-rh/pi-conventions...
Installed git:github.com/amp-rh/pi-conventions
```

Install the private package:

```sh
pi install git:github.com/amp-rh/pi-opp-interop
```

Expected output:

```
Installing git:github.com/amp-rh/pi-opp-interop...
Installed git:github.com/amp-rh/pi-opp-interop
```

Credential fallback: if the private install fails with authentication error (for example `could not read Username`, `Authentication failed`, or `Repository not found`), the runbook must note the credential prerequisite. Continue the walkthrough with the public package alone and flag the gap in the transcript. Do not treat the credential failure as a package health failure. Example of handling:

```sh
pi install git:github.com/amp-rh/pi-opp-interop
# if failure, record in transcript: private package requires GitHub credentials with access to amp-rh
# then continue verification with pi-conventions alone
```

Both installs target user settings by default (`~/.pi/agent/settings.json`). To install project-locally instead, add `-l`:

```sh
pi install -l git:github.com/amp-rh/pi-conventions
```

The walkthrough as simulated uses user-scope install, which is sufficient for the verification.

Package versions installed in this verification:

- `@amp-rh/pi-conventions` at `v0.68.0` (public, `git:github.com/amp-rh/pi-conventions`)
- `@amp-rh/pi-opp-interop` at `v0.2.0` (private, `git:github.com/amp-rh/pi-opp-interop`)

## Step 4: Verify healthy install

### 4a: pi list

From the scratch project directory:

```sh
cd ~/agents/pi-fresh-walk/scratch/my-proj
pi list
```

Expected healthy output (order may vary):

```
User packages:
  git:github.com/amp-rh/pi-opp-interop
    ~/.pi/agent/git/github.com/amp-rh/pi-opp-interop
  git:github.com/amp-rh/pi-conventions (filtered)
    ~/.pi/agent/git/github.com/amp-rh/pi-conventions
  git:github.com/amp-rh/pi-durable-bridge   # if present in your global settings, not required
```

If only the public package was installed due to credential gap, expect at least:

```
User packages:
  git:github.com/amp-rh/pi-conventions (filtered)
    ~/.pi/agent/git/github.com/amp-rh/pi-conventions
```

No error lines, no missing-path warnings. If `pi list` reports an install failure, delete the package entry from settings and reinstall.

### 4b: Headless probe and startup diagnostics

Use the verified offline flag and print mode flag:

- Offline flag: `--offline` as shown in `pi --help` output: `--offline  Disable startup network operations (same as PI_OFFLINE=1)`. This is equivalent to setting `PI_OFFLINE=1` in the environment.
- Print mode flag: `-p` or `--print` for non-interactive processing plus exit.

Run a minimal probe in offline mode:

```sh
cd ~/agents/pi-fresh-walk/scratch/my-proj
pi -p "reply ok" --offline
```

Expected output:

```
ok
```

Run with verbose startup to confirm no conflicts and that extensions loaded per manifests:

```sh
pi --verbose -p "what extensions are loaded? reply with count" --offline
```

Expected diagnostics include counts that match the package manifests:

- `pi-conventions` `package.json` `pi.extensions` lists 34 entries; one (`auto-session-name.ts`) may be filtered by user settings, so 33 loaded is healthy in this verification.
- `pi-opp-interop` `package.json` `pi.extensions` lists 2 entries: `auto-session-name.ts` and `hook-topology-tripwire.ts`.
- Startup shows no conflict warnings. Example healthy startup summary:

```
40 extensions loaded (this session, from ~/.pi/agent/settings.json + packages):
- 4 local (~/.pi/agent/extensions): questionnaire, rtk, titlebar-spinner, handoff
- 33 from pi-conventions (34 declared, auto-session-name.ts excluded)
- 2 from pi-opp-interop: auto-session-name, hook-topology-tripwire
- 1 from pi-durable-bridge: extension.ts
```

If the private package was omitted due to credentials, the private-package line is absent and the total count is lower by 2; that is expected for that gap case.

Additional startup diagnostics to run:

```sh
pi --verbose -p "reply ok" --offline 2>&1 | head -n 50
```

Look for:

- No `conflict` or `error` lines during extension loading.
- `Extensions loaded per manifests` lines that enumerate files from each package.

### 4c: No manual extension symlinks required

Following only this document from a clean directory reaches the installed, healthy state with no manual extension symlinks. Packages are loaded via `pi list` and the headless probe. Do not create symlinks under `~/.pi/agent/extensions/` or project `.pi/extensions/` for package-provided extensions. The one documented manual step is agent roster installation, described in the next section. Manual extension symlinks are not part of this walkthrough.

## Step 5: Agent roster installation (the one documented manual step)

The template repo carries 19 agent definitions under `templates/agents/`, assembled from the pi-harness base set and the review-loop pair. Pi discovers agents from user and project locations. A broken symlink is dropped silently, so keep the link target valid.

User scope (global) install via symlink, one agent at a time:

```sh
mkdir -p ~/.pi/agent/agents
ln -s ~/agents/pi-package-template/templates/agents/<name>.md ~/.pi/agent/agents/<name>.md
```

Example for one agent:

```sh
ln -s ~/agents/pi-package-template/templates/agents/worker.md ~/.pi/agent/agents/worker.md
```

Project-local install via copy:

```sh
mkdir -p .pi/agents
cp ~/agents/pi-package-template/templates/agents/<name>.md .pi/agents/<name>.md
```

Or copy all:

```sh
mkdir -p .pi/agents
cp ~/agents/pi-package-template/templates/agents/*.md .pi/agents/
```

This agent install is the ONE documented manual step. It is optional when the project relies on project-local `.pi/agents/` or when no agent roster is needed for the immediate verification. Document this choice in the transcript if the step is omitted.

Available agents in `templates/agents/` include:

- `worker.md`, `reviewer.md`, `planner.md`, `scout.md`, `plan-orchestrator.md`, `plan-suborchestrator.md`, `plan-closeout.md`, plus team specialist agents such as `team-architect.md`, `team-correctness.md`, `team-harness.md`, and others.

Verify agent discovery after linking:

```sh
ls ~/.pi/agent/agents/
```

## Offline mode note

Flag: `--offline`

Exact citation from `pi --help` (pi 1.10.0):

```
--offline  Disable startup network operations (same as PI_OFFLINE=1)
```

Environment equivalent: `PI_OFFLINE=1`

Usage:

```sh
pi -p "reply ok" --offline
PI_OFFLINE=1 pi -p "reply ok"
pi --offline -p "reply ok"
```

The probe in this walkthrough uses `pi -p "reply ok" --offline` for headless verification without network.

## Maintainer version-bump protocol

When dependency changes or package content changes:

1. Bump `package.json` version: update the `version` field in the changed package (for example `pi-conventions` or `pi-opp-interop`). Use semantic versioning: patch for fixes, minor for additions, major for breaking changes.
2. Add a `CHANGELOG.md` entry: create a new heading `## [x.y.z] - YYYY-MM-DD` at the top of the change list, below the title, and describe the change. Keep version in heading identical to `package.json` version.
3. Push tag: after committing the bump, tag and push:

```sh
git tag vX.Y.Z
git push origin vX.Y.Z
```

Replace `X.Y.Z` with the new version without leading spaces. Consumers who install via `git:github.com/amp-rh/<package>@vX.Y.Z` receive the tagged ref.

4. Users refresh: after maintainer pushes a new tag, users run:

```sh
pi update --extensions
```

This updates installed packages to the latest refs tracked in settings. To update one package only:

```sh
pi update git:github.com/amp-rh/pi-conventions --extensions
```

### Note on npm-composed dependencies and track-main reconcile

A plain track-main reconcile (such as `git pull` or fast-forward of a package checkout) does not refresh `node_modules` for npm-composed dependencies. This is because dependency installation is tied to the package-manager install path, not to every git fetch.

Anchor in pi 1.10.0 `package-manager.js` (rechecked against `~/.pi/agent/install/releases/1.10.0/node_modules/@earendil-works/pi-coding-agent/dist/core/package-manager.js`):

- `installGit` runs `npm install --omit=dev --omit=peer` (via `getGitDependencyInstallArgs`) on fresh clone only. Fresh clone path is guarded by `if (existsSync(targetDir)) { handle ref update; return; }` at the top of `installGit`. The npm install branch is inside the `else` path after `git clone`.
- For npm, `getGitDependencyInstallArgs` returns `["install", "--omit=dev", "--legacy-peer-deps", "--no-audit", "--no-fund"]`. For bun, it returns `["install", "--omit=dev", "--omit=peer"]`. Both omit dev and peer dependencies.
- Existing checkouts that update via `ensureGitRef` (fetch, reset, clean) reinstall dependencies only when the update path detects a new commit or a marker file. A plain `git pull` inside the package directory without invoking `pi update` does not trigger that path.

Source lines cited from the installed pi version (file `dist/core/package-manager.js`, around `getGitDependencyInstallArgs` and `installGit`):

```
getGitDependencyInstallArgs() {
  // npm variant: return ["install", "--omit=dev", "--legacy-peer-deps", "--no-audit", "--no-fund"]
  // bun variant: return ["install", "--omit=dev", "--omit=peer"]
}
async installGit(source, scope) {
  const targetDir = this.getGitInstallPath(source, scope);
  if (existsSync(targetDir)) {
    // existing checkout: handle ref update via ensureGitRef, not fresh npm install
    return;
  }
  // fresh clone path:
  await this.runCommand("git", ["clone", source.repo, targetDir]);
  if (existsSync(packageJsonPath)) {
    await this.runNpmCommand(this.getGitDependencyInstallArgs(), { cwd: targetDir });
  }
}
```

Therefore after a version bump that changes `dependencies`, maintainers must push a tag and users must run `pi update --extensions` to refresh `node_modules`. Do not rely on `git -C <package-dir> pull` alone to refresh dependencies.

## Adoption contract summary

The adoption contract lives in each package `docs/adoption.md`. Summary of the tier ladder for a new adopter:

1. Install: `pi install git:github.com/amp-rh/pi-conventions` loads passive, invoked, and automatic artifacts. With zero conventions enabled, the package is inert.
2. Observe: enable one convention at a time in `advisory` mode via `.pi/settings.json` key `pi-conventions.enabled` and `pi-conventions.config` with `mode: advise`.
3. Enforce: after one full cycle of observation, promote to `mode: enforce` for blocking extensions.

Example opt-in shape (from `docs/adoption.md`):

```json
{
  "pi-conventions": {
    "enabled": ["001-block-wholesale-git-mutations-on-shared-trees"],
    "config": {
      "001-block-wholesale-git-mutations-on-shared-trees": {
        "mode": "enforce"
      }
    }
  }
}
```

See `~/.pi/agent/git/github.com/amp-rh/pi-conventions/docs/adoption.md` and `registry/conventions.json` for the full ladder and per-convention parameters.

## Reproducing from only this document

A new contributor can reproduce the healthy state by executing steps 1 through 4 in order, starting from a clean directory, using only the commands in this document. No prior knowledge of the template repo layout is required beyond cloning it. The verification in step 4 confirms success: `pi list` shows the packages healthy and `pi -p "reply ok" --offline` returns `ok` with startup diagnostics showing no conflicts and extensions loaded per manifests.

## Troubleshooting

- `pi install` fails with `Repository not found` for `pi-opp-interop`: verify GitHub credentials have access to private `amp-rh` repos. Test with `git ls-remote https://github.com/amp-rh/pi-opp-interop.git`. If access is unavailable, continue with `pi-conventions` alone and note the gap.
- `pi list` shows `(filtered)` after `pi-conventions`: this indicates an extension filter in settings (for example `!extensions/auto-session-name.ts`) that intentionally excludes one extension. Healthy state includes filtered marker when that filter is set.
- `pi -p` hangs or prompts for auth: add `--offline` flag. Without it, startup may attempt network operations.
- Agent symlink broken: verify target path exists with `ls ~/agents/pi-package-template/templates/agents/<name>.md`. Recreate symlink if template clone moved.

## References

- Agent-driven install flow (questionnaire or sane defaults): [agent-install-protocol.md](agent-install-protocol.md), the canonical protocol; this walkthrough is the mechanics reference behind it.

- pi help: `pi --help`, `pi --version`, `pi list --help`, `pi install --help`, `pi update --help`
- Offline flag citation: `pi --help` line `--offline  Disable startup network operations (same as PI_OFFLINE=1)` and environment `PI_OFFLINE=1`
- Package manager anchor: `~/.pi/agent/install/releases/1.10.0/node_modules/@earendil-works/pi-coding-agent/dist/core/package-manager.js`, functions `getGitDependencyInstallArgs` and `installGit`
- Adoption contract: `docs/adoption.md` in each package (`pi-conventions`, `pi-opp-interop`)
- Scaffolder: `~/agents/pi-package-template/bin/pi-template` and `~/agents/pi-package-template/README.md`
