# Postmortem — {{incident title}}

<!-- Template guidance, never copied into the artifact: applicability — Triggered after a
     production incident affecting a handed-off release (spec §11.5). Lives at
     `operations/postmortems/{{yyyy-mm}}-{{incident-slug}}.md`, one file per incident. Class: Work
     record — written while the incident is being written up, never edited after it closes
     (§11.11). Language: en. No fixed word budget. Production incidents are **SRE-owned** (§1.1);
     this is the shared, blameless record co-authored with the delivery team. Filenames use
     colon-free timestamps (`2026-07-19T14-30-00Z`, §17.4); timeline entries below are UTC. -->

> {{Summary ≤5 lines: what broke, for how long, the impact, and the top action item.}}

- **ID:** {{DOC-POSTMORTEM-01}}
- **Type:** postmortem
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{component / release}} · post-incident (production)
- **Status:** {{Draft | In review | Approved | Done | Cancelled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{EVT-0030 · external-deployment-ref @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{INT-00x · ADR-00x}}
- **Verified against:** {{SRE incident record · production evidence}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

- **Date:** {{2026-07-19}} · **Severity:** {{P1/P2}} · **Duration:** {{...}}

## Timeline (UTC)

| Time | Event |
|---|---|
| {{HH-MM}} | {{detected — alert / report}} |
| {{HH-MM}} | {{diagnosis}} |
| {{HH-MM}} | {{mitigation}} |
| {{HH-MM}} | {{resolved}} |

## Impact

{{Who/what was affected and how much — orders delayed, sessions dropped, settlement impact,
customers affected. Cite production evidence; do not estimate without it.}}

## Root cause (5 whys)

1. Why? {{...}}
2. Why? {{...}}
3. Why? {{...}}
4. Why? {{...}}
5. Why? {{root cause}}

## Action items

| Action | Owner | Due | Tracking |
|---|---|---|---|
| {{...}} | {{...}} | {{...}} | {{open-items / INT / Slice ref}} |

> Blameless. Focus on systems, not people. Unknowns are Open — pending SRE, never guessed.
