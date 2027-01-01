# Data Model — Tích Sản (system entities)

> Five entities behind the Tích Sản recurring purchase plan: the plan a customer signs up for, the
> cycle it produces each month, the instruction sent to the core trading gateway, the fund basket
> it buys, and the cash sub-account it draws on. Approved 2026-03-18. Next: SA closes ENT-05, whose
> fields no source fixes, before SLICE-07 starts.

- **ID:** DATA-MODEL
- **Type:** data-model
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** project · S8 Application Design
- **Status:** Approved
- **Freshness:** Current
- **Parents:** REQ-04 @ APPR-14 · conceptual-design @ APPR-11
- **Supersedes:** —
- **Decisions:** ADR-003, ADR-006
- **Verified against:** 4c1e9b7
- **Approved:** APPR-19 · 2026-03-18

## Entity catalogue

| ID | Entity | Owner (writes) | Store | Fields |
|---|---|---|---|---|
| ENT-01 | SavingsPlan | tichsan-plan-svc | tichsan (PostgreSQL) | § ENT-01 below |
| ENT-02 | PlanCycle | tichsan-plan-svc | tichsan (PostgreSQL) | § ENT-02 below |
| ENT-03 | PurchaseInstruction | tichsan-exec-svc | tichsan (PostgreSQL) | § ENT-03 below |
| ENT-04 | FundBasket | product operations, outside this project | published by aps-core-trading; mirrored read-only | fixed by CTR-03 §2.2 — mirrored, never written here |
| ENT-05 | CashSubAccount | aps-core-trading | core trading ledger | not fixed by any source — Open — pending SA |

## ENT-01 · SavingsPlan

The plan a customer signs up for once. It is the only entity a customer edits directly.

| Field | Type | Key / relationship | Notes |
|---|---|---|---|
| id | uuid | PK | |
| customer_id | varchar(16) not null | — | APS trading account number; not a personal identifier |
| cash_sub_account_id | varchar(24) not null | FK → ENT-05 (logical, cross-system) | no database constraint: the ledger is another system's |
| basket_code | varchar(12) not null | FK → ENT-04 | |
| amount_vnd | bigint not null | — | the amount per cycle; BR-05 divides it by the reference price |
| debit_day | smallint not null | — | the day the customer chose; BR-01 moves the cycle, never this value |
| status | enum(ACTIVE, PAUSED, CANCELLED) not null | — | |
| activated_at | timestamptz not null | — | |
| cancelled_at | timestamptz | — | null when status is not CANCELLED; BR-04: cancellation binds the next cycle, not the current one |

**Relationships:** SavingsPlan 1—* PlanCycle · SavingsPlan *—1 FundBasket · SavingsPlan *—1
CashSubAccount

## ENT-02 · PlanCycle

One row per month per plan, written when the scheduler resolves the debit date, before anything is
sent anywhere. It carries the outcome of the cycle, including the outcomes where nothing was bought.

| Field | Type | Key / relationship | Notes |
|---|---|---|---|
| id | uuid | PK | |
| plan_id | uuid not null | FK → ENT-01 | |
| period | char(7) not null | — | |
| scheduled_date | date not null | — | after BR-01 has moved it off a non-trading day |
| deferred_from | date | — | null unless BR-01 moved it; the reason the date differs from debit_day |
| status | enum(PENDING, INSTRUCTED, SKIPPED_INSUFFICIENT_FUNDS, SKIPPED_PAUSED, FAILED) not null | — | |
| available_cash_vnd | bigint | — | null until the balance is read; what the balance check saw, kept for the customer notice |
| decided_at | timestamptz | — | null while PENDING |

**Unique:** (plan_id, period) — the constraint that makes REQ-04 criterion 1 hold when the
scheduler runs twice.

**Relationships:** PlanCycle *—1 SavingsPlan · PlanCycle 1—0..1 PurchaseInstruction

## ENT-03 · PurchaseInstruction

What was sent to the core trading gateway, and what came back. This project owns the instruction;
it does not own the order, the fill, or the fee.

| Field | Type | Key / relationship | Notes |
|---|---|---|---|
| id | uuid | PK | |
| cycle_id | uuid not null | unique, FK → ENT-02 | one instruction per cycle at most |
| basket_code | varchar(12) not null | — | copied at send time; the basket may be reweighted later |
| quantity | integer not null | — | BR-05 rounds down |
| reference_price_vnd | integer not null | — | the price the quantity was computed from |
| gateway_ref | varchar(32) | — | null until accepted; the core trading system's own identifier |
| state | enum(SENT, ACCEPTED, REJECTED) not null | — | terminal states of the order live in core trading, not here |
| sent_at | timestamptz not null | — | |

**Relationships:** PurchaseInstruction 1—1 PlanCycle

## ENT-04 · FundBasket, ENT-05 · CashSubAccount

Neither is written by this project.

**ENT-04** is published by the core trading system and mirrored read-only; its fields are fixed by
contract CTR-03 §2.2 and are not restated here (§11.11 rule 7, one fact, one place). What this project stores
is `basket_code` and nothing else.

**ENT-05** is a ledger record in the core trading system. No contract, schema, or migration
available to this project fixes its fields — the only access is a balance query — so this document
does not describe them. Open — pending SA: obtain the ledger's field contract from the core trading
team, or record that the balance query is the whole of the interface.

## ERD

```mermaid
erDiagram
  SAVINGS_PLAN ||--o{ PLAN_CYCLE : produces
  PLAN_CYCLE ||--o| PURCHASE_INSTRUCTION : instructs
  SAVINGS_PLAN }o--|| FUND_BASKET : buys
  SAVINGS_PLAN }o--|| CASH_SUB_ACCOUNT : draws_on
```

## Lifecycle — retention, deletion, residency, lineage

| Entity | Retention | Deletion or anonymisation | Residency | Where it comes from, where it goes |
|---|---|---|---|---|
| ENT-01 SavingsPlan | kept while the trading account is open, then per the account's own retention | never deleted by this project; customer_id is an account number, not a personal field | VN only | written by tichsan-plan-svc from the app; read by tichsan-exec-svc |
| ENT-02 PlanCycle | same as ENT-01 | never deleted; it is the evidence for a cycle the customer was told about | VN only | written by tichsan-plan-svc; nothing outside this project reads it |
| ENT-03 PurchaseInstruction | Not Assessed — the retention of order evidence is set by the core trading system's own policy and this project has not been given it. Open — pending SA | Not Assessed, same reason | VN only | written by tichsan-exec-svc; sent to aps-core-trading |
| ENT-04 FundBasket | not retained — mirrored, refreshed from source | not applicable | VN only | published by aps-core-trading |
| ENT-05 CashSubAccount | not stored | not applicable | VN only | queried, never persisted |

## Data dictionary

| Entity.field | Type | Meaning (glossary term) | Unit | Constraint |
|---|---|---|---|---|
| ENT-01.amount_vnd | bigint | glossary: `số tiền kỳ trích` | VND | multiple of 100000 — Open — pending BA: no approved rule states it |
| ENT-01.debit_day | smallint | glossary: `ngày trích` | day of month | 1..28 |
| ENT-02.period | char(7) | glossary: `kỳ trích` | — | YYYY-MM |
| ENT-02.available_cash_vnd | bigint | glossary: `số dư khả dụng` | VND | not negative |
| ENT-03.quantity | integer | glossary: `khối lượng` | units | multiple of the basket quantity step |
| ENT-03.reference_price_vnd | integer | glossary: `giá tham chiếu` | VND per unit | greater than zero |
