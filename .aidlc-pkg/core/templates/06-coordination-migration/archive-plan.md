# Archive Plan — {{2026-09}}

<!-- Applicability: Triggered — proposed at the start of each month and whenever asked (spec
     §11.11). Class: Work record — edited in place while open, moves once into `archive/` itself
     once applied and superseded by the next plan. Language: en. Lives at
     `.aidlc/migrations/archive-{{YYYY-MM}}.md` (§10.2). One approved plan moves everything in it
     in one Hub commit. Approvers: PO/PM for a dossier move; the owning authority (the role §5.1
     and `team.md` give that artifact's gate) for a retired living document. The plan never edits
     the content of a file it moves — only the path changes, in the same commit. An unapproved
     plan blocks nothing, and nothing named in it moves until approved. -->

> {{How many rows, of what kind · approval state · once approved, the single commit that applies
> it.}}

- **ID:** {{ARCHIVE-2026-09}}
- **Type:** archive-plan
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · archive
- **Status:** {{Proposed | Approved | Applied}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{closed dossiers · closed work records · retired living documents named below}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Rows

One row per move. `To` always keeps the artifact's own Hub-relative path unchanged after the
period segment — moving never renames or restructures what it moves.

| ID | From | To | Reason | Approver |
|---|---|---|---|---|
| {{SLICE-012}} | {{delivery/slices/SLICE-012/}} | `archive/{{2026-09}}/{{delivery/slices/SLICE-012/}}` | {{closed Done}} | {{PO/PM}} |
| {{SLICE-010}} | {{delivery/slices/SLICE-010/}} | `archive/{{2026-09}}/{{delivery/slices/SLICE-010/}}` | {{cancelled}} | {{PO/PM}} |
| {{INT-0031}} | {{never moves — records stay in place}} | {{—}} | {{answered}} | {{n/a}} |
| {{design/application-design.md}} | {{design/application-design.md}} | `archive/{{2026-09}}/{{design/application-design.md}}` | {{retired}} | {{SA}} |
| {{drafts/order-contract.md}} | {{delivery/hotfixes/HOTFIX-011/drafts/order-contract.md}} | {{deleted — not archived}} | {{promoted draft deletion}} | {{n/a — follows the gate approval that promoted it}} |

<!-- Reason is one of: closed Done, cancelled, resolved, reconciled, accepted, applied (the
     closing value of spec §11.11), retired, promoted draft deletion. A record or control document never appears as a moving row — see "What never
     moves" below; if one is listed here in error, remove the row rather than approve it. -->

## What never moves

- **Records** (`01-audit-records/` instances: interaction, approval, exception/waiver,
  revocation/supersede, impact, activation, external-deployment-reference, artifact-claim/release,
  generic event) — immutable and append-only where written; they are never relocated (spec §10.1,
  §11.11).
- **Control documents** (`project.md`, `team.md`, `components.md`, `registry.md`,
  `open-items.md` itself, `quality-policy.md`, activation policy, `link.md`, the Hub `README.md`)
  — edited in place, never archived.
- **Derived views** (`state.md`, `context.md`, `artifact-index.md`) — rebuilt or deleted, never
  archived.
- **Closed register rows** (`overview/open-items.md`, `discovery/project-charter.md` §8) — not an
  archive-plan input: a row leaves for its archive file in the same commit that closes it (spec
  §11.1, §11.2), never waiting for the next monthly plan.

## Links are never rewritten

A reference to a Hub path that no longer exists resolves under `archive/*/{{same path}}` — the
lookup tries every period segment for the same trailing path. The ID is the durable reference;
the path is where it lives today. Rewriting a link in an approved body or a completed record
would change content neither may suffer, so no row here ever edits a citing document's link.

<!-- Approval. Plain-language affirmative, in the approver's own words, quoted verbatim — not inferred and not
     supplied on the approver's behalf ("Approve the September archive plan as shown"). The
     decision is the approval record (`APPR-NN`): it holds that affirmative, identity, acting role
     (PO/PM, or the artifact's owning authority) and time, and the header `Approved:` names it.
     Never write it in this body: the approval binds the body, so writing it here voids it (spec
     §5.3, §10.3). -->

<!-- One commit applies the whole approved plan. A plan that has not reached this state blocks
     nothing — the closed items it describes stay exactly where they are, fully valid, until
     approval lands. -->

## Result

Filled in after the commit that applies this plan:

| ID | Moved? | Commit | Notes |
|---|---|---|---|
| {{SLICE-012}} | {{Open — pending commit}} | {{hub commit SHA}} | {{—}} |
