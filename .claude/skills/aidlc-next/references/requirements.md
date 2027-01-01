# Rules, process and stories at S4 and S5

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Rules, process and stories at S4 and S5

To-be rules and flows are written in the store's format, so that the store
update after release copies them instead of translating them.

- **Finding the rules.** Before drafting, and again once the to-be process
  is approved (over its decisions and outcomes), look at the requirement
  through the six lenses of the `business-rules.md` template, never by
  copying a source's own list of "rules". A question whose answer changes
  who gets money, how much, or whether something is allowed is asked before
  drafting; ask once who issues these policies, not once per rule.
- **When the change moves money**, follow one transaction from the request to
  its last state and ask at each step:
  - the same request comes twice;
  - no answer comes, or one that cannot be read, and what a second try then
    gives;
  - a partner's answer comes after a result is already recorded, above all one
    that contradicts it, or money moves back after the final state;
  - two people or two requests act at once (ask it for each SR that reads or
    writes something shared: a limit, a balance, one request);
  - the work stops midway, and how it goes on;
  - one run handles several items and one of them fails;
  - the day or time is one when a job must not run;
  - it is refused: where is the money, and who handles it?

  The first two always need an answer. An answer that changes the money or the
  state is an SR case; one nobody has decided is a critical question
  (`references/agree-and-review.md`).
- **BR or SR.** Apply the BR test of the `business-rules.md` template: a
  rule is a `BR-NN` when a constraint on a person, money or a contract is
  left once the mechanism is taken out, and a business owner, a law or a
  contract decides whether it changes. A missing document never makes it an
  SR; a policy nobody has decided is an open item, never an invented BR. It is one row of
  `requirements/business-rules.md`, table `ID · Topic · Rule · Change ·
  Source`: one sentence with the value inside it, `Source` naming the
  authority. A rule that branches ("if … otherwise …") or exists only because
  of the system — a screen choice, a job, a lock, a retry, a cut-off — is an
  `SR-NN`; the BR keeps the policy sentence. Field formats, null checks and
  error codes are not rules: they belong to the contract.
- **System rules** are blocks of `requirements/system-rules.md`, written from
  `02-discovery-requirements/system-rules.md`: `### SR-NN — <name>`;
  `Applies at:` element names of the `requirements/process/` files (in a
  Hotfix dossier, its own first, then the Hub's), in double quotes, exactly as
  labelled there; `Implements:` `BR-NN` or `—`; `Change:`;
  `Inputs: … — Outputs: …`; a table whose corner cell is the hit policy `U`
  (each case matches exactly one row) and whose rows are cases `C1…`, at
  least two, the "otherwise" row included, which states the remaining
  conditions explicitly; then `Source:`. The cases that do what was
  asked come first, then the others in the order of checking; a fault inside our
  own system is one last case, `Internal service error`, only where the template
  asks for it; data loaded before go-live is no case but a line of the
  requirement's `Input data`. A state is its label with its code
  (`Thất bại (FAILED)`), a message the text the user reads, in quotes, with
  its code, and a waiting case says who takes it next. Never the store's as-is
  annotations (`Running value`, `Effective behavior`, `Reconciliation`). The BA
  drafts; the SA reviews the rows that are system constraints; the PO/PM
  approves them with the business rules at Requirements (§5.1).
- **`Change`** on every BR row and SR block says what it does to the store's
  rules, store IDs read from the store's domain page (§13.4): `new`; a store
  BR or SR ID it modifies (`PT-BR03`, `PT-SR02`); `replaces <ID>, <ID>` (a
  split, a merge or a BR ↔ SR type change); or `retires <ID>` (the `Rule`
  cell, or the SR block's name, says the rule is dropped; the row or block is
  archived once its release ships, §11.11). An SR may name a store BR and a
  BR a store SR. Never edit `Change` after approval. To edit a shipped
  `BR-NN` or `SR-NN`, find the store rule whose `Source` cites it and write
  that store ID in the new revision's `Change`.
- **A store rule cited as today** is its ID followed in quotes by the name
  the store gives it (`PT-SR02/C2 "Tính điểm theo hóa đơn"`; a BR by the
  start of its Rule); an operation kept as today cites its Contract
  (`CT-NN`) instead of retyping its fields. Before relying on a cited ID,
  compare the name with the store page: a name the store no longer gives it
  means the number now carries another thing — cite the ID that carries it
  now, never today's name on the old ID. `bpmn.py check --store` does this
  for the `.bpmn` files.
- **The process** is `requirements/process/`, drawn before the system rules
  that apply at it: follow `references/process.md`. Every branch and end
  state of the process has a rule case and a story behind it, and every
  outcome a rule or story adds (a branch, an end state, a waiting case) is
  drawn, except what `references/bpmn-rules.md` §1 leaves off the diagram; a
  change to one changes the other in the same round.
- **Glossary.** Each requirement's `Glossary` section explains, in business
  words, the terms of that requirement the project glossary does not define,
  above all the terms it coins; a project-glossary term is linked.
- **Same value everywhere.** Before review, sweep every threshold, amount,
  time window, error code, message and state across the requirements, rules,
  stories and the process index: each has one value. The `.bpmn` files carry
  no value at a rule step (`references/bpmn-rules.md` §3).
- **Acceptance criteria** of a requirement or story are one table, `ID · Given
  · When · Then · Type · Rules applied`: `AC-NN` per document, `Type` from the
  set `user-story.md` declares, `Rules applied` citing the `BR-NN`/`SR-NN` the
  row exercises, a case as `SR-NN C2`. A requirement has no decision table of
  its own: its branches are `SR-NN` blocks, cited by ID. In a story, every case
  of an `SR-NN` the story applies is cited by at least one row, and the story
  has at least one `Happy path` and one `Negative` row (`RULE_CASE_UNTESTED`).
  A story whose flow has more than one step names its L1 file and those steps.
  A use case cites rules the same way in the `Rules applied` of its flow
  steps.
