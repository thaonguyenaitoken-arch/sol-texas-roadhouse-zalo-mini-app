# Technical Environment

<!-- Template guidance, never copied into the artifact: Core, always required. The constraints the
     solution must live within, filled by SA and loaded as context; it grounds every design stage.
     Lives at `discovery/technical-environment.md`. Class: living. Language: en (technical
     document, spec §11.11). Unknown values are `Open — pending SA`, never guessed. -->

> {{Summary ≤5 lines: the stack and hard constraints this design must live within.}}

- **ID:** {{TECH-ENV}}
- **Type:** technical-environment
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** project · S2 Context Loading
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{project.md @ APPR-00 · components.md @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Stack (current)

| Layer | Technology | Version | Notes |
|---|---|---|---|
| Frontend | {{... or `Not Applicable — backend scope`}} | {{...}} | |
| Backend | {{...}} | {{...}} | |
| Data | {{...}} | {{...}} | |
| Infra / Cloud | {{on-prem / cloud}} | {{...}} | {{data-residency zone}} |

## Integration points

<!-- Internal systems + market infrastructure. Reference component repos as components/<name>/... -->

| System | Direction | Protocol | Owner |
|---|---|---|---|
| {{core trading / risk / margin}} | {{in/out}} | {{REST / MQ / FIX}} | {{team}} |
| {{VSD settlement}} | {{out}} | {{batch / API}} | {{Ops}} |

## Prohibited / restricted

<!-- These are hard boundaries; a design that crosses one is blocked, not waived silently. -->
- Prohibited libraries / technologies: {{...}}
- Data residency / on-prem requirements: {{e.g. customer PII stays on-prem in VN}}
- License constraints: {{...}}

## Conventions

<!-- Repo layout, naming, the project's Gitflow branches (feature/*, bugfix/*, hotfix/*, dev, release/*, main), CI gates the project must follow. -->
{{Conventions the project inherits, or `Open — pending SA`.}}
