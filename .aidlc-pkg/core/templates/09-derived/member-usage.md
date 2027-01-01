# Member usage (DERIVED — format spec)

<!-- Template guidance, never copied into the artifact: applicability — Core but DERIVED. Lives at
     `overview/member-usage.md`. Class: Derived — rebuilt whole, never hand-edited, never an approval
     subject (§10.1, §12.1). Language: en. Rebuilt by `status` from the `.aidlc/audit/stage-cost/`
     records, grouped by each record's `Respondent / Acting role:`. A view that has grown is split by
     period; no finding reports it for its size (§11.11).

     A SENSITIVE measure, and its own body says so. Token counts are provider-reported when
     transcript data is available; stage attribution is best-effort (§15.2).
     The numbers are easy to game, unfair when people's work differs in difficulty, and they cut
     against "authority binds to the role, not the person". Read the whole cluster, never the cost
     column alone. Use it for a team to improve by — never a leaderboard to punish with. -->

- **Type:** member-usage (derived view)
- **Readers:** {{management — by role}}
- **Rebuilt from:** {{hub commit SHA}}
- **Figures:** provider-reported token counts · stage attribution best-effort (§15.2)

> This view is a sensitive measure. It is for the team to improve by, not a ranking to punish with;
> read the whole row, never one column alone. Work of unequal difficulty is not comparable by usage.

## Usage by member (regenerated)

"Done" is units accepted at a gate. `strong %` and `cache-read %` describe how the work was run, not
how good it was.

| Member | Done | Tokens (input · output) | Tokens/done | Rework | strong % | cache-read % |
|---|---|---|---|---|---|---|
| {{Thành viên A}} | {{8 units}} | {{1.2M · 310k}} | {{190k}} | {{1}} | {{40%}} | {{88%}} |
| {{Thành viên B}} | {{6 units}} | {{2.0M · 540k}} | {{423k}} | {{5}} | {{85%}} | {{41%}} |

Money columns (cost, cost per done) are added only when `cost-summary.md` carries a dated
`Price table:` (§15.2); without one, no figure here is in money.
