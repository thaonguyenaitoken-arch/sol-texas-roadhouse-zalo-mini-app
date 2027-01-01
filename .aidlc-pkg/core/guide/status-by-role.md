# Status by role — the reply shape of `aidlc-status`

`aidlc-status` builds every reply that reports in this shape (spec §8.2). Read this file whole, in
the run, before writing the reply's first line. Where it and the specification disagree, the
specification wins.

**What is literal.** The pattern of line 1, `Không có trạng thái xấu.`, `Xem dưới vai trò khác:`,
every heading, every column header, the `+N work item khác` line, the fixed sentences quoted below,
and the `→ Gợi ý ngay:` line are written exactly as here in every reply language — never
translated, reworded, reordered or extended; no other heading or table is added. Cells and free
sentences follow the reply's language. The reply fills every `<placeholder>`, `hh:mm` included;
figures in the examples are illustrative. Backticks and fenced blocks in this file mark what is
literal or show a shape; the reply writes neither (`—`, `Không có` are bare text).

## Every view

```text
**<project name> · <view label>** — snapshot <dd/mm/yyyy hh:mm> (fetched)
<one sentence on the bad state, with its source link — or: Không có trạng thái xấu.>  Xem dưới vai trò khác: `<view>` · `<view>`

<the view's #### sections, below>

### Việc cần làm
| # | Ưu tiên | Việc | Vì sao / nguồn | Gợi ý |
|---|---|---|---|---|
| 1 | High | <action> | <why, with its source linked> | `/aidlc-next <argument>` |

→ Gợi ý ngay: <row 1's action, and what it unblocks> — `/aidlc-next <argument>`.
```

- **Line 1.** `<project name>` comes from the heading of `project-hub/project.md`
  (`# Project — <name>`). `<view label>` is `PM`, `PO`, `BA`, `DA`, `Designer`, `Tech Lead`, `Dev`
  or `QA` — or the role (`SA`, `DevOps/SRE`) for a person whose roles give no view. The time is when
  this run read the Hub, from `date '+%d/%m/%Y %H:%M'`, never a commit's time; every
  `quá <n> ngày` counts to that date. `(fetched)` when this run fetched the Hub remote, else
  `(local)`.
- **Line 2.** One sentence on the first bad state that holds, in this order: a gate passed with no
  approval; an installed package whose files do not match `.aidlc-pkg/release-manifest.json`; an
  approved document whose body changed after its approval (`#### Sửa sau duyệt`); a Hub with no
  remote; a `blocked` work item and what blocks it; an open item waiting outside the team past its
  `Needed by`, and by how many days. It links the record that shows it. **The Hub has no remote**
  when `git -C project-hub remote` prints nothing or `project.md` records `remote: unbound`: check it
  on every run and link `[project.md](project-hub/project.md)`. Every other bad state is a row of
  `### Việc cần làm`, and the every-run rows of its last paragraphs stay rows even when line 2
  names one. With none, `Không có trạng thái xấu.`
- **`Xem dưới vai trò khác:`** follows two spaces after that sentence when the person holds other
  views: one backticked view per other role they hold, PO/PM offered as `po`; from `pm` or `po`, the
  other of the two comes first; joined by ` · `. With none, the clause is left out entirely.
- **Sections.** The view's `####` sections, below, in that order and no others.
- **`### Việc cần làm`** is the last heading and the last table.
- **`→ Gợi ý ngay:`** is the last line: row 1's action in a few words, what it unblocks when that
  helps, then ` — ` and row 1's Gợi ý command when it has one. Nothing comes after it.

## Rules every table follows

- **Links only where listed.** Linked: the Work item and Stories (US) cells of `#### Epic /
  feature`; every Nguồn, Vị trí and Bằng chứng cell; the source on line 2 and in a Vì sao / nguồn
  cell; the record a Lifecycle state waits on; the gate approval in `#### Tiến độ dự án`; the items
  of the release sentence; the file a fixed sentence names. A link is a Markdown link from the
  project root, the code as link text: `[SLICE-02](project-hub/delivery/slices/SLICE-02/index.md)`.
  A source pinned to a commit adds its first seven characters:
  `[team.md](project-hub/team.md) @ 7d2c4e1`. Every other code, in any cell or sentence, is plain
  text.
