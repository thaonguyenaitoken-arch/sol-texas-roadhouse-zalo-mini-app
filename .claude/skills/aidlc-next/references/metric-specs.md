# Metric specs

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Metric specs, when the reader acts as DA

At S4 the first eligible action is a Triggered metric spec with no file yet (a
requirement asks for a dashboard or report with computed numbers, or `team.md`
names a DA holder; §6, §11.6): one `requirements/metric-spec/MET-NN.md` per
metric from `02-discovery-requirements/metric-spec.md`, written only after the
`REQ-NN` it serves exists, citing it in `Parents:`; a missing REQ is prepared
first. Parameter mapping may cite a `knowledge-source/` document registered in
`discovery/knowledge-sources.md`.

At S9 a slice's `Parents:` lists each `MET-NN` it delivers `@ APPR-NN`; every
MET a REQ uses is delivered by exactly one slice. The slice is not Ready while
any is unapproved or `Data readiness: Blocked`; a Blocked MET keeps its slice,
held `blocked` with the reason. To split a number across slices, split the MET.
A source or dimension table several slices share is built in its own slice,
declared as their dependency. A DA-only project splits slices by dashboard,
report or metric group; such a slice may cite only its REQ and METs (§7).

In a Slice whose parent is an approved MET, the work is the SQL implementing it
in the component repo (S14a) and one SQL test per validation check (S14b), each
a `TC-NN` in `test-case.md` with Verifies `MET-NN VC-NN-NN` and Type
`data-reconciliation`, its result in `verification.md`. A check with no
registered source keeps its `TC-NN` with `Open — pending {role that owns the
source}` and an `overview/open-items.md` row; the DA corrects the MET and sends
it for re-approval, never inventing the source. An `Open — pending {role}` in a
MET's `## Open items` that blocks its gate also gets an `overview/open-items.md`
row naming that role (§11.6), in a commit that refreshes the register's summary
line and `Verified against:`. The Hub never holds SQL.
