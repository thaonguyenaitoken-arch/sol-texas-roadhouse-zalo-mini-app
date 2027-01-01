---
name: aidlc-bug
description: Record a bug — behaviour that is wrong against a document the project has already approved — as one BUG-NN file under delivery/bug/ and trace it to the documents it violates. Use when someone says "có bug", "báo lỗi", "log bug", "lỗi E2E", "CI fail", "test fail", "cảnh báo production", or reports something that does not work as the story says. Any role may raise one. No approver: the Tech Lead sees it in status. Records only — the root cause and the fix are `aidlc-next BUG-NN`. Never opens a Slice or a Hotfix, and never edits an approved document.
---

# AI-DLC bug

A bug is a record, not a vehicle (spec §11.4). This skill writes one file per
bug, `project-hub/delivery/bug/BUG-NN.md`, from `05-work-item/bug.md`: what was
seen, which approved document it violates, and which work item will carry the
fix. It does not look for the cause and does not fix: a Dev runs
`aidlc-next BUG-NN`, which finds the root cause through the 5 Whys, shows it
with the fix plan, and fixes on the Dev's go-ahead. A bug changes no approved
document, so it has no gate and no approver; the Tech Lead is informed, never
asked.

## Sequence

1. **Confirm who is reporting and in which role**, as `next` does (§8.2): match
   `git -C project-hub config user.email` and `user.name` against
   `project-hub/team.md`; ask when no row matches. Never take identity from the
   AI account running you. Any role may report a bug.
2. **Decide whether this is a bug.** Ask the first question that applies, and
   stop at it:
   - *Is the document wrong against what is wanted, rather than the behaviour
     wrong against the document?* Then it is a change request: say so, point to
     `aidlc-cr`, and write nothing.
   - *Is the document it would be measured against still `In review`, or not
     written?* Then no approved behaviour is violated: it is a review comment
     or an open item (§11.1). Say so and stop.
   - Otherwise it is a bug. A production incident is a bug too; its fix rides
     a Hotfix (§3.5), which this skill does not open.
3. **Trace it in the Hub, never from the report alone.** Open the documents the
   behaviour violates — the `REQ`, the story or use case and its acceptance
   criterion (`AC-NN`), the `BR` or `SR` (and its case `Cn`) the criterion
   applies, an `NFR` threshold, a `MET` validation check — and read
   each one's approval from its header: these are the record's `Parents:`, each
   written like `REQ-04 @ APPR-12`. A contract, design or data model whose
   violation depends on the cause goes under Trace `Design:`; the root-cause
   analysis of `aidlc-next BUG-NN` decides it. Resolve each ID to its current
   version through `overview/change-log.md` where the Hub has one.
   Where `project-hub/project-context/index.md` exists and the record names
   current behaviour on PROD, cite its store ID (`<CODE>-BRnn`,
   `<CODE>-SRnn`, `CT-NN`, `TP-NN`, `WF-nn`) from the store (`llms.txt`
   first) instead of restating it; a gap you find in the store is one row
   appended to `project-context/issues.md` —
   `| ISS-NN | date | who | domain | what is missing or wrong | open |`, the
   next free number — never an edit of a store page. Where it does not
   exist, record the gap as an `OI` row in `overview/open-items.md`.
   Find the work item that will carry the fix (§3.5, §14), the first that
   applies: a production incident is a Hotfix, opened by the Tech Lead;
   otherwise the open work item whose scope holds the code; otherwise, once
   its Slices are done, a remediation Slice the Tech Lead opens at S9. Name it,
   or say it is still to be opened and by whom; never open it. Cite only IDs
   you read in this session; none is `—`.
4. **Present the plan and wait.** One sentence on what this run will do, then a
   table — file · action · why — covering the bug file, the reservation line
   and the `registry.md` counter it advances (§13.4), the `verification.md`
   result when step 5 writes one, and the `issues.md` row of step 3 when there
   is one. Write nothing before the go-ahead, unless the
   request already gives it (§5.4). "Log bug giúp tôi" is the request, not the
   go-ahead; "làm luôn", "cứ ghi", "go ahead" are. A headless session whose
   request carries no go-ahead waits all the same: the plan in the reply is
   the deliverable.
