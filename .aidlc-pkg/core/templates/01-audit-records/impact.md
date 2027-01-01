# Impact — {{changed upstream artifact}} → downstream

<!-- Applicability: Triggered whenever an approved upstream artifact changes and downstream
     consumers must be reconciled (spec §12). Class: Record — field set only, no narration.
     Language: en. One record per
     propagation event; it marks consumers `Impacted` and blocks their Done/activation until
     reconciled. Lives at `.aidlc/audit/events/{{yyyy-mm}}/IMP-000-{{slug}}.md`. Immutable. -->

- **ID:** {{IMP-002}}
- **Timestamp:** {{2026-07-20T09-30-00Z}}
- **Scope:** {{project | SLICE-012}}
- **Context refs:** {{changed artifact @ new rev · prior rev}}
- **Respondent / Acting role:** {{agent — detected; reconciliation authority per consumer}}
- **Authority status:** n/a   <!-- a detected event exercises no authority (spec §15) -->
- **Supersedes:** —

## Change

- **Upstream artifact:** {{CTR-01 order contract}}
- **From → to revision:** {{blob SHA_old → SHA_new}}
- **Trigger:** {{approved change · data migration}}

## Impacted consumers

| Consumer | ID | Now | Reconciliation owner | Reconciled? |
|---|---|---|---|---|
| {{web order screen}} | {{SLICE-014}} | Impacted | {{Tech Lead}} | {{Open}} |
| {{operations runbook}} | {{operations/order-svc-runbook.md}} | Impacted | {{agent}} | {{Open}} |

<!-- Blocking impacts block Done/activation until reconciled (§12). Reconciliation updates the
     consumer's Freshness back to Current and cites this IMP-ID. -->
