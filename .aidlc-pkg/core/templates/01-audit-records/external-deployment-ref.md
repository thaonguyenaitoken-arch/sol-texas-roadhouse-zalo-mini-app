# External Deployment Reference — {{environment}}

<!-- Applicability: Triggered to mirror a production or external deployment outcome into the Hub
     FROM SRE EVIDENCE ONLY (spec §14, §1.1). Class: Record — field set only, no narration.
     Language: en. AI-DLC must
     not claim production state without SRE system-of-record evidence; this reference does not
     make the Hub the production source of truth. Lives at
     `.aidlc/audit/events/{{yyyy-mm}}/EVT-000-{{slug}}.md`, the month of `Timestamp:`. Immutable. -->

- **ID:** {{EVT-0035}}
- **Timestamp:** {{2026-07-22T07-10-00Z}}
- **Scope:** {{release activated by EVT-0030 | HOTFIX-007}}
- **Context refs:** {{activation event EVT-0030}}
- **Respondent / Acting role:** {{name · SRE}}   <!-- source of the evidence -->
- **Authority status:** {{Valid | Invalid | Unverified}}   <!-- the SRE role reporting from its system of record exercises SRE's deployment authority (§13); validated against team.md -->
- **Supersedes:** —

## Deployment fact (as reported by SRE)

| Field | Value |
|---|---|
| Environment | {{production | pre-prod}} |
| SRE system-of-record ref | {{release ID / ticket / tag in SRE system}} |
| Deployed composition | {{EVT-0030 — component SHAs}} |
| Outcome | {{deployed | rolled back}} |
| Reported at | {{SRE timestamp}} |

<!-- Production deployment, tag authority, rollback, and production data migration are
     SRE-owned (§13). This record is a mirror, not an AI-DLC action. -->
