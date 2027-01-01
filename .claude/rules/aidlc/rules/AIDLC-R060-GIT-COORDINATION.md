---
paths:
  - "project-hub/**"
  - "components/**"
  - "ops/**"
---

# AIDLC-R060-GIT-COORDINATION

Canonical source: §13.
Load level: progressive.
The canonical core and approved plan remain authoritative.

## §13 — excerpt from the canonical spec

The unified project tree (§10.2) runs two write models:

- **Hub (docs plane), on `dev`.** `dev` is the single, linear working mainstream, with no Hub work branches. A work item's governance identity is its **dossier folder** (§11.4). A Slice edits at Hub paths in place, isolated by `Status: In review` and its claim. A Hotfix, cutover, or data migration isolates non-BA drafts **by location** (the dossier's `drafts/`, under claim, §13.2), and a Hotfix its BA documents in the dossier's `requirements/`. Promotion commits push directly to `dev` under a governed identity. Hub `main` is the **activation plane**: protected, advanced only by a fast-forward merge from `dev` when an activation is approved (§14). A `dev` → `main` pull request, where used, is §4.6 assurance evidence; otherwise the activation approval is the record. No other Hub branch is a governance concept.
- **Component and ops repos (code plane), the project's Gitflow.** Work branches `feature/*`, `bugfix/*`, `hotfix/vX.Y.Z-<n>`; environment branches `dev`, `release/uat-*`, `release/staging`, protected `main`, and parallel `main-<variant>` lines (§13.3). PRs, CI, and branch protection are unchanged.

The agent executes Git on both planes; humans approve meaning, authority, and gated work products and need not run Git. A human may run Git by explicit exception under the same reconciliation, evidence, authority, and audit rules. No Git operation replaces a human gate. Production promotion, release/tag authority, rollback, and data migration stay SRE-owned.

### 13.1 Hub write model

