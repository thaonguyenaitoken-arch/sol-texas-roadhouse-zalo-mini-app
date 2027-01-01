# Code-Plane Linkage — {{SLICE-012}}

<!-- Applicability: Triggered — created only when code is affected (spec §11.4, §13.3). Class:
     Work record. Language: en. One row per affected repo. Lives at
     `delivery/{{slices|hotfixes}}/{{ID}}/code.md`. The single Hub file that links the docs plane
     to the code plane: delivery branch, PR, and exact pinned SHAs in every affected component/ops
     repo. The same `SLICE-NN`/`HOTFIX-NN` is shared across all repos (§13.4).

     A log, never an approval subject: updates (a new row, a head SHA, a PR) need no re-approval,
     because approval binds `index.md`/`design.md`/`verification.md` (§5.3). Technical Done reads
     the SHAs pinned here at that gate. -->

> {{Which repos this item touches · current branch/PR state per repo · whether every head SHA is
> pinned yet.}}

- **ID:** {{SLICE-012}} (code linkage)
- **Type:** code-linkage
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** delivery · code plane
- **Status:** {{Draft | Done | Cancelled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{dossier index SLICE-012 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}

## Affected repos (§13.3)

| Repo | Branch | PR | Base SHA | Head SHA |
|---|---|---|---|---|
| `components/{{order-svc}}` | `feature/SLICE-012-{{short-title}}` | {{#PR or "Open — pending push"}} | {{main base SHA}} | {{Open — pending push}} |
| `components/{{web}}` | `feature/SLICE-012-{{short-title}}` | {{#PR}} | {{base SHA}} | {{Open — pending push}} |
| `ops/{{ci-cd}}` | `feature/SLICE-012-{{short-title}}` | {{#PR — if pipeline changes}} | {{base SHA}} | {{Open — pending push}} |

<!-- Branch conventions (spec §13.3, the project's Gitflow): feature/<ID>-<title> for a Slice,
     bugfix/<ID>-BUG-NN-<slug> from where the defect was found, hotfix/vX.Y.Z-<n> for production. -->

## Pinning notes

- **SHAs are pinned facts:** never fabricate a head SHA before the push. Unknown = `Open — pending push`.
- **Promotion:** code promotes to component `main` preserving the UAT-tested SHA via
  fast-forward; a platform-rewritten SHA requires proven source-tree equivalence (§13.3).
- **Hotfix lineage:** a `HOTFIX-NN` branches from the exact SRE-confirmed production composition,
  not blindly from `main` (§13.3); record that base SHA here and the forward-port in `forward-port.md`.
