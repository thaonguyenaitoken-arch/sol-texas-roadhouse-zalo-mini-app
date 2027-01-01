---
name: aidlc-next
description: Do the next piece of AI-DLC work, including writing any Hub document. Use when the user asks for a project document to be written, drafted, or revised from the project's sources or a template (requirements, business or system rules, a BPMN process, a design, a plan, a record), asks what to do next, says continue, picks an action from status, requests a specific stage or micro-DLC capability, has just answered a question or taken a decision that must be recorded and carried through, asks what should be archived, or names a bug to fix (`BUG-NN`, "fix bug", "sửa bug").
---

# AI-DLC next

Resolve the highest-priority eligible action and show the alternatives; never
present one option as the only one.

## Sequence

1. Confirm identity and acting role as `status` does (§8.2): read
   `git -C project-hub config user.email` and `user.name`, and match them in
   `project-hub/team.md` — the email against the `Git email` cells of
   `## Role assignments`, ignoring case; else the name against the `Person`
   column of `## Roles held per person`, ignoring case, diacritics (đ as d),
   commas and word order; else the `Person:` line of
   `project-hub/.aidlc/me.md`, when that person is still a row of that table.
   Never take identity from the AI account running you. The acting role is the
   row's `Usual acting role`; ask when no row matches, or when the row holds
   several roles and the request does not decide.
2. Fetch and reconcile the Hub and every affected component revision, and
   rebuild the work item's context view at
   `project-hub/.aidlc/derived/context/<id>.md` from the canonical artifacts,
   never from conversational memory.
3. Protect unrelated local changes.
4. Compare every approved document the work relies on with its approval (*An
   approved parent is compared before you build on it*, in
   `references/writing-artifacts.md`) before anything else is asked or planned. A difference makes two
   records — a question to the document's authority, left Open, and the
   reader's decision about their own work — and nothing after this step runs
   until the reader has decided. Then ask the other applicable questions as
   interaction records, and write the answers into them. For a new
   requirements, design or contract document, or a large change to one, the
   questions, and the understanding you say back before step 5, follow
   `references/agree-and-review.md`.
   **At S10b, or whenever test cases are to be written,** read
   `references/test-cases.md` first: with no `## Test types` table in `quality-policy.md`,
   draft it, ask the SA, and write no `design.md` or `test-case.md` until
   their yes; at S10b write Dev-owned cases only; build no test code for a
   QA-owned case before Dev completed, even when asked. A case that fails
   because of the product, not the environment, is a bug: if a person reports
   it, record it through `aidlc-bug`; if only you found it, end the reply with
   `/aidlc-bug TC-NN`.
5. **Present the plan and wait.** Before any further write, show one plan: a
   sentence on what this run will do — for a document
   `references/agree-and-review.md` covers, also which review it will get, a
   fresh agent or you alone — then a table — file · action · why — of
   every file it will write: the stage's documents and code, `work-log.md`,
   the stage-cost record, `overview/cost-summary.md`, the change-log row, any
   `project-context/issues.md` row (§8.6). Write nothing until the person explicitly says to go ahead. Silence
   is not a go-ahead, nor is a question back: answer it and wait again. An
   answer to a question about the content is not a go-ahead either. A clear
   go-ahead already in the request — "làm luôn", "không cần hỏi", "go ahead
   without asking" — lets you skip the plan: write, and name every file you
   wrote in the reply's overview. A go-ahead given in the request never skips a
   critical question (`references/agree-and-review.md`): while one is open, show
   the open ones once and ask whether to leave them open. One plan and one
   go-ahead cover the run. The
   writes of steps 2 and 4 come before the plan and are not in it. This plan is
   a chat message, not an interaction record or an approval, and never stands
   in for the approved `plan.md` an install, repair or upgrade needs (§5.4,
   §16).
6. Execute the stage's work, then verify it. A document
   `references/agree-and-review.md` covers is reviewed there in two roles before
   step 9. Every Hub commit carries
   `AI-DLC-Agent: <adapter_id>` of your host (`claude-code` or `antigravity`) in its
   trailer block (§13.1, *Invariants*).
   Immediately before writing each new document, open its template again and
   take its headings and title line from it — not from the plan, an earlier
   turn, or an older document of the same kind (§11.11). For a delivery stage,
   log the work in waves in the dossier's `work-log.md`, one row per wave
   (what it covers, its status).
