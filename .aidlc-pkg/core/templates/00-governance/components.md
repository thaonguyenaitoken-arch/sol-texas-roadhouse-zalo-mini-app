# Components

<!-- Template guidance, never copied into the artifact: Triggered by a multi-repo project.
     `project-hub/components.md` — the Hub root, beside `README.md` — is precedence #3 and the
     **manifest of the unified project tree** (spec §10.2): every mounted repo is declared here
     with a `kind`, tree path, and remote. Class: control — edited in place, never archived.
     Language: en. Not Applicable for a single-repo project (record the reason in
     `artifact-index.md`). -->

> {{Summary ≤5 lines: how many repos are mounted, and any Design System consumption behind.}}

- **ID:** {{COMPONENTS}}
- **Type:** components
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · S1 / S9
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## Mounted repos (unified project tree manifest — §10.2)

> The container `<project>/` folder is not versioned; it is rebuildable from this table.
> Nested repos are prohibited — every repo is a sibling git root.

| Component | kind | Tree path | Remote | Owner team |
|---|---|---|---|---|
| {{order-svc}} | service | `components/order-svc` | {{git@…}} | {{Team A}} |
| {{web}} | service | `components/web` | {{git@…}} | {{Team B}} |
| {{ci-cd}} | ops | `ops/ci-cd` | {{git@…}} | {{SRE}} |
| {{infra}} | infra | `ops/infra` | {{git@…}} | {{SRE}} |

## Design System consumption (spec §5.2, §10.3)

<!-- What each component consumes from a published Design System, and at which exact version — a
     pin, never a range: the released version, or the full commit SHA where the Design System
     publishes no version (spec §10.3). This table is what §5.2's trigger reads: when a Design System publishes a
     breaking change, these are the projects that must be told, and an adoption nobody recorded is
     an adoption nobody can notify. A component consuming nothing has no row; empty rows are not
     created. `Source` names where the Design System is published. -->

| Component | Consumes | Source | Adopted at | Behind by | Verified against |
|---|---|---|---|---|---|
| {{web}} | `{{acme-ds@2.1.0}}` | {{Acme Design System · published catalogue link}} | {{2026-08-01}} | {{—}} | `{{hub commit SHA}}` |
| {{mobile-app}} | `{{acme-ds@1.9.2}}` | {{as above}} | {{2026-06-14}} | {{2 minor, 1 breaking}} | `{{hub commit SHA}}` |

## Scoped authority per component (spec §4.5)

| Component | Provides | Depends on | Executing authority | Accepting authority |
|---|---|---|---|---|
| {{order-svc}} | {{order-api (FIX)}} | {{market-data}} | {{Tech Lead}} | {{SA}} |

> Shared artifacts and cross-component integration retain **one Project SA** authority.
