# Quality Policy

<!-- Template guidance, never copied into the artifact: Core, always required.
     `project-hub/.aidlc/quality-policy.md` classifies required automated evidence and defines
     which failures are waivable (spec §5.3). Class: control — edited in place, never archived.
     Language: en. It holds the project Definition-of-Done rubric; the per-work-item completion
     checklist lives in `verification.md` § Definition of Done.
     § Test types is drafted by the agent the first time a work item reaches S10b Test Planning
     and the table is absent (spec §4.4): one row per type, each with its reason, from what the
     Hub states. It is written once the SA — the Tech Lead where team.md has no SA — confirms it. -->

> {{Summary ≤5 lines: what is mandatory-blocking, what is waivable, and who waives it.}}

- **ID:** {{QUALITY-POLICY}}
- **Type:** quality-policy
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · all gates
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## Evidence classes (spec §5.3)

| Check | Class | Waivable? | Authority to waive |
|---|---|---|---|
| Safety / integrity / critical security | mandatory blocking | no | — |
| Contract compatibility | mandatory blocking | no | — |
| Build / required migration / required recovery | mandatory blocking | no | — |
| {{unit-test threshold on changed code}} | policy-waivable | yes | {{Tech Lead}} |
| {{lint / style}} | policy-waivable | yes | {{Tech Lead}} |
| {{failing check reproduced at the PROD commit the store's Freshness table records, outside the scope of the change, not worsened (a failure in the changed scope blocks the gate)}} | verified pre-existing | conditional | SA (§6.1) |
| {{UI conformance on backend-only}} | Not Applicable | — | — |

> The agent never offers a generic `Continue anyway`. A waivable failure is valid only with an
> immutable exception record (`01-audit-records/exception-waiver.md`) carrying evidence, impact,
> alternative verification, authority, expiry, and remediation reference.

## Test types (spec §4.4)

The project baseline every work item's `design.md` § Types applied is drawn from. `Why` states
the project fact that makes the type necessary — a component, a contract, a UI, an NFR, a metric
spec — so a reader can tell when it stops applying. Owner QA means the QA holder reviews the cases
and builds their test code after Dev completed; no QA in `team.md` → the Tech Lead reviews.

| Type | Required | Why | Trigger | Tool / runner | Owner | Waivable | Authority to waive |
|---|---|---|---|---|---|---|---|
| unit | {{always}} | {{business rules live in order-svc domain code}} | — | {{jest}} | Dev | {{yes — coverage threshold only}} | Tech Lead |
| integration | {{always}} | {{order-svc persists to Postgres and calls the FIX gateway}} | — | {{jest + testcontainers}} | Dev | {{no}} | — |
| contract | {{triggered}} | {{web consumes CTR-01 from order-svc}} | {{a change to a provider or consumer of a CTR-NN}} | {{Pact}} | Dev | no | — |
| e2e | {{triggered}} | {{traders place orders through the web UI}} | {{a change to a user journey}} | {{Playwright}} | QA | {{yes}} | Tech Lead |
| security | {{triggered}} | {{orders move client money (NFR-03)}} | {{auth, authz, money or personal data touched}} | {{OWASP ZAP · authz tests}} | Dev | no | — |
| regression | {{always}} | {{existing order flows must not change}} | — | {{CI suite}} | Dev | {{yes}} | Tech Lead |
| data-reconciliation | {{triggered}} | {{dashboards compute MET-NN}} | {{a Slice whose parent is a MET-NN}} | {{dbt tests}} | Dev | no | — |

<!-- `Waivable: no` for anything §5.3 makes mandatory blocking (critical security, contract
     compatibility). A `Fail` of a waivable type passes Technical Done only with an `EXC-NN`
     whose respondent is the Tech Lead; every other `Fail` is fixed. -->

## Coverage / quality targets

- **Changed-code coverage target:** {{e.g. 80% lines}}

## Human QA trigger policy (spec §4.4)

Human QA is optional; triggered only by: {{regulatory/financial criticality · non-automatable
acceptance · device/UX testing · large blast radius · requested independent assurance}}.

## Definition-of-Done rubric (project baseline — tailor per work item)

- [ ] Control fields valid; all `Parents` resolve (no orphan IDs)
- [ ] No fabricated values; every unknown is `Open — pending {role}`
- [ ] Acceptance criteria met for covered stories
- [ ] Automated tests authored **and executed**; every `TC-NN` of `test-case.md` reads `Pass` in `verification.md`, or `Excepted EXC-NN` with the Tech Lead as respondent
- [ ] Impacted required documents updated (`verification.md` § Documentation impact clean)
- [ ] Mandatory blocking checks pass; any waiver has an exception record
- [ ] Approval record created for the exact reviewed blob (§5.3)
