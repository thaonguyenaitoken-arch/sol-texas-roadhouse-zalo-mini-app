# Rollback Plan — {{scope}}

<!-- Applicability: **Triggered** by any change carrying rollback risk — coordinated cutover, data
     migration, or high-risk activation (spec §11.8, §13.3). Not Applicable
     for a fully feature-flagged, instantly reversible change — record the reason in
     `artifact-index.md`. Production rollback is **SRE-owned** (spec §13). -->

> {{Summary ≤5 lines: what is rolled back and how, where the plan stands, and who acts next.}}

- **ID:** {{ROLLBACK-01}}
- **Type:** rollback-plan
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{CUTOVER-01 | DATA-MIG-01 | SLICE-07}} · S17
- **Status:** {{Draft | In review | Approved | Done | Cancelled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{parent work item @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Trigger conditions
- {{settlement reconciliation failure · error-rate threshold · failed UAT invariant · SRE go/no-go}}

## Rollback target
- **Restore to:** {{previous activated composition · exact component SHAs · pre-migration commit}}
- **Data considerations:** {{restore snapshot · roll-forward compensations · regulated retention}}

## Ordered steps
1. {{quiesce / flag off}}
2. {{revert composition to target · redeploy target SHAs}}
3. {{data restore or compensating correction}}

## Verify successful rollback
- {{invariants green · reconciliation clean · service healthy · evidence ref}}

## Authority
- **Authorizes:** {{SRE for production · PO/PM for business impact}}
- **Executes:** {{SRE in production; AI-DLC only on UAT-safe data}}

<!-- Mainstream is not moved backward for a Hotfix on an older production lineage (§14). -->
