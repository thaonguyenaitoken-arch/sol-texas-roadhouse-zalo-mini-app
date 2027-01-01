---
paths:
  - "project-hub/.aidlc/audit/**"
  - "project-hub/overview/open-items.md"
---

# AIDLC-R051-DECISION-PASS

Canonical source: §15.
Load level: progressive.
The canonical core and approved plan remain authoritative.

## §15 — excerpt from the canonical spec

**A completed record moves what it touches.** When an interaction record becomes `Answered`, or an approval record is written, the agent runs one bounded pass before its next action. It reads the artifacts the record names, their parents, and the files whose `Parents:` cite them (for a rules file, the documents that cite its changed IDs, §10.3) — one hop, re-rooted once where the decided fact is owned by a document the question did not name (§11.11 rule 7), capped at twenty-five files, beyond which it reads headers and the sections naming the decided term and records how many it did not open. The pass:

- **applies directly** what needs no approval: the record's own table, `Freshness: Impacted (<this record's ID>)` marks, open-item rows, derived views, drafts already under the deciding work item's claim, and, in a header, only `Freshness:`, `Verified against:`, and `Parents:` at reconciliation (§12). A living or work-record document with no `Approved:` is edited in place (§10.1) unless another work item holds it;
- **prepares for the owning gate**, by the in-place or draft model of §13.2 with a queued gate request, every approved body the decision changes, whoever the respondent was. An approval binds the body — first level-two heading to end of file (§10.3) — so any prose it covers is prepared under claim however small the edit (§5.3). The claim belongs to the work item the record names; a BA document takes no claim and is prepared in place at its Hub path for a Slice, or in the work item's own dossier `requirements/` with `Supersedes:` for a Hotfix (§13.2). `Status:` and `Approved:` follow the gate and are never the pass's to set;
- **only reports**, as an `Impacted` mark and an open item, an artifact another work item holds under claim, a parent above the respondent's authority, a completed record, and anything archived. Where the record names no work item — a project-scoped decision — the change is prepared under a remediation work item the pass opens (§14); where opening one is not the pass's to decide, the resulting action stays `Open — pending` and `next` proposes the work item.

Inside `project-context/` the pass touches only the glossary, as a diff the BA prepares for PO/PM approval (§11.2). A record that answers a store decision card (`QĐ-n`) cites the card; its answer reaches the store at the store's next update, never by a patch (§11.9.1).

The record's `Resulting actions` table — artifact, what the decision changes there, how it was moved or why not, reference — is where the person who decided sees what their decision reached. Nothing in the pass stops work (§5.4) or edits a body at a canonical path (§5.3, §13.2). The pass writes one event record naming its trigger, the files it opened, and the count it did not; a completed record with none behind it is `PASS_NOT_RUN` (§8.4). This pass is the primary refresh path (§12.2); its edits take the refresh row shape and go through the verify pass. A decision written as prose in a work product is `DECISION_IN_PROSE` until it is recorded, and recording it starts the pass.

**A row does not contradict itself.** `ROW_STATELESS` (§8.4, §11.1): a row states its status, and a cell naming who is pending and a cell carrying a resolution are updated in one edit or neither. A truncated read keeps the head of a row (§11.11) and returns the stale cell, so a register is kept short (§11.1).

A recorded answer is not necessarily an authorized decision. The agent validates authority against `team.md` and active delegation; an answer whose `Authority status:` is `Invalid` or `Unverified` stays visible but cannot transition gated state. An `Unverified` identity assurance (§4.6) does not stop it.

One Markdown file per interaction limits merge conflicts. Records may be batched into a checkpoint commit, but an approval record is persisted before subsequent execution commits. Approval, exception, revocation, and event records are append-only like interaction records: corrections create a new record with `Supersedes`. An approval stores the exact artifact blob/content digest, context commit, parent revisions, approver, acting role, identity-assurance method, authenticated principal identifier, evidence reference or digest, verification result, interaction reference, and the known deviations it was signed with (§5), by ID, or `none declared`. A later authority change does not invalidate a valid historical approval; revocation creates a new record. A global profile or local cache never grants authority.

Audit records follow §9.5 (minimization, redaction, access, retention, privacy). Evidence references are preferred over copied sensitive payloads; a record that would embed a secret is not written, a redacted incident reference is, and immutability is never a reason to commit a credential. Before the Hub is known, bootstrap interaction records are held in the bootstrap workspace and promoted to the Hub unchanged.

### 15.1 Painpoint records — the methodology records where it hurt

A **painpoint** is a moment where following AI-DLC cost a role something measurable — turns, rework, a wrong committed artifact, a person stepping in — and the cause traces to AI-DLC text, structure, or a tool AI-DLC demands, its measuring tools included. A problem in the project's own data is not one. A release that changes a rule changes whatever measures that rule in the same change.

One file per painpoint lives at `.aidlc/audit/feedback/<yyyy-mm>/PP-NNNN.md`, written from `painpoint.md`, with a `PP` ID reserved like any other (§13.4). It is never edited except that a later occurrence adds a line to `Occurrences:`; when a release fixed it in between, the new occurrence is a new record citing the old one as `Recurrence of:`.

**The person decides that a painpoint is recorded.** When someone asks — "ghi painpoint", "record this as a painpoint" — the agent drafts the record from what just happened, shows it, and writes it once confirmed. Nothing is written unasked; no automatic trigger ships. A painpoint blocks nothing (§5.4): it is written at the end of the task, with one line in chat saying where.

**What the record holds.** Role and stage or skill; the source (transcript position, commit, or file); the **verbatim AI-DLC text** involved, or `none — gap`; what the role tried and where it stalled, guessed, or drifted; the cost as a measured number (`Extra turns:`, `Wrong artifact committed:` with its SHA, `Human unblocked:`) or `UNDETERMINED` — never zero for an unmeasured cost; `Occurrences:`; `Authority status: n/a`; the package version; and an optional one-line fix. The record does not classify the painpoint; the AI-DLC team derives the class from these facts.

**Sending it upstream.** The Hub record is the default channel; the AI-DLC team collects records from hubs it can read. The upstream address is `upstream_repository` in the installed adapter manifest of your host (`.aidlc-pkg/adapters/<adapter_id>/manifest.json`; `claude-code` and `antigravity` carry the same address) — never one written into a rule or recalled; no skill restates it. Where the field is absent, write the Hub record and say the address was not available.

An issue is opened only when the person asks, the host's `gh` is authenticated with access to that repository, and the person approved the exact body. The body carries AI-DLC text and a paraphrase: no customer name, project data, screenshot, or credential (§2.4, §9.5). The agent first searches issues, open **and closed**, for the same root cause (same AI-DLC anchor and class), then takes the first step that works:

1. reopen the closed issue with the new occurrence (package version, date, evidence, what differs);
2. comment without reopening when the account cannot reopen, saying so;
3. open a new issue linking it as `Recurrence of #N` when the account cannot comment;
4. with no access, write the Hub record and stop.

