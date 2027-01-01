# Application Data Migration Runbook — {{DATA-MIG-NN}}

<!-- Applicability: **Triggered** with every `DATA-MIG-NN` that runs in production (spec §5.1,
     §13.3). AI-DLC **prepares** this runbook; **SRE executes it in production** and exclusively
     authorizes production data migration (spec §1.1, §13). Not Applicable for a UAT-only migration
     — record the reason in `artifact-index.md`. -->

> {{Summary ≤5 lines: what the migration changes in production, where SRE handoff stands, and who acts next.}}

- **ID:** {{DATA-MIG-01-RUNBOOK}}
- **Type:** data-migration-runbook
- **Readers:** DevOps / SRE · SA · Tech Lead · Dev
- **Scope / Stage:** {{DATA-MIG-01}} · S17 SRE handoff
- **Status:** {{Draft | In review | Approved | Done | Cancelled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{DATA-MIG-01 @ APPR-00 · SLICE-07 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Pre-checks
- [ ] {{backup verified restorable · maintenance window confirmed · dependent services quiesced}}
- [ ] {{source and target schema at expected revisions}}
- [ ] {{FIX / settlement gateways drained or paused as required}}

## Backup
1. {{take snapshot / export · record restore-point ref}}

## Execution (ordered)
1. {{step · exact script path in `ops/ci-cd/…` or `components/<name>/…`}}
2. {{...}}

## Validation
- {{run invariant checks · row-count reconciliation · sample integrity · settlement totals}}

## Abort checkpoints
- {{after step N: safe stop — state is consistent because ...}}

## Rollback / roll-forward
- **Rollback:** {{restore from the recorded backup point}}
- **Roll-forward:** {{compensating correction when restore is not viable}}

<!-- Executed by SRE in production. AI-DLC executes only against authorized UAT-safe data
     (§13.3). See rollback-plan.md for the coordinated rollback authority chain. -->
