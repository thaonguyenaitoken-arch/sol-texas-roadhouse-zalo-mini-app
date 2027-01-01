# System Rules — {{Product / Project name}}

<!-- Template guidance, never copied into the artifact: Triggered when a rule has branches, or when
     the system, a partner or operations puts a constraint on what users or partners experience
     (spec §11.6). One collection file per project or affected work-item scope, lives at
     `requirements/system-rules.md`; a Slice edits it in place; a Hotfix keeps
     `delivery/<kind>/<ID>/requirements/system-rules.md` in its dossier instead, holding only the
     new and affected `SR-NN` — each affected one copied from its current version and named in that
     file's `Supersedes:` field as `SR-NN @ <source path>@<blob>` — never merged back (spec §13.2).
     Class: living. Language: vi. The BA drafts; the SA reviews the rows that are system
     constraints; PO/PM approves at the Requirements gate together with `business-rules.md`
     (spec §5.1, §11.2). The file is NAMED, not numbered: it carries no `ID:` line; each block's
     `SR-NN` is reserved in `registry.md` before it is cited (§13.4).

     Form: one block per `SR-NN`, in the project context store's DMN block format, so the store
     update after release copies the block instead of translating it (spec §11.2, §14). Never a
     bullet list or prose.

     Which rules go here. A rule that passes the BR test of `business-rules.md` (what is left once
     the mechanism is taken out, and who decides to change it) is a `BR-NN` there. Everything else
     that shapes what users or partners experience is an `SR-NN`: the branches that carry out a BR
     ("nếu … thì …, ngược lại …"), product decisions (which screen, what is hidden), and constraints
     of the system, partners or operations (jobs, locks, routing, retries, error handling, alerts,
     cut-off windows). A field format or an error code is not a rule: it belongs to its contract.

     Block lines, in this order:
     - `### SR-NN — <name>`: level-3 heading, the name in business language.
     - `Applies at:` the names of elements of a `requirements/process/` BPMN file, each in double
       quotes, comma-separated, exactly as labelled there; in a Hotfix dossier, the dossier's own
       `requirements/process/` files first, then the Hub's. Until the flow is drawn, write
       `Open — pending BA` and list it under `## Open items`.
     - `Implements:` the `BR-NN` IDs this rule carries out, or `—` (a pure system constraint).
     - `Change:` what the block does to the store's rules, store IDs as the store writes them
       (spec §13.4): `new`; `<CODE>-SRnn` or `<CODE>-BRnn` (it modifies that rule, e.g. `PT-SR02`);
       `replaces <ID>, <ID>` (a split, a merge or a BR → SR type change; the store retires the old
       IDs); `retires <ID>` (the rule is removed: the block's name says it is dropped, and the block
       is archived once its release ships, spec §11.11). Never edit `Change:` after approval. To
       edit a shipped `SR-NN`, find the store rule whose Source cites this `SR-NN` and write that
       store ID in the new revision's `Change:`. After release the store records the rule under its
       own ID and cites this `SR-NN` in its Source.
     - `Inputs: … — Outputs: …`: column names separated by ` · `. An input that is the output of
       another system rule is written `<name> ← SR-NN`.
     - The table: the corner cell is the hit policy `U` (Unique); then one column per input and per
       output, in declaration order; the first cell of each row is the case, `C1`, `C2`, …
     - `Source:` the authority or decision the rule rests on (`BR-NN`, `KB-NN` item, `INT-NN`,
       `ADR-NN`).

     Hit policy `U` only (spec §11.2): each case matches exactly one row, so a reader finds a case by
     reading one row, never by reading rows in order. Several results of one case go in one row;
     the order in which checks run is a step of the process, not a row order. One block decides at
     one moment: two decisions at two steps are two blocks.

     Every block has at least two rows, and one of them is the "otherwise" row, so the reader sees
     what happens in every case — also for a rule with one branch. The otherwise row states the
     remaining conditions explicitly (`≥ ngưỡng duy trì`), because no two rows may match the same
     input; every value an input takes has a row. Cells: `-` means "any value" in an input; `—`
     means "nothing to say" in an output. Keep each cell short; a condition that needs a paragraph
     is two inputs. A value whose meaning is not obvious (`Ngoài phiên`, `NORMAL`) is defined in
     the glossary or a requirement's `Glossary` section, and linked.

     Order of cases: first the cases that do what the actor asked or the process intends; then the
     others in the order the system checks them; the internal service error last. A table with no
     case of the first kind uses the order of checking alone. A new block numbers its cases in that
     order. A block that already has numbers keeps each `Cn`: a new case takes the next free number
     and stands where the order puts it.

     Each row reads on its own: no cell says "như C1"; write the content again. Naming the case that
     comes next is fine. A tester can cause every row; a block in the middle of a chain (its output
     is the input of another block) is tested through the last one.

     Does a case belong? When the caller, the customer or Operations sees no different result, drop
     it; when that is unclear, write it and name it at the gate as one that may be dropped. The
     otherwise row always stays.
     - Set-up is not a case. Data or configuration loaded before go-live is one line of the
       requirement's `Input data`: what, who loads it, by when, and, when money is involved, what the
       system does if it is missing after all. Ask: with everything loaded, can this still happen?
     - A fault inside our own system is one case, `Internal service error`, whatever broke (saving
       data, the cache, reading a table): the last row of the block that answers the caller. Write it
       when the caller is a system that sends on its own, when nobody can tell what was recorded and
       a second try could do it twice, or when someone other than the person who tried acts next. It
       says what is recorded (yes, no, unknown) and who acts next. On a screen where trying again is
       safe there is no case: the shown text is one row of the requirement's `UI/UX requirements`.
     - The table stays `U` with that row: its value stands in the last input checked. When the fault
       can happen only after some checks, the earlier inputs hold the values that let the checking go
       on; when it can happen at any step they are `-`, and then every other row names a value, not
       `-`, in that last input. When a row already gives the same state to the same next person, name
       the fault there. Add an input only when none works.
     - An error a partner answers is a case of its own when it changes the state or who acts next.

     What a cell says:
     - a state or a result is its label with its code, the same label in every document
       (`Thất bại (FAILED)`);
     - a message is the text the user reads, in quotes, with its code; while the text is not
       decided, `Open — pending BA: câu hiển thị`;
     - a case that leaves something waiting says who takes it next (a role, a step of the process);
     - a threshold, an amount, a time window or an error code has one value across every document
       that states it; the `.bpmn` files state none (they name what is checked).

     A to-be block carries no as-is annotations (`Running value`, `Effective behavior`,
     `Reconciliation`, `Annotations:`): those belong to the store and are added when the store
     update copies the block (spec §14). A rule as it runs on PROD today is in the store
     (`<CODE>-SRnn`): cite its ID, followed in quotes by the name the store gives it
     (`PT-SR02/C2 "Tính điểm theo hóa đơn"`; a BR by the start of its Rule), for current
     behaviour, never restate it; a store rule is not an `SR-NN` (spec §11.9.1, §13.4). A store
     rebuilt later may give the number to another thing: before relying on a cited ID, check that
     the store still gives it that name, and when it does not, cite the ID that carries it now —
     never today's name on the old ID. An operation kept as today is not described again: cite its
     Contract (`CT-NN` of the store's `contracts.md`). -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **Type:** system-rules
- **Readers:** PO/PM · BA · SA · QA
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PRD-NN @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved. Never a `REQ-NN`, `US-NN` or `UC-NN`: they cite the rules they apply, so the edge is theirs (spec §10.3) -->
- **Supersedes:** —
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Rules

<!-- Worked example: the branches that carry out the margin-call rule BR-01 of business-rules.md.
     Every value is a placeholder; ground each one in a cited source (Rule 0). Under `U` no two rows
     match one input, so C1 and C2 bound the ratio on both sides and C4, the otherwise row, states
     what remains. C1 and C2 come first because issuing the margin call is what the rule is for. -->

### SR-01 — {{Xử lý khi tỷ lệ ký quỹ vi phạm}}

Applies at: {{"Kiểm tỷ lệ ký quỹ"}}
Implements: {{BR-01}}
Change: {{new · <CODE>-SRnn · replaces <ID>, <ID> · retires <ID>}}
Inputs: {{Tỷ lệ ký quỹ · Thời điểm phát hiện}} — Outputs: {{Kết quả · Thông báo cho khách}}

| U | {{Tỷ lệ ký quỹ}} | {{Thời điểm phát hiện}} | {{Kết quả}} | {{Thông báo cho khách}} |
|---|---|---|---|---|
| C1 | {{≥ ngưỡng xử lý và < ngưỡng duy trì}} | {{Trong phiên}} | {{Đã phát hành margin call (MC_ISSUED)}} | {{"Vui lòng nộp thêm tiền ký quỹ" (MC01)}} |
| C2 | {{≥ ngưỡng xử lý và < ngưỡng duy trì}} | {{Ngoài phiên}} | {{Chờ phát hành đầu phiên kế tiếp (MC_PENDING), bộ phận Ký quỹ xử lý}} | {{"Vui lòng nộp thêm tiền ký quỹ" (MC01)}} |
| C3 | {{< ngưỡng xử lý}} | - | {{Bán giải chấp (FORCE_SOLD)}} | {{"Tài khoản đã được bán giải chấp" (MC03)}} |
| C4 | {{≥ ngưỡng duy trì}} | - | {{Không xử lý}} | — |

Source: {{BR-01 · chính sách ký quỹ mục … · INT-NN}}

## Open items

- Open — pending BA: {{SR-NN — bước BPMN chưa vẽ, hoặc điều kiện chưa có nguồn}}
- Open — pending SA: {{SR-NN C2 — ràng buộc hệ thống chưa được xác nhận}}
