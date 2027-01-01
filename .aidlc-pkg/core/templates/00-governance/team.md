# Team

<!-- Template guidance, never copied into the artifact: Core, always required.
     `team.md` is the canonical project authority source (spec §9.2), and lives at the Hub root,
     beside `README.md` — the two-plane rule with no exception: a file a person reads to learn
     something is not under `.aidlc/`. Class: control — edited in place, never archived. Language:
     en. A role in a global profile does NOT grant authority. The RACI section is built from role names above and yields to §4.2 and §5.1 (§9.2). Protected coordination hotspot —
     optimistic + protected updates (§9.4). -->

> {{Summary ≤5 lines: who holds which role, and any open delegation.}}

- **ID:** {{TEAM}}
- **Type:** team
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · S1 Workspace Detection
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

<!-- Every gated decision records the respondent's `Acting as` role (spec §5, §15). This file
     states current authority only — no revision counter, no dated sections, no strike-through, no
     former holders; git is the history. An approval record is committed separately, and the
     commit that adds it fixes which `team.md` was in force at the time. Organisation membership
     alone grants nothing. No word budget and no size cap (§11.11): a roster that has grown
     because someone narrated in it is `DECISION_IN_PROSE`, which names the defect rather than
     its symptom. -->

## Role assignments (accountabilities, not headcount — §4.2)

| Role | Person | Git email | Scope | Notes |
|---|---|---|---|---|
| PO/PM | {{name}} | {{git config user.email · or —}} | Discovery, scope, Ready, UAT acceptance, activation, migration approval | |
| SA (Project) | {{name}} | {{git config user.email · or —}} | Architecture, shared contracts, key NFRs, infra/topology, cross-Unit integration | exactly one owns shared artifacts (§4.5) |
| Tech Lead | {{name}} | {{git config user.email · or —}} | Unit delivery, local technical design, component/Unit Done | |
| Designer | {{name / none}} | {{git config user.email · or —}} | UI/UX final approval | omit if backend-only |
| BA | {{name / none}} | {{git config user.email · or —}} | business analysis and review of agent-drafted requirements, rules and acceptance criteria | no separate gate (§4.2) |
| Dev | {{name / none}} | {{git config user.email · or —}} | collaborates with and reviews agent output | no mandatory gate (§4.2) |
| QA | {{name / none}} | {{git config user.email · or —}} | reviews QA-owned test cases and builds their test code (§4.4) | optional; with no holder the Tech Lead reviews (§4.2) |
| DA | {{name / none}} | {{git config user.email · or —}} | metric specs (S4), the SQL implementing them and the SQL tests from their checks (S14a/S14b) | no separate gate (§4.2): Requirements approves a metric spec, Technical Done the slice; a named holder triggers metric specs (§6) |
| DevOps / SRE | {{name}} | {{git config user.email · or —}} | platform/access constraints; owns production release | |

<!-- A row reading none on a role a remaining gate of an open work item needs is reported as
     GATE_AUTHORITY_VACANT at every status until a person holds it (§5.1). Designer none on a
     backend-only project is not reported: the gate is Not Applicable. Never write an outside
     team's name in this table — it holds no authority here (§9.2). -->
<!-- `Git email` is what `git config user.email` returns in this person's clone, written by onboarding once the
     person confirms it (spec §8.1), on every row that names them; `—` until then. A cell naming several people
     holds their emails in the same order, joined by ` · `. `status` matches it, ignoring case, to know who is
     reading, and falls back to the name (§8.2). It names a person and proves no approval (§4.6). -->

### Few people, many roles (spec §4.2, §4.6)

A small team covering every row is a **legitimate team**, not an incomplete one.
Write the same name in as many roles as it actually holds, rather than leaving
placeholders or inventing colleagues — a fabricated second name is the only thing
here that breaks an audit later:

| Role | Person | Git email | Scope | Notes |
|---|---|---|---|---|
| PO/PM | Trần Văn A | a@example.com | as above | also BA |
| SA (Project) | Trần Văn B | b@example.com | as above | also Tech Lead and Dev |
| Tech Lead | Trần Văn B | b@example.com | as above | |
| Designer | none | — | — | backend-only |
| BA | Trần Văn A | a@example.com | as above | |
| Dev | Trần Văn B | b@example.com | as above | |
| QA | none | — | — | the Tech Lead reviews QA-owned cases |
| DA | none | — | — | no dashboard or report in scope |
| DevOps / SRE | Trần Văn B | b@example.com | as above | |

