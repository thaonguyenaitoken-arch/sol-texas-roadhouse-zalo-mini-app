---
name: aidlc-check
description: Audit an AI-DLC project for drift between its documents and its code, for missing or unfinished artifacts, and for Hub header or control-field values (`Status`, `Freshness`, `Authority status`, register cells) outside the set their template or the spec declares. Use when the user asks whether anything is wrong, wants a conformance or consistency check, asks whether Hub documents' field values are valid, or suspects the design and the implementation have diverged. Read-only except the derived `traceability.md` it rebuilds; repair needs an approved plan.
---

# AI-DLC conformance audit

Read-only, except one derived view: when `overview/traceability.md` is
`VIEW_STALE`, rebuild it whole from its inputs, write its `Rebuilt from:` line,
and commit it with the `AI-DLC-Agent:` trailer (spec §8.4, §12.1). Nothing here
blocks anything; the output is a repair plan to offer.

## What this audit is for

The project is worth running because its documents and its code say the same
thing. This audit reads for the two ways that stops being true:

- **Drift** — the code moved past what the design says, or a decision got made
  in conversation and never written down.
- **Gaps** — an artifact this project's own stage calls for does not exist, or
  exists with a placeholder where a choice belongs.

It is not an installation inspector: `aidlc-doctor` is the command for a broken
package. The one installation check here is the installed
`.aidlc-pkg/release-manifest.json`: an installed file whose SHA-256 differs from
its manifest row is reported under *stops you now*, with `aidlc-bootstrap`
repair as the fix.

## Walk these in order, and stop reading a branch once it is clean

1. **Placeholders.** A placeholder still carrying `{{` in the summary line, a
   control field, or a table cell is a field nobody chose. Name the file and
   the field, and offer the guided fill — a defaulted value is worse than an
   empty one because it looks decided. Read only the header and the prose:
   `{{` is also Mermaid, Go and JavaScript syntax. Skip fenced blocks, `.mmd`
   sources, and anything under `discovery/references/`.
2. **Unanswered questions.** An interaction record with `Status: Open` is the
   project waiting on a person. Name who, and what is blocked behind it. An
   answer that sits in prose while its record stays open is reported as both:
   an answer unrecorded, and a record unclosed. An open record addressed
   outside the team and past its `Needed by:` is
   `EXTERNAL_DEPENDENCY_OVERDUE`, under *stops you now*.
3. **Coverage and applicability.** For the resolved profile and the current
   stage, which artifacts should exist? `templates/_meta/COVERAGE.md` is the
   catalogue — every shipped template with its class, its language, and how a
   file written from it ends. Whether a type applies here is decided by the
   `Applicability:` comment at the head of the template where it carries one,
   otherwise by §11.2–§11.8 and §6.2 of the spec, read against this project's
   profile (`Entry × Scope × Work type`), stage, and what `project.md` records.
   A type recorded Not Applicable with its reason is complete, not missing.
4. **Design against code.** Read the design artifacts, then read what the
   repository actually contains, and name every place they disagree — an
   endpoint the contract does not describe, a component the architecture never
   mentions, a decision the code embodies that no ADR records. Cite both sides.
   Where a component repository declared in `components.md` is not
   materialized on this machine, say so and move on: that is a statement about
   this checkout, not a finding about the project.
5. **Traceability.** Every requirement reaches a design element and a work item;
   every work item cites the requirement it serves. Name the orphans in both
   directions. Then the rules and the process: every name in an `Applies at:`
   line of a `system-rules.md` is the name of an element in a
   `requirements/process/` file — for a Hotfix dossier's copy, its own
   `requirements/process/` files first, then the Hub's; every store ID in a
   `Change` cell or line (`<ID>`, `replaces <ID>, <ID>`, `retires <ID>`)
   resolves in the store (*The project context store*); every ID in a
   `Rules applied` cell resolves to a `BR-NN` row or an `SR-NN` block, and a
   case (`SR-NN C2`) to a row of that block. Each miss is
   `CITATION_UNRESOLVED`. A `BR-NN` row whose rule holds a branch
   ("if … otherwise …") is `FACT_OUT_OF_PLACE`. In each story, every case of an
   `SR-NN` the story cites is cited by at least one acceptance criterion, and
   the story has at least one `Happy path` and one `Negative` criterion; each
   gap is `RULE_CASE_UNTESTED`, naming the story and the missing case or
   type.
