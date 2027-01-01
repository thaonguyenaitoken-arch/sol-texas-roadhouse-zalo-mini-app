# The change log and the write model

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## The change log

After a delivery test passes — `verification.md` at Technical Done — add a row
to `overview/change-log.md`, written from `00-governance/change-log.md`:
date · change name · description · new IDs ·
replaced IDs with their source · other documents affected.

How a work item writes approved documents (§13.2):

- **A Slice edits in place**, BA and non-BA documents alike, at their Hub path
  with `Status: In review`, `Approved: —` until the owning gate, taking a claim
  for an approved non-BA artifact. Its dossier holds only `index.md`,
  `design.md`, `verification.md`, `test-case.md`, `code.md` and `work-log.md`;
  screenshots go to `design/media/`, named with the work-item ID.
- **A Hotfix keeps its BA documents in its own dossier**, in `requirements/` or
  `discovery/` mirroring the Hub folders: only new and affected IDs, each
  affected one with `Supersedes: ID @ <source path>@<blob>`, never promoted.
  Its PRD, business-rules and system-rules collections hold only their new
  and affected `PRD-NN` blocks, `BR-NN` rows and `SR-NN` blocks, each
  Supersedes entry naming the block or rule ID. Its `requirements/process/`
  holds only the `.bpmn` flows it changes, copied from their current version,
  with its own `README.md` process index naming each copied flow in
  `Supersedes:` as `<path>@<blob>`. Its non-BA edits go claim →
  dossier draft → byte-identical promotion at the owning gate.
- Every work item writes its test cases in `test-case.md` and their observed
  results in `verification.md`; `test-case.md` is approved with
  `verification.md`.

Before an edit, resolve the current BA ID through the newest shipped
change-log row (a Hotfix dossier copy stays current until replaced); start
from that source, preserve unrelated IDs in Hub collections, record its actual
path and blob in `Replaces`, and leave the prior dossier and its approvals
untouched. With no row, use the Hub file. REQ, EPIC, selected US/UC and a
triggered MET are per-ID files under `requirements/items/`, `epics/`,
`user-stories/`, `use-case/` or `metric-spec/`; the PRD, business rules and
system rules are single collections, and Charter §5 indexes the PRD blocks
without copying them. Two open items carrying one ID: warn, never block; the
later shipper rebases onto the first before its row.
