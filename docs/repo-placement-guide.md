# Repo placement guide for the amp-rh workspace

Purpose: answer two questions for humans and agents working in the amp-rh
workspace. Where does a bug or feature request go, and when does work
belong in an existing repo versus a proposal to create a new one. The
offload-issue skill (ships in the private git:github.com/amp-rh/pi-opp-interop
package) applies these rules mechanically; this document is the canonical
source with full rationale. When the catalog changes, this document and the
skill's catalog table change together in the same change.

## Catalog

| Repo | Kind | Scope |
| --- | --- | --- |
| amp-rh/pi-conventions | public package | Generic Pi conventions: extensions, skills, prompts, and numbered conventions for any Pi project. Anything not specific to OPP or Red Hat. |
| amp-rh/pi-opp-interop | private package | OPP and Red Hat specific extensions and skills, plus amp-rh workspace administration tooling (offload-issue). |
| amp-rh/pi-package-template | public repo (not a package) | Scaffolder for packages and projects, the 17-agent roster, install and protocol docs, and the venue for new-repo proposals. |
| amp-rh/pi-durable-bridge | private package | Durable agent bridge. Independent lifecycle on purpose. |
| amp-rh/pi-workspace | private repo | Pi source workspace: main mirrors upstream pi, local branch carries the conventions layer. |

Historical: amp-rh/agents is archived (extensions absorbed into
pi-conventions at v0.68.0; durable bridge extracted to pi-durable-bridge);
amp-rh/pi was a stale fork and was deleted. Neither is ever routed to.

## Placement rules

1. Default to the narrowest existing repo whose scope matches the work. A
   bug or feature about an artifact goes to the repo that ships it: a
   convention extension bug goes to pi-conventions, a prow artifact skill
   bug goes to pi-opp-interop, a scaffolder bug goes to pi-package-template.
2. Ambiguous or cross-cutting work resolves by audience, not by size:
   - Useful to any Pi project on any machine: pi-conventions.
   - Useful only to OPP or Red Hat workflows, or to running the amp-rh
     workspace itself: pi-opp-interop.
   - About scaffolding, templates, the agent roster, or the workspace
     docs: pi-package-template.
   - About the durable agent bridge: pi-durable-bridge.
   - About the pi source workspace: pi-workspace.
3. Propose a new repo only when the work has a distinct consumer base or
   lifecycle that would pollute every existing repo:
   - A standalone tool that is not a Pi package at all.
   - An artifact that must live independently the way pi-durable-bridge
     did (separate consumers, separate release cadence, separate trust
     boundary).
   - A body of work whose scope would force unrelated churn in an
     existing repo.
   File proposals as issues on amp-rh/pi-package-template titled
   `New repo proposal: <name>` with the consumer base, the lifecycle, and
   why no existing repo fits.
4. Never propose a new repo for a single small artifact that fits an
   existing package. Widen the package's README charter instead; that is
   how pi-opp-interop gained workspace administration tooling.

## Rationale

The generic package stays generic because it is public: amp-rh-specific
content in it would leak private structure and burden unrelated consumers.
The private package carries workspace-specific tooling because its install
base is exactly the machines that need it. The template repo is the docs
home because every machine that installs the workspace can read it, and it
never ships as a package, so it can hold guidance without versioning
constraints. One skill or one extension never justifies a new repo; a new
repo needs its own consumers, cadence, or trust boundary.

## Filing

Use the offload-issue skill or the /offload-issue slash command from any
session. It classifies against this guide, files the issue with one gh
call, and returns to the calling session's work in progress. To harvest
candidates from the current session and workspace first, use the
propose-promotion skill (or /propose-promotion); it assesses candidates
against the rules above, dedupes against open issues, and files each via
offload-issue.