An occurrence on a version at or after the closing release is a regression and the comment says so; on an older version it is an upgrade gap. An issue closed as a decision (`wontfix`, "by design") is never reopened by an agent: it comments with the evidence. One reopen per issue per project per release; later occurrences only add to `Occurrences:`. The Hub record is written first and carries `Upstream: none | issue #N | reopened #N | commented #N | declined`.

**Closing the loop.** A release that answers a painpoint says so in its CHANGELOG by class and anchor, and `upgrade` reports which Hub records the new release addressed. A fixed painpoint's record is not archived or edited; the CHANGELOG line is its resolution.

### 15.2 Cost accounting — recorded, never gated

The methodology records what a stage cost. Nothing is gated, reported as a finding, or blocked on the number (§11.11, §8.4); a cost record is read by a person who wants it, never by a `check`.

**A stage is a loop, so cost is measured per turn and the cache is split out.** A stage's cost is the sum over its model calls, and most of it is context reloaded each turn, so the four token classes are kept apart: **input**, **output**, **cache write** (the cold first load, ~1.25× input), and **cache read** (the repeated context, ~0.1× input). Lumping them together misstates the cost by an order of magnitude.

**Tokens come from the host; cost is not billing data.** Prefer the host session transcript's per-response usage metadata, scoped to the stage by a marker captured when the stage starts. In Claude Code, read assistant `message.usage` from the session JSONL and from every `<session-id>/subagents/agent-*.jsonl` beside it, where subagent and workflow usage is kept; keep the latest update per `message.id`, so streaming duplicates count once; skip rows whose `message.model` is `<synthetic>`, rows without `usage`, and `isSidechain` rows of the session file, so nothing counts twice. Antigravity documents no per-response usage: its transcript (`brain/<conversation-id>/.system_generated/logs/transcript.jsonl` under `~/.gemini/antigravity-cli/`, `antigravity-ide/`, or `antigravity/`, the ID in `ANTIGRAVITY_CONVERSATION_ID`) gives each step a `created_at` and no token count, so on Antigravity the time comes from it and the four token columns read `Open — pending: Antigravity exposes no per-response usage`. Read only usage metadata, never prompt or response text. If no transcript can be read, use the host usage panel; if neither is accessible, write `Open — pending` in all four columns and still create the record (§2.1). Token counts are exact per response; their allocation to a stage is best-effort, because the agent captures the stage boundary. `Source:` states which source was used. The record reports no billed dollars, and **no financial decision rests on these records or the views built from them**. Rework a person caused by changing their mind is told apart from rework an agent caused by working badly.

