# Traceability (DERIVED — format spec)

<!-- Template guidance, never copied into the artifact: applicability — Core, but DERIVED. The
     traceability view maps each requirement to its stories, acceptance criteria, test cases,
     verification evidence, and approvals — the matrix an auditor asks for, rebuilt rather than
     kept (spec §12.1). Class: Derived — rebuilt whole, never hand-edited, never an approval
     subject (§10.1). No generator ships and no digest is recorded over this view (§12.1) — the
     one provenance line is `Rebuilt from:`. Lives at `overview/traceability.md`; over 128 KB
     splits by epic into `overview/traceability/{{EPIC-NN}}.md` (§11.11).
     Language: en. No fixed word budget; a large project splits by requirement range or domain
     rather than narrating around the table. Conflicting canonical facts (e.g. a TC that cites a
     retired AC) are reported as a finding row, never silently resolved.

     One row per item, no body: ID, one-line title, status, and the path of the record that holds
     the content. A row that needs a paragraph is a paragraph that belongs in a record. -->

- **Type:** traceability (derived view)
- **Readers:** PO/PM · SA · Tech Lead
- **Rebuilt from:** {{hub commit SHA}}

## Requirement → story → acceptance → test → evidence → approval (rebuilt)

| REQ | US | AC | TC | Verification evidence | APPR |
|---|---|---|---|---|---|
| {{REQ-014}} | {{US-07}} | {{AC-1}} | {{TC-021}} | {{verification.md § run ref}} | {{APPR-0031}} |
| {{REQ-014}} | {{US-07}} | {{AC-2}} | {{TC-022}} | {{verification.md § run ref}} | {{APPR-0031}} |

## Screen → field → entity (rebuilt)

<!-- Joins the view-model binding table (`uiux-spec.md` § View models, column `Bound to`) with
     the contract field table (`contract.md`, column `Source`) — never authored directly (§12.1). -->

| Screen | Element | Bound to (`CTR §op.field` or `local`) | Entity (`ENT.field` or `derived`) |
|---|---|---|---|
| {{Commission screen}} | {{Total commission}} | {{CTR-01 §GetCommissionSummary.total_amount}} | {{derived: sum of period fills}} |
| {{Commission screen}} | {{Period selector}} | {{local}} | {{—}} |

## Findings (rebuilt; section omitted when none)

<!-- One row per finding the last `check` found, ranked by cost (§8.4). "Raised as" cites
     the open-items row or record the finding produced, if any. -->

| Finding | Artifact | Detail | Raised as |
|---|---|---|---|
| {{PARENT_SUPERSEDED}} | {{US-41}} | {{Parents: CTR-01 @ APPR-old, but CTR-01 now reads Approved: APPR-new}} | {{open-items.md row {{NN}}}} |
| {{CITATION_UNRESOLVED}} | {{design.md}} | {{cites REQ-099, absent from registry.md}} | {{open-items.md row {{NN}}}} |
| {{BINDING_UNRESOLVED}} | {{uiux-spec.md § View models}} | {{Bound to CTR-01 §GetOrder.discount — field not declared by CTR-01}} | {{open-items.md row {{NN}}}} |
| {{APPROVED_BODY_CHANGED}} | {{REQ-01.md}} | {{body differs from the blob APPR-0008 cites}} | {{open-items.md row {{NN}}}} |
| {{IMPACT_UNRECONCILED}} | {{delivery/slices/SLICE-014/design.md}} | {{Freshness: Impacted (IMP-00x), next gate is Technical Done}} | {{open-items.md row {{NN}}}} |
| {{FACT_OUT_OF_PLACE}} | {{US-41}} | {{tc13 states a field name and a sort order}} | {{open-items.md row {{NN}}}} |
| {{SCREENSHOT_STALE}} | {{uiux-spec.md § Mockups and screenshots}} | {{Captured from older than the screen's Approved:}} | {{open-items.md row {{NN}}}} |
| {{DECISION_IN_PROSE}} | {{delivery/slices/SLICE-041/design.md}} | {{"BA quyết 15/08" with no INT-/APPR- citation}} | {{open-items.md row {{NN}}}} |
| {{VIEW_STALE}} | {{overview/traceability.md}} | {{a commit newer than `Rebuilt from:` touched an input}} | {{open-items.md row {{NN}}}} |
| {{ROW_STATELESS}} | {{overview/open-items.md}} | {{row {{NN}} carries no `Status`; a `Closed` row still in the table}} | {{open-items.md row {{NN}}}} |
| {{CLAIM_UNSOURCED}} | {{requirements/business-rules.md}} | {{BR-0{{N}} cites KB-{{NN}}, which `knowledge-sources.md` does not carry}} | {{open-items.md row {{NN}}}} |
