# Refresh Plan — {{2026-10}}{{-2}}

<!-- Applicability: Triggered — proposed when `check` reports a refresh finding (`DOC_CONTRADICTS_CODE`,
     `SOURCE_MOVED`, `DECISION_UNAPPLIED`, `VERIFIED_AGAINST_UNRESOLVED`, `DOC_INCOMPLETE`) on a living
     document, and once per hub as the first full read that writes the anchors (spec §12.2). Class:
     Work record — edited in place while open, moves once into `archive/` when applied. Language: en.
     Lives at `.aidlc/migrations/refresh-{{YYYY-MM}}{{-n}}.md`, beside the archive plans (§10.2). One
     approved batch is one promotion commit. Approver: the owning authority of the documents in the
     batch (§5.1). A plan that has not been approved blocks nothing. It never rewrites a document:
     every change it carries is a row below, and `diff` of each old and new body equals the union of
     that document's rows. A row with no resolvable `Source` is not written; it is counted. -->

> {{One batch or several · documents and rows · rows the verifier could not settle · proposals
> dropped for want of a source · approval state.}}

- **ID:** {{REFRESH-2026-10}}
- **Type:** refresh-plan
- **Readers:** PO/PM · SA · Tech Lead · Dev
- **Scope / Stage:** project · refresh
- **Status:** {{Proposed | In review | Approved | Applied}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{the findings this plan answers, by document}}
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Batch {{1}} · {{SA}} · {{design/}}

Summary line, as the gate request carries it: `{{5 documents, 11 edits, 0 uncited proposals
dropped, 1 row the verifier could not tell (row 7)}}`.

| # | Document | Where | Was | Now | Because | Source | Verified |
|---|---|---|---|---|---|---|---|
| 1 | {{design/data-model.md}} | {{## ENT-03 · Order · row `qty`}} | {{`integer, > 0`}} | {{`integer, 1–9999`}} | `DOC_CONTRADICTS_CODE` | {{order-svc:src/order/model.py:41@8f1c2d3 — `qty = Field(ge=1, le=9999)`}} | {{Supported}} |
| 2 | {{design/application-design.md}} | {{## Containers · BFF}} | {{`calls Pricing synchronously`}} | {{`calls Pricing through the event bus`}} | `DOC_CONTRADICTS_CODE` | {{bff:src/pricing/client.ts:12@8f1c2d3 — `bus.publish('pricing.quote', …)`}} | {{Cannot tell — a synchronous path also exists at :30}} |
| 3 | {{design/component-design.md}} | {{## Layout · `cmd`}} | {{`3 binaries`}} | {{`5 binaries`}} | `DOC_CONTRADICTS_CODE` | {{report-svc@8f1c2d3 — `git ls-tree -d --name-only 8f1c2d3 cmd/ cmd/jobs/ \| wc -l` → `5`; rule: one `main.go` per directory}} | {{Supported}} |

<!-- Rules of the row (spec §12.2): `Was` and `Now` verbatim; one paragraph or one table row at
     most; `Source` is a coordinate plus an excerpt of at most 160 characters produced by
     `git show <sha>:<path> | sed -n <line>p` or copied from the record — never paraphrased. A
     NUMERIC row carries its counting rule and its command, and is measured at the revision the
     document pins, not at HEAD — a numeric row whose `Source` cell carries neither is `Cannot tell`
     in the `Verified` column, never `Supported`, because the verifier cannot reproduce a number it
     was not told how to count. Row 3 below is what a numeric row looks like; row 1 is not one. A row is numeric when its number
     came from counting something the row does not show; a row quoting the whole set it counts —
     `three states: A, B, C` becoming `four states: A, B, C, D` — shows its own working and is not. A row that changes a business document by the code plane is not a
     row; it is a question record to PO/PM or the UI/UX authority (§10.1). -->

**Uncited claims dropped:** {{2}} — {{one line each: what was proposed and why no source resolved}}

**Verify pass:** {{session · model · date}}; rows struck as `Not supported`: {{none}}.

## What this plan never touches

Records and `archive/`; control documents (`project.md`, `team.md`, `components.md`, the policies,
the register, `README.md`) — a refresh adds register rows for its findings and edits none; any
business document by the code plane; a body whose only defect is style, structure or completeness.

## Approval

One approval record per batch, citing the old and new blob of every document in it. The approver
reads rows, not documents, and strikes by number; a struck row re-cuts the draft and re-raises the
request.

<!-- The decision is the approval record (`APPR-NN`): it holds the verbatim affirmative ("Approve
     batch 1 as shown, strike row 7"), identity, acting role (the owning authority: SA, Tech Lead or PO/PM) and time, and the header `Approved:`
     names it. The time elapsed since the request is read from the request's and the approval's
     timestamps: stated, never judged; it is what makes an unread approval visible. Never write the
     decision in this body: the approval binds the body, so writing it here voids it (spec §5.3,
     §10.3). -->

## Result

| Batch | Rows | Struck | Cannot tell | Dropped | Promotion commit | `Verified against:` written on |
|---|---|---|---|---|---|---|
| {{1}} | {{11}} | {{1}} | {{1}} | {{2}} | {{hub commit SHA}} | {{5 documents}} |