5. **After the go-ahead, write the record.** Reserve `BUG-NN` as §13.4 says —
   counter and reservation line in one small commit, pushed where the Hub has
   a remote; where the counter table has no `BUG` row, that commit adds one.
   Then write `delivery/bug/BUG-NN.md` with `Status: Open`, creating
   `delivery/bug/` if absent, and the `issues.md` row when the plan holds
   one, and commit them. The reservation is part of
   writing the record: "đừng sửa tài liệu khác" or "don't touch other
   documents" never covers `registry.md` or the reservation log, and a bug
   whose number was not reserved first is not written (§13.4). Run every git
   command as `git -C project-hub …`; the go-ahead covers these commits.
   - Fill every field; an unknown is `Open — pending <role>` with nothing after
     it — a note goes in the body or `## Open items` (§10.3).
   - `Date:` is the machine clock with its real UTC offset: run
     `date '+%Y-%m-%dT%H:%M:%S%:z'` right before writing and copy what it
     prints exactly, the offset with its colon — never a rounded or remembered
     time, never a time from the report. Write the file
     with your file-writing tool, not a shell heredoc.
   - `Verified against:` is the build or commit the reporter tested, or
     `Open — pending QA`.
   - `Owner:` is the Dev named in the `## Assignment` of the work item that
     carries the fix; while that item is still to be opened or names nobody,
     `Open — pending Dev` — any Dev takes it by running `aidlc-next BUG-NN`.
   - Root cause is left as the template says for a record not yet
     investigated: `RCA status: Chưa điều tra`, no Whys, no guessed cause
     anywhere, Impact included. Execution plan and every Resolution field read
     `Open — pending aidlc-next BUG-NN` (`—` for Commit, Files changed,
     Verified by, Closed on, Cancelled because).
   - **When the bug is a failing test case the reporter ran** — `TC:` names a
     `TC-NN` — write that case's result in the work item's `verification.md`
     § Commands run and observed results, in the same commit as the bug file:
     `Fail — <what the reporter saw> (BUG-NN)`. It is the reporter's observed
     result, recorded, not claimed; a Command or Evidence cell the report does
     not give stays as it is or reads `Open — pending QA`.
6. **Hand over**, in this order: one sentence on where the bug stands; that any
   Dev sees it in `aidlc-status dev` and the Tech Lead in `aidlc-status tl`;
   every step a person takes that is not a command, such as a log to attach.
   The last line is the one command run next, by whom: the Owner's — or, with
   no Owner, any Dev's — `/aidlc-next BUG-NN`, which finds the cause and
   proposes the fix (§8.6). A reply that only shows the plan ends with the
   go-ahead it waits for and nothing after it — no command, and no `BUG-NN`:
   the bug has no number yet.

## What this skill never does

- Edits a requirement, story, business rule, design or contract: a bug that
  needs one changed is a change request.
- Edits a page of the project context store; a gap there is an `ISS-NN` row.
- Opens a Slice, a Hotfix, or a dossier of any kind.
- Looks for the cause, writes a cause, or fixes code: that is
  `aidlc-next BUG-NN`.
- Asks anyone to approve the bug: it has no gate.
- Writes an ID it did not read, or anything before the go-ahead.

## Invariants

Rule 0 — evidence or ask. Never infer the project, the acting role, the Hub, or
the role of a folder from a folder name, directory contents, or a `.git`
directory.

