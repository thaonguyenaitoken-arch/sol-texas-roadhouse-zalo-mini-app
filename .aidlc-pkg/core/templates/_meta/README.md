# AI-DLC · Artifact Template Pack

Markdown templates for every AI-DLC output artifact. The pack follows the spec at
`.aidlc-pkg/core/spec/AI-DLC-spec.md` and mirrors its nine logical families (§11.8).
`COVERAGE.md` lists every template with its class, language, and how a file written from it ends.

## How to use

1. **Resolve the type in `COVERAGE.md` first, then open the one template it names.** Searching
   the pack by filename is how the wrong one gets picked. Write the artifact at its canonical Hub
   or repo path.
2. Fill the fixed Markdown **control fields** at the top (`ID`, `Parents`, `Freshness`, …).
   **There is no YAML frontmatter** — see `_conventions.md §1`.
3. Replace every `{{placeholder}}` and resolve every `<!-- guidance -->` note.
4. Never fabricate. Unknown values are `Open — pending {role}` (`_conventions.md §3`).
5. The artifact passes its gate only when the applicable gate checklist is clean and the
   authorised approver has created an immutable approval record (`_conventions.md §7`).

## The nine families

| Folder | Family (spec §11.8) | Placement |
|---|---|---|
| `00-governance/` | Governance / control | Hub root and `.aidlc/` (+ `link.md` in component repos) |
| `01-audit-records/` | Immutable audit | Hub `.aidlc/audit/<kind>/<yyyy-mm>/` |
| `02-discovery-requirements/` | Discovery / requirements | Hub `discovery/` (charter, elicitation, brief), `project-context/shared/glossary.md`, and `requirements/` (PRD, REQ, business rules, metric specs, epics, stories, use cases, plans) |
| `04-design/` | Product / solution design | Hub `design/` |
| `04-design/contracts/` | Contract variants | Hub `contracts/` (Markdown canonical; projections generated) |
| `05-work-item/` | Delivery work item (dossier) | Hub `delivery/{slices,hotfixes}/<ID>/`, `delivery/bug/` |
| `06-coordination-migration/` | Coordination / data migration | Hub `delivery/{cutovers,data-migrations}/`, `.aidlc/migrations/` (archive and refresh plans) |
| `07-baseline-uat/` | Release / UAT | Hub `activation/mainstream.md`; UAT report and release notes |
| `08-publish-handoff/` | Publish / handoff docs | Hub `operations/`; handed to SRE |
| `09-derived/` | Derived views (format specs) | Regenerated — never hand-edited |

## Placement — Hub vs component vs project root (spec §10.2)

Every project is **one folder** with the Hub and all mounted repos as **sibling git roots**.
Cross-references use project-root-relative paths (`components/<name>/…`, `ops/ci-cd/…`).

- **Hub (`project-hub/`)** — docs plane, single linear history, no work branches. Holds all
  governance, requirements, design, contracts, work-item dossiers, activation, and audit.
- **Component repo (`components/<name>/`)** — code plane, branch-governed. Holds only
  `link.md` (its Hub pin) and code/tests/build. Work-item state lives in the Hub dossier,
  which links the code plane through `code.md`.
- **Ops repo (`ops/<name>/`)** — SRE-owned CI/CD and infra. Linked from Hub dossiers the
  same way.
- **Project root `README.md`** — always project-owned. This template pack and AI-DLC
  install/upgrade never create or replace it.

Work-item dossier folders live at **stable paths** while open. Lifecycle changes (Done,
cancelled) update a status field; a closed dossier moves once into `archive/` (spec §10.2, §11.4,
§11.11).

## Exception — generated contract projections

OpenAPI / AsyncAPI / Protobuf / GraphQL SDL are generated from the canonical Markdown contracts
in `04-design/contracts/`. They are native and never hand-edited authority (spec §11.3,
`_conventions.md §12`).

## Read next

- `_conventions.md` — control fields, audit records, IDs, freshness, claims/drafts/promotion,
  paths, Windows-safe naming. Every template assumes it.
- `COVERAGE.md` — every template → its class, language, and end.
