# Registry

<!-- Template guidance, never copied into the artifact: Core, always required.
     `project-hub/.aidlc/registry.md` allocates human-readable sequential IDs (spec §13.4). Class:
     control — edited in place, never archived. Language: en. IDs are never reused after canonical
     reservation. Protected coordination hotspot — allocation uses an optimistic Hub transaction;
     a conflict forces refresh and a new reservation (§9.4).

     Rules that matter for this file specifically:
     - An ID is RESERVED BEFORE IT IS CITED. The reservation is its own small commit to this file,
       pushed fetch–rebase–push before any other file names the ID (§13.4); one such commit may hold
       several reservations, one line per ID.
     - A cited ID is NEVER RENUMBERED. On a collision the later writer takes the next free number;
       every earlier citation stays correct, and completed records are never edited to repair one.
     - The counter is confirmed before a number is taken: the highest ID of that prefix that resolves
       anywhere in the Hub — its folder, `archive/`, a search — wins, and the log catches up in the
       same commit (§13.4).
     - This file holds the counter table and nothing else. Each reservation is one line —
       `| ID | date | principal | purpose |` — appended to
       `.aidlc/reservations/{{yyyy-mm}}.md` in the same commit that advances the counter; that log
       is written from the `## Reservations` shape below and needs no template of its own. The month
       file's entries are individually never edited once written, but this file as a whole is Control class, not a Record: it is never
       described as "append-only", and its counters are updated in place as numbers are taken. -->

> {{Summary ≤5 lines: which prefixes are active, roughly how many IDs allocated, and anything
> pending.}}

- **ID:** {{REGISTRY}}
- **Type:** registry
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · all stages
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## Next counters

| Prefix | Next | Prefix | Next |
|---|---|---|---|
| DISC | {{DISC-01}} | SLICE | {{SLICE-001}} |
| PRD | {{PRD-01}} | HOTFIX | {{HOTFIX-001}} |
| REQ | {{REQ-001}} | CUTOVER | {{CUTOVER-01}} |
| BR | {{BR-01}} | DATA-MIG | {{DATA-MIG-01}} |
| EPIC | {{EPIC-01}} | INT | {{INT-0001}} |
| US | {{US-001}} | APPR | {{APPR-0001}} |
| PERSONA | {{PERSONA-01}} | EXC | {{EXC-001}} |
| RISK | {{RISK-01}} | IMP | {{IMP-001}} |
| ADR | {{ADR-001}} | EVT | {{EVT-0001}} |
| NFR | {{NFR-001}} | PP | {{PP-0001}} |
| CTR | {{CTR-01}} | OBJ | {{OBJ-01}} |
| ENT | {{ENT-01}} | SH | {{SH-01}} |
| TC | {{TC-001}} | DELIVERABLE | {{DELIVERABLE-01}} |
| CLAIM | {{CLAIM-001}} | MET | {{MET-01}} |
| OI | {{OI-0001}} | BUG | {{BUG-01}} |
| UC | {{UC-01}} | KB | {{KB-01}} |
| PE | {{PE-01}} | AA | {{AA-01}} |
| AAT | {{AAT-01}} | SR | {{SR-01}} |

## Reservations

<!-- This file holds counters only. Each reservation is one line, appended to
     `.aidlc/reservations/{{yyyy-mm}}.md` in the same commit that advances the counter above — the
     month file, not this one, carries the reservation log. Row shape: -->

| ID | Date | Principal | Purpose |
|---|---|---|---|
| {{REQ-001}} | {{2026-07-19T09-05-00Z}} | {{agent · PO/PM session}} | {{margin-call requirement}} |

<!-- Never reuse a released ID (§13.4). -->
