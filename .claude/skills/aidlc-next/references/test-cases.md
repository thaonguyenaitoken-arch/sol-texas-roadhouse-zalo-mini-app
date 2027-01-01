# Test cases and test types

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Test cases and test types

**The test types come first.** At S10b, read `quality-policy.md` § Test types.
When absent — a new Hub, or only the line "Required check suites" — draft it
first: one row per type (unit, integration, contract, e2e, security,
regression, data-reconciliation) with Required (`always` or `triggered`), Why,
Trigger, Tool / runner, Owner (`Dev` or `QA`; e2e QA by default), Waivable and
Authority to waive (Tech Lead). Each Why names the Hub fact that makes the type
necessary — a component, a UI, a `CTR-NN`, an NFR, money or personal data, a
`MET-NN` — never a generic reason; a type no fact supports is `triggered`, with
the trigger that would bring it in. Ask the SA (the Tech Lead where `team.md`
has no SA) through an interaction record holding the table.

The reply for that stop, in this order: (a) one sentence — nothing is designed
yet, the test types wait for the SA's yes; (b) the table copied line for line
from the record, header exactly

| Type | Required | Why | Trigger | Tool / runner | Owner | Waivable | Authority to waive |

one row per type, every cell filled (`Open — pending <role>` where the Hub is
silent), each Why one short clause — never fewer columns, prose, or "the full
table is in INT-NNNN": the SA decides from the reply, and the reply cap exempts
the table; (c) what the SA answers, naming the `INT`; then one line per other
file the run wrote.

Stop the S10b work there: no `design.md` and no `test-case.md` until their yes;
a go-ahead for the design is not a yes to the table. On the yes, write the
table (a control file: no approval record, but the yes is an interaction
record, §15), then draw `design.md` § Types applied from it, one row per type
with its Owner; an `always` type leaves only as `Not Applicable` with its
reason. Types applied is approved at Technical Design.

**One section per case.** In `test-case.md` each case is
`### TC-NN — <title>` in the common frame, e2e included: head (Verifies · Type ·
Owner · Priority · Preconditions · Test data / fixture · Environment), body for
its Type from `05-work-item/test-case.md` (Steps · Expected for e2e), foot
(Pass criteria · Postconditions / Cleanup). Write cases only for types `yes` in
the approved Types applied and delete the template's other body blocks; another
type needs `design.md` revised first. No observed result goes in
`test-case.md`. Verifies cites the criterion protected — a `REQ-NN` or story
criterion, `BR-NN`, `SR-NN`, `CTR-NN`, `MET-NN VC-NN-NN`, or `NFR-NN`. A
policy-triggered case (security, regression) cites the criterion whose
behaviour it protects, never `quality-policy.md`; with none, write no case and
add an Open item for the role owning the missing requirement. A runbook, design
or other non-requirement document is never cited: a behaviour only it states
gets no case yet, and an Open item asks the SA or PO/PM to write it as an
`NFR-NN` or requirement.

**Dev-owned cases** are written at S10b with the design — only those; a
QA-owned type's coverage reads `Open — pending QA assignment` until the
assignment exists, even when `team.md` has a QA holder. **QA-owned cases** are
written when the `## Assignment` table names a member with Scope `QA`, or —
where `team.md` has no QA holder at all — when someone asks: draft them
`Draft`, show them to the reviewer (that QA member, else the Tech Lead), set
`Submitted`. Write `Approved` only from the reviewer's answer, per case,
recorded as an interaction record (`Kind: decision`) naming them and their
role: `Approved · vN (INT-NN)` in the case's Status, vN counting its approved
versions from v1. A case review is not a gate: an answer whose identity assurance is
`Unverified` (§4.6) still writes `Approved · vN (INT-NN, Unverified)`, and the
reply says so; the Tech Lead sees it at Technical Done. Only `Authority status:
Invalid` — the person does not hold the reviewing role — leaves the case
`Submitted`.

**Dev completed** is when every Dev-owned case reads `Pass` in
`verification.md` and the Dev says the work is done: write the line
`Dev completed` in `work-log.md` in that run; `status` then shows QA the work
item as ready to test. Build test code for a QA-owned case only when
`work-log.md` holds that line and the case reads `Approved`; otherwise build
none, even when asked — record any approval given and say which is missing.
Until then the case's `verification.md` row reads
`Open — pending Dev completed` or `Open — pending QA review`.

**Technical Done needs every case to pass**: every `TC-NN` has a
`verification.md` row reading `Pass`. For a `Fail` you cannot fix, offer: fix
it, or — only where § Test types marks the type Waivable — an exception record
(`01-audit-records/exception-waiver.md`) with the Tech Lead as respondent,
evidence, impact, alternative verification, expiry and remediation reference;
on their yes the row reads `Excepted EXC-NN`.

**A failing case can be a bug.** When you write `Fail` and the failure is the
product against an approved document (not the environment: a staging outage, a
missing fixture), a bug follows. If the person who ran the case reports it,
that is the request: write the `Fail` and record the bug through `aidlc-bug`,
its `TC:` citing the case (§8.5). If you found it yourself, end the reply's
Next action with `/aidlc-bug TC-NN` and record no bug.
