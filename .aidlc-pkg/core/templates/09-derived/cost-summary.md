# Cost summary (DERIVED — format spec)

<!-- Template guidance, never copied into the artifact: applicability — Core but DERIVED. Lives at
     `overview/cost-summary.md`. Class: Derived — rebuilt whole, never hand-edited, never an approval
     subject (§10.1, §12.1). Language: en. Rebuilt by `status` from the `.aidlc/audit/stage-cost/`
     records; `check` reports `VIEW_STALE` when a newer cost record post-dates `Rebuilt from:`. A view
     that has grown is split by period, never narrated down; no finding reports it for its size
     (§11.11).

     Token counts are provider-reported when transcript data is available; attribution to stage is
     best-effort (§15.2). This view is a usage panel over recorded AI-DLC stage/wave records, not the
     host account's complete usage. It states those exclusions in its body. Cost is recorded, never
     gated, and no financial decision rests on it. Token→money needs a dated price table because
     model prices move.

     A figure with no stage-cost record behind it reads `Open — pending` with its reason in a few words (`no stage-cost record`,
     `no estimate recorded`), and so does a sum with such a term (§15.2) — except a token total, which sums the
     records that hold counts and says how many it leaves out as `Open — pending` (an Antigravity record, an
     unreadable transcript); it is `Open — pending` only when no record holds counts. The `{{...}}` figures in the tables below are format
     examples: never copy one into a view, never estimate one. A Hub with no records still gets the view, with `0` records, the
     coverage panel and its exclusions, and `Open — pending` in every figure. -->

- **Type:** cost-summary (derived view)
- **Readers:** PO/PM · SA
- **Rebuilt from:** {{hub commit SHA}}
- **Figures:** provider-reported token counts · stage attribution best-effort (§15.2) · **Price table:** {{prices as of YYYY-MM-DD | none — no billed USD}}

## Coverage (regenerated)

- **Included:** recorded AI-DLC stages and delivery work-log waves in `.aidlc/audit/stage-cost/`.
- **Records:** {{N total · N with transcript usage · N pending}}
- **Excluded:** conversations, reviews, and other work outside AI-DLC stages/waves are not included
  unless recorded separately. This total is not the host account's total usage.
- **Record rule:** the always-loaded kernel requires a stage/wave record and a refreshed panel before
  stage work is reported complete. This view reports files present in the audit folder; it does not
  infer unrecorded off-stage usage.

## Totals (regenerated)

Token figures keep the four classes apart, never one lumped total (§15.2). A money column appears
only when `Price table:` names a dated price table; with `none`, the view shows tokens only.

| Scope | input | output | cache_write | cache_read |
|---|---|---|---|---|
| Total | {{2,140,000}} | {{186,000}} | {{1,020,000}} | {{9,800,000}} |
| Discovery (S1–S8 `cost_discovery`) | {{320,000}} | {{28,000}} | {{150,000}} | {{1,400,000}} |
| Project (S9 `project`) | {{90,000}} | {{9,000}} | {{60,000}} | {{410,000}} |
| Delivery (work items) | {{1,730,000}} | {{149,000}} | {{810,000}} | {{7,990,000}} |

| Metric | Value |
|---|---|
| Progress | {{8/12 units accepted}} |
| Vs estimate | {{82% of estimate — or Open — pending: no estimate recorded}} |
| Rework | {{6 returns · 17% of input + output tokens}} |
| Human review | {{4h30 across 9 gates}} |

## Cost by unit (regenerated)

Discovery (S1–S8) is one shared `cost_discovery`, never divided into slices (§15.2). A delivery unit
is its work item ID.

| Unit | input | output | cache_write | cache_read | Most expensive stage |
|---|---|---|---|---|---|
| {{SLICE-012}} | {{910,000}} | {{78,000}} | {{420,000}} | {{4,200,000}} | {{S14a — 61%}} |
| {{HOTFIX-004}} | {{240,000}} | {{21,000}} | {{110,000}} | {{1,050,000}} | {{—}} |
| {{DATA-MIG-01}} | {{Open — pending: no stage-cost record}} | {{Open — pending}} | {{Open — pending}} | {{Open — pending}} | {{—}} |
