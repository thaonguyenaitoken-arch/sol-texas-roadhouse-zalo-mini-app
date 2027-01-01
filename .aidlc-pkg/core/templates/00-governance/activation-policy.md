# Activation Policy

<!-- Template guidance, never copied into the artifact: Triggered — created only when
     policy-based activation is enabled for low-risk work (spec §14).
     `project-hub/.aidlc/activation-policy.md`. Class: control — edited in place, never archived.
     Language: en. Not Applicable when all activation is explicit PO/PM approval (the default);
     record the reason in `artifact-index.md`. -->

> {{Summary ≤5 lines: which work is eligible for automatic activation, and what is excluded.}}

- **ID:** {{ACTIVATION-POLICY}}
- **Type:** activation-policy
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · S17 activation
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## Scope of automatic activation

- **Eligible work:** {{low-risk slices matching ALL conditions below}}
- **Excluded (always require explicit PO/PM approval):** high-risk or coordinated cutover · data
  migration · security/topology impact · first MVP release.

## Mechanical conditions (agent evaluates; no judgement)

- [ ] {{no shared-contract change}}
- [ ] {{no data migration / no schema change}}
- [ ] {{all mandatory blocking checks green}}
- [ ] {{documentation completeness clean}}
- [ ] {{SRE delta review not triggered — §14.1}}
- [ ] {{blast radius within {{limit}}}}

## Recording

Every policy-based activation records the policy revision applied and the exact evidence
evaluated, as one policy evaluation per run (`00-governance/policy-evaluation.md`, spec §14.1); the
activation event (`01-audit-records/activation-event.md`) cites it. A failed condition falls back to
explicit PO/PM approval.
