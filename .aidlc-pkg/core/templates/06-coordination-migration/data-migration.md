# Application Data Migration — {{DATA-MIG-NN}}

<!-- Applicability: **Triggered** by application data transformation inside the active Slice
     (spec §13.3, §11.6). It has its own dossier, scheduled inside the Slice that needs it (which
     cites the ID), and **no** branch of its own. Not Applicable when no application data is
     transformed — record the reason in `artifact-index.md`. The agent executes **only against authorized UAT-safe data**; SRE
     exclusively authorizes and executes production data migration. Lives at
     `delivery/data-migrations/{{DATA-MIG-NN}}/` (spec §10.2, §13.3); on close the dossier moves once
     into `archive/` (§11.11). -->

> {{Summary ≤5 lines: what data is transformed, where the migration stands, and who acts next.}}

- **ID:** {{DATA-MIG-01}}
- **Type:** data-migration
- **Readers:** PO/PM · SA · Tech Lead · Dev
- **Scope / Stage:** within {{SLICE-07}} · S13 / S14
- **Status:** {{Draft | In review | Approved | Done | Cancelled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{ENT-01 @ APPR-00 · CTR-data-NN @ APPR-00 · SLICE-07 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-0xx}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Source & target model
- **Source:** {{schema / table @ version — never fabricate; `Open — pending Tech Lead` if unknown}}
- **Target:** {{schema / table @ version}}
- **Classification:** {{PII · custody balances · settlement records · regulated retention}}

## Transformation rules
- {{field-by-field mapping · defaults · derivations — cite ENT-NN, do not redefine fields}}

## Volume & timing evidence
- **Row / volume estimate:** {{from source count — `Open — pending Tech Lead`}}
- **Duration / locking:** {{expected window · lock scope · online vs offline}}

## Idempotency & validation invariants
- **Idempotency:** {{re-run safety key / applied-marker}}
- **Invariants:** {{sum(balances) preserved · no orphaned settlements · row-count reconciliation}}

## Backup, abort & recovery classification
- **Backup / restore point:** {{pre-migration snapshot ref}}
- **Abort checkpoints:** {{step boundaries where a clean, consistent stop is possible}}
- **Recovery mode:** {{Rollback (restore) | Roll-forward (compensating) — classify explicitly}}

## UAT rehearsal
- **Rehearsed on UAT-safe data:** {{Open — pending Tech Lead}} · **Result:** {{evidence ref}}

<!-- Production execution is SRE-owned via data-migration-runbook.md (§13.3, §13). -->
