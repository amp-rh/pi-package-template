# Repo placement guide for the amp-rh pi family

Purpose: answer two questions for humans and agents working in the amp-rh
pi family. Where does a bug or feature request go, and when does work
belong in an existing repo versus a proposal to create a new one. The
offload-issue skill (ships in the private git:github.com/amp-rh/pi-opp-interop
package) applies these rules mechanically; this document is the canonical
source with full rationale. When the catalog changes, this document and the
skill's catalog table change together in the same change.

## What the family is

The amp-rh pi family is a personal collection: packages, templates, and
workspaces built on the pi coding agent harness (earendil-works/pi) and
maintained under the amp-rh account. Family members are not official pi
extensions and have no affiliation with upstream pi.

Membership is defined by the name, with no list to maintain: a repo is a
family member when it lives under the amp-rh account and is named
`pi-<domain>`. Derived terms:

- **family packages**: the installable members (pi-conventions,
  pi-opp-interop, pi-durable-bridge), the thing `pi install` delivers.
- **family repos**: all members, including pi-package-template and
  pi-workspace.

The word **workspace** refers only to the pi-workspace repo, never to the
collection. Documentation never calls the family "shared tooling".

## Catalog

| Repo | Kind | Scope |
| --- | --- | --- |
| amp-rh/pi-conventions | public package | Generic Pi conventions: extensions, skills, prompts, and numbered conventions for any Pi project. Anything not specific to OPP or Red Hat. |
| amp-rh/pi-opp-interop | private package | OPP and Red Hat specific extensions and skills, plus family administration tooling (offload-issue, propose-promotion). |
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

The generic package stays generic because it is public: family-specific
content in it would leak private structure and burden unrelated consumers,
and the public package must never read as an official pi extension. The
private package carries family-specific tooling because its install
base is exactly the machines that need it. The template repo is the docs
home because every machine that installs the family can read it, and it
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

## When a promotion lands

Promotion does not end at the issue. When a promoted artifact ships in a
family package release, the origin workspace's local copy is removed in
the same landing change: delete the repo-local extension, skill, or
script; update any settings that pointed at it; and reconcile so the
package becomes the only source. A local copy left behind becomes a
shadow duplicate of the shipped artifact. The rollback exception applies:
`~/agents/pi-harness` stays as the rollback source until the rollback
window closes by explicit decision.
