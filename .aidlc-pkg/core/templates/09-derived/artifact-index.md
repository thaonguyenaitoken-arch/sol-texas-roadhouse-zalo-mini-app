# Artifact Index (DERIVED — format spec)

<!-- Template guidance, never copied into the artifact: applicability — Core, but DERIVED.
     `project-hub/.aidlc/artifact-index.md` is the rebuildable index of every logical artifact
     type and its **applicability disposition** (spec §11.1, §12.1), and the S6 capability
     manifest (spec §6). Class: Derived — rebuilt
     whole, never hand-edited, never an approval subject (§10.1). This is where each
     `Not Applicable` type is recorded **with a reason** (§11.1, §6) — empty placeholder files are
     never created. Language: en. No fixed word budget; one row per logical type keeps it linear
     in the catalog, not the project. -->

- **Type:** artifact-index (derived view)
- **Readers:** PO/PM · SA · Tech Lead
- **Rebuilt from:** {{hub commit SHA}}

## Disposition per logical type (regenerated)

> Disposition ∈ `Applicable — Standalone` · `Applicable — Embedded` · `Not Applicable` ·
> and each present artifact also carries Freshness `Current | Impacted | Superseded`.

| Logical type | Disposition | Physical / host artifact | Freshness | Approval record |
|---|---|---|---|---|
| requirements | Applicable — Standalone | `requirements/items/REQ-NN.md` (one per requirement) | Current | {{APPR-000x}} |
| business planning | Applicable — Embedded | `discovery/project-charter.md` §§ 1–9 | Current | — |
| data dictionary | Applicable — Embedded | `design/data-model.md` § Data dictionary | Current | — |
| interaction/accessibility | Applicable — Embedded | `design/uiux-spec.md` § Interaction & accessibility | Current | — |
| UI/UX spec | Not Applicable | — (backend-only service, §6.2) | — | — |
| {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

<!-- One row per logical type from spec §11.8. `Not Applicable` MUST carry a reason in the
     host column. Embedded types point at the host artifact + section. -->

## Capability manifest (regenerated)

<!-- The activation manifest S6 emits (spec §6): one row per capability, regenerated when an input
     changes; a changed row carries `Impacted` after its state (`Blocked · Impacted`). `State` is one of `Applicable · Triggered · Not
     Applicable · Consumed · Blocked`; unresolved required evidence is `Blocked`, never guessed.
     `requirements/delivery-plan.md` § Resolved applicable stages carries what PO/PM approves from
     it. -->

| Capability | State | Reason code | Required artifact | Prerequisite | Gate | Authority | Trigger evidence | Rule revision |
|---|---|---|---|---|---|---|---|---|
| {{reverse-engineering}} | {{Applicable}} | {{a stable reason code}} | {{project-context/}} | {{approved-hub-context}} | {{Current-State Baseline}} | {{SA}} | {{project.md › Entry: brownfield}} | {{spec §6 @ release vX.Y.Z}} |
| {{hotfix}} | {{Blocked}} | {{a stable reason code}} | {{dossier index}} | {{production-lineage}} | {{Requirements}} | {{PO/PM}} | {{—}} | {{spec §6 @ release vX.Y.Z}} |
