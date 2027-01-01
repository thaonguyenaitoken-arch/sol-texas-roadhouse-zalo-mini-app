# Technical Design — {{SLICE-012 in components/order-svc}}

<!-- Applicability: Triggered when a work item changes component behavior (spec §11.4, §11.8).
     Class: Work record. Language: en. Split trigger at about 3,000 words — by component, never
     by cutting content (§11.11). Lives at `delivery/{{slices|hotfixes}}/{{ID}}/design.md`. The
     "Change impact" section is present only for an approved change intake (`INT-NN`, §3.5) or
     another triggered change (spec §11.6) — omit it entirely, not as an empty heading, when no
     upstream-approved artifact changes. Cites the Hub's
     `REQ`/`ENT`/`BR`/`CTR` and adds only scope-specific detail — never restates or redefines
     canonical requirements or entities (§12). Gate: Technical Design → Tech Lead, SA
     when the change carries architecture, shared-contract, cross-Unit, important-NFR, or
     infrastructure/topology impact (§5.1). -->

> {{What this design implements, for which component · its current review state · the next human
> gate and who acts.}}

- **ID:** {{DSN-SLICE-012-order-svc}}
- **Type:** design
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{components/order-svc}} · S10 Functional Design
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-001 @ APPR-00 · ENT-01 @ APPR-00 · BR-003 @ APPR-00 · US-07 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Logic & rules

{{Step-by-step behavior for this component. Decision points, business rules applied (cite
BR-NN), validation, idempotency, and edge cases. Present tense, declarative.}}

## Entities used

{{Reference the Hub data model — do not redefine fields. e.g. ENT-01, ENT-02.
Note which fields are read vs written and any invariants enforced here.}}

## Contracts consumed / provided

{{CTR-01 @ rev — endpoints this component calls or serves. Cite the contract ID; do not copy
the schema.}}

## FE components

{{Which screens/view models from the UI/UX spec this implements — or "Not Applicable — backend
service" for a headless component.}}

## Error handling

<!-- Codes are owned by the contract: this table cites `CTR-NN § Errors`, never restates a status
     code or error string (§11.11 rule 7, one fact, one place). -->

| Condition | Behavior | Surfaced as |
|---|---|---|
| {{margin check fails}} | {{reject order, no side effects}} | {{CTR-01 § Errors → MARGIN_INSUFFICIENT}} |
| {{duplicate client order id}} | {{idempotent replay of prior result}} | {{CTR-01 § Errors → duplicate/idempotency}} |
| {{downstream FIX gateway timeout}} | {{Open — pending SA — retry/backoff policy}} | {{CTR-01 § Errors → gateway timeout}} |

## Code flow

A Mermaid sequence of the **actual** code call path — one per significant action. Kept in step
with the code it describes (§12); a drifted diagram is `Impacted`, not silently stale.

```mermaid
sequenceDiagram
  actor User
  User->>OrderController: {{POST /orders}}
  OrderController->>OrderService: {{createOrder(dto)}}
  OrderService->>MarginPolicy: {{check(account, order)}}
  MarginPolicy-->>OrderService: {{ok | insufficient}}
  OrderService->>FixGateway: {{submit(order)}}
  FixGateway-->>OrderService: {{ack (clOrdID)}}
  OrderService->>OrderRepo: {{save(order)}}
  OrderRepo-->>OrderService: {{persisted}}
  OrderService-->>OrderController: {{result}}
  OrderController-->>User: {{201 Created}}
```

**Key functions / classes:** {{OrderController.create · OrderService.createOrder ·
MarginPolicy.check · FixGateway.submit — name the actual symbols so a reviewer can trace the
code. Note anything asynchronous or transactional (e.g. order persisted only after FIX ack).}}

## Test plan

The **agent derives** this approach from the requirements and acceptance criteria and
**generates and runs** the tests (§4.4). The test cases land in `test-case.md` and the executed
results in `verification.md`, not here.

- **In scope:** {{order placement path · margin check · idempotent replay}}
- **Out of scope:** {{FIX gateway internals (third party) · settlement (SLICE-020)}}
- **Framework:** {{jest | pytest | ...}}
- **Coverage target:** {{per quality-policy.md — e.g. 80% lines on changed code}}

**Types applied** — one row per type in `quality-policy.md` § Test types (§4.4), with the same
Owner. A type the policy marks `always` leaves only as `Not Applicable` with its reason.
`test-case.md` holds cases only for the types marked `yes`; adding a type later revises this
table first.

| Type | Owner | Applicable? | Focus |
|---|---|---|---|
| unit | {{Dev}} | {{yes}} | {{margin policy · validation branches}} |
| integration | {{Dev}} | {{yes}} | {{controller → service → repo}} |
| contract | {{Dev}} | {{yes if provider/consumer of CTR-01}} | {{order-api conformance}} |
| regression | {{Dev}} | {{yes}} | {{prior order behavior unchanged}} |
| security | {{Dev}} | {{triggered — auth/authz on order endpoints}} | {{ownership checks}} |
| e2e | {{QA}} | {{Not Applicable — backend service}} | {{—}} |
| data-reconciliation | {{Dev}} | {{Not Applicable — no parent MET-NN}} | {{—}} |

**Strategy:** {{how edge cases, error conditions, and each acceptance criterion map to a TC-NN in
`test-case.md`. Note fixtures/UAT-safe data only — the agent never runs against production
data (§13.3).}}

## Change impact

<!-- Present only for an approved change intake or another triggered change (spec §11.6). A
     requested revision to a work product still in review is NOT a change here (§5). -->

- **Trigger:** {{approved change INT-NN · defect beyond approved AC · upstream change}}
- **Summary:** {{what behavior/contract/data changes and why}}
- **Components affected:** {{components/order-svc · components/web}}
- **Contracts affected:** {{CTR-01 — breaking? expand-and-contract? flag?}}
- **Data / migration:** {{ENT-01 field added → DATA-MIG-NN — or "none"}}

**Impacted artifacts (→ IMP-NN):**

| Artifact | ID | Direction | Impact | IMP record |
|---|---|---|---|---|
| {{order contract}} | {{CTR-01}} | upstream | {{new field}} | {{IMP-00x — Open}} |
| {{web order screen}} | {{SLICE-014}} | downstream consumer | {{must adopt field}} | {{IMP-00x — Open}} |
| {{operations runbook}} | {{operations/order-svc-runbook.md}} | downstream | {{doc update}} | {{IMP-00x — Open}} |

**Compatibility / rollout strategy:**

- **Consumers to notify:** {{components/web · partner-x}}
- **Strategy:** {{expand-and-contract · N-1 window · feature flag · coordinated cutover CUTOVER-NN}}
- **If not backward-compatible:** {{write CUTOVER-NN covering merge/deploy order + rollback (§13.3)}}