6. **Freshness.** `Freshness:` is one closed set on every document — `Current |
   Impacted | Superseded` (§10.3). A document behind a changed parent is
   `Impacted (<record ID>)`, the ID of the `IMP-NN` or `INT-NNNN` record that
   marked it in parentheses; a retired document is `Superseded`. A parent that
   changed after the document was written makes it `Impacted` even when nothing
   about it looks wrong: compare the `Verified against` line to the parents'
   current state, and where the mark is missing the finding is
   `PARENT_SUPERSEDED` with `Impacted (<record ID>)` as the value to write.
   The project context store has its own freshness: a production deployment
   makes it stale. Read the external deployment references
   (`01-audit-records/external-deployment-ref.md`) under `.aidlc/audit/events/`
   whose `Environment` is `production`, whatever their `Outcome` — a release, a
   superseding release or a rollback. Per repository, when the commit that the
   newest such reference gives for it in `Deployed composition` differs from
   that repository's `Commit` in the Freshness table (`Repo | PROD ref | Commit
   | Checked on`) of `project-context/index.md`, report `CONTEXT_STORE_STALE`
   for that repository. A production deployment reference with no
   `project-context/index.md` is `CONTEXT_STORE_STALE` too, with the proposal
   to build the store for the first time.
7. **Gates, approvals, and quality evidence.** A gate that transitioned with no
   approval record, or an approved artifact whose body changed afterwards
   (`APPROVED_BODY_CHANGED`). The fix is a new approval citing the new content,
   never an edit to the old record. An approved process index
   (`requirements/process/README.md`) also binds the `Blob` of each row: a
   `.bpmn` file whose current blob differs is `APPROVED_BODY_CHANGED`. For
   every file whose header cites `Approved: APPR-NNNN`, take the blob from that record's
   `Content digest (blob)` row — a bare file name there resolves through
   `git log --all --find-object=<blob> --name-only` — and compare bodies, from
   the first `## ` line to the end: `git cat-file -p <blob> | sed -n '/^## /,$p'`
   against the same cut of the file. Equal, or equal to the body another
   approval of the file cites: clean. Different: walk the commits since the one
   that added the record,
   `git log --format='%H %aI %G? %an <%ae>%n%(trailers)' <added>..HEAD -- <file>`,
   and cut the body of `git show <c>^:<file>` and `git show <c>:<file>` for
   each. A commit whose two bodies are equal changed only the header; one whose
   new body some approval cites was approved again; neither is reported. One
   that changed the body while the header still cites the approval is. For each
   reported commit give its short hash, date, the body diff, and who made it
   from the strongest source: a verified signature (`%G?` is `G`); else the
   pull request's author and merger
   (`gh api repos/<owner>/<repo>/commits/<sha>/pulls`); else the git author,
   labelled self-declared. Label it an agent's when it is signed by a governed
   credential or carries `AI-DLC-Agent:` (§13.1) — `Co-Authored-By:` naming an
   AI is reported as what it says — and unknown otherwise; never guess. Name
   the documents whose `Parents:` cite the file, and offer the two repairs: the
   owning role approves the current body, or the approved body is restored.
   Where an interaction record shows someone chose to continue on that body
   (`next`, §8.3), report it as `Accepted (INT-NNNN, <person> · <role>)`, still
   in the list. A history rewritten or squashed after the approval leaves no
   commit to name: say so and still name the file.
   **Gate readiness.** For each open work item, the gates it has not passed and
   their authority in `team.md`; a role with no holder is
   `GATE_AUTHORITY_VACANT`, named with the gate and the earliest work item that
   reaches it. A gate request or a dossier that names a difference between the
   artifact and a prototype, code, or another document, with no open item or
   work item carrying it, is `DEVIATION_UNTRACKED`. An approval whose
   `Known deviations:` line is absent is read as `not stated`, never as `none`.
   **Quality evidence.** Required evidence follows `quality-policy.md` and §4.4:
   a test case of a work item in or past `verify` with no observed result in
   `verification.md`, or a `Fail` with no exception record, is a gap at its
   gate.
8. **Links and contract pins.** References that no longer resolve, and pinned
   contract versions the implementation has moved past.
