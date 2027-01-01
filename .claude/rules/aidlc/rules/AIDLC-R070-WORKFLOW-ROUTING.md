# AIDLC-R070-WORKFLOW-ROUTING

Canonical source: §11.
Load level: always.
The canonical core and approved plan remain authoritative.

## §11 — excerpt from the canonical spec

The document catalog is divided into:

- Core: always required for the applicable profile.
- Triggered: created by scope, impact, or risk.
- Per-work-item: created for a Slice or a Hotfix (and for data-migration and coordinated-cutover work).
- Derived: rebuildable views, never the sole source of truth.

Every template also belongs to one of the five document classes in §10.1, which decide how its file
changes and how it ends (§11.11).

### 11.1 Control documents

- `project.md`
- `team.md`
- `components.md` (multi-repository delivery)
- `.aidlc/registry.md`
- `.aidlc/reservations/<yyyy-mm>.md` (the reservation log of `registry.md`)
- `overview/state.md` — a **derived view** (§10.1), listed here for its location only: rebuilt, never hand-edited, never an approval subject
- `link.md` (component)
- `artifact-index.md` — a **derived view** (§10.1) on the same terms: the agent writes its applicability dispositions, `Not Applicable` and its reason included (§11.8), as it rebuilds the view from what the Hub holds, never as a hand-kept log
- `overview/open-items.md`
- `quality-policy.md`
- activation/deployment policies as applicable
- `activation/mainstream.md` — the pointer to the approved composition (§14)
- the Hub `README.md` — what the project is, who holds which role, and where each reader starts
- `knowledge-source/README.md` — what that folder is for and what does not go in it (§10.2)

`overview/open-items.md` is one register table, one row per item, each row carrying an `OI-NNNN`
reserved in `registry.md` (§13.4).

**Every row states its own status.** `Status` is a column — headed `Trạng thái` in a
Vietnamese-language register; the template says which column it is — with one value of `Open |
Blocked | Waiting | Closed | Superseded`, read from the row and never inferred from other cells. A
**risk** register adds `Mitigating` (a risk being actively worked) and `Accepted` (a risk a named
authority has decided to carry). An `Accepted` row names the record of that decision (`INT-` or
`APPR-`) in its mitigation cell and the accepting role in its owner cell, never in prose under the
table. This is the one enum for every register; no register declares its own values. A row whose
status cannot be read from the row is `ROW_STATELESS` (§8.4).

The risk register's `Type` column takes exactly one of `Risk | Compliance`: `Compliance` is a legal,
regulatory or policy obligation the project must meet, and `Risk` is everything else. A conflict
between two stakeholder units is analysed in the Charter's stakeholder-conflicts table, which is not
a register; a conflict that needs action becomes a risk row, and the table cites it.

**Live rows come first.** The register is ordered by status: blocking rows, then open rows (a risk
register sorts `Mitigating` with them), then rows waiting on someone outside the team. **Any commit
that writes the register** — changing a status or appending a row — restores the order; there is no
periodic tidy. A truncated read keeps the head (§11.11), so the live rows survive it.

**A row in a terminal state leaves the file.** `Closed` and `Superseded` in any register, and
`Accepted` in a risk register, are terminal. Writing one edits the row and, in the same commit, moves
it to `archive/<yyyy-mm>/overview/open-items.md` — for a risk, to
`archive/<yyyy-mm>/discovery/project-charter.md` section 8 — in the month it reached that state. A
row's story lives in the record its `Ref` cell names, never in the row.

`registry.md` holds the ID counter table and nothing else; each reservation is one line appended to
`.aidlc/reservations/<yyyy-mm>.md` in the commit that takes the number (§13.4). The agent reads both
before every governed write, so the cleanup above is mandatory.

The `Pending on (role)` cell names a `team.md` role. An item waiting on someone outside the team
carries both, as `<role> · external: <owner>` — `PO/PM · external: Foundation`. The record the row
cites carries the channel, the date sent, and the date needed (§15); the row does not. `status` lists
these rows as their own group, overdue first.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
