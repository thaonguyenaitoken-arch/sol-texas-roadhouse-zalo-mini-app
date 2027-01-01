# Project Mainstream Pointer

<!-- Applicability: **Core** — present once a first release is activated (spec §14). A **mutable**
     pointer to the currently approved delivery composition. **Small by design** — the composition
     is recorded in the activation event it points at. -->

> {{Summary ≤5 lines: which composition is the approved mainstream, and the activation event it points at.}}

- **ID:** {{MAINSTREAM}}
- **Type:** mainstream
- **Readers:** PO/PM · SA · Tech Lead · Dev
- **Scope / Stage:** project · S17
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## Current approved composition
- **Points to:** {{EVT-0030}} → `.aidlc/audit/events/{{yyyy-mm}}/{{EVT-0030}}-{{slug}}.md`

<!-- Mainstream (the approved composition) and environment / production deployment are SEPARATE
     lineages. Mainstream is NEVER moved backward for a Hotfix on an older production lineage;
     that Hotfix stays on its production release lineage while the fix is forward-ported (§14). -->
