# Delivery work log — {{SLICE-012}}

<!-- Template guidance, never copied into the artifact: applicability — Core for a delivery dossier
     (Slice / Hotfix). A non-gated log of the delivery broken into waves/phases — the work breakdown
     that `stage-cost` buckets by (§15.2). Class: work record — edited as the work proceeds, never an
     approval subject (like `code.md`, §5.3); it moves once into `archive/` with the dossier on close.
     Language: en. Lives at `delivery/{{slices|hotfixes}}/{{ID}}/work-log.md`.

     Not the plan (`design.md`) and not conformance (the Definition of Done in `verification.md`).
     S1–S8 record their cost against `cost_discovery` and S9 against `project` (§15.2); they need no
     work log. -->

- **ID:** {{SLICE-012}} (work log)
- **Type:** work-log
- **Readers:** Tech Lead · Dev
- **Scope / Stage:** delivery · {{current S-capability}}

## Waves

One row per wave/phase of delivery work actually done — the axis `stage-cost` buckets by (§15.2). Add
a row when a wave starts; set its status and link its cost record as it proceeds. `Cost record` names
the `stage-cost` file(s) for that wave; cost is recorded, never gated. Prefer provider-reported
transcript usage and use the host usage panel only as fallback. Stage-window attribution is
best-effort; use `Open — pending` only when neither source is accessible.

| Wave | Work | Status | Cost record |
|---|---|---|---|
| {{W1}} | {{data model + migration}} | {{done}} | {{.aidlc/audit/stage-cost/2026-09/SLICE-012-W1-…md}} |
| {{W2}} | {{order API}} | {{in progress — or Open — pending}} | {{…}} |

## Assignment

<!-- Only a member assigned after Delivery Scope/Ready approved `index.md` — typically QA (spec
     §4.4). Same columns as `index.md` `## Assignment`, whose approved body is not edited (§5.3,
     §10.3). Omit the section while it would be empty. -->

| Member | Scope | Components |
|---|---|---|
| {{a person in `team.md`}} | {{QA}} | {{components this person works on}} |
