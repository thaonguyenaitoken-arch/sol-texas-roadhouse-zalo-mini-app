# Data Model — {{scope}} (system entities)

<!-- Applicability: Triggered by material data scope (spec §11.6). SA's technical entities; each
     gets a stable `ENT-NN` — a number with the name beside it, never the name alone (§13.4). FE and BE both derive from this. The Data dictionary is EMBEDDED here
     (an embedded section, §11.8); promote it to a standalone file only when it is published separately.
     Class: Living. Language: en. Split trigger at about 2,000 words of prose — by entity group into
     `design/data-model/<group>.md`, never by cutting detail (§11.11). Lives at
     `design/data-model.md`.

     Scale: a model of a few entities carries one `## ENT-NN · Name` section with a field table per
     entity, as below. A model of many entities — the case that established this rule had 33 —
     carries the `## Entity catalogue` table for every entity, and a field table only for the
     entities whose attributes a source actually fixes (a schema, a migration, a contract); an entity
     the sources name without fields is a catalogue row with `Fields: not fixed by any source`, never
     an invented table.

     This model says what is approved. What runs on PROD today is the project context store: cite
     its IDs (`CT-NN`, `<CODE>-SRnn`) or page for current behaviour, never restate it (spec §11.9.1,
     §13.4). -->

> {{Summary, at most five lines: what entities this model covers, where it stands, what happens
> next and who acts.}}

- **ID:** {{DATA-MODEL}}
- **Type:** data-model
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S8 Application Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-01 @ APPR-00 · conceptual-design @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Entity catalogue

<!-- Every entity, one row. Required when the model carries more entities than field tables; harmless
     when it carries few. `Owner` says which component writes it; `Store` where it lives; `Fields`
     points at the section below or says which source fixes them, or that none does. -->

| ID | Entity | Owner (writes) | Store | Fields |
|---|---|---|---|---|
| ENT-01 | Order | {{order-svc}} | {{orders (PostgreSQL)}} | § ENT-01 below |
| ENT-02 | Account | {{account-svc}} | {{accounts (PostgreSQL)}} | § ENT-02 below |
| {{ENT-03}} | {{Fee}} | {{billing-svc}} | {{billing (PostgreSQL)}} | {{not fixed by any source — Open — pending SA}} |

<!-- The per-entity table owns SHAPE — key, type, relationship. The data dictionary below owns
     UNIT and CONSTRAINT. A field whose constraint matters appears in both, stating a different fact
     in each, because one fact lives in one place (§11.11 rule 7). Repeating `> 0` here and in the dictionary is
     the no-copy rule broken in the smallest possible way, and the two copies drift. -->

## ENT-01 · Order
| Field | Type | Key / relationship | Notes |
|---|---|---|---|
| id | uuid | PK | |
| account_id | uuid | FK → ENT-02 | |
| side | enum(BUY, SELL) | — | values in the dictionary |
| qty | integer | — | range in the dictionary |
| status | enum(PENDING, FILLED, REJECTED) | — | transitions in the dictionary |

**Relationships:** Order *—1 Account · Order 1—* Fill

## ENT-02 · Account
{{repeat — fields, constraints, relationships}}

<!-- The business meaning of an entity is owned by the glossary
     (`project-context/shared/glossary.md`) and cited here by
     term, never restated. This document is the technical one: it names structures, keys, and
     relationships (spec §11.11 — two audiences, two standards; §11.11 rule 7, one fact, one place). -->

## ERD

```mermaid
erDiagram
  ACCOUNT ||--o{ ORDER : places
  ORDER ||--o{ FILL : has
```

## Lifecycle — retention, deletion, residency, lineage

<!-- Decided forward, not discovered afterwards. The project context store records what the running
     system already does; this section says what this design commits to. `Not Assessed` is a legal answer
     with a reason; an invented retention period is not (spec §2.1). -->

| Entity | Retention | Deletion or anonymisation | Residency | Where it comes from, where it goes |
|---|---|---|---|---|
| {{ENT-01}} | {{10 years — securities record keeping}} | {{never deleted; personal fields anonymised at year 10}} | {{VN only}} | {{written by order-svc; replicated to the reporting store nightly}} |

## Data dictionary

<!-- EMBEDDED, an embedded section (§11.8). The dictionary owns unit and constraint — its own facts (§11.11 rule 7, one fact, one
     place). Meaning cites the glossary term; it is not restated here. Promote to a standalone
     file only when published separately. -->

| Entity.field | Type | Meaning (glossary term) | Unit | Constraint |
|---|---|---|---|---|
| ENT-01.qty | integer | glossary: `order quantity` | shares | > 0 |
| ENT-01.status | enum | glossary: `order status` | — | PENDING → FILLED / REJECTED |
| ENT-02.margin_balance | decimal | glossary: `margin call` | VND | ≥ 0 |
