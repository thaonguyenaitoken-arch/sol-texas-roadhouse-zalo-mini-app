---
name: aidlc-status
description: Report where an AI-DLC project stands, in the view of the role reading it, the reader found from the git account. Use when the user asks what the status is, where the project is, what is blocked, what is waiting for approval, what changed, what the last check found, what a role has to do (status pm, po, ba, da, designer, tl, dev, qa), or what the AI cost so far. Read-only: rebuilds the derived state.md and writes nothing canonical.
---

# AI-DLC status

Read-only with respect to project artifacts, worktrees, branches, and remote
history. Fetching remote refs is permitted; checkout and merge are not. When a
refresh is unavailable, report the exact local snapshot time instead of implying
freshness. Every status it reports is read from the Hub (§8.2).

## The reply

A turn that reports does these steps in this order, each finished before the
next:

1. Open `.aidlc-pkg/core/guide/status-by-role.md` and read it whole in this
   run.
2. Read the clock with `date '+%d/%m/%Y %H:%M'`: line 1's snapshot time, and
   the date every overdue count runs to.
3. Rebuild the views of *The view it leaves behind* — `overview/state.md` and
   `overview/cost-summary.md` on every such turn — then list
   `project-hub/overview/` and check both are there. The reply links
   `cost-summary.md`; a link to a view this step did not write points nowhere.
4. Build the reply in that shape — its first two lines, its headings, its
   column headers, its last `### Việc cần làm` table and its `→ Gợi ý ngay:`
   line, literal in every reply language — never from memory or from an
   earlier reply.