- Hub `dev` accepts commits only from governed agent/system identities executing the AI-DLC flow; humans have no direct Hub write path. Hub `main` accepts only the activation merge from `dev`. Commits are signed through a platform-managed or enterprise-approved credential; the event records the authenticated human principal, agent/runtime identity, session/operation ID, credential owner, and authorization evidence. A Git author string is attribution, not identity assurance. Every agent commit on the Hub carries `AI-DLC-Agent: <adapter id>` (the installed adapter manifest's `adapter_id`) in its trailer block: the message's last paragraph, with other trailers and no blank line between.
- One action → one small commit referencing its record (§15). Concurrent writers use fetch–rebase–push with optimistic retry (§9.4). Two sessions never share a clone: a session whose clone moves under it (a rebase it did not start, `origin/dev` advanced over its unpushed commits, a reset it did not run) stops writing, says so, and continues only in its own clone.
- Force push, history rewrite, and edits to completed §15 records are prohibited; control and living documents are edited in place (§10.1).
- Never discard unrelated changes, bypass claim rules, or resolve a semantic conflict without the authorized human decision.

### 13.2 Claims, drafts, and promotion

**Copy-on-write, for a Hotfix, a cutover, or a data migration** changing an approved **non-BA** artifact (design, data model, contracts, NFR, security, runbooks, guides):

1. **Claim.** A record: user, acting role, dossier, artifact, base revision. One active claim per artifact; another work item sees `held by {work item}`, cannot draft or promote it until release, and continues with everything else. Contention is surfaced, never silently queued.
2. **Draft.** Copy the artifact into the dossier's `drafts/` and work there; canonical paths stay untouched.
3. **Promote.** Gate approval authorizes one atomic Hub commit (§5.3): apply the approved draft blobs to their canonical paths, delete the drafts, reference the approval, release the claims. A failure before the commit leaves canonical truth unchanged.
4. **Release without promotion.** Request Changes keeps claim and draft. Cancelling releases the claims; the drafts move with the dossier into `archive/` (§11.11).

A new non-BA artifact needs no claim: these work items draft it and land it through the same promotion commit.

**A Slice edits in place.** Its dossier has no `drafts/`, `requirements/`, `discovery/`, or `media/` (§11.4).

- Claim a non-BA artifact first, as in step 1. A BA document takes no claim; two open work items on one BA ID warn and never block (§5.4).
- Before editing a BA ID, resolve its current version from `overview/change-log.md` (possibly a Hotfix dossier copy), start from it, preserve unrelated IDs in a Hub collection, and write the ID at its canonical Hub path. Leave the source dossier and its pinned blobs untouched.
- The edited file carries `Status: In review` and `Approved: —`; the prior approved blob stays in git, approvals pinned to it still resolve, and a `Parents:` citing it resolves `@ draft` (§10.3). A new artifact is written at its canonical path.
- The owning gate's approval binds the body where it sits and writes `Approved: APPR-NNNN`: that is the promotion. The same commit releases the claim and marks consumers `Impacted`.
- After the delivery test passes, `overview/change-log.md` gets the row, its `Replaces (ID ← source)` cell citing the prior source path and blob. Until then the work item cites the in-place draft explicitly. A **shipped** row is a row written this way, at Technical Done; it says what the next editor starts from, not what production runs. Production is read from deployment records, never from the log: the store update takes only the rows of the work items a production external deployment reference names (§14).

**A Hotfix's BA documents** (what the Hub keeps under `requirements/` or `discovery/`) live in its dossier's `requirements/` and `discovery/`, mirroring the Hub (§11.4), with no claim, draft, or promotion:

- **Only new and affected.** A new ID is written only in the dossier. An affected ID is copied from its current version and edited there; the file's `Supersedes:` (§10.3) names each source as `<ID> @ <source path>@<blob>`, separated by ` · `. A collection copies only affected entries (`BR-NN` rows, `SR-NN` blocks, `PRD-NN` blocks), each naming its own ID; REQ, US, UC, and EPIC files hold one ID each. The dossier's `requirements/process/` holds only the `.bpmn` flows the Hotfix changes, with its own process index naming each source flow in `Supersedes:` (§11.4). The source is not retired.
- **Approved where it sits, never merged back.** The Requirements gate approves the dossier body (§5.3); neither that nor activation moves it into the Hub.
- **The current version of an ID** is named by the newest shipped `overview/change-log.md` row under `New IDs` or `Replaces (ID ← source)`: a Hotfix mirror until replaced, else the Hub file. A flow's current version is likewise the newest shipped row naming its `requirements/process/*.bpmn` path under `Other documents affected`. `artifact-index.md` and `traceability.md` index dossier BA documents beside the Hub's.
- **Overlap warns, never blocks.** The agent warns `<ID> is also being replaced by <work item>` and continues (§5.4); the later shipper rebases onto the version shipped first before writing its row.

The first project-level requirements (the first S4) go in Hub `requirements/`; later project-level change updates the charter in place (§11.6).

**A refresh writes in place** (§12.2): `Status: In review`, `Approved: —`, never into `drafts/`. Approving the plan's rows authorizes only that write; the document's own gate writes `Approved: APPR-NNNN` and flips `Status:`. `check` reports a document left `In review` after its plan is applied as an open item. An unchanged body keeps its approval.

### 13.3 Code plane: branches, promotion, and lineage

Component and ops repos follow **the project's Gitflow**; the methodology adds no branch namespace.

| Environment | Branch | Role in AI-DLC |
|---|---|---|
| SIT | `dev` | integration verification; CI auto-deploys; **never a promotion source** |
| UAT | `release/uat`, `release/uat-<n>`, `release/uat-vX.Y.Z` | UAT evidence (§14) binds here; parallel branches carry variant UAT |
| Staging | `release/staging` | release composition; load/stress evidence |
| Production | `main`, `main-<variant>` | activated composition; parallel production lines; tag `vX.Y.Z` at release |

Work branches embed the dossier ID so the Hub↔code link survives:

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
