# Architecture Assurance — {{scope}}

<!-- Applicability: Triggered by a risk trigger routed to Architecture Assurance (spec §4.5,
     §5.1). Records an independent architecture review of an already-designed solution: what was
     examined, what the reviewer concluded, and what must hold for the verdict to stay valid.
     Approved at the Architecture Assurance gate. Class: Living. Language: en.
     Lives at `design/architecture-assurance.md`. -->

> {{Summary, at most five lines: what was reviewed, the verdict, where it stands, what happens
> next and who acts.}}

- **ID:** {{AA-01}}
- **Type:** architecture-assurance
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S8 Application Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{application-design @ APPR-00 · architecture-assurance-trigger @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## What triggered this review

{{high-risk · cross-component contract change affecting settlement}}

- **Trigger record:** {{architecture-assurance-trigger.md @ rev}}
- **Reviewed revision:** {{application-design @ exact SHA}}

## What was examined

<!-- Name the artifacts and the exact revisions. A review of "the architecture" reviews nothing
     checkable later. -->

| Artifact | Revision | Depth |
|---|---|---|
| {{application-design.md}} | {{SHA}} | {{read}} |
| {{contracts/rest.md}} | {{SHA}} | {{read}} |
| {{nfr.md}} | {{SHA}} | {{skim}} |

## Findings

| # | Finding | Severity | Evidence |
|---|---|---|---|
| {{1}} | {{settlement retry has no idempotency key}} | {{blocking}} | {{contracts/rest.md §4}} |
| {{2}} | {{no stated budget for the margin call}} | {{advisory}} | {{application-design.md §6}} |

## Verdict

{{Approved with conditions | Approved | Rejected}}

- **Conditions that must hold:** {{idempotency key added to the settlement contract before Ready}}
- **Assumptions the verdict rests on:** {{traffic stays under 2k rps; margin-svc SLO unchanged}}
- **Re-review required when:** {{either assumption breaks, or the reviewed revision changes}}

<!-- A conditional approval whose conditions are not tracked is an unconditional approval. Each
     condition above carries a remediation reference (§5.4) or it is not a condition. -->

## Remediation references

- {{condition 1 → SLICE-0xx / ADR-0xx}}
