# The project context store

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## The project context store

`project-hub/project-context/` says what runs on PROD today; it is built and
kept by the Tech Lead with the `aidlc-context` skill, store
folder `project-hub/project-context`. Hub living documents say what is
approved.

- **Read the store before you write current behaviour.** Where
  `project-context/index.md` exists, before writing or revising a requirement,
  business rule, design, contract, data model or UI/UX document, read the
  store — `llms.txt` first, then the pages it points to — for what the product
  does now. Where the document describes current behaviour, cite the store ID
  (`<CODE>-BRnn`, `<CODE>-SRnn`, `CT-NN`, `TP-NN`, `WF-nn`, `ISS-NN`) instead
  of restating it. The store allocates these IDs; never reserve one in
  `registry.md`. They resolve on the store page that defines them.
- **A gap is an issue row, never a patch.** When the store is missing or wrong
  about something your work needs, append one row to
  `project-context/issues.md` —
  `| ISS-NN | date | who | domain | what is missing or wrong | open |`, the
  next free number — put it in the step-5 plan, and go on. The Tech Lead's
  next store update handles it. Never edit a store page. Where
  `project-context/index.md` does not exist, record the gap as an `OI` row in
  `overview/open-items.md` instead.
- **A decision card that needs the business.** A store decision card (`QĐ-n`)
  whose question needs a business answer is asked through an interaction
  record (*Asking the human* (`SKILL.md`)) that cites the card by its domain page and
  `QĐ-n`. The answer reaches the store at its next update; never write it into
  the card.
- **Only two writes inside the store**: the glossary,
  `project-context/shared/glossary.md`, and `issues.md` rows — or any file
  while running the `aidlc-context` skill, which owns the
  store. A glossary change, including a diff the store skill proposes, is
  prepared by the BA as a diff and approved by the PO/PM with an approval
  record before it is applied; the glossary keeps its `Approved:` header.
  Every other file there belongs to the skill. The closed-tree rule and the
  Markdown-only rule do not apply inside it.

### S3 and the Current-State Baseline gate

For a brownfield entry, S3 is the Tech Lead running
`/aidlc-context` with store folder
`project-hub/project-context`; that skill's two gates apply. Then present the
gate package to the SA: the Hub commit; the store source files (`index.md`,
`domains/*.md`, `contracts.md`, `wireframes.md`) with their blob SHAs listed in
the approval record — these files carry no `Approved:` header, so the approval
record is the binding; the output of `ctx.py check` (exit 0); and the claim
sample in the store's `verification.md`. Store updates after later
deployments do not reopen this gate; they rest on the store's own checks.
