# Component Design — {{component}}

<!-- Applicability: Triggered when a component needs internal design beyond the system view
     (spec §11.3). Describes one component's internal structure — modules, responsibilities,
     internal interfaces, key classes — distinct from the governance `components.md` repo map and
     from `application-design.md`'s system view. Class: Living. Language: en.
     Lives at `design/component-<name>.md`. -->

> {{Summary, at most five lines: what this component's internal design covers, where it stands,
> what happens next and who acts.}}

- **ID:** {{COMPONENT-DESIGN-order-svc}}
- **Type:** component-design
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{components/order-svc}} · S8 Application Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{application-design @ APPR-00 · REQ-01 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Internal structure

<!-- Modules/layers inside the component and how they collaborate. One diagram if useful. -->

```mermaid
flowchart TB
  api[order-api handler] --> svc[OrderService]
  svc --> margin[MarginClient]
  svc --> repo[OrderRepository]
  repo --> db[(order-db)]
```

## Modules & responsibilities

| Module / layer | Responsibility | Internal interface |
|---|---|---|
| {{OrderService}} | {{orchestrate placement + margin gate}} | {{place(cmd): OrderId}} |
| {{MarginClient}} | {{call margin-svc, map errors}} | {{check(accountId, notional)}} |
| {{OrderRepository}} | {{persist ENT-01}} | {{save / findById}} |

## Key classes / modules

- {{`OrderService` — transaction boundary; idempotency-key handling}}
- {{`FixSessionManager` — FIX 4.4 session lifecycle}}

## Internal decisions

- {{Retry / idempotency approach → ADR-00x}}
