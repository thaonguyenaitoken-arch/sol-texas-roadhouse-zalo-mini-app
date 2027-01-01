# US-01 · {{Short title}}

<!-- Template guidance, never copied into the artifact: Triggered per user-facing capability;
     parents a `REQ-NN` and an `EPIC-NN`. One `US-NN` per story; lives at
     `requirements/user-stories/US-NN.md`, which a Slice edits in place; a Hotfix keeps
     `delivery/<kind>/<ID>/requirements/user-stories/US-NN.md` in its dossier instead — only a new or
     affected story, an affected one copied from its current version with
     `Supersedes: US-NN @ <source path>@<blob>`, never merged back (spec §13.2). Class: living. Language: vi. Acceptance
     criteria are EMBEDDED here as a Given/When/Then TABLE, one row per criterion (an embedded
     section, §11.8) — they are not a separate artifact and are the basis for the story's
     test cases.

     Every story opens with an As-is statement before its desired change. Use observed current
     behaviour, `Chưa có — luồng mới` for a genuinely new flow, or `Open — pending BA/PO/PM` when
     the sources do not settle it. Never infer current behaviour by negating the desired outcome.

     Story authoring:
     - For human interaction, name the persona and the value: "Là <persona>, tôi muốn <goal>, để
       <outcome>".
     - For a pure event or integration flow with no human action, name the trigger, the responsible
       system and the beneficiary: "Khi <trigger>, <system> thực hiện <capability>, để <beneficiary>
       đạt <outcome>". Never write "As the system" without naming who benefits.
     - Keep the need and value in the story. Screens, endpoints, schemas and implementation details
       belong in their owning documents.
     - Keep acceptance criteria in this story, in the table, never as a list or prose (spec §11.2).
       One row per criterion, `AC-NN` numbered within the story (cited as `US-NN AC-NN`, §13.4).
       One row = one observable behaviour: Given sets known state (never a user action), When is
       one action or event in business terms (no URL, screen field or endpoint), Then is an outcome
       the user or an outside system can observe, with concrete values ("phí = 0,15 %"), never
       "hợp lệ" or "báo lỗi phù hợp". A state is its label with its code (`Thất bại (FAILED)`); a
       message is the text the user reads, in quotes, with its code — a paraphrase is `Open —
       pending BA: câu hiển thị`. A criterion that needs several steps is several rows.
     - `Type` is one of `Happy path`, `Data variation`, `Edge case`, `Negative`. Cover the normal
       path and the relevant edge and failure cases: at least one `Happy path` row and one
       `Negative` row.
     - `Rules applied` cites the `BR-NN` (business-rules.md) and `SR-NN` (system-rules.md) the row
       exercises, by ID, a case of a system rule as `SR-NN C2`, or `—`. Every case of an `SR-NN`
       the story applies is cited by at least one row; a missing case or a missing `Happy path` or
       `Negative` row is `RULE_CASE_UNTESTED` (spec §8.4). Never copy a rule into the story; the
       requirement's `Business rule:` line already names its rules.

     Process. The business process is not drawn here: it is a BPMN file in `requirements/process/`,
     drawn with `aidlc-next` and approved at Requirements (spec §11.2). A story whose
     flow has more than one step names its L1 file and the steps it covers under `## Process`, with
     each step's element name in double quotes, exactly as labelled in the file. A one-step story
     writes `—`. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{US-01}}
- **Type:** user-story
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S5 Stories / Conceptual Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-01 @ APPR-00 · EPIC-01 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## As-is

> **As-is:** {{Hành vi hiện tại: dẫn store ID kèm tên store đặt cho nó trong ngoặc kép (`<CODE>-SRnn "<tên>"`, `<CODE>-BRnn`, `TP-NN`, `WF-nn`) nếu store có; nếu không, hành vi quan sát từ nguồn đã dẫn; hoặc `Chưa có — luồng mới`; nếu chưa xác định được thì `Open — pending BA/PO/PM`.}}

<!-- Do not derive As-is by negating the desired outcome. Keep the source or open question visible. -->

## Story

> Là {{PERSONA-01}}, tôi muốn {{năng lực}}, để {{lợi ích}}.

## INVEST check

<!-- Confirm all six before the story is Ready. Flag any that fail. -->
Independent · Negotiable · Valuable · Estimable · Small · Testable — {{xác nhận / ghi chú ngoại lệ}}.

## Process

- **L1:** {{`requirements/process/<flow-slug>.bpmn` · hoặc —}}
- **Steps:** {{"Tên bước 1", "Tên bước 2"}}

## Acceptance criteria (embedded · Given / When / Then)

| ID | Given | When | Then | Type | Rules applied |
|---|---|---|---|---|---|
| AC-01 | {{bối cảnh}} | {{hành động}} | {{kết quả đo được}} | Happy path | {{BR-01 · SR-01 C1}} |
| AC-02 | {{bối cảnh với giá trị khác}} | {{...}} | {{...}} | Data variation | {{SR-01 C2}} |
| AC-03 | {{trường hợp biên}} | {{...}} | {{...}} | Edge case | {{SR-01 C3}} |
| AC-04 | {{bối cảnh lỗi}} | {{...}} | {{...}} | Negative | {{SR-01 C4}} |

## Notes

<!-- Edge cases, out-of-scope for this story, linked TC-NN once tests exist. -->
- {{Nguồn / căn cứ cho As-is và story: store ID kèm tên store đặt cho nó (`<CODE>-SRnn "<tên>"`, `TP-NN "<tên>"`) nếu store có; nếu không, path · section · revision; hoặc `Open — pending ...`}}
- {{Ngoài phạm vi: ...}}
- {{Open — pending PO/PM: ...}}
