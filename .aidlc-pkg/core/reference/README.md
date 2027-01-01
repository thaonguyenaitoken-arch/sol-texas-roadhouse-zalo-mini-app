# Reference set — three filled documents

An empty template tells a writer what sections to produce. It does not tell them how much to say,
how a source is cited, or what a row looks like when the sources disagree. A filled example does,
and the gain plateaus after two or three of them — so there are three here (§11.8).

Read the one closest to what you are writing, then write your own document about **your** project.

| File | Template | Class · Language | What it is here to show |
|---|---|---|---|
| `hub/requirements/items/REQ-04.md` | `02-discovery-requirements/requirements.md` | living · vi | One requirement, one file. Acceptance criteria embedded and measurable, one table with `Type` and `Rules applied`. Rules cited by ID, never restated; no decision table of its own |
| `hub/requirements/business-rules.md` | `02-discovery-requirements/business-rules.md` | living · vi | One file for the whole project, one table `ID · Topic · Rule · Change · Source` in the project context store's format, open items as text below it. One sentence per rule, the value inside it. A rule the project does not own, beside rules it does. A source-conflict row that resolves nothing and says so. A branch moved out to a system rule |
| `hub/design/data-model.md` | `04-design/data-model.md` | living · en | A technical document, long because detail is what it is for. An entity catalogue, field tables only where a source fixes the fields, and `not fixed by any source` where none does |

## The project the three examples describe is invented

**An Phú Securities (APS)** is not a company. **Tích Sản** is not a product. Neither exists, and
the three example documents describe no real customer or system.

Every value in these three files is invented with them: the dates, the commit SHAs, the approval
numbers, the fee figures, the counts. They are here so you can see what a filled control field
looks like — not so you can copy a number into your own document.

Their sources are invented too: each row cites the fictional project's own artifacts, never a law,
a circular, or a real exchange rule.

## Four rules for reading it

1. **The three filled documents are never a source.** A row in your document citing them is a
   row with no source. Copy the shape; find your own evidence (§2.1).
2. **It is not a Hub.** `check` does not run here, the SHAs resolve to nothing, and nothing in this
   folder is approved, claimed, or archived. The `Approved:` lines show the field's shape.
3. **Longer is not the lesson.** No document here carries a word budget, and none is reported for
   its length (§11.11). `data-model.md` is long because detail is what a technical document is for;
   `REQ-04.md` is short because a requirement states one testable behaviour, and one behaviour does
   not take many words.
4. **Where the example and the template disagree, the template wins**, and where the template and
   the specification disagree, the specification wins.

## What each one is doing that an empty template cannot show you

**`REQ-04.md`** — the acceptance criteria are `Given / When / Then` with numbers in them, because
a criterion nobody can measure is not a criterion. The rules it applies appear only as IDs in the
`Business rule:` header line; their text lives once in the rules files (§12, one fact, one place).
It has no decision table: its branches are the system rule `SR-01`, and each criterion names the
rules it exercises in `Rules applied`.

**`business-rules.md`** — `BR-03` is the row this file exists for. Two of the project's own sources give
two different fee rates. The rule says `chưa chốt` with both values, the Source names both, and the
open item names who resolves it. A weaker model's instinct is to pick the newer number and move
on; that instinct is what the row form is built to stop. `BR-01` and `BR-05` rest on data a system
this project does not own publishes, so their Source says so and the reader knows whom to ask.
`BR-02` keeps only the policy sentence; what the system does when the money is short is a branch,
so it goes to the system rule `SR-01`, as the note under the table says.

**`data-model.md`** — five entities, three field tables. `ENT-05` is the cash sub-account, which
belongs to the core trading system: the catalogue lists it, and its `Fields` cell says
`not fixed by any source` with an open item behind it, rather than a table somebody guessed.
The lifecycle section answers residency and deletion, and says `Not Assessed` with a reason where
the project has not decided — which is a legal answer, and an invented retention period is not.

The reference Hub follows the §10.2 tree: requirements-analysis documents sit under `requirements/`,
beside `discovery/`. A package install does not rewrite these samples.
