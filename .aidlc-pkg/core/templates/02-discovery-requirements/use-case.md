# UC-01 · {{Tên use case}}

<!-- Template guidance, never copied into the artifact: Triggered when PO/PM chooses the Use Case
     authoring path for a project or requirement that needs actor/system interaction detail. One
     living file per UC-NN at `requirements/use-case/UC-NN.md`, which a Slice edits in place; a Hotfix keeps `delivery/<kind>/<ID>/requirements/use-case/UC-NN.md` in its dossier. Only new and
     affected cases are authored; an affected one cites `UC-NN @ <source path>@<blob>` in
     `Supersedes:`, never merged back (§13.2). Class: living. Language: vi. Human readers:
     PO/PM, BA, QA and BizUser; PO/PM approves at the Requirements gate.

     Reserve UC-NN in registry.md before use (§13.4). Trace the case to its REQ-NN. Each flow step
     cites, in `Rules applied`, the `BR-NN` (requirements/business-rules.md) and `SR-NN`
     (requirements/system-rules.md) it applies, by ID, a case as `SR-NN C2`, or `—`; never copy a rule here (§11.2).
     The business process is the BPMN file in `requirements/process/`, not redrawn here: a case
     whose flow has more than one step names its L1 file in the Context table.

     Every case starts with an As-is statement. If current behaviour is not known, write
     `Open — pending BA/PO/PM` and leave the question visible; never derive As-is by negating the
     desired outcome. Use `Main` for the normal flow, `A1`, `A2` ... for alternatives, and `E1`,
     `E2` ... for exceptions. This template describes the business interaction; API, data model,
     screen and implementation details stay in their owning artifacts. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{UC-01}}
- **Type:** use-case
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-NN @ APPR-00 · or @ draft}}
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Context

<!-- One row describes this case; its UC-NN is the stable reference. -->

| Tên use case | Tác nhân chính | Trigger | Tiền điều kiện | Hậu điều kiện | Truy vết từ requirement | Quy trình (BPMN L1) |
|---|---|---|---|---|---|---|
| {{Tên ca sử dụng}} | {{PERSONA-01 hoặc vai trò}} | {{Sự kiện bắt đầu}} | {{Điều kiện trước khi chạy}} | {{Kết quả sau khi chạy}} | {{REQ-01}} | {{`requirements/process/<flow-slug>.bpmn` · hoặc —}} |

## Use case

<!-- One case may trace to more than one requirement; cite each ID above. -->

> **As-is:** {{Hành vi hiện tại: dẫn store ID kèm tên store đặt cho nó trong ngoặc kép (`<CODE>-SRnn "<tên>"`, `<CODE>-BRnn`, `TP-NN`, `WF-nn`) nếu store có; nếu không, hành vi quan sát từ nguồn đã dẫn; hoặc `Open — pending BA/PO/PM`.}}

| # | Actor | Action | System response | Flow | Rules applied |
|---|---|---|---|---|---|
| 1 | {{Tác nhân}} | {{Hành động}} | {{Phản hồi của hệ thống}} | Main | {{BR-01 · hoặc —}} |
| 2 | {{Tác nhân}} | {{Hành động}} | {{Phản hồi của hệ thống}} | Main | {{BR-01 · SR-01}} |
| A1 | {{Tác nhân}} | {{Hành động thay thế}} | {{Phản hồi}} | Alternative | {{SR-01}} |
| E1 | {{Tác nhân / hệ thống}} | {{Tình huống lỗi}} | {{Phản hồi / cách xử lý}} | Exception | {{BR-03}} |

<!-- `Rules applied` links to the owning rule file and ID, for example
     `[BR-01](../business-rules.md#rules)` or `[SR-01](../system-rules.md)`. The link makes
     navigation work in both directions without restating the rule. Add rows only for behaviour supported by cited
     sources; unresolved rows are `Open — pending {role}`. -->

## Open items

- {{Open — pending BA/PO/PM: chi tiết luồng, actor, rule hoặc trạng thái chưa được xác nhận.}}