9. **Shape.** A folder under `project-hub/` or `.aidlc/` that the Hub tree does
   not draw is `UNDECLARED_FOLDER` — offer a `Move` plan into the place the
   tree gives its content, never an archive row. `CONTAINER_IS_GIT_REPOSITORY`
   when a `unified-project-tree` container is itself a Git repository — under
   declared `single-repo` the root is the repository by design — and
   `NESTED_REPOSITORY_DETECTED` when a repository sits inside another's working
   tree, which no topology permits. The remedy is a move plan the human
   approves, or recording a `single-repo` choice. The tree stops at
   `project-context/` (*The project context store*). A `.bpmn` file under the
   Hub's or a Hotfix dossier's `requirements/process/` is a business-process
   source, not a breach of the Markdown-only rule (§10). Header and
   control-field checks apply to that folder's `README.md`, the process index,
   and never to a `.bpmn` file. Run
   `python .claude/skills/aidlc-next/scripts/bpmn.py check` on all `.bpmn`
   files of each such folder in one call, with
   `--store project-hub/project-context` where `project-context/llms.txt`
   exists; each error it prints is `DOC_INCOMPLETE` on that file, quoting the
   script's message. The check is read-only; never run `layout` here.
10. **Front doors.** `README_MISSING` for a Hub or materialized component with
    no root README; `README_STALE` for a placeholder or one describing something
    other than what the repository holds, citing what it claims against
    `components.md` or the store's `index.md`; `README_IS_LEGACY_PACKAGE_DOC`
    for a root README that documents the AI-DLC package, not the project
    (instructions for installing the package). All advisory; a proposal the
    human declined is not raised again at the same blob.

## The project context store

`project-hub/project-context/` is the as-is store that the
`aidlc-context` skill builds; its layout and formats (`.bpmn`,
`.dmn`, `.svg`, `.html`, `.txt`) belong to that skill. This audit reads it for
two things only: that a store ID a Hub document cites (`<CODE>-BRnn`,
`<CODE>-SRnn`, `CT-NN`, `TP-NN`, `WF-nn`, `ISS-NN`, or a decision card
cited with its page, `domains/<CODE>.md QĐ-n`) resolves there, only on the
page that defines it — never in `registry.md`, and never through
`views/id-registry.txt`; an ID listed under a store page's `Retired IDs` is
`CITATION_UNRESOLVED` with the note `retired → <new id>`; and its freshness
(step 6). No other step — the
closed tree, the Markdown-only rule, placeholders, coverage, header fields —
applies inside it, except to `shared/glossary.md`, which is a Hub living
document. The store's own contract is checked by the skill's `ctx.py check`:
suggest it to the Tech Lead, and run it only when the person asks.

## Named findings

Report each by its name, after the plain statement. The first two find most of
the drift in a Hub for the cost of two header lines and one search:

- `PARENT_SUPERSEDED` — a parent whose `Approved:` is newer than the approval
  the consumer's `Parents:` line cites.
- `CITATION_UNRESOLVED` — an ID or path that resolves nowhere. A path also
  resolves under `archive/*/<same path>`, and a store ID on the store page
  that defines it; check them before reporting. A store ID listed under
  `Retired IDs` is reported with the note `retired → <new id>`.
- `CONTEXT_STORE_STALE` — a repository whose commit in the newest production
  external deployment reference differs from its `Commit` in the store's
  Freshness table, or a production deployment with no store yet (step 6). The
  fix offered: the Tech Lead updates the store — or builds it the first time —
  with `/aidlc-context`, store folder
  `project-hub/project-context`.
- `BINDING_UNRESOLVED` — a view model bound to an operation or field the
  contract does not declare, or a contract field sourced from an entity field
  that does not exist.
- `APPROVED_BODY_CHANGED` — a body whose bytes differ from the blob its
  approval cites, reported with each commit that changed it, who made it, and
  the diff (step 7).
- `IMPACT_UNRECONCILED` — a recorded impact nobody has answered.
- `FACT_OUT_OF_PLACE` — a technical fact in a business document, a rule
  stated in a technical document with no `BR-NN` or `SR-NN`, or a `BR-NN` row
  whose rule branches. For a branching BR row the fix offered: the BA moves the branches to an `SR-NN` block in
  `requirements/system-rules.md` that `Implements:` the BR, and the BR keeps
  the policy sentence; both are approved again at Requirements.
