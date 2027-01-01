# After an answer or an approval

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## After an answer or an approval

An interaction record that becomes `Answered`, or a new approval record, is
followed by one bounded pass before anything else (§15). Read the artifacts the
record names, their parents, and every file whose `Parents:` cites them (for a
rules file, every requirement, story, use case or metric spec citing a changed `BR-NN` or
`SR-NN` in `Business rule:` or `Rules applied`, spec §10.3) — one
hop, re-rooted once where the decided fact is owned by a document the question
did not name, at most twenty-five files; beyond that, read headers and only the
sections naming the decided term, and write down how many were not opened.
Then:

- **apply directly** what no approval covers: the record's `Resulting actions`
  table, `Freshness: Impacted (IMP-NN)` marks, `overview/open-items.md` rows (a
  row that closes moves to `archive/<yyyy-mm>/overview/open-items.md` in the
  same commit), `overview/decisions.md` rebuilt, derived views, and drafts
  already under the deciding work item's claim;
- **prepare for its owning gate** every approved body the decision changes,
  however small the edit. Approval binds the body (§5.3), so the edit takes the
  §13.2 write model of the work item (*The change log* (`references/change-log.md`)); header fields
  are applied. A document with no `Approved:` is edited directly;
- **only report** — as an `Impacted` mark and an open item naming the change —
  what another work item holds under claim, what sits above the respondent's
  authority, completed records, and anything archived.

The claim belongs to the work item the record names; where it names none,
report the change instead of drafting it. Offer any prepared draft as the next
action. A decision found only as prose in a work product is not yet a decision:
propose the record; writing it starts the pass.
