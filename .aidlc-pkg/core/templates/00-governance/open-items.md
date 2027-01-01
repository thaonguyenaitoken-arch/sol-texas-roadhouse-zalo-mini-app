# Open Items

<!-- Template guidance, never copied into the artifact: Core, always required. Lives at
     `overview/open-items.md`, at the Hub root beside `README.md` (spec §11.1, §10.2 — the
     two-plane rule: a page a person reads to learn something is not under `.aidlc/`).

     One row per item, no body: ID, one-line title, status, and the path of the record that holds
     the content. A row that needs a paragraph is a paragraph that belongs in a record.

     Class: control — open rows only. Every row carries an `OI-NNNN` from `registry.md`. One line
     per row; the story lives in the record `Ref` names. Closing a row is
     editing its `Status`, `Closed on`, `Closed by` cells and moving it, in the same commit, to
     `archive/{{yyyy-mm}}/overview/open-items.md` — the month the row closed in. Never append a
     dated `### Added` section, never strike through old text, never leave a closed row here
     (§10.1, §11.11 "current truth, present tense"). `Verified against:` is one line, replaced,
     never stacked.

     Language: vi. -->

> {{Summary ≤5 lines: how many items are open, how many block a gate, what happens next.}}

- **ID:** {{OPEN-ITEMS}}
- **Type:** open-items
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · all stages
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## Register

<!-- A blocking item cannot be closed by the agent — only by an authorised answer recorded as an
     interaction (§2.1). Do not silently drop items; resolve or re-scope them explicitly. `Ref`
     cites the record that raised the row — `INT-`, `APPR-`, or `IMP-` — or "—" when raised by
     ordinary discovery, not a record. `Pending` names a `team.md` role, or `<role> · external:
     <owner>` when the item waits on someone outside the team — the role stays accountable; the
     owner is recorded, not granted authority (§9.2). Channel and dates live in the record `Ref`
     cites, never in the row.

     `Status` is one of `Open | Blocked | Waiting | Closed | Superseded` and is read FROM THE ROW,
     never inferred from whether `Ref` is filled. Ordering serves a session reading from the top;
     `Grep` ignores order and returns a dead row and a live one identically, so a row whose state
     cannot be read from the row is `ROW_STATELESS` (§8.4).

     Rows are ordered live first — `Blocked`, then `Open`, then `Waiting` — and the order is restored
     by any commit that writes this table: the one that changes a row's status, and equally the one
     that appends a row. Never by a periodic tidy. A truncated whole-file read keeps the head
     (§11.11).

     A `Closed` or `Superseded` row is terminal and leaves this table in the same commit that
     writes that status, landing at `archive/{{yyyy-mm}}/overview/open-items.md`, whose table adds
     `Closed on` and `Closed by` columns to the shape below (§11.1). -->

| ID | Opened | Scope | Item | Pending | Status | Ref |
|---|---|---|---|---|---|---|
| {{OI-0001}} | {{2026-07-19}} | {{project}} | {{FIX gateway session limit unknown}} | {{SA}} | {{Open}} | {{—}} |
| {{OI-0002}} | {{2026-09-14}} | {{SLICE-041}} | {{design.md — held by another claim, decision not moved}} | {{Tech Lead}} | {{Open}} | {{IMP-00x}} |
| {{OI-0003}} | {{2026-09-03}} | {{project}} | {{RBAC role list for scope_type PARTICIPANT — needed for go-live}} | {{PO/PM · external: Foundation}} | {{Open}} | {{INT-0031}} |
