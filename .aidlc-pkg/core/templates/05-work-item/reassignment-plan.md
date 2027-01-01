# Reassignment Plan — {{components/order-svc}}

<!-- Applicability: Triggered when a component's delivery ownership changes (spec §4.5). Class:
     Work record. Language: en. Lives at `delivery/{{...}}/{{ID}}/reassignment-plan.md` or a
     component-scoped equivalent path. Changing who executes/accepts a component requires this
     agent-written plan plus PO/PM approval, an outgoing/incoming technical handoff, an access
     update, and context reconciliation. Ownership derives from `team.md` (authority by
     artifact/scope) — membership alone grants nothing; this plan is what updates it. -->

> {{Which component's ownership changes, outgoing → incoming · handoff and access-update state ·
> PO/PM decision.}}

- **ID:** {{REASSIGN-order-svc-001}}
- **Type:** reassignment-plan
- **Readers:** PO/PM · SA · Tech Lead · Dev
- **Scope / Stage:** {{components/order-svc}} · delivery ownership
- **Status:** {{Draft | Approved | Applied}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{team.md @ APPR-00 · components.md @ APPR-00 · affected work items}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Ownership change

| | Outgoing | Incoming |
|---|---|---|
| Team | {{team A}} | {{team B}} |
| Executing Tech Lead | {{name}} | {{name}} |
| Accepting Tech Lead | {{name}} | {{name}} |

## Technical handoff (outgoing → incoming)

- **In-flight work items:** {{SLICE-012 state · open drafts/claims · open PRs}}
- **Knowledge transfer:** {{design rationale · known risks · operational quirks}}
- **Handoff record:** {{INT-NN — outgoing/incoming confirmation}}

## Access update

- **Grant incoming:** {{Hub read access + components/order-svc}}
- **Revoke outgoing:** {{repo access · Hub materialization}}
- **Not transferred:** `.aidlc/me.md` local caches are never shared context (§9.3, §9.4)

## Context reconciliation

- **Incoming rebuilds context** from canonical artifacts (§12); claims re-validated to new holder.
- **Open claims / drafts:** {{re-held by incoming · or released — list CLAIM-NN}}

<!-- The PO/PM decision is the approval record (`APPR-NN`): it holds the verbatim affirmative, identity,
     acting role and time, and the header `Approved:` names it. Never write it in the body: the
     approval binds the body, so writing it there voids it (spec §5.3, §10.3). -->