- `RULE_CASE_UNTESTED` — a case of an `SR-NN` a story applies that no
  acceptance criterion of the story cites, or a story with no `Happy path` or
  no `Negative` criterion (step 5). The fix offered: the BA adds the criterion.
- `VIEW_STALE` — a derived view whose `Rebuilt from:` commit is older than a
  commit that touched its inputs; `git log <rebuilt-from>..HEAD -- <inputs>`
  decides it.
- `SCREENSHOT_STALE` — a screenshot whose screen changed after it was taken.
- `DECISION_IN_PROSE` — a decision narrated inside a work product with no
  record behind it.
- `ROW_STATELESS` — a register row whose own status cannot be read from the
  row, a row whose `Pending` and `Resolution` cells disagree, or a `Closed` row
  still sitting in `overview/open-items.md`.
- `CLAIM_UNSOURCED` — a claim of fact in a living document whose cited source
  does not resolve.

Six belong to the refresh (§12.2):

- `DOC_CONTRADICTS_CODE` — a technical document whose cited claim the code
  contradicts **at the component revision the document pins**, never at HEAD
  (step 4, named). Cite both sides with a coordinate; a numeric claim carries
  the command and its output. Never raised on a business document (§10.1):
  there the same observation is a question record to PO/PM or the UI/UX
  authority.
- `SOURCE_MOVED` — a component commit after the revision a technical document
  was last compared against, touching a path the document cites;
  `git diff --name-only <pinned>..HEAD -- <paths>` decides it.
- `DECISION_UNAPPLIED` — an answered record or an ADR whose decision a document
  it names has not absorbed. The document is behind the decision, not wrong
  against the code. Check this before `DOC_CONTRADICTS_CODE` on the same
  passage.
- `VERIFIED_AGAINST_UNRESOLVED` — a `Verified against:` naming no revision git
  can resolve.
- `DOC_INCOMPLETE` — a heading the template declares that is missing or empty,
  a control field absent **or carrying a value outside the enum declared for
  it**, or a language other than the `COVERAGE.md` row (see *Field values*).
- `PASS_NOT_RUN` — a completed §15 record with no pass record behind it.

## Field values

A finding that reports a value outside its set quotes the line that declares
the set — a coordinate plus an excerpt. A finding that cannot quote a declaring
line is not reported as out-of-enum; how the Hub's other documents are written
is not a declaring line. The sets:

- **A document's `Status:`** — the placeholder set on that field in its type's
  template, the values between the double braces on the `- **Status:**` line of
  `core/templates/<group>/<name>.md` (an ADR is `Proposed | Accepted |
  Superseded`; a dossier index carries the work-item lifecycle). Only a
  template that carries `Status:` with no placeholder set takes the base set
  `Draft | In review | Approved | Superseded | Done | Cancelled` (§10.3).
- **A control field the template omits is not read** — `Status:` on
  `project.md` or `overview/open-items.md`, whose templates declare none, is
  neither checked nor reported, and nothing removes it. The template's control
  block is the closed field set: absent is `DOC_INCOMPLETE`, extra is nothing.
- **A register row's `Status` cell** — §11.1's `Open | Blocked | Waiting |
  Closed | Superseded`; a risk register adds `Mitigating | Accepted`.
- **An interaction record's `Status:`** — §15's `Open | Answered | Withdrawn`;
  no other record kind carries the field.
- **`Authority status:`** on every record under `.aidlc/audit/`, the painpoint
  included — §15's `Pending | Valid | Invalid | Unverified | n/a`. A record
  kept outside `.aidlc/audit/` carries none.
- **`Freshness:`** — step 6's closed set.

Values are literal tokens in the declared spelling — `In review` is in the set
and `In Review` is not; a lowercase or hyphenated value the template declares is
correct. The only values with anything after the token are
`Impacted (<record ID>)` and, on a record written from an earlier template, an
`Authority status:` token followed by a remark in parentheses such as
`n/a (detected event)`: the value is the text before the parenthesis, and it is
not reported, because a completed record is never edited (§15). When many
records share one defect, report it once with a count.

## Refresh plan

