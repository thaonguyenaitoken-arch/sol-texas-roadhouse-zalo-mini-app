# Change log

<!-- Template guidance, never copied into the artifact: applicability — Core. Lives at
     `project-hub/overview/change-log.md`. A running log of every shipped change to the project
     (slice, hotfix, data migration, cutover) and which canonical documents each touched. Class: Living — appended in
     place, an approval subject only through the change it records, not as a whole
     (§10.1). Language: en. Never archived — the log is the project's memory; split by year if it
     grows, and no finding reports it for its size (§11.11).

     Created or adjusted AFTER the delivery test passes (§11.4; guide §7; skill aidlc-next).
     A Slice edits its BA documents (PRD-NN blocks, REQ, US, business rules, use cases) in place in
     the Hub; a Hotfix keeps them in its own dossier's `requirements/`, and discovery items in its
     `discovery/`, never merged back into the Hub (§13.2). Its row names the BA IDs it created under
     "New IDs" and each one it replaced, with the source it was copied from, under "Replaces"; every
     other canonical artifact it touched goes under "Other documents affected", with the path of
     each `requirements/process/*.bpmn` flow it shipped (Hub or Hotfix dossier); `aidlc-next` builds
     the list for the store update after release from these rows (§14). The current version
     of a BA ID is read from the newest shipped row naming it: a Hotfix mirror resolves there until
     replaced; an in-place Slice row resolves to the canonical Hub file. With no row, use that Hub
     file. A later shipper whose copy overlapped an earlier one rebases onto the version shipped
     first before its row is written. What runs on PROD today is the project context store
     (`project-context/`, §11.9.1), not this log. -->

> {{One line: the project's change history at a glance — newest row on top.}}

- **Type:** change-log
- **Readers:** PO/PM · BA · SA
- **Freshness:** Current

## Change log

Newest first. One row per shipped change (Slice / Hotfix …). "New IDs" lists the BA IDs the
change created; "Replaces" lists each BA ID it changed, with the actual prior source path and
blob (Hub or dossier); "Other documents affected" lists the other canonical
artifacts it touched, by ID, and the path of each `requirements/process/*.bpmn` flow it shipped.
An empty cell is `None`.

| Date changed | Change name | Description of change | New IDs | Replaces (ID ← source) | Other documents affected |
|---|---|---|---|---|---|
| {{2026-09-17}} | {{SLICE-04}} | {{Short description of the shipped change}} | {{PRD-07 · REQ-031 · US-044}} | {{PRD-03 ← requirements/prd.md}} | {{CTR-01 · requirements/process/nop-tien.bpmn — or None}} |