7. **Record what the stage cost and refresh the usage panel — always, before
   the turn ends** (*Recording cost* (`references/cost.md`)). The kernel requires both even when a
   direct authoring request bypasses this sequence. This is a completion check,
   not a human gate.
8. **After a delivery test passes, update the change log** (`references/change-log.md`).
9. Present the next human gate.

## Where the work is

This file holds what every run does. The work itself is in `references/`, one
file per kind of work. Before step 5, read in full each file whose row matches
the run; a run usually needs two or three. Never plan or write from memory of a
file you have not read in this session.

| When the run… | Read |
|---|---|
| chooses the action itself (a bare "next" or "continue", a pick from `status`) | `references/proposals.md` |
| writes or revises any Hub document | `references/writing-artifacts.md` |
| writes a new document under `requirements/`, `design/` or `contracts/`, or makes a large change to one, a dossier's copy or draft of one included | `references/agree-and-review.md` |
| follows an interaction record that became `Answered`, or a new approval | `references/after-decision.md` |
| edits an approved document, or a delivery test has passed | `references/change-log.md` |
| reaches step 7 — every run | `references/cost.md` |
| writes a requirement, business rule, design, contract, data model or UI/UX document; runs S3; finds the store wrong | `references/store.md` |
| writes business rules, system rules, stories, use cases or acceptance criteria (S4, S5) | `references/requirements.md` |
| draws, changes or checks the to-be process, `requirements/process/*.bpmn` | `references/process.md`, then `references/bpmn-rules.md`; the scripts are in `scripts/` |
| presents a gate, or finds the next action blocked | `references/gates.md` |
| writes an activation event, or records a production deployment | `references/release.md` |
| runs S7 where the scope has UI | `references/design-system.md` |
| runs S10b, or writes, reviews or runs test cases | `references/test-cases.md` |
| acts as DA, or touches a `MET-NN` | `references/metric-specs.md` |
| names a bug, `BUG-NN` | `references/bug.md` |

## Boundaries

A requested micro-DLC capability still requires its prerequisites: missing
parent artifacts and gates are prepared, presented and approved, never
bypassed because the user asked for the child directly.

## Invariants

Rule 0 — evidence or ask. Never infer the project, the acting role, the Hub, or
a folder's role from a folder name, directory contents, or a `.git` directory.

