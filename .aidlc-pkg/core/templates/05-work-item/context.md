# Context — {{SLICE-012}}

<!-- Applicability: Core per work item, DERIVED. Class: Derived (spec §10.1, §12.1) — rebuilt
     whole, never hand-edited, never an approval subject. Language: en. One `Rebuilt from:` line
     plus the fixed fields below. Lives at `.aidlc/derived/context/{{ID}}.md`. Regenerated at the
     start of every stage/capability execution (§12) so the agent executes only against reconciled
     context, never conversational memory. **Deleted, not archived, when the dossier moves to
     `archive/`** (spec §11.4, §11.11). -->

> {{Current stage · whether context is reconciled or blocked on an open ambiguity/impact.}}

- **ID:** {{SLICE-012}} (context view)
- **Type:** dossier-context
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** delivery · {{current S-capability}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Supersedes:** —
- **Rebuilt from:** {{hub commit SHA}}

- **Rebuilt at:** {{2026-07-19T14-30-00Z}} · **by:** {{agent identity}}

## Project frame

- **Profile:** {{greenfield · backend · slice}} (from `project.md`)
- **Current lifecycle / stage:** {{in-progress · S14a Implementation}}
- **Current mainstream:** {{activated YYYY-MM-DD · EVT-0030}} (from `mainstream.md`)

## Parents pinned (exact revisions — §12)

| Parent | ID | Revision | State |
|---|---|---|---|
| {{requirement}} | {{REQ-001}} | {{@ SHA}} | {{Current | Impacted}} |
| {{contract}} | {{CTR-01}} | {{@ SHA}} | {{Current}} |

## Applicable inputs

- **Requirements / business rules:** {{REQ-001 · BR-003}}
- **Contracts & decisions:** {{CTR-01 @ rev · ADR-00x}}
- **NFRs:** {{NFR-001 latency budget · NFR-006}}
- **Risks / blockers / open interactions:** {{RISK-04 · blocker: Open — pending SA · INT-00x}}

## Outputs & gate

- **Required outputs this stage:** {{design.md (logic, code flow, tests) · verification.md}}
- **Next human gate:** {{Technical Design → Tech Lead (SA if contract/cross-Unit/NFR/infra impact) — §5.1}}

## Reconciliation status

- **Missing / stale / impacted / conflicting parents:** {{none — or list with IMP-NN}}
- **Open ambiguities to ask:** {{none — or "Open — pending {role}"}}

<!-- Blocking impacts block Done/activation until reconciled (§12). If a parent is Impacted,
     record the IMP-NN and do not present the gate until Freshness returns to Current. -->