**One record per stage, at a path, with no registry ID.** A `stage-cost` record (`stage-cost.md`) lands at `.aidlc/audit/stage-cost/<yyyy-mm>/` for **each AI-DLC stage the agent runs**, including work routed directly to a skill rather than through `aidlc-next`. The always-loaded kernel makes it a workflow completion check: before declaring stage work complete, verify the immutable record exists at its path, then rebuild `overview/cost-summary.md` from the current records so the usage panel is present and current. If either Hub write fails, report the audit or panel as incomplete. This is not a human gate and holds up no approval or downstream work.

There is one record per stage for S1–S9 and, for the delivery stage, **one per wave in the dossier's `work-log.md`** — not per DoD row in `verification.md`, which is conformance, not a work breakdown. The record is written for the stage that just ran, not only when a gate is due, so a session that only closes out prior work still records that stage. It lists the four token classes per segment `[session · model]`; a new segment starts when a session is resumed or the model changes mid-stage, and its cold cache write is real cost. A subagent's usage is its own segment `[session · subagent · model]`, and a stretch run in fast mode (`usage.speed: "fast"`, priced higher) is its own segment marked `fast`. The record is never cited by another artifact and is aggregated by folder scan, so it reserves no ID in `registry.md` and adds no §13.4 prefix; its identity is its path.

**Each record carries its time** in one **Actual time** table with the columns Segment, PIC, and Time. A slice record has a Stage row and a Slice row; any other scope has the Stage row only. **Stage:** PIC the name in `Respondent`; Time the sum of the segments' `elapsed`. **Slice:** PIC the Members in the `## Assignment` tables of the slice's `index.md` and `work-log.md`, comma-separated; Time the sum of the Stage-row Time of every stage-cost record of the slice, this one included. Times are wall-clock from the transcripts' timestamps, so they include waiting for a person; a cell is `Open — pending` where no transcript can be read, and so is any sum with such a term, never an estimate. Like `member-usage.md`, these measures gate nothing.

**Scope follows the stage group**, because a slice exists only from S9. S1–S8 discovery is one shared `cost_discovery`, never divided among slices; S9 is scoped to the `project`; S10–S17 delivery is scoped to the delivery work item — the Slice, Hotfix, data migration, or cutover.

**Two derived views, read through the status skill.** On every stage-cost write, `aidlc-next` refreshes the usage panel; `status` rebuilds both views from the complete record set. `overview/cost-summary.md` serves the PM — total, discovery versus delivery, progress against estimate, rework, the most expensive units; `overview/member-usage.md` serves management, grouped by each record's `Respondent / Acting role:`. The cost summary carries a coverage panel saying it counts only stage and wave records, not conversations, reviews, or other work outside AI-DLC stages, so its total is not the host account's usage. Both are derived views (§12.1), rebuilt whole, never hand-edited, read through `aidlc-status` with no new command.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
