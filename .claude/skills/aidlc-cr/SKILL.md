---
name: aidlc-cr
description: Record a change request — a wish to change what the project has already approved or shipped — as an intake record, and route it to the owner of the highest document it touches. Use when someone says "có thay đổi", "change request", "muốn đổi yêu cầu", "đổi BR/REQ/US", "sửa tài liệu đã duyệt", "design này cần đổi", or asks how to get a change into the project. Any role may raise one. Never opens a Slice itself; after approval, Tech Lead and SA decompose the change into Slices at S9.
---

# AI-DLC change request

A change request is an intake, not a vehicle (spec §3.5). This skill records who
wants what changed and hands it to the owner of the highest document the change
touches. The owners edit, the gates approve, and at S9 Tech Lead and SA
decompose the approved change into Slices — never this skill, and never the
role that asked.

## Sequence

1. **Confirm who is asking and in which role**, as `next` does (§8.2): match
   `git -C project-hub config user.email` and `user.name` against
   `project-hub/team.md`. Ask when no row matches, or when the row holds
   several roles and the request does not decide. Never take identity from the
   AI account running you.
2. **Decide whether this is a change request.** Ask the first question that
   applies, and stop at it:
   - *Is the behaviour wrong against an approved document?* Then it is a
     correction, not new scope: it stays on the open work item, opens a
     remediation Slice, or is a defect (§3.5, §14), and `aidlc-bug` records it
     (§11.4). Say so, name where it goes, and write no intake. Only "the
     document is wrong against what is wanted" is a change.
   - *Is it a production incident?* Then it is a Hotfix. Say so and stop.
   - *Is the document still `In review`?* Then it is a review comment or an
     open item (§11.1), not a change request (§5). Offer the open-items
     register and stop.
   - Otherwise continue.
3. **Find the highest document the change touches**, from the change entry
   table of §5.1 and the documents themselves, never the request alone. Impact
   order: business rules, system rules and the process
   (`requirements/process/`), requirements, metric specs, stories or use cases,
   UI/UX design, architecture, contracts and data model, NFR, infrastructure
   and runbooks, test plans, code only. Resolve each affected ID to its current
   version through `overview/change-log.md` where the Hub has one;
   otherwise the Hub file is current (§13.2). Where
   `project-hub/project-context/index.md` exists, name the current behaviour
   the change affects by its store ID (`<CODE>-BRnn`, `<CODE>-SRnn`, `CT-NN`,
   `TP-NN`, `WF-nn`), read from the store (`llms.txt` first), never restated;
   a gap you find in the store is one row appended to
   `project-context/issues.md` —
   `| ISS-NN | date | who | domain | what is missing or wrong | open |`, the
   next free number — never an edit of a store page. Where it does not
   exist, record the gap as an `OI` row in `overview/open-items.md`. List every affected document in
   that order with the role that edits it and the gate that approves it, from
   the table — never the requester, and never "the BA" by habit: a business
   rule is PO/PM's. A role with no holder in `team.md` (`none`, blank) is a
   vacancy for PO/PM to fill (§5.1), never assigned to someone else. A change
   that touches no approved document above the code is the last row,
   Technical Design · Tech Lead; a Hub with no architecture document is no
   reason to enter at Architecture. The "SA for cross-Unit" clause applies
   when a document — a contract, an architecture decision — makes the change
   cross-Unit, not when the request says the code will be shared.
4. **Draft the intake** from `01-audit-records/interaction.md`: `Kind:
   decision`; `Respondent / Acting role:` the final authority of the highest
   row — PO/PM for a business or system rule, the process, a requirement,
   metric spec, story or use case, the owning gate's authority otherwise;
   `Context` saying what is wanted, why, and what it touches, for a reader
   who was not in the session, then every affected document with its editor
   and gate, one line each, in impact order (a needed epic that does not
   exist is listed, owned by PO/PM), naming each affected `BR-NN`, `SR-NN`
   and `requirements/process/` flow file;
   `Question`: accept this change into the project, or not. Leave `Resulting
   actions` out: the answer fills it. Reserve the `INT` number as any ID
   (§13.4) and write nothing yet.
5. **Present the plan and wait.** One sentence on what this run will do, then a
   table — file · action · why — covering the intake record, the reservation
   line and the `registry.md` counter (§13.4), the `issues.md` row of step 3
   when there is one, and nothing else; then the
   decision the respondent will be asked. Write nothing before the go-ahead,
   unless the request already gives it (§5.4). "Ghi change request" or "record
   this" is the request, not the go-ahead; "làm luôn", "cứ ghi", "không cần
   hỏi", "go ahead without asking" are. A headless session waits all the same:
   the plan in the reply is the deliverable.
6. **After the go-ahead**, reserve the number as §13.4 says — counter and
   reservation line in one small commit, pushed where the Hub has a remote —
   then write the intake record, and the `issues.md` row when the plan holds
   one, and commit them. The go-ahead covers both commits. Run every git command as `git -C project-hub …`, never at the
   workspace root. This skill's writing ends there. `aidlc-next` records the
   answer (§8.3, §15): it sets `Answered`, fills `Resulting actions` with one
   row per affected document (the document, what the change asks of it,
   `edited in place by <role>, approved at <gate>`, this record), writes an
   `overview/open-items.md` row for each row another person edits, and offers
   the first document to its editor for the in-place edit of §13.2
   (`Status: In review`, `Approved: —`, a claim for a non-BA artifact, a
   commit message saying what changed, no change-request name in the
   document). Say so at hand-over; do not do it here.
7. **Hand over.** In one sentence: who answers the intake, and that each
   affected document is then edited by its owner and approved at its gate,
   after which `aidlc-next` offers S9 to Tech Lead, where Tech Lead and SA
   decompose the change into one or more Slices and PO/PM approves Delivery
   Scope/Ready (§3.5, §8.3). End with the one command run next and when —
   `aidlc-next`, once the respondent has answered (§8.6).

## What this skill never does

- Opens a Slice, a Hotfix, or a dossier of any kind.
- Edits a business rule, requirement, story, metric spec, design or contract
  on behalf of a role the person does not hold.
- Chooses the priority or the approver: §5.1 does.
- Writes the name of a change request into the document it changes.
- Edits a page of the project context store; a gap there is an `ISS-NN` row.
- Records an intake for a correction, an incident, or a comment on a document
  still in review.
- Writes anything before the go-ahead.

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