Read `project-hub/project.md` and `.aidlc-pkg/adapters/<adapter_id>/manifest.json` (your host's: `claude-code` or `antigravity`)
before host-specific work. A digest mismatch, a release that failed verification,
or an unverified release is reported loudly as a critical finding with its
repair, without stopping the requested work.

No install, repair, upgrade, adapter change, move or delete happens before the
human approves the `plan.md` they were shown, read in full, in their own words;
approval is never inferred from the request that produced the plan.

**No finding blocks the work.** A detector reports what it found, what would
fix it, and in what order, and the work continues. Release verification,
plan approval, protected paths, topology corruption and the audit chain
are reported first and loudest; the human decides. This is not a licence to
write without permission: in `aidlc-next`, step 5 shows one plan of every file
the run will write, and nothing is written until the person says go ahead,
unless the request already says so (§5.4).

**Every Hub commit says an agent made it.** Every commit in `project-hub/` — a
record, an approval, a reservation, a document edit — carries
`AI-DLC-Agent: <adapter_id>` (the `adapter_id` of the manifest above: `claude-code` or
`antigravity`) in the
message's last paragraph with any other trailer the host adds, no blank line
between them, since git reads only the last paragraph as trailers (§13.1):

```text
<subject>

<body>

AI-DLC-Agent: <adapter_id>
Co-Authored-By: <the host's own line, if it adds one>
```

It is attribution, not identity: only a signature proves who committed.

The canonical rules are in `.aidlc-pkg/core/`; this skill routes and does not
restate them. Templates are read from
`.aidlc-pkg/core/templates/<group>/<name>.md`; every template path in this skill
(`01-audit-records/interaction.md`, `_meta/COVERAGE.md`) is relative to that
root, never to the Hub — `project-hub/01-audit-records/` is not in the §10.2
tree. A file written from a template lands where its `Lives at` line says.

## Asking the human

Ask in chat or through the host's question prompt, but never let an actionable
question and its answer live only in the conversation. First write it as an
interaction record — `Kind: question`, `Status: Open`, from
`01-audit-records/interaction.md`, under an `INT-NNNN` reserved in
`registry.md` — into `project-hub/.aidlc/audit/interactions/<yyyy-mm>/` (the
month of its `Timestamp:`), then ask. Write the answer into the record in the
person's exact words, with respondent, acting role and time, and set
`Status: Answered` **before acting on it**. A question for someone outside
`team.md` is the same record with `Owner outside the team`, `Channel`,
`Sent on`, `Needed by` and `External reference` filled; its respondent is the
`team.md` role who brings the answer in. Until the answer, stop only the action
that waits on it. If the session ends first, the open record remains:

```markdown
# Interaction — {what needs deciding, in plain words}

## Context
{what is being worked on; what was found, and where; why a person is needed
now; what waits on the answer and what does not}

## Question
{one decision, in one sentence}

## Options shown
1. {concrete option — what it means in practice · what follows from it}
2. {concrete option — what it means in practice · what follows from it}
3. Other (describe)

## Agent recommendation
{which option, and why — and what it rests on: project evidence, external
research with its sources, or neither}
```

**Unsure what to recommend?** Do not invent options or a preference. Ask, in
one short message naming what you are unsure of and what you would look for,
whether you may search the internet — with generic terms only: no project
name, customer or personal data, internal system name, code, or credential.
With permission, cite source, title and date, labelled external practice,
which never outranks the project's constraints. Without it, say the
recommendation is uncertain and why, and give the options without a
preference.

**Record or message.** A question is a record when its answer changes what the
project records — a decision, approval, clarification, scope or plan choice —
and a chat message when it only chooses what you do next ("shall I run
`check`?", "may I search?", "may I edit these files?"). A bootstrap plan
approval goes into its `plan.md` only. When the person asks *you* to recommend
on a decision no record has closed, write the record with options,
recommendation and `Rests on:` before answering, answer in chat with the same
text, and record their choice; a recommendation only in chat becomes
`DECISION_IN_PROSE` once acted on.

**The question stands on its own**: a title saying what needs deciding, short
context, one question, concrete options ("Use PostgreSQL", not "Use a
database") each saying what follows, and your recommendation. Explain every
ID, abbreviation and term at first use, in the respondent's language. The chat
question is this same text, never a bare one-liner; someone opening only the
record weeks later can tell what was asked and why. One question per record.
While open, its `## Answer` section is absent, and it is never written on the
human's behalf. No other place holds a question — no plan file, no `plans/`,
`gates/` or `decisions/` folder; `check` reports them.

Ask when ambiguity affects artifact quality, on architectural trade-offs, and
on scope. Never ask what canonical artifacts or a prior stage already settled,
or style a template fixes.

## Replying in chat

Every reply has the shape §8.6 gives it:

1. **Overview** — what happened and what changed: each changed file by path,
   with one line on what it now says.
2. **Detail.** When the turn stops for someone to confirm a table — the
   test-types draft, a plan — the Detail is that table copied whole from the
   record: every row, every column.
3. **Next action** — something concrete to do ("approve the plan above",
   "answer the question on the deposit cut-off"), never a generic offer of
   help.

Stay under 500 words of prose unless asked for depth; a table the
specification requires in full (the plan table, the finding table, a §16 plan,
the test-types draft) does not count, and an overlong reply is a writing fix,
never a finding. Mix Vietnamese and English as the person does; never
translate a technical term. Follow the register of
`.aidlc-pkg/core/guide/writing-style.md`: no opener announcing what follows
("Dưới đây là…"), no filler connective.

The acting role, resolved as §9.3 orders it, decides which identifiers a reply
shows:

- to a PO/PM, an item's short name first, its document code or record ID
  optionally after in parentheses — "the biometric-login story (US-004)"; never
  a bare code for the name. A code inside a backticked file path
  (`requirements/user-stories/US-004.md`) stays;
- a commit hash only to a Dev or Tech Lead;
- with the acting role unresolved, no document codes, record IDs or commit
  hashes.

Records keep every identifier verbatim. A `status` reply follows its own shape
file (§8.2).

## Resuming

`project-hub/overview/state.md` is a regenerated view: read it to resume,
rebuild it whole from the records when stale, and never write into it a fact
the records do not hold. On resume, do not replay onboarding, re-detect the
workspace, or repeat the orientation message — report where the work stands
and the next action, then continue.
