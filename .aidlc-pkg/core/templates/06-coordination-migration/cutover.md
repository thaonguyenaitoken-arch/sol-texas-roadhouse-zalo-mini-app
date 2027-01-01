# Coordinated Cutover — {{CUTOVER-NN}}

<!-- Applicability: **Triggered** when a non-backward-compatible, non-flaggable multi-component
     activation groups several Slices (spec §13.3, §5.1). This is a
     coordination record, **not a branch model**. Not Applicable when every merged change is
     backward-compatible or feature-flagged — record the reason in `artifact-index.md`. Attempt
     expand-and-contract, versioning, or feature flags **before** a hard cutover. Lives at
     `delivery/cutovers/{{CUTOVER-NN}}/` (spec §10.2, §13.3); on close the dossier moves once into
     `archive/` (§11.11). -->

> {{Summary ≤5 lines: which Slices this cutover groups, the sequence, and where rehearsal and approval stand.}}

- **ID:** {{CUTOVER-01}}
- **Type:** cutover
- **Readers:** PO/PM · SA · Tech Lead · DevOps / SRE
- **Scope / Stage:** {{grouped work items}} · S16–S17 coordination
- **Status:** {{Draft | In review | Approved | Done | Cancelled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{SLICE-07 @ APPR-00 · SLICE-09 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-0xx}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Composition

| Component | Current | Target |
|---|---|---|
| {{components/order-svc}} | {{SHA / tag}} | {{SHA}} |
| {{components/web}} | {{SHA / tag}} | {{SHA}} |

## Compatibility & why hard cutover
- **Expand-and-contract / versioning / flags attempted:** {{outcome, or why infeasible}}
- **Breaking surface:** {{shared contract CTR-NN · schema · FIX session}}

## Merge / build / deploy order
1. {{ops/ci-cd build order · component sequence}}
2. {{...}}

## Flags & configuration
- {{feature flags, config keys, and their cutover values}}

## UAT & rollback rehearsal
- **UAT rehearsal:** {{Open — pending Tech Lead}} <!-- against UAT-safe data only -->
- **Rollback rehearsal:** {{Open — pending SRE}} — see `rollback-plan.md`

## Abort criteria & observability
- **Abort if:** {{settlement mismatch · error-rate threshold · failed validation invariant}}
- **Observability:** {{dashboards / alerts / signals watched during the cutover window}}

## Authorities & SRE handoff
- **Technical plan:** SA · **Business scope / activation:** PO/PM · **Production execution:** SRE
- **SRE handoff package:** {{operations-runbook.md @ rev}}

<!-- A work item in a mandatory cutover group is not independently activatable (§13.3).
     Production promotion, deploy-order execution, and rollback are SRE-owned (§13). -->
