# Decision Log (DERIVED — format spec)

<!-- Template guidance, never copied into the artifact: applicability — Core once the first
     interaction record is Answered or the first ADR is Accepted. `overview/decisions.md` answers
     "what was decided about X" for a reader who will not open the records (spec §12.1). Class:
     Derived — rebuilt whole by the §15 pass after every Answered record and every approval, never
     hand-edited, never an approval subject (§10.1). Language: the project's business document
     language for the decision sentence; labels, IDs, and paths ASCII. Inputs: every Answered
     interaction record of kind question, decision, or onboarding whose Scope is the project or an
     artifact, and every ADR with Status Accepted. A record another record `Supersedes` is dropped;
     a decision scoped to a work item leaves this log when its dossier archives. Over 128 KB this view splits by year decided into `overview/decisions/{{yyyy}}.md`, keeping the
     current year here with one line per earlier file (§11.11). `check` reports `VIEW_STALE` when a
     commit newer than `Rebuilt from:` touched an input.

     One row per item, no body: ID, one-line title, status, and the path of the record that holds
     the content. A row that needs a paragraph is a paragraph that belongs in a record. -->

- **Type:** decision-log (derived view)
- **Readers:** PO/PM · SA · Tech Lead
- **Rebuilt from:** {{hub commit SHA}}

> {{One line: how many decisions hold and the newest.}}

## Project

| Decision · Quyết định | Decided by · Ai quyết | Date | Record |
|---|---|---|---|
| {{Tab mặc định của màn hình chính là "Khách hàng".}} | {{Trần Văn A · PO/PM}} | {{2026-09-15}} | {{INT-0231}} |

## By artifact

### {{REQ-017 · Hạn mức rút tiền ngày}}

| Decision · Quyết định | Decided by · Ai quyết | Date | Record |
|---|---|---|---|
| {{Hạn mức tính theo ngày giao dịch, không theo ngày lịch.}} | {{BA · Nguyễn Thị B}} | {{2026-08-20}} | {{INT-0088}} |

## Architecture (ADR)

| ADR | Title | Status | Date |
|---|---|---|---|
| {{ADR-009}} | {{Event ordering per account}} | Accepted | {{2026-08-30}} |

## Earlier years

- {{`overview/decisions/2026.md`}} — only once this view has split (§11.11)
