# Actions `next` proposes unasked

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Five actions `next` proposes unasked

- **A change intake's answer and hand-over.** An interaction record raised by
  `aidlc-cr` (`Kind: decision`, §3.5) is yours from the answer on. When its
  respondent answers: set `Answered`; fill `Resulting actions`, one row per
  affected document — the document, what the change asks of it,
  `edited in place by <role>, approved at <gate>`, this record; write one
  `overview/open-items.md` row per row whose editor is someone else; and offer
  the first document to its editor for the in-place edit of §13.2
  (`Status: In review`, `Approved: —`, a claim for a non-BA artifact, no change
  request named in the document). In the reply, name for **every** document
  still unedited or unapproved its editor and the gate it waits for; a role
  nobody holds in `team.md` is named as the vacancy PO/PM fills (§5.1), never
  assigned. When every affected document is approved, offer S9 to the Tech
  Lead to decompose the change into Slices; never open one before those
  approvals (§8.3). A dossier opened from an intake carries the `## Impact`
  table of `05-work-item/dossier-index.md`, citing the intake.
- **A document refresh.** When `check` reports `DOC_CONTRADICTS_CODE`,
  `SOURCE_MOVED`, `DECISION_UNAPPLIED`, `VERIFIED_AGAINST_UNRESOLVED` or
  `DOC_INCOMPLETE` on a living document, or the pass above leaves a document
  behind its decision, the next action is a **refresh plan**, never a direct
  edit. Write it as a file from `06-coordination-migration/refresh-plan.md`
  into `project-hub/.aidlc/migrations/`, named for the month
  (`refresh-2026-10.md`): **rows** of `Document · Where · Was · Now · Because ·
  Source`, built and verified as §12.2 and the template say. The store
  (*The project context store* (`references/store.md`)) is a source beside the code: a row it
  supports cites the store page and ID. A row whose
  source does not resolve is not written, only counted on the plan's first
  line. The authority approves by striking rows by number; only then is the
  body written in place as `Status: In review`, `Approved: —` — the plan's
  approval is not the document's (§13.2). The body diff equals the union of
  the document's rows.
- **An archive plan.** At the start of each month, and when asked, propose one
  from `06-coordination-migration/archive-plan.md`: one row per move — a work
  record whose `Status:` holds its closing value (`Done`, `Cancelled`, or the
  value its template declares, §11.11), a living document carrying
  `Freshness: Superseded` — with from and to paths, reason, and approver. A
  closed dossier still holding the current version of a BA ID stays out until
  a later `change-log.md` row replaces it (§11.11). Closed register rows
  are not an input: they left when they closed. Closure is read from the status
  field, never prose. Links are never rewritten; a moved path resolves under
  `archive/*/<same path>`.
- **A follow-up outside the team.** For an open record past, or within a week
  of, its `Needed by:`, offer the accountable role the follow-up message — the
  record's question, in the channel's register — and append the date to
  `Sent on:` when they say it went. Never send it yourself.
- **A release waiting for its production deployment.** An activation event
  (`Type: Activate`) that no production external deployment reference cites
  in `Scope` or `Context refs`: propose to the PM and the Tech Lead to record
  the deployment once SRE confirms it (`references/release.md`), with the
  days since the activation. A release not yet deployed is not a fault;
  never report it as one.
- **A store update after a production deployment.** The store is stale for a
  repository (`CONTEXT_STORE_STALE`, §8.4) when the commit that the newest
  production external deployment reference
  (`01-audit-records/external-deployment-ref.md`, `Environment` `production`,
  any `Outcome`: a release, a superseding release or a rollback) gives for it
  in `Deployed composition` differs from that repository's `Commit` in the
  Freshness table (`Repo | PROD ref | Commit | Checked on`) of
  `project-hub/project-context/index.md`. Propose to the Tech Lead that they
  update the store with `/aidlc-context`, store folder
  `project-hub/project-context`, from the diff between the two commits. With
  the proposal, list the `BR-NN`, `SR-NN` and `requirements/process/*.bpmn`
  files the deployment shipped, read from the `overview/change-log.md` rows of
  its work items (`New IDs`, `Replaces (ID ← source)`, and the `.bpmn` paths
  under `Other documents affected`), and state the mapping the update applies
  (§14):
  - each `BR-NN` row becomes a store BR row: drop the `Change` column, add
    `Reconciliation`; `Source` keeps its authority and cites the `BR-NN`;
  - each `SR-NN` block becomes a store SR block: rewrite `Implements:` and
    every `← SR-NN` chain input to store IDs, drop the `Change:` line, add
    `— Annotations: Running value · Effective behavior · Reconciliation` with
    those three columns; `Source:` keeps its authority and cites the `SR-NN`;
  - `Change` says where it lands: `new` adds a store rule, a store ID is that
    rule's new text, `replaces <ID>, <ID>` adds the new rules and retires the
    old IDs, `retires <ID>`
    retires that ID;
  - each flow keeps its element IDs.
  A production deployment reference with no `project-context/index.md` is
  stale too: propose to build the store for the first time, with the same
  list of shipped BR rows, SR blocks and flows. The technical living documents
  are then refreshed against the store and the code (§12.2).
