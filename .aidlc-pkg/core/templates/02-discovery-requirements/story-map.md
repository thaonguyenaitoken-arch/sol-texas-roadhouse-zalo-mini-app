# Story Map: {{Product / Journey name}}

<!-- Template guidance, never copied into the artifact: Triggered when the story set benefits from
     a journey view. Lives at `requirements/story-map.md`. Class: living. Language: vi. Read
     left-to-right as the user journey (the activity backbone); read top-down as priority, sliced
     by release. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{STORY-MAP}}
- **Type:** story-map
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S5 Stories / Conceptual Design
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PRD-NN @ APPR-00 · EPIC-NN @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Backbone and slices

<!-- Columns = activities in journey order (the backbone). Rows = release slices, highest
     priority on top. Cells hold US-NN. Leave a cell blank where an activity has no story
     in that release. -->

| Hoạt động → | {{Mở tài khoản}} | {{Đặt lệnh}} | {{Quản lý ký quỹ}} | {{Thanh toán / báo cáo}} |
|---|---|---|---|---|
| **Release 1 (MVP)** | {{US-01}} | {{US-03}} | {{US-05}} | {{US-07}} |
| **Release 2** | {{US-02}} | {{US-04}} | {{US-06}} | |
| **Sau này** | | | {{US-08}} | {{US-09}} |

## Notes

- {{Ràng buộc trình tự hoặc phụ thuộc, hoặc `Open — pending PO/PM`}}