A refresh finding is repaired by a refresh plan, not by the repair plan below.
Write it from `core/templates/06-coordination-migration/refresh-plan.md` to
`project-hub/.aidlc/migrations/`, named for the month it opens
(`refresh-2026-10.md`, and `refresh-2026-10-2.md` for a second batch in the
same month), and follow §12.2. Every change is a **row** —
`Document · Where · Was · Now · Because · Source` — with `Was` and `Now`
verbatim, at most one paragraph or one table row each, and a `Source` that is a
coordinate plus an excerpt of at most 160 characters that `git show` produced.
A numeric row — its number came from counting something the row does not show —
carries its counting rule and its command, measured **at the revision the
document pins**, never at HEAD; one that carries neither is `Cannot tell` when
verified, never `Supported`. Write the plan to its file before raising the
request; rows in a chat message are not a plan. A proposal whose source does
not resolve is not written as a row; it is counted, and the count goes on the
plan's first line. Then a session that did not draft the rows reads each one
against its source — a different model where the project has one — and marks
it `Supported`, `Not supported`, or `Cannot tell`. The authority approves by
reading rows and striking by number.

Never rewrite the document instead: `diff` of the old and new body equals the
union of that document's rows, and nothing else in the file moved.

## Report

Lead with one sentence naming what matters most. Then the two sections §8.4
gives, never one flat list:

- **stops you now** — what is most likely to bite. Each entry says what is
  wrong, where, and the fix being offered, so the reader's next move is a
  decision rather than an investigation. Offer to prepare it.
- **fix soon** — everything else, including scheduled debt.

**Never report a document for its length** (§11.11). A figure a template names
is a split trigger for the writer, not a ceiling. What does belong in
*fix soon* is a header carrying more than one `Verified against:` line, which is
replaced in place.

Then a repair plan: the ordered set of actions, smallest first where the same
action clears several findings, with how many findings each clears. The six
refresh findings go to the refresh plan; the repair plan says so and points at
it.

**Neither section gates anything.** Say what is wrong, offer the plan, and
carry on with what the person asked for. Repair still needs an approved plan
before it writes; check never silently fixes what it found.

A shortfall an accountable human has knowingly accepted is recorded in an
exception record (`01-audit-records/exception-waiver.md`) with who accepted it
and when, and reported as `Excepted` with the record reference — never as
`Failing`, and never as a fresh finding every run. An expired record returns it
to an ordinary finding and says that it expired.

## Derived views

`overview/state.md`, `overview/decisions.md`, `overview/traceability.md`, and
`.aidlc/artifact-index.md` are summaries for a human, rebuilt from the
canonical records. When one disagrees with the records, the records win and the
view gets rewritten. Never edit a view to make a finding go away, and never
read one to decide something the records answer.

## Invariants

Rule 0 — evidence or ask. Never infer the project, the acting role, the Hub, or
the role of a folder from a folder name, from directory contents, or from the
presence of a `.git` directory.