Read the installed identity at `project-hub/project.md` and the adapter
manifest `.aidlc-pkg/adapters/<adapter_id>/manifest.json` (your host's: `claude-code` or `antigravity`) before host-specific
work. A digest mismatch, a release that failed verification, or an unverified
release is a critical finding: report it loudly with its repair, and do not
stop the work that was asked for.

No install, repair, upgrade, adapter change, move, or delete write occurs
before the human approves the plan they were shown — one `plan.md`, read in
full, approved in their own words, never inferred from the request.

**No finding blocks the work.** Report what was found, what would fix it, and
in what order, and continue. Release verification, plan approval,
protected paths, topology corruption and the audit chain are reported first
and loudest; the human decides. This is not permission to write: show one plan
of every file the run will write, and write nothing in it until the person
says to go ahead, unless the request already says so (§5.4).

**Every Hub commit says an agent made it.** A commit in `project-hub/` carries
the trailer `AI-DLC-Agent: <adapter_id>`, your host's manifest's `adapter_id` (`claude-code` or `antigravity`), in the
message's last paragraph with every other trailer the host adds — no blank
line between them, because git reads only the last paragraph as trailers
(§13.1):

```text
<subject>

<body>

AI-DLC-Agent: <adapter_id>
Co-Authored-By: <the host's own line, if it adds one>
```

It is attribution, not identity: only a signature proves who committed.

The canonical rules are in `.aidlc-pkg/core/`; this skill routes and does not
restate them. Every template path in this skill (`01-audit-records/interaction.md`,
`_meta/COVERAGE.md`, `09-derived/state.md`) is relative to
`.aidlc-pkg/core/templates/`, never to the Hub; the template's `Lives at` line
says where the file written from it lands.

## Asking the human

Never let an actionable question and its answer live only in the conversation.
First write it as an interaction record — `Kind: question`, `Status: Open`,
from `01-audit-records/interaction.md`, under an `INT-NNNN` reserved in
`registry.md` — into `project-hub/.aidlc/audit/interactions/<yyyy-mm>/`, the
month of its `Timestamp:`; then ask it in chat. Write the answer into the
record in the person's exact words, with respondent, acting role and time, and
set `Status: Answered` **before acting on it**. A question for someone outside
`team.md` also fills `Owner outside the team`, `Channel`, `Sent on`,
`Needed by` and `External reference`; its respondent is the `team.md` role who
brings the answer in. Until the answer comes, continue only work that does not
wait on it.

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

When the evidence does not tell you what to recommend, do not invent a
preference: ask whether you may search the internet, using generic terms only
(no project name, customer or personal data, internal system name, code, or
credential). Cite what you find (source, title, date) as external practice,
below the project's own constraints. Without permission, give the options
without a preference and say why.

A question is a record when its answer changes what the project records — a
decision, an approval, a clarification, a scope or plan choice. It stays a chat
message when it only chooses what you do next ("may I edit these files?"). A
bootstrap plan approval goes into its `plan.md` only. When asked to recommend
on a decision no record has closed, write the record, with `Rests on:`, before
you answer: a recommendation that lives only in chat becomes
`DECISION_IN_PROSE` once somebody acts on it.

Write for a reader who has not seen your working: concrete options ("Use
PostgreSQL", not "Use a database"), every ID and term explained where it first
appears, in the respondent's language (the `COVERAGE.md` row for
`interaction.md`). What you ask in chat is the same text. While the record is
open its `## Answer` section is absent, never written on the human's behalf.
There is no `plans/`, `gates/` or `decisions/` folder for questions; `check`
reports them. Do not ask what the canonical artifacts already answer, what a
prior stage settled, or what a template already fixes.

## Replying in chat

Every reply has the shape §8.6 gives it: **Overview** (what happened, each
changed file by its path with one line on what it now says); **Detail** (a
table someone must confirm, such as a plan, copied whole: every row, every
column); **Next action** (something concrete, such as "approve the plan
above", never a generic offer of help). Stay under 500 words of prose unless
asked for more; a table the specification requires does not count. Mix
Vietnamese and English the way the person does, never translate a technical
term, and follow `.aidlc-pkg/core/guide/writing-style.md`. A `vi` document
written or edited in the run gets its self-edit pass.

The acting role, resolved as §9.3 orders it, decides which identifiers a reply
shows. To a PO/PM, name an item by its short name first, its code or record ID
in parentheses — "the biometric-login story (US-004)"; a code inside a file
path in backticks stays. A commit hash goes only to a Dev or a Tech Lead. While
the acting role is unresolved, leave codes, record IDs and hashes out. Records
keep every identifier verbatim.

## Resuming

`project-hub/overview/state.md` is a regenerated view: read it to resume,
rebuild it whole from the records when stale, and never write into it a fact
the records do not hold. On resume, do not replay onboarding, re-detect the
workspace, or repeat the orientation message — report where the work stands
and the next action, then continue.
