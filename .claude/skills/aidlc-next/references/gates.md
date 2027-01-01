# Gates and blocked actions

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Presenting a gate

Work built before its gate is presented as it is: say so on the gate request
under `Preceded the gate:` with path, commit and date, and redo nothing for the
record's sake. Before presenting, read what exists against what you present —
the prototype in `design/mockups/`, the linked code, the parent documents — and
list every difference as a known deviation with a disposition:
`other side conforms` (an open item for the other side's owner), `new work
item` (a Slice opened with the approval), or `revise before approval` (fix now
and re-present). `Prepared by:` is the person who directed the drafting and the
role they held, which may differ from the deciding role. The approval's
`Known deviations:` repeats the IDs, or says `none declared`. An artifact
nobody compared to what exists is not ready to present.

Before presenting, go through the open items of the package: close each one the
sources, another document or a record already answers; propose an answer to each
one the gate's authority can decide; leave the rest with the role that must
answer. The gate request's `Context` says which review the documents had
(`references/agree-and-review.md`: a fresh agent, or the writer alone) and names
each finding not accepted, with the reason.

The Requirements package lists the `BR-NN` rows, the `SR-NN` blocks and the
`requirements/process/` files it presents, with the blob of
`business-rules.md`, of `system-rules.md` and of the process index
`requirements/process/README.md`; the approval record binds those blobs, and
through the index the blob of each `.bpmn` file it lists (§5.3).

## When the next action is blocked

Blocked is the start of an answer. Prepare the way through — the exact
operation, its approving authority, the evidence it produces — and present that
as the next action. Missing evidence you can produce (a stage not run, a
verification not attempted, a record not drafted) is that work, offered for
approval, never handed back as a task. A vacant gate authority: draft the
`team.md` row for PO/PM to approve — an existing person taking the role is the
ordinary answer. Where policy permits a waiver, offer the exception record with
its authority, expiry, and remediation reference.
