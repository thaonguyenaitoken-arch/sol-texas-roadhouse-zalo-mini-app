# Knowledge Sources

<!-- Template guidance, never copied into the artifact: Core, always required. The permitted
     knowledge sources the agent may cite to satisfy Rule 0 (spec §2.1). Loaded at S2 Context
     Loading; grounds every downstream artifact. Lives at `discovery/knowledge-sources.md`. Class:
     living. Language: en (technical document, spec §11.11). S2 has no dedicated human gate — this
     register is validated within the Requirements gate. Split trigger: a register covering several
     source groups splits by group into `discovery/knowledge-sources/{{group}}.md` (§11.11). -->

> {{Summary ≤5 lines: what sources ground this project's decisions, and what stands unconfirmed.}}

- **ID:** {{KNOWLEDGE-SOURCES}}
- **Type:** knowledge-sources
- **Readers:** PO/PM · BA · SA · Tech Lead
- **Scope / Stage:** project · S2 Context Loading
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{project.md @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Permitted sources

<!-- Rule 0 grounds every claim in THESE sources — the organisation's own KB and cited regulation — never
     unattributed external "best practices". Authority = what the agent may treat as fact.
     Each row carries a `KB-NN` reserved in registry.md (§13.4); a document cites the source by it
     (`KB-02 §3.2`). The project context store (`project-context/`, §11.9.1) is part of the Hub,
     not a source: it takes no KB row, and a document cites its IDs directly (§13.4). -->

| KB | Source | Location | Authority | What it grounds |
|---|---|---|---|---|
| {{KB-01}} | {{Internal KB — Margin & Custody}} | {{kb://... or repo path}} | Canonical | {{margin-call rules · custody-fee formulas}} |
| {{KB-02}} | {{Regulation — TT 96/2020}} | {{official cite}} | Regulatory | {{disclosure · reporting obligations}} |
| {{KB-03}} | {{VSD settlement spec}} | {{doc ref @ version}} | External-authoritative | {{settlement cycle · cutoff times}} |
| {{KB-04}} | {{Prior activated release}} | {{activation/mainstream.md · EVT-NN}} | Canonical | {{existing behavior to preserve}} |
| {{KB-05}} | {{FIX gateway interface doc}} | {{components/... path}} | Provider-owned | {{order message fields}} |

## Usage rules

<!-- Keep this list short; it is a reminder of §2.1, not a re-derivation of it. -->
- Cite the source, stable ID, version, or commit whenever evidence exists (§2.1).
- A source not listed here is not authoritative; treat gaps as `Open — pending {role}`.
- Conflicting canonical sources block the affected gate until reconciled (§2.2).
- External guidance is admissible only when explicitly attributed, never as anonymous "best practice".

## Open items

- Open — pending SA: {{unconfirmed source location or version}}
