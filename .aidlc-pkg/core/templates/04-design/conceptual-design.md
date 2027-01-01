# Conceptual Design — {{scope}}

<!-- Applicability: Optional / Triggered (spec §11.3). Include only when object relationships are
     not obvious; skip for trivial, UI-only, or fix work. This is the business logical model
     (pre-technical) — distinct from the SA system model in `data-model.md`, and read by business
     readers (PO/PM gate) rather than a purely technical audience. Approved as part of the
     Requirements gate. Class: Living. Language: vi. Lives at
     `design/conceptual-design.md`. -->

> {{Summary, at most five lines: what business objects this model covers, where it stands, what
> happens next and who acts.}}

- **ID:** {{CONCEPTUAL-DESIGN}}
- **Type:** conceptual-design
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{scope}} · S5 Stories / Conceptual Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{US-01 @ APPR-00 · US-02 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{INT refs}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Outcome expectation

<!-- What this scope must achieve, restated as a property/state. -->
{{Mọi lệnh được đặt đều được kiểm tra ký quỹ tài khoản trước khi chuyển tới FIX order gateway.}}

## Stories in scope

{{US-01, US-02, ...}}

## Business objects (logical model)

| Đối tượng | Thuộc tính chính (kiểu logic) | Quan hệ (bản số) |
|---|---|---|
| {{Lệnh (Order)}} | {{id, status, side, qty: number}} | {{Lệnh *—1 Tài khoản}} |
| {{Tài khoản (Account)}} | {{id, margin balance: money}} | {{Tài khoản 1—* Lệnh}} |

## Traceability walk (proof of sufficiency)

> Đi qua **từng** story bằng mô hình này. Nếu một story không thể diễn giải được, mô hình chưa đầy
> đủ — hãy sửa trước khi sang kiến trúc.

| Story | Đi qua các đối tượng | Đủ chưa? |
|---|---|---|
| US-01 | {{Tài khoản đặt Lệnh → Lệnh được kiểm tra với số dư ký quỹ}} | {{có / không}} |
| US-02 | {{...}} | {{...}} |

## Gaps found

- {{Bất cứ điều gì việc kiểm tra phát hiện ra — hoặc "không có".}}
