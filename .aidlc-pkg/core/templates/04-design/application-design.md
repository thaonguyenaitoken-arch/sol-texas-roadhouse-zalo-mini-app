# Application Design — {{solution / scope}}

<!-- Applicability: Applicable for any non-trivial solution scope (spec §11.3, S8). Consolidated
     system architecture; each major trade-off is promoted to an ADR (`adr.md`). Approved at the
     Architecture gate (SA). Class: Living. Language: en. Lives at
     `design/application-design.md`. -->

> {{Summary, at most five lines: what this architecture covers, where it stands, what happens
> next and who acts.}}

- **ID:** {{APPLICATION-DESIGN}}
- **Type:** application-design
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S8 Application Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-01 @ APPR-00 · conceptual-design @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-01, ADR-02}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Data stores

<!-- One row per store this design commits to. This is what binds the architecture to
     `data-model.md`: every `ENT-NN` the model owns resolves to a store named here, and a store with
     no entity behind it is either dead or an entity nobody wrote down. Cross-checking the two is a
     read of two tables, which is the whole reason this section exists. A store another team owns is
     listed with its owner and marked read-only for this project. -->

| Store | Kind | Owner | Entities it holds | Read / write by |
|---|---|---|---|---|
| {{orders (PostgreSQL)}} | {{relational}} | {{this project}} | {{ENT-01, ENT-03}} | {{order-svc writes · bff reads}} |
| {{core ledger}} | {{relational}} | {{another team}} | {{ENT-05}} | {{this project reads only}} |

## Architecture overview

<!-- C4-ish prose: components, responsibilities, boundaries. One diagram. -->

```mermaid
flowchart LR
  web -->|order-api| ordersvc[order-svc]
  ordersvc -->|margin check| marginsvc[margin-svc]
  ordersvc -->|FIX 4.4| fix[FIX gateway]
  ordersvc --> db[(order-db)]
```

## Components & responsibilities

| Component | Responsibility | Provides | Consumes |
|---|---|---|---|
| {{order-svc}} | {{order placement, margin gate}} | {{order-api (CTR-01)}} | {{margin-svc, FIX gateway}} |
| {{web}} | {{trader UI}} | {{—}} | {{order-api}} |

## Scenario walk (system level)

| Story / flow | Path through components | OK? |
|---|---|---|
| US-01 | {{web → order-api → order-svc → margin-svc → FIX gateway}} | {{yes / no}} |

## Key trade-offs → ADRs

- {{Sync vs async margin check → ADR-01}}
- {{FIX gateway ownership and session lifecycle → ADR-02}}
