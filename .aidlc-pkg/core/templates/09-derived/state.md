# State (DERIVED — format spec)

<!-- Template guidance, never copied into the artifact: applicability — Core, but DERIVED. Lives
     at `overview/state.md`, at the Hub root — a rebuildable materialized view (spec §10.1
     precedence #7, §12.1). Class: Derived — rebuilt whole, never hand-edited, never an approval
     subject (§10.1). A missing `state.md` is recoverable; a conflicting one is regenerated, not
     manually merged (§9.4). Language: en. A view that has grown is split by what it covers, never
     narrated down; no finding reports it for its size (§11.11). This file documents the
     SHAPE the agent regenerates; it is emitted by /aidlc-status and stage-entry context
     rebuild (§8.2, §12), never hand-filled. Rebuilt by `status` on every run; `check` reports
     `VIEW_STALE` when a commit newer than `Rebuilt from:` touched its inputs.

     One row per item, no body: ID, one-line title, status, and the path of the record that holds
     the content. A row that needs a paragraph is a paragraph that belongs in a record. -->

- **Type:** state (derived view)
- **Readers:** PO/PM · SA · Tech Lead
- **Rebuilt from:** {{hub commit SHA}}

## Overview (regenerated)

- **Mainstream:** {{EVT-0030 — or none}} · **UAT state:** {{none | In UAT | Request Changes | Accepted}} <!-- the Status of the newest uat-report (spec §14) -->
- **Snapshot / fetch time:** {{time — or "local snapshot only, refresh unavailable" (§8.2)}}

## Active work (regenerated from dossiers)

| Work item | Kind | Lifecycle state | Acting owner | Next gate |
|---|---|---|---|---|
| {{SLICE-012}} | slice | {{in-progress}} | {{Tech Lead}} | {{Technical Done}} |

## Pending approvals · blockers · impacts

- **Stale views:** {{count}}
- **Pending gates:** {{gate · work item · authority}}
- **Blockers:** {{blocking Open — pending items (from open-items.md)}}
- **Impacted artifacts:** {{IDs marked Impacted, with source IMP-NN}}
- **Waiting outside the team:** {{owner · item · sent on · needed by — overdue first}}
- **Vacant gate authority:** {{role · gate · earliest work item}}

## Recommended actions

{{highest-priority eligible action(s); selecting one transfers control to /aidlc-next (§8.3)}}
