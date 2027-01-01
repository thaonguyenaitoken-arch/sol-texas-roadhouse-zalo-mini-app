# Delivery Plan: {{Scope name}}

<!-- Template guidance, never copied into the artifact: Core, always required once scope is
     decomposed. Output of S6 Workflow Planning; lives at `requirements/delivery-plan.md`. Class:
     living. Language: vi. It is an **automated checkpoint**, not a standalone gate — it is
     presented and approved within the **Delivery Scope/Ready** review (§7 S6, §5.1). Records the
     resolved applicable stages, required documents, and the slice decomposition with
     dependencies and sequence. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{DELIVERY-PLAN}}
- **Type:** delivery-plan
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S6 Workflow Planning
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PRD-NN @ APPR-00 · REQ-NN @ APPR-00 · STORY-MAP @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Resolved applicable stages

<!-- From Entry × Scope × Work type (§6). Mark Not Applicable stages with a
     reason; a Not Applicable stage is not reported missing. -->
- {{S7 UI/UX: Applicable / Not Applicable — phạm vi backend}}
- {{S8 Application Design: Applicable}}
- {{S13 Infrastructure Design: Triggered — có ảnh hưởng đến topology}}
- {{... các giai đoạn khác}}

## Required documents

<!-- The applicable document set this scope must produce before Done/activation (§11.6). -->
- {{hợp đồng giao tiếp (REST/FIX) · mô hình dữ liệu · thiết kế NFR · verification · bàn giao SRE}}
- {{Open — pending SA: bất kỳ tài liệu bắt buộc nào chưa xác định}}

## Decomposition and sequence

<!-- One row per SLICE-NN (or DATA-MIG-NN / CUTOVER-NN where the work type applies). Each work
     item lists dependencies and the affected component repos (components/<name>/...). Stable IDs
     from registry.md. -->

| Hạng mục công việc | Phạm vi | Phụ thuộc vào | Repo bị ảnh hưởng | Trình tự |
|---|---|---|---|---|
| {{SLICE-01}} | {{cảnh báo gọi ký quỹ}} | — | {{components/margin-svc}} | 1 |
| {{SLICE-02}} | {{gửi thông báo}} | {{SLICE-01}} | {{components/notify-svc}} | 2 |
| {{SLICE-03}} | {{...}} | {{...}} | {{...}} | {{...}} |

## Open items

- Open — pending Tech Lead: {{vướng mắc về năng lực / mức độ sẵn sàng kỹ thuật cho một lần pull}}
