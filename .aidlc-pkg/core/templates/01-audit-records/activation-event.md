# Activation Event — {{release}}

<!-- Applicability: Triggered at release activation / supersede / rollback (spec §14). Class:
     Record — field set only, no narration of the session. Language: en. Activation history is
     expressed through append-only event records, never by editing an earlier record. Lives at
     `.aidlc/audit/events/{{yyyy-mm}}/EVT-000-{{slug}}.md`, the month of `Timestamp:`. Immutable.
     `mainstream.md` is updated in the same flow. -->

- **ID:** {{EVT-0030}}
- **Timestamp:** {{2026-07-21T11-00-00Z}}
- **Scope:** project · S17 activation
- **Context refs:** {{uat-report.md @ SHA · component SHAs}}
- **Respondent / Acting role:** {{name · PO/PM}}   <!-- or policy-based, cite activation-policy -->
- **Authority status:** {{Valid | Invalid | Unverified}}
- **Supersedes:** {{EVT-0025 (prior activation) — or "—"}}

## Event

- **Type:** {{Activate | Supersede | Roll back}}
- **Release:** {{SLICE-021 · SLICE-022 · HOTFIX-004}}
- **Composition:** {{component SHAs · build artifacts/images · contract versions · feature flags/configuration · migration/IaC revisions}}
- **UAT evidence / known issues:** {{uat-report.md @ SHA · accepted known issues — or "none"}}
- **Predecessor mainstream:** {{EVT-0025}}
- **Rollback target:** {{EVT-0025 composition}}
- **Authorised by:** {{PO/PM approval APPR-00x | activation-policy.md @ rev + evidence}}

## Result

- **`mainstream.md` now points to:** {{EVT-0030}}
- **Notes:** {{e.g. Hotfix on older production lineage — mainstream NOT moved backward (§14)}}

<!-- Mainstream (approved composition) and environment/production deployment are separate
     lineages (§14). Production outcomes are mirrored only from SRE evidence via
     external-deployment-ref.md. -->
