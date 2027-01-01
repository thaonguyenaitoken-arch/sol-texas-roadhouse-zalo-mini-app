# Exception / Waiver — {{accepted shortfall}}

<!-- Applicability: Triggered when a quality target stated in `quality-policy.md` is not met and
     that policy permits accepting the shortfall (spec §5.3). Class: Record — field set only, no
     narration. Language: en.
     Safety, integrity, critical security, contract compatibility, build, and required
     migration/recovery are NEVER accepted this way. Lives at
     `.aidlc/audit/exceptions/{{yyyy-mm}}/EXC-000-{{slug}}.md`. Immutable. -->

- **ID:** {{EXC-004}}
- **Timestamp:** {{2026-07-19T16-20-00Z}}
- **Scope:** {{SLICE-012 · components/order-svc}}
- **Context refs:** {{quality-policy.md @ rev · verification.md @ rev}}
- **Respondent / Acting role:** {{name · Tech Lead}}
- **Authority status:** {{Valid | Invalid | Unverified}}
- **Supersedes:** —

## Accepted shortfall

- **Policy target:** {{quality-policy.md — unit-test coverage on changed code ≥ 80%}}
- **Measured:** {{74% on changed code}}
- **Class:** policy-waivable (per quality-policy.md)

<!-- This record is what the conformance audit reads before reporting the same shortfall again: a
     valid, unexpired record naming this target reports it as accepted, with this record and its
     accountable respondent as the evidence. An expired record returns the shortfall to an ordinary
     finding and says that it expired. Neither state stops any work. -->

## Justification

- **Evidence:** {{observed result / command output reference}}
- **Impact assessment:** {{what risk this leaves open}}
- **Alternative verification:** {{compensating check performed instead}}
- **Expiry:** {{2026-12-31}}  <!-- YYYY-MM-DD; a passed expiry returns the finding to its original class -->
- **Remediation reference:** {{SLICE-0xx / TODO ticket carrying the fix}}

<!-- The agent never offers a generic "Continue anyway" (§5.3). Without a valid authority and
     all fields above, the check stays blocking. -->