- **Stories in one cell**: `[US-04](project-hub/requirements/user-stories/US-04.md) <title>`, the
  title cut at about 45 characters with `…`, several joined by `<br>`.
- **A work item's epic** is the epic of the stories it cites. One that cites no story but a
  requirement goes under the epic of the stories that cite that requirement, its Stories cell `—`;
  one that cites neither sits last under `—`.
- **A cell holds only what its column asks**: a code without its title (titles only in Epic and
  Stories cells), and no status word or bracketed note the column does not ask for.
- **Long tables**: at most ten rows, then one row with `...` in every cell. `### Việc cần làm`
  keeps every High row.
- **Empty tables** keep their header and one row: `Không có` in the first text column, `—` in the
  others.
- **Token figures**: the four token classes of the records summed, in millions with two decimals
  and a decimal comma — `0,05M`; under 0,01M in full, dot-grouped — `9.870`; `pending` where a record
  holds `Open — pending`; money instead when the Hub has a price table. The classes stay apart in
  `overview/cost-summary.md`, which the line under each cost table links (§15.2).
- **Dates** are `dd/mm`; only line 1 carries the year and the time.

## Words

**Trạng thái** of a story, from the Hub:

| Hub fact | Word |
|---|---|
| the story's `Status:` is Draft or In review | `pending` |
| Approved, and no work item cites it in `Parents:` | `planned` |
| its work item is `discovery` or `ready` | `planned` |
| its work item is `in-progress` | `dev` |
| its work item is `verify` | `testing` |
| its work item is `done`, or the story's `Status:` is Done | `done` |
| an activation event covering its work item was added since the person's last report | `release` |

A `blocked` work item gives its stories the word of the stage it stopped in, plus ` · blocked`.
Where several work items cite one story, the least advanced decides; a `cancelled` one counts for
nothing. **Trạng thái epic** is the least advanced word among its stories in `dev` or `testing`; with
none there, `done` when every story is `done` or `release` (`release` when all are), else `planned`
when one is, else `pending`. ` · blocked` follows when any work item under it is `blocked`.

**Lifecycle state** of a work item: its `Status:` value verbatim, ` — `, its current stage from
`work-log.md`'s `Scope / Stage` line (left out when there is none), then `, chờ ` and what it waits
on, a gate or a linked record: `blocked — S14a, chờ [OI-03](project-hub/overview/open-items.md)`,
`ready — chờ PO/PM Ready`.

## PM

#### Tiến độ dự án
Two or three sentences: where discovery stands, with its gate approval linked and dated; how many
work items run and at which stage each is; which are ready and which still in discovery.

The store line, literal except its values, follows as the section's last sentence:
`Project context store: kiểm <dd/mm> · triển khai PROD gần nhất <dd/mm>.` — `kiểm` is the oldest
`Checked on` date of the Freshness table (`Repo | PROD ref | Commit | Checked on`) in
`project-hub/project-context/index.md`, linked to that file; `triển khai PROD gần nhất` is the
`Reported at` date of the newest external deployment reference whose `Environment` is `production`
(any `Outcome`: a release, a superseding release or a rollback), linked (`—` when there is none).
When, for any repository, the commit that the newest such reference gives for it in `Deployed
composition` differs from that repository's `Commit` in the Freshness table, ` Cũ — chờ Tech Lead cập nhật.`
follows (`CONTEXT_STORE_STALE`, spec §8.4). A Hub with no store writes
`Project context store: chưa có.` instead, followed by ` Cũ — chờ Tech Lead cập nhật.` when a
production deployment reference exists (the store is then built for the first time).

#### Epic / feature
| Epic | Trạng thái epic | Work item | Stories (US) | Lifecycle state |
|---|---|---|---|---|

