# Link

<!-- Template guidance, never copied into the artifact: Core for every component/ops repo in a
     multi-repo project. Lives at `.aidlc/link.md` in the component repo (`components/<name>/.aidlc/link.md`,
     spec §10.2), not in the Hub. It is the component's pointer to the Hub and its approved pins (spec §10.1
     precedence #4). Class: control — edited in place, never archived. Language: en. Not
     Applicable for a single-repo project. -->

> {{Summary ≤5 lines: which Hub revision this component is pinned to, and any mismatch.}}

- **ID:** {{LINK-order-svc}}
- **Type:** link
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** component · S1 Workspace Detection
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{this component commit SHA}}

## Hub binding

- **Hub remote:** {{git@… project-hub}}
- **Hub path from project root:** `project-hub/`
- **This component tree path:** `components/{{order-svc}}`
- **Last-seen Hub commit:** {{SHA}} <!-- refreshed on fetch; status may report snapshot time -->

## Approved pins (consumed Hub context — §6 "Consumed")

> Pin the exact Hub revisions this component builds against. A pin mismatch is a blocker
> surfaced by `/aidlc-check`.

| Consumed artifact | Hub ID | Pinned revision |
|---|---|---|
| {{order contract}} | {{CTR-01}} | {{blob/commit SHA @ rev}} |
| {{data entity}} | {{ENT-01}} | {{SHA}} |
| {{applicable NFR}} | {{NFR-001}} | {{SHA}} |

<!-- The component must not recreate Consumed artifacts; it references these pins. -->
