# Elicitation Plan: {{Feature / Project name}}

<!-- Template guidance, never copied into the artifact: Core, human-reviewed. Start this path
     during S2 Context Loading when the project needs deeper discovery before requirements
     authoring. The plan is prepared by the BA from the approved project context, knowledge
     sources and team authority; PO/PM confirms it at the Requirements gate. Lives at
     `discovery/elicitation-plan.md`. Class: living. Language: vi.

     This is the methodology and session plan, not the requirement itself. It chooses how the
     team will obtain evidence from stakeholders. The round records and the requirement brief are
     separate artifacts: a round verification is written once per round under
     `discovery/elicitation/rounds/`, while `discovery/requirement-brief.md` is the
     synthesis passed into S4 authoring. Do not create agent-only working files (`_source/`,
     `_audit/`, `_session-state/`) in the Hub; use interaction records and the work-item dossier
     for those working traces.

     Use the stakeholder names and authority exactly as the project sources provide them. An
     unknown person or unit is `Open — pending PO/PM`, never an invented name. The plan may be
     adjusted during elicitation; a material change updates this living document and records the
     decision that caused it. -->

> {{Tóm tắt, tối đa 5 dòng: kế hoạch này phục vụ việc gì, đang ở đâu, và vòng tiếp theo ai làm gì.}}

- **ID:** {{ELICITATION-PLAN}}
- **Type:** elicitation-plan
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S2 Context Loading
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{project.md @ APPR-00 · team.md @ APPR-00}}
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Context summary

<!-- Record only signals that affect technique choice. Cite the owning source for project facts;
     do not copy the Project Charter's vision or stakeholder register into this plan. -->

- **Domain:** {{lĩnh vực hoặc `Open — pending PO/PM`}}
- **Greenfield / Brownfield:** {{Greenfield | Brownfield}}
- **Regulated:** {{Yes — cite constraint or regulation | No | Open — pending PO/PM}}
- **Stakeholder access:** {{Full | Limited | Async only | Open — pending PO/PM}}
- **Timeline pressure:** {{Tight | Normal | Flexible | Open — pending PO/PM}}
- **Complexity signals:** {{integration count, user groups, rule density, or `Open — pending BA`}}
- **Context sources:** {{project.md · team.md · PROJECT-CHARTER when it exists · knowledge sources · project context store (brownfield)}}

## Elicitation technique selection

<!-- The BA proposes; PO/PM confirms. Select only techniques justified by this context. The matrix
     is a reference for the choice, not a checklist requiring every technique. -->

### Technique-context matrix

| Technique | Phù hợp nhất với | Chi phí thời gian | Chất lượng đầu ra | Dùng khi |
|---|---|---|---|---|
| **Interview 1-1** | Pain point sâu, kiến thức SME, chủ đề nhạy cảm | 30–60 phút | Sâu, ít độ phủ | Stakeholder có kiến thức riêng |
| **Workshop / JAD** | Căn chỉnh liên phòng ban, ra quyết định | 2–4 giờ | Căn chỉnh cao | Các bên đang bất đồng |
| **Observation** | AS-IS và workaround chưa được ghi lại | 2–8 giờ | Bắt được việc thực tế | Có khoảng cách giữa lời nói và thao tác |
| **Document analysis** | Chính sách, quy định, tài liệu hệ thống | 1–4 giờ | Nền tảng tốt | Có hệ thống hoặc quy định kế thừa |
| **Brainstorming** | Sinh lựa chọn và edge case | 1–2 giờ | Rộng, ít sâu | Không gian giải pháp chưa rõ |
| **Prototype walkthrough** | UI/UX và workflow | 1–2 giờ | Phát hiện hiểu sai sớm | Có giao diện hoặc trải nghiệm mới |
| **Focus group** | Mẫu hình của một nhóm người dùng | 90 phút | Có động lực nhóm | Nhiều người dùng cùng vai trò |
| **Survey** | Kiểm chứng định lượng | Async | Rộng, ít sâu | Cần số liệu từ tập người dùng lớn |
| **Event Storming** | Mô hình miền và business flow phức tạp | 2–4 giờ | Hiểu miền tốt | Có DDD hoặc nhiều quy tắc nghiệp vụ |
| **5-Why drilling** | Nguyên nhân gốc của một nhu cầu | 15–30 phút | Làm rõ vấn đề thật | Có câu “cần X” nhưng chưa rõ vì sao |

### Plan per stakeholder

<!-- Cite the stakeholder as `SH-NN`. Write the unit name beside the ID only while the Project Charter
     does not exist yet, and mark it as becoming that charter's §4 row: the Charter adopts these
     `SH` IDs and writes the name once (Charter §4). Once the Charter exists, cite `SH-NN` alone. -->

| Stakeholder | Kỹ thuật | Round | Pre-work | Đầu ra cần có |
|---|---|---:|---|---|
| {{SH-01 · đúng tên từ nguồn}} | {{Interview + 5-Why}} | 1 | {{đọc intent / brief}} | {{problem và success signal}} |
| {{SH-02 · đúng tên từ nguồn}} | {{Workshop}} | 1 | {{gửi stakeholder map}} | {{scope và priority}} |
| {{SH-03 · người dùng chính}} | {{Interview + Observation}} | 1 | {{câu hỏi trước buổi}} | {{AS-IS và edge cases}} |
| {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

## Session preparation

- [ ] Mục tiêu buổi làm việc nói rõ quyết định hoặc thông tin cần chốt.
- [ ] Đúng stakeholder và authority được xác định từ nguồn dự án/RACI hiện hành.
- [ ] Pre-read đã gửi và có link tới nguồn.
- [ ] Thời lượng được time-box.
- [ ] Người ghi nhận và cách lưu câu trả lời đã thống nhất.
- [ ] Định dạng đầu ra, action item và owner được thống nhất.
- [ ] Có kế hoạch đóng open item sau buổi làm việc.

## Risks to elicitation quality

| Rủi ro | Cách giảm thiểu |
|---|---|
| Stakeholder nói điều họ muốn thay vì điều họ thực sự làm | Thêm observation và đối chiếu với nguồn khác |
| Group-think trong workshop | Interview riêng trước, workshop dùng để căn chỉnh |
| BA dẫn dắt câu trả lời | Dùng câu hỏi mở, tránh gợi ý giải pháp |
| Recency bias | Hỏi ví dụ trải dài qua nhiều thời điểm |
| Vắng tiếng nói của người dùng hoặc đơn vị liên quan | Ghi `Open — pending {role}` và đặt câu hỏi xác nhận |
| Câu trả lời mơ hồ hoặc không đo được | Ép về scenario, ví dụ, baseline, target, method và owner |

## Notes and assumptions

- {{Giả định phục vụ việc chọn kỹ thuật, kèm nguồn hoặc `Open — pending {role}`.}}
- {{...}}

## Next round

- **Round tiếp theo:** {{Round 1 | Round 2 | Handoff to S4}}
- **Câu hỏi còn mở:** {{OI-NNNN / INT-NNNN / hoặc `Không có`}}
- **Người thực hiện:** {{BA / PO/PM / stakeholder đúng tên trong nguồn}}
