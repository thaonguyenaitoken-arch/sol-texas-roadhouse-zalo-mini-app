# Architecture Assurance Trigger — {{scope}}

<!-- Applicability: Triggered when a risk trigger routes work to Architecture Assurance (spec
     §4.5, §5.2). States what tripped the trigger and what scope is sent for independent review,
     so the reviewer knows the question before reading the design. Class: Living. Language: en.
     Lives at `design/architecture-assurance-trigger.md`. -->

> {{Summary, at most five lines: what tripped the trigger, the scope sent for review, where it
> stands, what happens next and who acts.}}

- **ID:** {{AAT-01}}
- **Type:** architecture-assurance-trigger
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S8 Application Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{application-design @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## What tripped the trigger

- **Trigger:** {{high-risk | security-sensitive}}
- **Evidence:** {{regulated payment data crosses a new third-party component}}
- **Detected at:** {{S8 Application Design · SLICE-014}}

## Scope sent for review

<!-- Bound it. An unbounded referral makes the reviewer scope the work, which is the SA's job. -->

- **In scope:** {{settlement path: order-svc → margin-svc → ledger}}
- **Out of scope, and why:** {{reporting pipeline — unchanged, no regulated data}}
- **Artifacts and revisions:** {{application-design @ SHA · contracts/rest @ SHA}}

## The question being asked

{{Does the synchronous settlement path meet the availability NFR across the third-party boundary,
and does the retry design preserve exactly-once semantics?}}

## Known risks and open questions

| Risk / question | Owner's current view | Confidence |
|---|---|---|
| {{retry duplicates a ledger entry}} | {{idempotency key planned, not yet in the contract}} | {{low}} |

## Decision needed by

{{gate / date}} — {{Architecture Assurance gate for SLICE-014}}