Only work items that are `in-progress`, `verify` or `blocked`, grouped by epic, the epic cells empty
on its second and later rows. Epic is the Hub epic's code and title; work items under no epic sit
last under `—`. When the table leaves work items out, this line follows it:
`` +<n> work item khác — bảng đầy đủ ở lens `po`. ``
`<n>` counts every work item not `cancelled` that the table leaves out.

#### Đội ngũ
| Thành viên | Vai trò | Thay đổi | Nguồn |
|---|---|---|---|

One row per person who joined, left or changed role since the last report — Thay đổi
`Onboard <dd/mm>`, `Rời dự án <dd/mm>`, `Thêm vai trò <role>`, `Bỏ vai trò <role>`, dated by the
`team.md` commit — and one row per role a gate of an open work item needs that nobody holds:
Thành viên `—`, Thay đổi `Vai trò <role> chưa có người — <what it stops>`. Nguồn is `team.md`
linked, `@` that commit. With neither, one row
`— | — | Không thay đổi kể từ lần status trước | <team.md @ head>`.

#### Sửa sau duyệt
| Tài liệu | Commit | Người sửa (nguồn) | Agent | Cho đi tiếp | Nguồn |
|---|---|---|---|---|---|

One row per approved document whose body differs from the body of the approval its header cites,
compared as `aidlc-check` step 7 compares (spec §5.3, §8.4). Commit: the short hash of each commit
that changed the body, joined by ` · `. Người sửa (nguồn): the name and its source — `chữ ký`,
`PR #<n>`, or `git author, tự khai`. Agent: `AI-DLC-Agent: <id>` when the commit carries it,
`Co-Authored-By: <name>` when only that, else `không xác định`. Cho đi tiếp:
`<person> · <role> · INT-NNNN` for every interaction record in which someone chose to continue on
that body (spec §8.3), else `—`. Nguồn links the document and the approval. With none, one row
`— | — | — | — | — | Không có tài liệu nào bị sửa sau duyệt`.

#### Chi phí AI theo stage · thành viên
| Thành viên | Vai trò | S1–S8 | S9 | S10–S17 | Tổng | Record |
|---|---|---|---|---|---|---|

One row per member with a record in `.aidlc/audit/stage-cost/`, Vai trò from `team.md`, each stage
column the member's records in that range summed, `—` with none; Record counts the member's records,
`(<n> pending)` after it when some are pending. Then this sentence, filled:
`Token provider-reported, gán stage best-effort. Gồm <n> record stage/wave; không gồm hội thoại và review ngoài stage — không phải tổng usage của tài khoản. [cost-summary.md](project-hub/overview/cost-summary.md)`
Like `member-usage.md`, it is for the team to improve by, never a ranking (§15.2).

#### Hiệu suất thành viên
This one sentence, as plain text:

Chưa có nguồn — chưa định nghĩa.

## PO

#### Epic / feature
The PM's table and rules, with every work item not `cancelled`, plus a row per approved story no
work item cites yet (Work item and Lifecycle state `—`). Under it, one sentence on releases, never
repeated in a later report:
`Release lần đầu kể từ lần status trước: <items linked> (<what it shipped>, <dd/mm>). Các epic/US đã báo release ở lần trước không lặp lại.`
or, with no activation since the last report, `Không có release mới kể từ lần status trước.`

#### Tiến độ
One or two sentences: discovery done or not; delivery counted by stage, blocked ones named; what is
ready; what finished since the last report.

#### Vướng mắc · chậm trễ
| Ở đâu | Việc | Chờ ai | Từ / hạn | Nguồn |
|---|---|---|---|---|

One row per `blocked` work item, blocking open item, open item past its `Needed by`, and vacant role a
gate needs. Ở đâu: work item and stage (`SLICE-02 · S14a`). Chờ ai: the role, or
`external: <owner>` outside the team. Từ / hạn: `<dd/mm> → hạn <dd/mm> (quá <n> ngày)`.

## BA

