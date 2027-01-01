# ADR-{{NN}} · {{Decision title}}

<!-- Applicability: Triggered — one file per architecture decision (spec §11.3). Records a single
     significant choice and its consequences; superseding an ADR creates a new ADR while the old
     one is marked Superseded (never edited away). An accepted ADR's body is never edited — only
     its header (Status, Freshness, Supersedes) changes in place; a changed decision is a new ADR,
     never a rewrite of this one. Approved at the Architecture gate (SA). Class: Living. Language:
     en. Lives at `design/adr/ADR-{{NN}}.md`. -->

> {{Summary, at most five lines: the decision, where it stands, what happens next and who acts.}}

- **ID:** {{ADR-01}}
- **Type:** adr
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S8 Application Design
- **Status:** {{Proposed | Accepted | Superseded}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{application-design @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

<!-- The decision's state is the header `Status:` above and nothing in the body restates it: a
     body line saying "Proposed" is frozen by the approval that contradicts it, because promotion
     applies the approved blob verbatim (spec §10.3, §13.2). Three ADRs on one hub shipped saying
     of themselves that they were not yet approved. -->

## Context

<!-- The forces at play. What problem or constraint demands a decision? -->
{{Margin check adds latency; synchronous coupling to margin-svc risks the order-path availability.}}

## Decision

{{Call margin-svc synchronously with a 500 ms budget behind a circuit breaker; reject on breaker open.}}

## Alternatives considered

| Option | Pros | Cons | Why not |
|---|---|---|---|
| {{A — sync call}} | {{simple, strong consistency}} | {{latency, coupling}} | {{chosen}} |
| {{B — async pre-check}} | {{decoupled}} | {{stale margin, complexity}} | {{rejected}} |

## Consequences

- {{Positive: bounded latency; clear, testable failure mode.}}
- {{Negative: order path depends on margin-svc availability → NFR-002.}}
