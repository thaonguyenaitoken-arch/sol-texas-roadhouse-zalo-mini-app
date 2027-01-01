# Discovery Item: {{Short title}}

<!-- Template guidance, never copied into the artifact: Triggered whenever a question,
     opportunity, or hypothesis enters the Discovery Track. One `DISC-NN` per item; lives at
     `discovery/items/DISC-NN.md`, which a Slice edits in place; a Hotfix keeps
     `delivery/<kind>/<ID>/discovery/items/DISC-NN.md` in its dossier instead — only a new or
     affected item, never merged back (spec §13.2). Class: living. Language: vi. Discovery runs continuously and
     independently from Delivery (§4.1) — a discovery item does not start Delivery; its Outcome
     may spawn a requirement or epic that later enters the Ready queue. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{DISC-01}}
- **Type:** discovery-item
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** discovery · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PROJECT-CHARTER @ APPR-00 · or @ draft}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## What / Why

<!-- The question, opportunity, or problem worth exploring, and why it matters to the organisation. -->
{{Chúng ta đang tìm hiểu điều gì, và vì sao là lúc này?}}

## Hypothesis

<!-- A falsifiable statement. "We believe {change} for {user} will produce {outcome}." -->
{{Giả thuyết có thể kiểm chứng, hoặc `Open — pending PO/PM`.}}

## Findings (evidence)

<!-- Cite sources from knowledge-sources.md; never present inference as fact (Rule 0). -->
- {{Bằng chứng, số liệu, ghi chú phỏng vấn — kèm nguồn}}
- {{Bằng chứng, hoặc `Open — pending {role}`}}

## Outcome

<!-- Exactly one resolution. Cross-reference the artifact created, or record the drop reason. -->
- **Kết luận:** {{Promoted → REQ-NN / EPIC-NN · hoặc Dropped · hoặc Deferred}}
- **Lý do:** {{vì sao có kết luận này}}
- **Người ghi nhận:** {{PO/PM · vai trò đang thực hiện · INT-NN}}