5. Write the cache (*Write the cache as the run's last step*).

A turn that asks, or that answers a wrong role, does none of these.

In a status reply that file decides identifiers: document codes and record IDs
stand bare in a cell or a sentence, linked only where that file shows a link,
and a seven-character commit pins a source, for every role. The views and the
cache the run rebuilds or writes are not named in the reply: nothing follows
the `→ Gợi ý ngay:` line.

## Who is reading

The person types only `/aidlc-status`, perhaps with a view. Find who they
are and which view they want before reporting anything, and ask only what
nothing answers.

**1. The person.** Read `git -C project-hub config user.email` and
`git -C project-hub config user.name`, and match them against
`project-hub/team.md` at the head, in this order:

- the email against the `Git email` cells of the `## Role assignments` table,
  exactly, ignoring case — a cell naming several people holds their emails in
  the same order, joined by ` · `, and the person is the name at the matching
  position of that row's `Person` cell;
- else the name against the `Person` column of `## Roles held per person`, both
  lowered, diacritics dropped (đ as d), commas dropped and word order ignored,
  so `Nguyen, Van A` matches `Nguyễn Văn A`;
- else the `Person:` line of `project-hub/.aidlc/me.md`, when that person is
  still a row of `## Roles held per person`.

One person matched is the person; their roles held and usual acting role are
their row of `## Roles held per person`, whichever table found them. A git
account names a person and proves no approval (§4.6); `status` approves
nothing.

**2. The view.**

| View | Asked as | Given by the role |
|---|---|---|
| PM | `pm` | PO/PM |
| PO | `po` | PO/PM |
| BA | `ba` | BA |
| DA | `da` | DA |
| Designer | `designer` | Designer |
| Tech Lead | `tl` | Tech Lead |
| Dev | `dev` | Dev |
| QA | `qa` | QA |

SA and DevOps/SRE give no view: a person whose roles give none gets the reply
with no section but `### Việc cần làm`, labelled with their role, and is never
asked which view.

- A view named in the request — `/aidlc-status pm`, "status PO",
  "status Tech Lead", in any case or language — when the person's row holds the
  role that gives it. When it does not, the reply is *Wrong role*, below.
- Else the `Status view:` line of `me.md`, when its `Person:` line is the person
  of step 1 and its `Acting role:` line is still among the roles their row
  holds.
- Else the person's one view, when their roles give exactly one.
- Else ask which view.

**Asking.** Ask instead of reporting when step 1 matches no row, or more than
one, or step 2 ends at "ask". The reply is then the question and nothing else:
no heading, no table, no figure. These questions choose what this run shows, so
they stay chat messages and are never interaction records.

- Who: name the git account you read and ask only who they are — "Mình chưa
  thấy tài khoản git `<email>` trong team.md. Bạn là ai trong team?". When
  several rows matched, name only those. Never ask for their role: their roles
  are what `team.md` says.
- Which view: name the person and offer the views their roles give, the view of
  their `Usual acting role` first, as the suggested choice — "Chị B giữ PO/PM:
  chị xem view `pm` (gợi ý) hay `po`?". A usual acting role that gives two
  views (PO/PM) suggests `pm`. Still ask: the suggestion answers nothing until
  the person picks it.

When the person answers, check the answer against `team.md`, then report or
reply in the same turn:

- a name that is a row is the person; a view named in the first request is now
  checked as step 2 says; with no view named and several possible, ask the
  view question once;
- a view picked from the offer is the view;
- a name that is no row gets no status, only this:
  "Mình chưa thấy <tên> trong [team.md](project-hub/team.md), nên chưa báo
  status được. Nhờ PO/PM thêm bạn vào team.md, hoặc chạy
  `/aidlc-onboarding` để tham gia dự án."

**Wrong role.** A person found in `team.md` who names a view whose role their
row does not hold gets no status. The reply is these two lines, filled from
their row, and nothing else:

> Bạn không giữ vai trò <role that gives the view> trong [team.md](project-hub/team.md), nên mình không mở view `<view>`.
> Vai trò của bạn: <roles held, as team.md writes them>. Bạn xem được: `<view>` · `<view>`.

When their roles give no view, the second line ends `Bạn xem được: Việc cần
làm, qua \`/aidlc-status\`.` A PO/PM holder may name `pm` or `po`.

A turn that asks, or that answers a wrong role or an unknown name, writes
nothing — no `me.md` line, no view rebuilt.

**What is cached** is only what the person answered, as the run's last step
below: `- **Person:** <name as team.md writes it>` when they answered who they
are; `- **Person:**`, `- **Acting role:** <role as team.md writes it>` and
`- **Status view:** <view label, as line 1 writes it>` when they picked a view
in answer to the view question — a picked view is kept with the person who
picked it, however step 1 found them. A person found from git, or a view named
in the request, is never cached: git finds them again, and a one-off `pm` does
not change what the next plain `/aidlc-status` shows.

`status` never writes `team.md`. A person found by name whose `Git email` cells
in `## Role assignments` are `—` or missing gets one Low row in
`### Việc cần làm` — add their git email to `team.md` — whose Gợi ý is
`/aidlc-onboarding`.

## Since the last report

The anchor is per person: the line
`- **Last-seen Hub commit:** <sha>` in `project-hub/.aidlc/me.md`, the local,
uncommitted cache of §9.3. The head is the Hub commit this run reports from.
The anchor holds when `git merge-base --is-ancestor <anchor> <head>` succeeds.
With no `me.md`, no such line, or an anchor that does not hold, this is the
first report: mark nothing as new. Otherwise
`git log <anchor>..<head> -- <path>` says what is new:

| Path | New since the last report |
|---|---|
| `team.md` | people who joined, left, or changed role |
| `knowledge-source/`, `requirements/prd.md` | source documents and `PRD-NN` blocks, new or changed |
| `.aidlc/audit/approvals/` | approvals |
| `.aidlc/audit/interactions/` | gate requests answered, returned ones included |
| `.aidlc/audit/events/` | activation events |

Each new fact appears only in the view that owns it: team changes in the PM's
`#### Đội ngũ`; source documents, `PRD-NN` blocks, approvals and returned gate
requests in the BA's tables, a metric spec's in the DA's; activations in the
PO's release sentence and as `release` in the PO, PM and Dev views.

**An approved body that changed.** For every document whose header cites
`Approved: APPR-NNNN`, compare its body with the body of the blob that record
cites, as `aidlc-check` step 7 does. A difference is a `High` to-do row in
the view of the role that approved it (the record's acting role): the document,
the commit that changed the body, and who made it from what source, suggesting
`aidlc-next` to approve the current body or restore the approved one. The
PM and Tech Lead views also list every interaction record in which someone chose
to continue on an unapproved body (§8.3): document, commit, respondent · acting
role, `INT-NN`. Both stay until the body is approved again or restored.

**A release is reported once.** An item is `release` when an activation event
(`Type: Activate`) covering its work item was added between anchor and head —
the work item and its stories; in every later report it is `done`. On a first
report only the newest activation's items are `release`.

**The store's freshness**, in the Tech Lead and PM views: one line, where
`status-by-role.md` places it. A production deployment makes the store stale:
read the external deployment references
(`01-audit-records/external-deployment-ref.md`) under `.aidlc/audit/events/`
whose `Environment` is `production`, whatever their `Outcome` — a release, a
superseding release or a rollback. Per repository, compare the commit that the
newest such reference gives for it in `Deployed composition` with that
repository's `Commit` in the Freshness table (`Repo | PROD ref | Commit |
Checked on`) of `project-hub/project-context/index.md`. A difference makes the
store stale for that repository, the same fact `aidlc-check` reports as
`CONTEXT_STORE_STALE`; the line then names the Tech Lead's next step, an update
with `/aidlc-context`, store folder
`project-hub/project-context`. A production deployment reference with no
`project-context/index.md` is stale too, and the next step is to build the
store for the first time. A Hub with no store and no production deployment
says so in that line.

**A release waiting for production.** In the PM, Tech Lead and DevOps/SRE
views, each activation event (`Type: Activate`) that no production external
deployment reference cites in `Scope` or `Context refs` is a to-do row, with
the days since the activation, until such a reference exists
(`status-by-role.md` gives the row). It is not a finding: a release not yet
deployed is valid.

**Write the cache as the run's last step**, after the reply is built. A run
that reported does every step below that applies; one skipped makes the next
run ask again or report old facts as new:

1. Make sure the file `git -C project-hub rev-parse --git-path info/exclude`
   prints holds the line `**/.aidlc/me.md`, and append it when absent: that
   file is local to this clone and never committed.
2. Write the head to the `- **Last-seen Hub commit:**` line.
3. When the person's message in this turn answered the view question,
   write `- **Person:**`, `- **Acting role:**` and `- **Status view:**`; when
   it answered only the who question, `- **Person:**` (*What is cached*). Read
   `me.md` back and check the lines are there.

Replace each line in place, leave every other line of `me.md` as it is, and
create the file with only these lines when there is none. `me.md` is a
rebuildable local cache and not a project artifact, so this is not a canonical
write and is never committed. Where `git ls-files` shows `me.md` already
tracked, the exclude cannot hide it: say so in a Low row and leave the index
alone.

## The view it leaves behind

Before the reply is composed (*The reply*, step 3), `status` rebuilds
`project-hub/overview/state.md` whole from the records, in the shape of
`09-derived/state.md`: `Rebuilt from: <hub commit SHA>`, the overview, active
work, pending approvals · blockers · impacts, and recommended actions. In the
same run it rebuilds, from the `.aidlc/audit/stage-cost/` records,
`overview/cost-summary.md` for the PM and `overview/member-usage.md` for
management, in the shapes of `09-derived/cost-summary.md` and
`09-derived/member-usage.md`.

Always rebuild the cost summary, even with no records, and show its coverage
panel and exclusions. A figure that no stage-cost record holds reads
`Open — pending: <why>` — never a number copied from the template and never an
estimate — so a Hub with no records has `0` records and `Open — pending` in
every figure. Keep the four token classes apart unless a price table gives
money, never one lumped total; before writing a per-slice table, check that its
rows add up, class by class, to all of the slice's records. Figures use
provider-reported transcript tokens when available; attribution to a stage is
best-effort and money is not billed (§15.2). Cost is recorded, never gated:
these views inform and never block a gate.

It reports every view `check` marked `VIEW_STALE`. Each view is a reading
surface and never authority; where two records disagree it reports the conflict
as a finding instead of choosing a side. The tables this skill requires do not
count toward the §8.6 word cap. Viewing status never produces a canonical write.

## Invariants

Rule 0 — evidence or ask. Never infer the project, the acting role, the Hub, or
the role of a folder from a folder name, from directory contents, or from the
presence of a `.git` directory.

Read the installed identity — `project-hub/project.md`,
`.aidlc-pkg/release-manifest.json` and
`.aidlc-pkg/adapters/<adapter_id>/manifest.json` (your host's: `claude-code` or `antigravity`) — before host-specific work. An
installed file whose SHA-256 differs from the release manifest is a critical
finding — except a target the last operation's `plan.md` kept as `Preserve`,
which is the project's own file — reported loudly with its repair (`aidlc-bootstrap`), without stopping
the work that was asked for.

No install, repair, upgrade, move, or delete occurs before the human approves
the plan they were shown — one `plan.md`, read in full, approved in their own
words. Approval is never inferred from the request that produced the plan.

**No finding blocks the work.** A detector reports what it found, what would
fix it, and in what order, and the work continues. Release verification,
plan approval, protected paths, topology corruption and the audit chain
are reported first and loudest; they are still reports, and the human decides
what to do about them.

The canonical rules are in `.aidlc-pkg/core/`. This skill routes; it does not
restate them.

**Where the templates are.** Every template is read from
`.aidlc-pkg/core/templates/<group>/<name>.md` — the installed package, never
the Hub. A template path named in this skill (`09-derived/state.md`) is
relative to that root; the template's own `Lives at` line gives where the file
written from it lands in the Hub.

## Replying in chat

A status reply follows `status-by-role.md`; a question or a refusal follows
*Who is reading*. Any other reply — a free question about status — has the
§8.6 shape: an overview, the detail, and one concrete next action, under 500
words of prose. Mix Vietnamese and English the way the person does, never
translate a technical term, and follow `.aidlc-pkg/core/guide/writing-style.md`.
Records keep every identifier verbatim; the shape file decides only what a
reply shows (§8.2).

## Resuming

`project-hub/overview/state.md` is a regenerated view: read it to resume,
rebuild it whole from the records when it is stale, and never write a fact into
it that the records do not hold. On resume, do not replay onboarding,
re-detect the workspace, or repeat the orientation message — report where the
work stands and the next action, then continue.
