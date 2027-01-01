# Writing an artifact

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Writing an artifact

Read `templates/_meta/_conventions.md` once per session before the first
artifact (header, record field set, ID rules, class table). Resolve the
logical type in `templates/_meta/COVERAGE.md` (each template's class,
language, and ending) and open the one template it names. The type applies per
the template's `Applicability:` comment read against the resolved profile;
where there is none (all of `00-governance/`), whenever its group applies, per
§11.2–§11.6, §11.8, §6.2 and `project.md`. A type recorded Not Applicable
carries its reason, never an empty stub.

What every artifact gets right:

- **A claim of fact carries a source that resolves, or it is not written
  (§12.3).** Before a checkable statement — a threshold, rate, deadline, owner,
  count, another system's behaviour — goes into a living document, open its
  source and confirm the coordinate exists in this Hub. **A source named in a
  brief is not a source until it resolves**: a brief citing `KB-13` when
  `knowledge-sources.md` lists none gives nothing to cite, so the rule is not
  written. The document carries only the hole — `Open — pending <role>`, or an
  open-items row naming who can supply the source — and the count,
  `Uncited claims dropped: N`, goes on the gate request or record that presents
  it (§12.2), else in your reply; never in the document. Writing the rule
  anyway with an open item beside it is the failure this replaces.
- **`Readers:` names the roles the document is written for** before the body.
- **A register row you touch leaves the register ordered**, live rows first,
  in the same commit (§11.1).
- **The ID is reserved before it is cited.** Every ID — `PRD`, `REQ`, `US`,
  `UC`, `MET`, `EPIC`, `BR`, `SR`, `ADR`, `CTR`, `ENT`, `PERSONA`, `RISK`,
  `OBJ`, `SH`, `DELIVERABLE`, work-item and record prefixes — comes from
  `.aidlc/registry.md`: confirm the counter against the highest ID on disk,
  advance it and append the line to `.aidlc/reservations/<yyyy-mm>.md` in its
  own commit, pushed before any file names the number (one commit may hold
  several reservations); take the next free number on a lost race; never
  renumber a cited ID. Every time `next` writes into a record — reservation
  line, stage-cost `Timestamp:`, a register row's `Opened` — is read from
  the UTC clock with the command in `cost.md`, never typed.
- **`Parents: REQ-04 @ APPR-0112`** — the parent's ID and the approval it was
  read at, or `@ draft` — is the only authored edge. `Consumers:` is never
  written; it is rebuilt into `artifact-index.md` and `traceability.md`.
- **Header and body.** The header ends at the first `## `; normative content
  lives in the body, and approval binds the body. `Status:`, `Approved:`,
  `Freshness:`, `Verified against:` are updated in place after approval (one
  `Verified against:` line, replaced). A gate's request and decision are their
  records only: when a gate passes, a dossier's `index.md` changes in its
  header — `Status:`, `Approved:`, the summary line's next gate — never with a
  gate log or state column in its body (§11.4).
- **An approved parent is compared before you build on it.** For each document
  you will rely on whose header cites `Approved: APPR-NNNN`, take the body (from
  the first `## `) of the blob that record's `Content digest (blob)` row names
  (`git cat-file -p <blob>`) and of the current file, and compare. Equal: go
  on. Different: write two records, and nothing else until both exist:
  1. **The document's fate is its authority's.** A question (`Kind: question`,
     `Status: Open`) to the approval record's acting role, its holder named
     from `team.md`: approve the current body again, or restore the approved
     one. Context: the document; both blobs; each commit since the approval
     that changed the body, with its author and source — a verified signature,
     else the pull request, else the git author labelled self-declared — and
     whether it carries `AI-DLC-Agent:`; the body diff. You never answer it,
     and the reader's words are never its answer: that role answers at its own
     `next`, and `status` shows it to them.
  2. **The reader's work is the reader's.** Ask the person running this
     session, in their language, what their work does meanwhile — three
     options in this fixed order, each with what follows:
     1. *Continue on the current body* — goes on now on a body nobody approved,
        which the authority may still restore; approves nothing.
     2. *Continue on the approved body* (read from the blob, file left as is) —
        goes on now; revisited if the authority approves the current body.
     3. *Wait* for the answer to record 1 — nothing of the work is written
        until then.
     Their answer is a decision record (`Kind: decision`, `Status: Answered`)
     citing record 1, the document, both blobs and the commits. Its respondent
     is the reader in the role **they named** in the request, else the role
     owning the stage in `team.md`, said in the reply; never swap a named role
     for another they hold — if it does not fit, say so and keep it.
     Identity assurance follows §4.6: a git author string or chat statement is
     `Unverified`; `Authority status:` is `Valid` when `team.md` gives that
     person the acting role (§15).
  Until the reader answers, write record 1 and its reservation only — no draft
  against either body, even when the request says go ahead or assume. Then do
  what the reader chose. Continuing approves nothing: no `APPR` is written or
  changed, and the document stays unapproved until its owning gate (§5.3,
  §8.3). This is not the `Continue anyway` §5.3 forbids — it is a recorded
  decision by a named person in a named role. Nothing is blocked.
- **An approved body uses the work item's §13.2 model** (*The change log* (`references/change-log.md`)). Each owning gate releases the claim, and in that commit marks every
  consumer whose `Parents:` cites the older approval (and, for a rules file,
  every requirement, story, use case or metric spec citing a changed `BR-NN` or `SR-NN`,
  spec §10.3, §12)
  `Freshness: Impacted (IMP-NN)`, writes the `IMP-NN` record, and adds one
  `overview/open-items.md` row per approved consumer. Nothing stops.
- **The tree is closed.** A folder exists once its first content does, and
  only where §10.2 draws it. A document goes where its template's `Lives at`
  says. A work item keeps one `Status:` and one path until it closes.
- **Language follows the reader.** `COVERAGE.md` gives each template's
  language — `vi` for PO/PM, BA, DA and business readers, `en` for technical
  ones, `respondent` for an interaction record (the language of the person it
  quotes); labels, IDs, paths and headings stay ASCII. The first five lines
  say what the document is, where it stands, and who acts next; the template's
  budget is kept by splitting, never cutting; template guidance is never copied
  in. Headings and title come from the template, never an older sibling. A
  technical or domain term stays in English, with no gloss in parentheses; the
  glossary (`project-context/shared/glossary.md`) defines it, or the
  requirement's `Glossary` section for a term it coins. An edit replaces the wrong sentence where it stands —
  no history, no strike-through (§11.11). Every document you write or edit
  gets one self-edit pass against `.aidlc-pkg/core/guide/writing-style.md`
  before the run ends, over the parts changed in this run, on the documents in
  the plan only.
- **A screen binds to the contract as written.** A view model binds each
  element to `CTR-NN §<operation>.<field>` or `local`, naming the operation as
  the contract does (a method, a section number, a method and path); a
  contract field binds to `ENT-xx.field`, `derived: <rule>`, or `—`. A binding
  not found in the contract by search is `BINDING_UNRESOLVED`: leave it
  unbound and say why, never invent a name.