#### PRD cần chuyển thành REQ/US
| PRD | Vị trí | Mới / đổi | REQ/US hiện có | Nguồn |
|---|---|---|---|---|

One row per: a `PRD-NN` block no `REQ-NN` cites in `Parents:` (`mới`); a block changed since the
requirements citing it were approved (`đổi nội dung — <codes> đang trích bản cũ`); a `REQ-NN` no story
or use case cites (REQ/US hiện có `<REQ> · chưa có US`); a file in `knowledge-source/` not registered
in `discovery/knowledge-sources.md` (PRD = the file name, `mới — chưa có PRD`). Decide by opening
every file under `requirements/items/` and every story and use case, never by a requirement's own
`Status:`. Vị trí links the file; Nguồn links its origin — the `change-log.md` row that logged
it, with its date, else the file at the commit that added it.

#### Tài liệu đã nộp
| Tài liệu | Gate | Kết quả | Người duyệt · ngày | Nguồn |
|---|---|---|---|---|

Every BA document except metric specs: each waiting at its gate (`Waiting — <role>, từ <dd/mm>`,
Người duyệt `—`); each returned and not re-sent — its gate request `Answered` and no approval citing
it as `Interaction reference` (`Changes requested — <why, from the answer>`); and each approval added
since the last report (`Approved`). Nguồn links the approval or interaction record.

## DA

#### REQ cần metric spec
| REQ | Số liệu cần tính | Vị trí |
|---|---|---|

One row per `REQ-NN` that asks for a dashboard or a report with computed numbers and that no
`MET-NN` cites in `Parents:` (§6, §11.6); a requirement that computes no number gets no row. Số liệu
cần tính: the numbers it asks for, in a few words, from its Statement and acceptance criteria. Decide
by opening every file under `requirements/items/` and the `Parents:` line of every file under
`requirements/metric-spec/`. Vị trí links the requirement's file.

#### Metric spec đã nộp
| Metric spec | Gate | Kết quả | Người duyệt · ngày | Data readiness | Nguồn |
|---|---|---|---|---|---|

The BA's `Tài liệu đã nộp` rules for metric specs at Requirements, plus every `MET-NN` whose header
reads `Data readiness: Blocked` and is not already a row, Kết quả its `Status:`. Data readiness:
`Ready`, or `Blocked — <why>`, the why from its Parameter mapping's `Bảng còn thiếu`, else its Open
items. Nguồn links the approval or interaction record, else the metric spec's file.

#### Slice cần SQL
| Work item | Metric spec | Check còn thiếu | Bằng chứng |
|---|---|---|---|

One row per Slice, not `cancelled`, whose `design.md` or `test-case.md` cites an approved `MET-NN`
in `Parents:` and where a `VC-NN-NN` of that metric spec's Validation checks has no `TC-NN` whose
Verifies cites it (`VC-NN-NN chưa có TC`), or has one with no observed result — its row in
`verification.md` § Commands run and observed results missing or `Open — pending run`
(`TC-NN chưa có kết quả`). Several in one cell are joined by `<br>`. Bằng chứng links `test-case.md`,
or the Slice's `index.md` when there is none.

## Designer

No section of its own: line 1, line 2, `### Việc cần làm`, the last line. A person whose roles give no
view (SA, DevOps/SRE) gets the same, labelled with their role.

## Tech Lead

#### Slice
| To do | Doing | Done |
|---|---|---|

A board: To do holds `discovery` and `ready` work items, `(ready)` or `(discovery)` after each;
Doing holds `in-progress`, `verify` and `blocked`, each `· <stage>`, and `· blocked` or ` verify`
where it applies; Done holds `done` work items no activation event covers yet, and those covered by
one added since the last report. Columns fill top-down; an empty cell is blank.

Under the board, the store line of `#### Tiến độ dự án` (PM), with the same values. While the store
is stale, `### Việc cần làm` carries a Medium row `Cập nhật project context store`, Vì sao the
external deployment reference linked, Gợi ý `/aidlc-context`, store folder
`project-hub/project-context`.