Nothing about this shape is marked, penalised, or requires an exception. Authority
attaches to the role, so B acting as SA *is* the SA even when B also wrote the code
as Dev — and the agent produced that code in either case. One person holding every
row may add a `solo` note to their approvals so a later reader knows the project had
one person; it selects nothing and waives nothing.

## RACI per decision area

<!-- Template guidance, never copied into the artifact: filled in when the team is split up, from the
     role names in Role assignments above — never a person and never a new role (an outside team's
     name is never written, §9.2). Role assignments say who holds which role; this says who decides
     what, per recurring decision area, and the two can diverge. No dates and no prose: a decision
     narrated here is DECISION_IN_PROSE and its record is an `INT-NN`. Current state only; git is the
     history. No word budget (§11.11).

     Where a decision area is a gate of §5.1, its Accountable is that gate's Final authority; where
     the row and §4.2 or §5.1 disagree, §4.2 and §5.1 win and the row is corrected in the same
     commit. `GATE_AUTHORITY_VACANT` (§5.1) resolves from Role assignments and Scoped authority only
     and never reads this section. The agent produces the work product (§5 step 1) and holds no
     letter here: Responsible is the human role that directs and answers for the work.

     Every cell comes from the PO/PM's own words, an `INT-NN` record or §4.2 / §5.1. Role
     assignments' Scope column says who holds a role, not who is Consulted or Informed, so a C or I
     cell with no source is `Open — pending PO/PM`, never inferred; the four decision areas are the
     owner's sample and every cell starts as `Open — pending PO/PM` until a source fills it.
     Accountable: where the decision area is a gate of §5.1, write that gate's Final authority
     (functional scope and acceptance criteria are the Requirements gate; a technical approach is
     Technical Design or Architecture, which §5.1 gives to Tech Lead or SA, not to PO/PM); where it
     is not a gate and the PO/PM has not named the role, write `Open — pending PO/PM`. Never write
     "as the PO/PM said" or cite an `INT-NN` for a statement nobody made. Write the table and nothing else in the artifact: no "derived
     from" note and no sentence of this guidance.

     Letters: Responsible (does the work) / Accountable (final decision, one role) / Consulted (input
     before the decision) / Informed (after the decision). -->

| Decision area | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Functional scope | {{role · hoặc Open — pending PO/PM}} | {{one role · hoặc Open — pending PO/PM}} | {{roles · hoặc Open — pending PO/PM}} | {{roles · hoặc Open — pending PO/PM}} |
| Regulatory boundaries | {{...}} | {{...}} | {{...}} | {{...}} |
| Technical approach | {{...}} | {{...}} | {{...}} | {{...}} |
| Acceptance criteria | {{...}} | {{...}} | {{...}} | {{...}} |
| {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |


## Scoped authority by artifact / component (spec §4.5)

> Distinguish `Executing Tech Lead` from `Accepting Tech Lead` where they differ.

| Artifact / scope | Executing authority | Accepting authority |
|---|---|---|
| Shared contracts, cross-component integration | {{Project SA}} | {{Project SA}} |
| {{components/order-svc local design}} | {{Executing Tech Lead}} | {{Accepting Tech Lead}} |

## Active delegations

{{role → delegate · scope · expiry · interaction ref — or "none"}}

## Approval identity (spec §4.6)

| Gate / risk class | Accepted assurance method | Authenticated principal source |
|---|---|---|
| {{Requirements}} | {{Git-platform review / enterprise identity / signed record}} | {{principal ID mapping}} |

- **Agent approval authority:** none — the agent produces the work product; a human decides.

<!-- There is no independent-acceptor column and no separation-of-duties policy block: authority
     attaches to the role, not the person, and the agent produces while the human decides. One
     person holding several roles approves their own project's gates and nothing is marked. Where a
     second accountable human genuinely matters — a regulated engagement, a production change
     window — put it in the operating agreement. -->

## Roles held per person

> The table above is indexed by role. This one is indexed by person, and it is what onboarding
> fills. A person holding four roles writes four here and is not asked to justify it.

| Person | Roles held | Usual acting role |
|---|---|---|
| {{Trần Văn A}} | {{PO/PM · BA · SA}} | {{PO/PM}} |

## Change control

Changing a component's delivery ownership requires a `reassignment-plan` (see
`05-work-item/reassignment-plan.md`), PO/PM approval, technical handoff, access update, and
context reconciliation (§4.5). Record the approval as `APPR-NN`, not by editing history.
