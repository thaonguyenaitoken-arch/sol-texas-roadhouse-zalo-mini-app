# Elicitation Verification: Round {{N}} — {{Feature / Project name}}

<!-- Template guidance, never copied into the artifact: Core, human-reviewed, one artifact per
     completed elicitation round. The agent creates a copy at
     `discovery/elicitation/rounds/round-<N>-verification.md` after the BA confirms that the
     round's questions were answered. It is prepared from the question/answer interaction records
     and cited sources; BA reviews it before the next round or before the Requirements gate.
     Class: living while the elicitation path is active; archive it with the elicitation package
     when the work is closed. Language: vi.

     This file verifies evidence quality. It does not silently resolve conflicts, invent missing
     answers, or become a second requirements document. Every unresolved fact remains
     `Open — pending {role}` and every assumption is linked to the owning project record. The
     result tells the BA whether to continue the loop or hand off to S4 synthesis. -->

> {{Tóm tắt, tối đa 5 dòng: round này đã làm rõ gì, còn vướng gì, và quyết định tiếp theo là gì.}}

- **ID:** {{ELICITATION-VERIFICATION-ROUND-{{N}}}}
- **Type:** elicitation-verification
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S2 Context Loading → S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{ELICITATION-PLAN @ APPR-00 · INT-NNNN}}
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

**Round:** {{N}} · **Generated:** {{ISO 8601}} · **Source:** {{INT-NNNN interaction record(s) and cited sources}}

## A. Summary

| Aspect | Status |
|---|---|
| Questions answered | {{All / Partial — list Q-IDs / Not answered}} |
| Conflicts | {{None / count — list Q-IDs}} |
| Vague or unmeasurable answers | {{Clean / count — list Q-IDs}} |
| New assumptions | {{count → cite owning record}} |
| New edge cases | {{count → list}} |

## B. Issues

<!-- Record each issue once. Categories are fixed so the next round can use the Action column
     directly. A conflict stays open until its sources are reconciled; an assumption is not a
     confirmed fact. -->

| # | Category | Where (Q-ID) | Vấn đề | Action |
|---:|---|---|---|---|
| 1 | {{conflict / vague / unmeasurable / assumption / edge-case / 5why / empty}} | {{Q-01}} | {{mô tả vấn đề, không kết luận thay stakeholder}} | {{round tiếp / log assumption / reconcile / accepted by role}} |
| 2 | {{...}} | {{...}} | {{...}} | {{...}} |

- **Assumption records:** {{A-NN / path, or `Không có`}}
- **Open interactions:** {{INT-NNNN, or `Không có`}}

## C. 5-Why drill

<!-- This review is mandatory for every round. If no candidate exists, write that explicitly. -->

| “We need X” | Chuỗi Why → nguyên nhân gốc | Kết quả |
|---|---|---|
| {{Nhu cầu được nêu}} | {{Why 1 → Why 2 → ... → root cause}} | {{Confirmed / Open — pending {role}}} |
| {{None this round}} | — | — |

## D. Decision

**LOOP** nếu có ít nhất một conflict chưa giải quyết, vùng scope/regulatory quan trọng còn rỗng,
edge case mới cần hỏi tiếp, hoặc có từ ba vấn đề chất lượng chưa hạ xuống được assumption có owner.

**HANDOFF TO S4** nếu các vấn đề còn lại đã được log đúng owner, không còn conflict chưa giải quyết,
và mỗi requirement quan trọng có acceptance signal kiểm chứng được. Handoff không biến assumption
thành fact và không thay thế phê duyệt Requirements gate.

- **Recommendation:** {{LOOP — tạo round {{N+1}} | HANDOFF TO S4}}
- **Confidence:** {{High | Medium | Low}}
- **Rationale:** {{lý do dựa trên bảng B và nguồn đã dẫn}}

## E. Next-round question seed

<!-- Chỉ có khi chọn LOOP. Lấy từ Action ở bảng B; không tạo lại câu hỏi đã đóng. -->

1. {{[OPEN] — câu hỏi lấy từ issue chưa đóng}}
2. {{[DOC] / [WORKSHOP] / [5WHY] — câu hỏi tiếp theo}}

## F. Audit and handoff notes

- **Round result recorded in:** {{INT-NNNN / interaction records}}
- **Brief input:** {{discovery/requirement-brief.md khi HANDOFF TO S4 | chưa tạo}}
- **BA next action:** {{review round / answer questions / approve handoff}}