While an activation event (`Type: Activate`) has no production external deployment reference citing
it in `Scope` or `Context refs`, `### Việc cần làm` carries a row in the PM, Tech Lead and DevOps/SRE
views: Pending `Chờ SRE xác nhận deploy PROD của <EVT-NNNN>` for PM and Tech Lead, Low `Ghi nhận
deploy PROD của <EVT-NNNN>` for DevOps/SRE with Gợi ý `/aidlc-next`; Vì sao `kích hoạt <dd/mm>, <n>
ngày chưa có bằng chứng deploy PROD`, the activation event linked. Then the store row above follows.

#### Chi phí AI theo slice
| Work item | Stage hiện tại | Wave | Token | So với estimate | Rework | Nguồn |
|---|---|---|---|---|---|---|

One row per work item that is `in-progress`, `verify` or `blocked`, or has a stage-cost record and
is not `done`. Wave: `W<current>/<waves>` from `work-log.md`'s Waves table, else `—`. Token: its
records summed. So với estimate: a percent of the estimate the Hub records for it, else
`chưa có estimate` — never invented. Rework: `<n> lần (<reason>)` from the records' `## Rework`, else
`—`. Nguồn links the stage-cost month folder. Then this sentence, filled:
`Discovery S1–S8 dùng chung <figure>, không chia cho slice. <n> record; <k> pending. [cost-summary.md](project-hub/overview/cost-summary.md)`

#### Bug
| Bug | Severity | Trạng thái | Work item | Owner | Nguồn |
|---|---|---|---|---|---|

One row per `delivery/bug/BUG-NN.md` whose `Status:` is `Open` or `In progress` — a bug needs no
approval, so this is how the Tech Lead learns of it (spec §11.4). Critical, High, Medium, Low; by
number within one severity. Trạng thái: `pending` for `Open`, `dev` for `In progress`. Work item:
the work item of its `Scope / Stage:`, else `—`. Owner: the name its `Owner:` gives, or its
`Open — pending …` verbatim. Nguồn links the bug file. In `### Việc cần làm`, a `Critical` bug is a
High row, and any other bug whose `Owner:` is still `Open — pending …` is a Medium row, Gợi ý
`/aidlc-next BUG-NN`.

#### Sửa sau duyệt
The PM view's `#### Sửa sau duyệt`, the same table and rows.

## Dev

#### Việc của tôi
| Work item · wave | Thuộc US · Epic | Loại | Trạng thái | Nguồn |
|---|---|---|---|---|

Each wave of `work-log.md` not yet `done` in every work item whose `## Assignment` names the
reader — `SLICE-02 · W2 <wave work>` — and the work item as one row when it has no wave left. When
nothing names the reader, every work item's rows. Thuộc US · Epic: plain codes, `US-05 · EPIC-01`.
Loại: `Slice` or `Hotfix`. Trạng thái: a wave in progress takes its work item's word — `dev` for
`in-progress`, `test` for `verify`, `dev · blocked` for `blocked`; a wave not started is `pending`;
a work-item row is `pending` for `discovery` or `ready`, as a wave otherwise, and `done` for `done`
— `release` once. Nguồn links `work-log.md`, or `index.md` when there is no wave.

Every bug `Open` or `In progress` whose `Owner:` names the reader or is still `Open — pending …` is a
row too — the reader's own first, then unowned, each by Severity then number: `BUG-03`, Thuộc US ·
Epic from its `Parents:`, Loại `Bug`, Trạng thái `pending` or `dev` (`chưa có Owner` after it when
unowned), Nguồn the bug file. Each is also a `### Việc cần làm` row — High for `Critical`, Medium
otherwise — Gợi ý `/aidlc-next BUG-03`: that run finds the cause, shows the fix plan, and fixes once
the Dev approves (spec §11.4).

## QA

#### Test case chờ duyệt
| Work item | Test case | Loại | Trạng thái | Nguồn |
|---|---|---|---|---|

