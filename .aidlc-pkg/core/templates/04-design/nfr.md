# NFR — {{scope}}

<!-- Applicability: Triggered by measurable non-functional needs (spec §11.3). Every requirement
     gets a stable NFR-NN; this document carries the measurable target and how it is implemented
     and verified in one place — replacing the former nfr-requirements + nfr-design templates
     (spec §11.11 merge rule: one authority approves both, one reader reads them together). Big
     implementation choices are promoted to an ADR. Approved at Technical Design; by impact the
     authority is Tech Lead (local) or Project SA (important NFR) (§5.1). Class: Living. Language:
     en. Lives at `design/nfr.md`. -->

> {{Summary, at most five lines: which NFRs this covers, where they stand, what's still Open, who
> approves next.}}

- **ID:** {{NFR}}
- **Type:** nfr
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{scope}} · S11 NFR Requirements / S12 NFR Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-01 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Measurable targets

| ID | Category | Requirement (measurable) | Target |
|---|---|---|---|
| NFR-001 | performance | {{p95 order-placement latency}} | {{< 300 ms}} |
| NFR-002 | availability | {{order-svc uptime (trading hours)}} | {{99.9%}} |
| NFR-003 | security | {{orders authenticated + authorized}} | {{100%, mTLS}} |
| NFR-004 | observability | {{order-path traces sampled + alerted}} | {{≥ 10%, p95 alert}} |

<!-- Every target must be measurable and verifiable. "Fast" or "secure" is not a target;
     "p95 < 300 ms" is. Unknown targets are Open — pending SA. -->

## Assurance trigger

- {{Important performance / HA / security NFRs → Architecture Assurance Required (§4.5); SA approves.}}

## Implementation and verification

<!-- One subsection per NFR-NN above: approach, technology, and how it is verified. -->

### NFR-001 — {{p95 < 300 ms}}

- **Approach:** {{cache account margin snapshot; async fill notification; DB index on account_id}}
- **Tech:** {{Redis snapshot · Postgres partial index}}
- **Verification:** {{k6 load test at 500 rps + SLO dashboard}}

### NFR-002 — {{99.9% uptime}}

- **Approach:** {{circuit breaker on margin-svc; graceful reject on breaker open (→ ADR-01)}}
- **Tech:** {{Resilience4j}}
- **Verification:** {{chaos test — margin-svc down; see `security-resilience.md` § Availability & DR targets}}

### NFR-003 — {{mTLS + authz}}

{{repeat — approach, tech, verification}}
