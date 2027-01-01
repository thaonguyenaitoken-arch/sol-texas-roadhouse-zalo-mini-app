# AIDLC-R030-AUTHORITY-APPROVAL

Canonical source: §4.6.
Load level: always.
The canonical core and approved plan remain authoritative.

## §4.6 — excerpt from the canonical spec

**The agent is never an approver.** It collects, validates, persists, and executes authorized decisions; it cannot create the authority it needs. `team.md` grants authority but proves no identity, so every gated decision records both:

- Project policy names the accepted assurance methods per gate: an authenticated Git-platform review, an enterprise identity assertion, a signed approval record, or an immutable external approval reference.
- The authenticated principal resolves to the person and scoped role in `team.md` at the commit that records the approval. A display name, local profile, chat statement, commit author, or agent-supplied identity is not that evidence, and a record resting on one says so.
- When assurance is unavailable or unmatched, the identity assurance is `Unverified`, the record says why, and work continues (§5.4). Identity assurance is not `Authority status:` (§15): an approval whose identity assurance is `Unverified` and whose `Authority status:` is `Valid` passes its gate.
- **No rule requires a second person.** Never ask for one, withhold a gate for want of one, or mark a record because the approver holds several roles.
- **Preparing and deciding are two acts.** The gate request records `Prepared by:` and that role; the approval records the decider and role. One person may do both.

`team.md` states current authority only — no revision numbers, dated sections, or former holders; git holds history, and authority changes are recorded with before and after revisions. `solo` is a note a record may carry, not an assurance level.

An approval record stores the assurance method, principal identifier, evidence reference, verification time and verifier, acting role, and known deviations by open-item or work-item ID, or `none declared` (§5).

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