Every QA-owned case (spec §4.4) whose `Status` in `test-case.md` is `Draft` or `Submitted`, in a
work item whose `## Assignment` names the reader with Scope `QA` — or any QA-owned case when
`team.md` has no QA holder and the reader is the Tech Lead. `Submitted` first; each is a High row of
`### Việc cần làm`, Gợi ý `/aidlc-next <ID>`. Nguồn links `test-case.md`.

#### Test case lỗi
| Work item | Test case | Loại | Kết quả | Bug | Nguồn |
|---|---|---|---|---|---|

Every `TC-NN` whose row in `verification.md` § Commands run and observed results reads `Fail` — not
`Excepted` — in a work item whose `## Assignment` names the reader with Scope `QA`, or any work item
when `team.md` has no QA holder and the reader is the Tech Lead. Kết quả: the row's cell as written.
Bug: the `BUG-NN` whose `TC:` cites the case and whose `Status:` is `Open` or `In progress`, else
`—`. A row with no open bug is a High row of `### Việc cần làm`, Gợi ý `/aidlc-bug TC-NN`, which
records the failure as a bug traced to the case and the documents it violates (spec §8.5), and
routes an environment failure too. Nguồn links `verification.md`.

#### Sẵn sàng test
| Work item | Thuộc US · Epic | Vào verify | Bằng chứng | Nguồn |
|---|---|---|---|---|

Every work item in `verify`, and every one whose `work-log.md` records Dev completed (spec §4.4) and
whose QA-owned cases have no `Pass` yet. Vào verify: the date of the commit that set `Status:` to
`verify` or recorded Dev completed. Bằng chứng links `verification.md` and `test-case.md`. Nguồn
links `index.md`.

## Việc cần làm

One row per action, numbered from 1. Việc is concrete — "Duyệt Ready cho SLICE-03". Vì sao / nguồn
says why with the source linked, and what it unblocks. Gợi ý is the backticked `next` command that
does it — `/aidlc-next approve SLICE-03`, `/aidlc-next OI-03` — `/aidlc-onboarding` for a row about
`team.md`, `/aidlc-context` with store folder `project-hub/project-context` for the store row (`#### Slice`), and a bare — when nobody on the team can act from here (every Pending row).

Ưu tiên is exactly one of `High`, `Medium`, `Low`, `Pending`; rows run in that order, and within High
a decision waiting on the reader comes first.

- **High** — a decision waiting on the reader's role: an open gate request (`Kind: gate-request`,
  `Status: Open`) whose `Gate:` or `Respondent / Acting role` names that role, or an open question
  record addressed to it; a document of the reader's role its gate returned; a document whose body
  changed after an approval made in the reader's role (the record's acting role), Việc
  `Duyệt lại hoặc khôi phục <document>`, Vì sao the commit and who made it, Gợi ý
  `/aidlc-next <document>`; each action of the shortest unlock list (§8.6), the count it clears in
  Vì sao.
- **Medium** — work the reader's role can do now that another open item waits on: a draft its gate
  needs, a `blocked` work item the reader can clear.
- **Low** — anything else the reader's role can do now: a findings count from the last `check`
  (linked to `overview/traceability.md`), the git email missing from `team.md`, a tracked `me.md`.
- **Pending** — waits on another role or someone outside the team; Việc opens with `Chờ` and who
  (`Chờ schema event_logs từ team Event Logs`); Vì sao names who, an outside owner as
  `<role> · external: <owner>`, overdue first. Pending even when it is an unlock action.

Rows on every run while they hold, in any view: a Hub with no remote; repos `components.md` declares
that are not materialized on this machine; every open item waiting outside the team; every gate an
open work item still has to pass whose authority role nobody holds (`GATE_AUTHORITY_VACANT`), High
for a PO/PM holder, Pending for everyone else.

A Hub with no remote is exactly one row, chosen by the reader's roles in `team.md`, not by the view:
a PO/PM holder gets Low, Việc `Gắn remote cho Hub`, Gợi ý `/aidlc-onboarding`; anyone else gets
Pending, Việc `Chờ PO/PM gắn remote cho Hub`, Gợi ý —.
