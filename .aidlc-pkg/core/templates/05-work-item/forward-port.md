# Forward-Port — {{HOTFIX-007}}

<!-- Applicability: Triggered for every Hotfix whose production lineage differs from project
     mainstream (spec §13.3, §14). Class: Work record. Language: en. Lives at
     `delivery/hotfixes/{{ID}}/forward-port.md`. The fix is made on the exact SRE-confirmed
     production composition, not blindly from `main`. `mainstream.md` is NOT moved backward;
     instead the agent forward-ports the fix into current `main` and into every affected in-flight
     work item. This record tracks each forward-port target and its status until all are
     reconciled. -->

> {{Source production lineage the fix was made on · which targets still need the fix · whether
> reconciliation is complete.}}

- **ID:** {{FP-HOTFIX-007}}
- **Type:** forward-port
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{HOTFIX-007}} · code plane
- **Status:** {{Open | Reconciled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{HOTFIX-007 dossier @ APPR-00 · production composition SHA (SRE-confirmed)}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** — <!-- tracked per target below; SRE owns production release/lineage authority -->

## Source (production lineage)

- **Fix branch base:** {{hotfix/v1.4.2-1 from production composition SHA}}
- **SRE-confirmed production SHA:** {{SHA — never fabricated; Open — pending SRE if unknown}}
- **`mainstream.md` moved backward:** No (production and mainstream are separate lineages — §14)

## Forward-port targets

| Target | Repo / work item | Fix applied? | Verified? | Reference |
|---|---|---|---|---|
| Current main | `components/{{order-svc}}` main | {{Open — pending}} | {{Open — pending run}} | {{PR #}} |
| In-flight | {{SLICE-012}} | {{Open — pending}} | {{Open — pending run}} | {{PR #}} |
| In-flight | {{SLICE-014}} | {{Open — pending}} | {{Open — pending run}} | {{PR #}} |

<!-- A target with the fix not yet applied leaves that work item Impacted; Done/activation is
     blocked until every affected target is forward-ported and re-verified (§12, §13.3). -->

## Completion

- **All targets reconciled:** {{no — 2 open | yes}}
- **Handoff:** {{approved Hotfix composition handed to SRE without moving mainstream (§14)}}
