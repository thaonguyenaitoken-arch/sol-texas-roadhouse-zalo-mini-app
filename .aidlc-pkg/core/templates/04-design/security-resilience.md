# Security & Resilience Design — {{scope}}

<!-- Applicability: Triggered by security, privacy, regulated-data, or HA/DR needs (spec §11.3,
     §11.6). Security, privacy, availability, and disaster recovery in one document — replacing
     the former security-privacy-design + availability-dr templates (spec §11.11 merge rule: one
     SA authority approves both, one reader reads them together). Sensitive/regulated data and
     HA/DR importance both make the affected gate Architecture Assurance Required (§4.5) — SA
     approves. Production DR execution stays SRE-owned (§1.1). Class: Living. Language: en. Split
     trigger at about 3,000 words — by concern, never by cutting content (§11.11). Lives at
     `design/security-resilience.md`. -->

> {{Summary, at most five lines: what's covered, where it stands, what's Open, who approves next.}}

- **ID:** {{SECURITY-RESILIENCE}}
- **Type:** security-resilience
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S11 / S12 NFR · S13 Infrastructure Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-01 @ APPR-00 · data-model @ APPR-00 · nfr @ APPR-00 · infrastructure-design @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Data classification

| Data | Class | Regulated? | Handling |
|---|---|---|---|
| {{account holder ID (CMND/CCCD)}} | {{PII / sensitive}} | {{yes}} | {{encrypt at rest, masked in logs}} |
| {{order + position}} | {{financial / confidential}} | {{yes}} | {{access-controlled, audited}} |
| {{custody balance}} | {{financial / confidential}} | {{yes — custody}} | {{segregated, VSD-reconciled}} |

## Threats & controls

| Threat | Control | Verification |
|---|---|---|
| {{order tampering}} | {{mTLS + request signing}} | {{NFR-003}} |
| {{PII leak in logs}} | {{log masking + field encryption}} | {{security scan}} |

## Auth model

- **AuthN:** {{mTLS service-to-service · OIDC for the trader UI}}
- **AuthZ:** {{role-based — trader / risk / back-office; per-account scoping}}

## PII handling

- {{Data minimization · retention {{period}} · masking rule · subject-access path}}

## Compliance mapping

| Obligation | Source | Where met |
|---|---|---|
| {{securities disclosure / record-keeping}} | {{TT 96/2020/TT-BTC}} | {{audit records + retention}} |
| {{client asset segregation}} | {{custody regulation}} | {{custody balance controls}} |
| {{unresolved}} | {{Open — pending SA}} | {{—}} |

## Availability & DR targets (cite NFR)

| Metric | Target | Driving NFR |
|---|---|---|
| RTO | {{≤ 15 min}} | {{NFR-002}} |
| RPO | {{≤ 1 min}} | {{NFR-002}} |

## Redundancy & failover

- **Redundancy:** {{order-svc N+1 · order-db primary + sync replica}}
- **Failover:** {{automatic DB failover · order-svc rerouted by ingress}}
- **Degraded mode:** {{reject new orders if margin-svc is down (→ ADR-01)}}

## Backup / restore

| Data | Backup | Restore test |
|---|---|---|
| {{order-db}} | {{continuous WAL + daily snapshot}} | {{monthly restore drill}} |

## DR rehearsal

- {{Rehearsal cadence + last result — Open — pending SRE evidence}}
- {{Production DR execution is SRE-owned (§1.1); this design is handed off, not executed here.}}
