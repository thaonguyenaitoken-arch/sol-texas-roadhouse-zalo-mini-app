---
paths:
  - "project-hub/project.md"
  - "project-hub/components.md"
---

# AIDLC-R020-PROFILE-RESOLUTION

Canonical source: §6.
Load level: progressive.
The canonical core and approved plan remain authoritative.

## §6 — excerpt from the canonical spec

The profile is `Entry × Scope × Work type`:

- **Entry:** `greenfield | brownfield`
- **Scope:** `full-product | backend | frontend | data | infrastructure | component-internal`
- **Work type:** `slice | hotfix | data-migration | coordinated-cutover`

Contract type, topology, and risk triggers refine artifacts and gates; they are not profile axes. Solution authority comes from `team.md`.

The Requirements authoring path — `user-story` (default) or `use-case` for process- or integration-heavy work — is chosen by PO/PM at S1, recorded in `project.md`, and selects the S4 path. The Use Case path reserves `UC-NN` IDs before authoring (§13.4).

A metric spec is Triggered when a requirement asks for a dashboard or report with computed numbers, or `team.md` names a DA holder: S4 writes one `MET-NN` per computed number, after the `REQ-NN` it serves and before epics (§11.6). No MET exists without its REQ.

Applicability states: `Applicable` (must run and produce its artifacts), `Triggered` (runs when impact or risk conditions hold), `Not Applicable` (not asked, created, or reported missing), `Consumed` (supplied by the Hub or another owner; never recreated), `Blocked` (applicable but missing a prerequisite or approval).

Resolution order: (1) validate inputs, rejecting unknown or contradictory values; (2) seed capabilities from Entry and Scope; (3) add the Work type's mandatory capabilities and recovery obligations; (4) evaluate contract, topology, impact, risk, and policy triggers; (5) resolve prerequisites and consumed Hub artifacts; (6) emit one activation manifest, where unresolved required evidence is `Blocked`, never guessed.

**Prerequisites are not gates.** A prerequisite is a state the project already holds: `external` (`approved-hub-context`, `production-lineage`, asserted by a human) or a `gate` another capability drives (`current-state-baseline`, an approved Delivery Scope/Ready). Content inside a delivery record — `data-recovery-plan`, `cutover-rehearsal` — is judged at that record's gate (§13.3), never a prerequisite. A capability never requires its own gate or its own artifact's content: Reverse Engineering produces the Current-State Baseline and never waits for it.

**Day one.** A new approved project holds only `approved-hub-context`; discovery, requirements, design, `reverse-engineering`, and Slice capabilities resolve `Applicable` or `Triggered`. Only `hotfix` (`production-lineage`) and `automated-activation-policy`, `data-migration`, `coordinated-cutover` (an approved Delivery Scope/Ready) start `Blocked`.

S6 persists the manifest in `.aidlc/artifact-index.md` § Capability manifest, a derived view (§12.1) — per capability: state, reason code, required artifact, prerequisite, gate, authority, trigger evidence, rule revision — and regenerates it when an input changes, marking entries `Impacted`; `requirements/delivery-plan.md` § Resolved applicable stages carries what PO/PM approves from it. Every authored required artifact has a registered template.

### 6.1 Entry

Greenfield skips S3. Brownfield runs S3 before changing an undocumented area: the Tech Lead builds the project context store with the `aidlc-context` skill, store folder `project-hub/project-context` (§11.9). The skill's two gates apply before any page is written — the PROD ref of each repository is confirmed, and the Tech Lead approves the domain list and scan scope — and a third before the first calls table: the Tech Lead approves `reference/_tables.md`. Where Python is missing, the agent says so and records an open item; it never hand-writes a substitute.

Entry describes the product, not the folder: any entry runs read-only existing-content discovery (§11.9) when the root holds project content, and asks about the outcome.

The SA approves the Current-State Baseline (§5.1, §11.9.1). A failing check counts as pre-existing only when reproduced at the PROD commit the store's Freshness table records, outside the scope of the change, not worsened, and accepted through the quality-exception authority. A failure in the changed scope blocks the gate.

### 6.2 Scope behavior

- Full product: all applicable capabilities; S3 per Entry.
- Backend/service: no S7 or UI conformance checks.
- Frontend/mobile: S7 and the FE architecture variant; consumes backend contracts, never invents them.
- Data: data-contract, pipeline, data-model, and data-NFR variants; no UI unless in scope.
- Infrastructure: infrastructure contracts, NFRs, deployment, operations.
- Component-internal: consumes approved Hub context; component-delivery capabilities only.
- Any scope with UI: `project.md` records a **Design System baseline** — `<name>@<ref>` (§10.3) or `none` with a reason. S7 declares its tokens in `design-tokens.md` as `consumed` or `extended` (pinning the reference `components.md` records under `Consumes:`), or `forked` or `project-owned` (with a reason, named first in `uiux-spec.md` § Design System position; none needed when the baseline is `none`). An S7 package without a token source is incomplete. A Design System is never a prerequisite; moving existing screens onto one is a change request.
- A `hotfix` runs the smallest impact-resolved subset with verification, production-lineage evidence, rollback, and forward-port.

### 6.3 Relationship

There is no relationship axis: the organisation's own team delivers everything. A component repository consumes the Hub's approved context, holds only local delivery artifacts, and never redefines shared project truth (§10.2).

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