Read the installed identity — `project-hub/project.md`,
`.aidlc-pkg/release-manifest.json` and
`.aidlc-pkg/adapters/<adapter_id>/manifest.json` (your host's: `claude-code` or `antigravity`) — before host-specific work.

No install, repair, upgrade, move, or delete occurs before the human approves
the plan they were shown — one `plan.md`, read in full, approved in their own
words. Approval is never inferred from the request that produced the plan.

**No finding blocks the work.** A detector reports what it found, what would
fix it, and in what order, and the work continues. Release verification,
plan approval, protected paths, topology corruption and the audit chain
are reported first and loudest; they are still reports, and the human decides
what to do about them. Asking before touching the project's files is a courtesy
to its owner, not a conformance finding.

**Every Hub commit says an agent made it.** A commit you make in `project-hub/`
carries the trailer `AI-DLC-Agent: <adapter_id>`, the `adapter_id` of
your host's adapter manifest (`claude-code` or `antigravity`), in the message's last
paragraph together with every other trailer — no blank line between them,
because git reads only the last paragraph as trailers (§13.1):

```text
<subject>

<body>

AI-DLC-Agent: <adapter_id>
Co-Authored-By: <the host's own line, if it adds one>
```

It is attribution, not identity: only a signature proves who committed.

The canonical rules are in `.aidlc-pkg/core/`. This skill routes; it does not
restate them.

**Where the templates are.** Every template is read from
`.aidlc-pkg/core/templates/<group>/<name>.md` — the installed package, never
the Hub. A template path named in this skill (`01-audit-records/interaction.md`,
`_meta/COVERAGE.md`) is relative to that root; the template's own `Lives at`
line gives where the file written from it lands in the Hub.

## Asking the human

Ask in chat, but never let an actionable question and its answer live only in
the conversation. Write the question first as an interaction record —
`Kind: question`, `Status: Open`, from `01-audit-records/interaction.md`, under
an `INT-NNNN` reserved in `registry.md` — into
`project-hub/.aidlc/audit/interactions/<yyyy-mm>/`, the month of its
`Timestamp:`, then ask it. When the answer comes, write it into that record in
the person's exact words, with respondent, acting role, and time, and set
`Status: Answered` **before acting on it**. A question for someone outside
`team.md` is the same record with `Owner outside the team`, `Channel`,
`Sent on`, `Needed by` and `External reference` filled; the respondent is the
`team.md` role who will bring the answer in. Until then, stop the action that
waits on the answer and continue only work that does not. If the session ends
first, the open record is what remains.

**Unsure what to recommend?** Do not invent options or a preference. First ask,
in one short message, whether you may search the internet for current best
practice. Search with generic terms only — no project name, customer or
personal data, internal system name, code, or credential. With permission, cite
what you found (source, title, date) and label it external practice; it never
outranks the project's own constraints. Without permission, say the
recommendation is uncertain and why, and give the options without a
preference.

**What is a record, and what stays a message.** A question is a record when its
answer changes what the project records — a decision, an approval, a
clarification, a scope or plan choice. It stays a chat message when it only
chooses what you do next ("shall I run `check` now?", "may I edit these
files?"). A bootstrap plan approval is written into its `plan.md` and nowhere
else. When the person asks *you* to recommend on a decision no record has
closed, write the record with the options, your recommendation, and `Rests on:`
before you answer. A recommendation that lives only in chat becomes
`DECISION_IN_PROSE` the moment somebody acts on it.

**The question stands on its own** for a human who has not seen your working,
in the template's sections: a title saying what needs deciding, `## Context`,
`## Question` (one decision), `## Options shown` (concrete options that each
say what follows — "Use PostgreSQL", not "Use a database" — then "Other"), and
`## Agent recommendation` with what it rests on. Explain every ID, abbreviation, and term where it
first appears, and write in the respondent's language, which the `COVERAGE.md`
row for `interaction.md` records as `respondent`. What you ask in chat is this
same text. One question per record. While the record is open its `## Answer`
section is absent, not stubbed, and it is never written on the human's behalf.
There is no other place for a question — no plan file, no `plans/`, `gates/`,
or `decisions/` folder; `check` reports them.

Ask when ambiguity affects artifact quality, on architectural trade-offs, and on
scope decisions. Do not ask what the canonical artifacts already answer, what a
prior stage settled, or anything about style a template already fixes.

## Replying in chat

Every reply has the shape §8.6 gives it:

1. **Overview** — a sentence or two on what happened and what changed: each
   changed file by its path, with one line on what it now says.
2. **Detail.** When the turn stops for someone to confirm a table — a plan —
   the Detail is that table, copied whole from the record that asks.
3. **Next action** — something concrete to do: "approve the plan above",
   "answer the question on the deposit cut-off". Never a generic offer of help.

Stay under 500 words of prose unless the person asks for a thorough
explanation; a required table (the plan table, the finding table, a §16 plan)
does not count, and a reply over the cap is a writing fix, never a finding. Mix
Vietnamese and English the way the person does, never translate a technical
term, and follow `.aidlc-pkg/core/guide/writing-style.md`. A `vi` document
written or edited in the run gets its self-edit pass.

The acting role reading the reply, resolved as §9.3 orders it, decides which
identifiers it shows:

- to a PO/PM, name an item by its short name first; its document code
  (`EPIC-01`, `REQ-03`, `US-02`) or record ID (`APPR-…`, `INT-…`) may follow in
  parentheses — "the biometric-login story (US-004)". A bare code standing in
  for the name is not allowed. A code inside a file path in backticks stays;
- a commit hash goes only in a reply to a Dev or a Tech Lead;
- while the acting role is unresolved (§9.3), leave document codes, record IDs
  and commit hashes all out.

Records keep every identifier verbatim; this decides only what a reply shows.

## Resuming

`project-hub/overview/state.md` is a regenerated view: read it to resume,
rebuild it whole from the records when it is stale, and never write a fact into
it that the records do not hold. On resume, do not replay onboarding,
re-detect the workspace, or repeat the orientation message — report where the
work stands and the next action, then continue.
