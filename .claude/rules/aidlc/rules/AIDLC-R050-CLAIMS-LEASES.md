---
paths:
  - "project-hub/.aidlc/audit/**"
  - "project-hub/delivery/**"
  - "project-hub/.aidlc/registry.md"
  - "project-hub/.aidlc/reservations/**"
---

# AIDLC-R050-CLAIMS-LEASES

Canonical source: §13.5.
Load level: progressive.
The canonical core and approved plan remain authoritative.

## §13.5 — excerpt from the canonical spec

Every work-item and artifact claim is a renewable lease. It records claim ID, holder identity and agent/session, dossier, affected artifacts/repos/branches, base revisions, acquisition time, expiry, renewal time, and recovery policy.

- Active work renews before expiry through an optimistic Hub transaction.
- An expired claim is never silently stolen. The next agent fetches current state, proves expiry, checks for unpublished or unpromoted work, records a stale-claim recovery event, then renews for the same owner, performs an approved handoff, or releases per project policy.
- A live holder may hand off or release. Forced release needs the authority `team.md` assigns and recovery evidence; that holder may be the person asking (§4.6).
- Multi-artifact and multi-repo work acquires claims in project-tree path order, all-or-none: a conflict releases that attempt's claims and is reported.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
