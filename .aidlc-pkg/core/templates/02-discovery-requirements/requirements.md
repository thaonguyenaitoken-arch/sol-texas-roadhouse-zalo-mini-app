# REQ-01 · {{Requirement title}}

<!-- Template guidance, never copied into the artifact: Core, always required. One canonical
     requirement per physical file (spec §11.11 split rule — a document several work items change at
     once is split by ID, never a monolith). Lives at `requirements/items/REQ-NN.md`. Class: living.
     Language: vi. Every requirement cites a parent `PRD-NN` — no orphan requirements. Acceptance
     criteria are EMBEDDED here and in `user-story.md` (an embedded section, §11.8); they are
     not a separate artifact.

     Changing a requirement: a Slice edits this file in place and says what changed — in the commit
     message and in the interaction that asked for it — and never attaches the name of a change
     request to the requirement. A Hotfix keeps the dossier copy of spec §13.2
     (`delivery/<kind>/<ID>/requirements/items/REQ-NN.md`, `Supersedes: REQ-NN @ <source path>@<blob>`).
     A detail not yet known is `Open — pending {role}`, never a guess.

     Structure, one file per REQ: a header that names the business and system rules this requirement applies and the stories that use
     it, then Glossary, Description (Statement), Rationale, Priority, Input data, Exception /
     Override, UI/UX requirements, Acceptance criteria, Source and Open items.
     - Glossary (spec §11.2): the words of this requirement a reader from another team would not
       know and the project glossary (`project-context/shared/glossary.md`) does not define — above
       all every term this requirement coins. A term the project glossary defines is linked, never
       repeated. `Không có` when there is none.
     - A state is written as its label with its code (`Thất bại (FAILED)`), the same label in every
       document; a message as the text the user reads, in quotes, with its code. A threshold, an
       amount, a time window or an error code has the same value here as in the rules and stories
       that state it.
     - `Business rule:` is the edge from this requirement to the rules it applies, written here
       because this requirement is the one that consumes them. List `BR-NN` and `SR-NN` IDs only; a
       rule's text lives once in `requirements/business-rules.md` or `requirements/system-rules.md`
       and is never restated here (§12 no-copy rule).
     - `Used by:` is an index, not a source. The authored edge is the story's or use case's own
       `Parents:` line (spec §10.3: an edge is written once, at the consumer). List `US-NN` or
       `UC-NN` IDs that cite this requirement, never a role name; where `Used by:` and a `Parents:`
       line disagree, `Parents:` wins and this line is corrected in the same commit. A header edit
       does not void an approval (spec §5.3).
     - A requirement keeps no decision table of its own: its branches are system rules, `SR-NN`
       blocks in `requirements/system-rules.md`, cited by ID (spec §11.2).
     - UI/UX requirements and Acceptance criteria are required and are tables. A requirement with no
       screen writes `không có` under UI/UX requirements. Take values from the sources; an undecided
       value is `Open — pending {role}`. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{REQ-01}}
- **Type:** requirement
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PRD-NN @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Business rule:** {{BR-NN · SR-NN · or —}}
- **Used by:** {{US-NN · UC-NN · or —}}
- **Supersedes:** —
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Glossary

<!-- One sentence each, in business words. A coined term says what the thing is in plain business
     language, never a word-for-word translation of a technical word (`báo có chưa khớp giao dịch
     thu hộ`, not `báo có mồ côi` for an orphan record). Define a term here before another section
     uses it. A term the project glossary defines is a link, not a row. -->
| Term | Meaning | Not to be confused with |
|---|---|---|
| {{thuật ngữ}} | {{một câu bằng lời nghiệp vụ}} | {{thuật ngữ dễ nhầm, hoặc —}} |

## Description (Statement)

<!-- One testable behavior; present tense. -->
Hệ thống {{phải ...}}.

## Rationale

<!-- Why the requirement exists. Where it comes from is written once, in Source below. -->
{{Vì sao yêu cầu này tồn tại.}}

## Priority

{{Must / Should / Could}}

## Input data

<!-- What the behaviour reads: each datum, where it comes from, and whether it is required. `Không
     có` when the requirement reads nothing. Do not invent a field the sources do not name. Data or
     configuration that must be loaded before go-live (a bank list, a working-day calendar, a limit)
     is a line here, never a case of a system rule: what, who loads it, by when, and, when money is
     involved, what the system does if it is missing after all. -->
- {{tên dữ liệu — nguồn — bắt buộc / tuỳ chọn}}
- {{dữ liệu hoặc cấu hình phải nạp trước go-live — ai nạp — trước khi nào — nếu vẫn thiếu, hệ thống làm gì (khi có tiền)}}

## Exception / Override

<!-- A case no cited rule covers, and who may override the behaviour, when, and
     where the override is recorded (INT-NN or APPR-NN). `Không có` when neither exists. -->
- {{ngoại lệ hoặc ghi đè — ai · điều kiện · bản ghi}}

## UI/UX requirements

<!-- Required, and a table. One row per screen element the requirement constrains. `Loại` is one of:
     Thứ tự / vị trí · Thao tác · Trạng thái · Truy cập · Nội dung. Write `không có` when the
     requirement has no UI. Take values from the sources; never invent a screen. -->
| # | Màn hình | Thành phần | Loại | Yêu cầu |
|---|---|---|---|---|
| 1 | {{tên màn hình}} | {{thành phần}} | {{Thứ tự / vị trí · Thao tác · Trạng thái · Truy cập · Nội dung}} | {{yêu cầu cụ thể}} |

## Acceptance criteria (embedded, measurable)

<!-- Required, and a table: the main flow and the edge and error cases. Each row is one testable
     Given / When / Then; `ID` lets a story, a test or a verification cite it. `Type` is one of
     `Happy path`, `Data variation`, `Edge case`, `Negative`; `Rules applied` cites the `BR-NN` and
     `SR-NN` the row exercises, a case as `SR-NN C2`, or `—` (spec §11.2). -->
| ID | Given | When | Then | Type | Rules applied |
|---|---|---|---|---|---|
| {{AC-01}} | {{bối cảnh}} | {{hành động}} | {{kết quả đo được}} | Happy path | {{BR-NN}} |
| {{AC-02}} | {{trường hợp biên hoặc lỗi}} | {{...}} | {{...}} | {{Edge case · Negative}} | {{SR-NN C2}} |

## Source

<!-- Where the requirement comes from: glossary term · knowledge-sources ref · interaction record,
     each as path · section · revision, or `Open — pending {role}` (Rule 0). Never cite a source
     you did not read. -->
- {{nguồn: đường dẫn · mục · phiên bản}}

## Open items

<!-- Any unresolved detail of THIS requirement stays visible here; a blocking Open — pending
     blocks the gate. -->
- Open — pending PO/PM: {{yêu cầu hoặc ngưỡng chấp nhận chưa quyết định}}
