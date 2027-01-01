# Revocation / Supersede — {{target record}}

<!-- Applicability: Triggered. Class: Record — field set only, no narration. Language: en.
     Committed records are never
     edited; a correction, revocation, or reversal of a prior approval/decision creates this NEW
     record pointing at the target (spec §15). Lives at
     `.aidlc/audit/exceptions/{{yyyy-mm}}/EXC-000-{{slug}}.md` (or `approvals/{{yyyy-mm}}/` when
     revoking an approval, keeping the `EXC` ID). Immutable.

     The ID is the next `EXC` from `registry.md`'s counter table — the prefix §13.4 reserves for
     exception, waiver, revocation and supersede records. There is no `REV` prefix and this is not
     an `EVT`: a record minted under a prefix the counter does not carry is invisible to the
     allocation log, which is the collision §13.4 exists to prevent. -->

- **ID:** {{EXC-005}}
- **Timestamp:** {{2026-07-20T08-00-00Z}}
- **Scope:** {{artifact / gate affected}}
- **Context refs:** {{context commit SHA}}
- **Respondent / Acting role:** {{name · role with authority to revoke}}
- **Authority status:** {{Valid | Invalid | Unverified}}
- **Supersedes:** {{APPR-0003}}   <!-- required: the exact record being revoked/superseded -->

## Action

- **Type:** {{Revoke approval | Supersede decision | Correct record}}
- **Target record:** {{APPR-0003 · approval of REQ-01.md @ blob SHA}}
- **Reason:** {{why the prior record no longer holds}}

## Effect

- **New authoritative record (if any):** {{APPR-0007 — the replacement approval}}
- **Downstream impact:** {{artifacts now marked Impacted → IMP-00x}}

<!-- A later authority change does NOT retroactively invalidate a valid historical approval;
     this record forward-corrects it without rewriting history (§15). -->
