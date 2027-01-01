# AI-DLC · Template Conventions

Shared rules every template in this pack depends on. These conventions implement the spec at
`.aidlc-pkg/core/spec/AI-DLC-spec.md`. Read this once; every template assumes it.

<!-- One rule dominates this pack: canonical project artifacts are Markdown with fixed
     control FIELDS, not YAML frontmatter. If you are about to write `---` at the top of
     a project artifact, stop. -->

## 1 · No YAML frontmatter (spec §10.3)

Canonical project artifacts open with **fixed Markdown control fields**, never YAML
frontmatter. Do not write a bare `---` line anywhere in a `.md` template — it is neither
frontmatter nor a section divider here (use headings). Generated contract projections keep their
own formats (spec §10).

**Project-artifact control block** (adapt fields per type; drop the ones that do not apply):

```markdown
# {{English name}}

<!-- Template guidance, never copied into the artifact: applicability, where it lives,
     class, language, readers. -->

> {{Summary, at most five lines, plain language: what this is · where it stands · what
> happens next and who acts.}}

- **ID:** {{TYPE-00}}                      <!-- reserved in registry.md before it is cited -->
- **Type:** {{type-slug}}
- **Readers:** {{PM · BA · QA · BizUser}}         <!-- the roles it is written for, as COVERAGE.md and team.md spell them (spec §10.3); an audit record drops this line -->
- **Scope / Stage:** {{scope}} · {{S-capability}}
- **Status:** {{Draft | In review | Approved | Superseded | Done | Cancelled}}   <!-- the base set (spec §10.3); a template declares its type's set as this placeholder -->
- **Freshness:** {{Current | Impacted | Superseded}}                   <!-- Current | Impacted | Superseded -->
- **Parents:** {{PARENT-00 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00, INT-00}}
- **Verified against:** {{hub commit SHA}}  <!-- one line, replaced, never stacked -->
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## {{First body section}}
```

**Header and body (spec §10.3, §5.3).** Everything above the first `## ` heading is the
header: title, summary, control fields. Everything from the first `## ` heading on is the
body, and the body is what an approval binds. The header describes the body and never adds
a requirement, rule, decision, or criterion to it. That is what lets `Status:`, `Approved:`,
`Freshness:`, and `Verified against:` be updated in place after an approval without voiding
it. `Status:` and `Approved:` are navigation: approval itself is established by the approval
record, and a header that disagrees with the records is corrected, not believed.

Some templates open with an `> Applicability:` blockquote instead of a guidance comment. That
blockquote is template guidance too: it is not copied into the artifact.

**`Parents:` is the only authored edge.** It is written once, at the consumer, as
`PARENT-00 @ APPR-00` — the parent's approval record, which fixes the parent's approved body
(§5.3, §7) — or `PARENT-00 @ draft` while the parent is unapproved. `Consumers:` is never authored: the reverse
index is rebuilt into `artifact-index.md` and `traceability.md` from every `Parents:` line in the
Hub, never hand-maintained. A parent that later carries a newer `Approved:` than the one a
consumer's `Parents:` cites is the definition of drift, found by reading two header lines.

**A hub with no approvals yet reads `@ draft` everywhere, and that is correct.** Replacing
`@ draft` with an invented `APPR-NN` to make the set look complete is the one wrong answer.

## 2 · Audit records are one file per record (spec §15)

Interaction, approval, exception/waiver, revocation/supersede, impact, activation, external
deployment reference, artifact claim/release, and generic event records are **immutable once
complete**, **append-only**, and use **one Markdown file per record**. An interaction record is
open from the commit that asks until its answer is written into it, once; a question addressed to
a role, a decision, an onboarding answer, and a gate request are all interaction records in
`.aidlc/audit/interactions/<yyyy-mm>/` (spec §15). Records are the only immutable class — control and
living documents are edited in place (spec §10.1). They never carry the project
control block above; they use the §15 field set:

```markdown
# {{Record title}}

- **ID:** {{INT-000}}                       <!-- from registry.md -->
- **Timestamp:** {{2026-07-19T14-30-00Z}}   <!-- ISO-like, NO colons (§17.4) -->
- **Scope:** {{project | WORK-ITEM | ARTIFACT ref}}
- **Context refs:** {{parent IDs @ rev · context commit}}
- **Respondent / Acting role:** {{name · role}}
- **Authority status:** Valid              <!-- Pending | Valid | Invalid | Unverified | n/a (spec §15): Pending while an interaction record's Status is Open; Valid, Invalid or Unverified once the authority is exercised; n/a on a record that exercises none -->
- **Supersedes:** —
```

Only the interaction record adds `- **Status:** {{Open | Answered | Withdrawn}}` and `Kind:` to this
set, because it is the one record open between two commits; no other record kind carries `Status:`
(spec §15). A completed record is never edited. A correction is a **new** record with `Supersedes:`
pointing at the superseded ID (spec §15). A recorded answer is not automatically an
authorized decision — authority is validated against `team.md`. A record holds its field set
and nothing else: no account of the session, no renumbering history. **A record cites; it does not
quote.** The answer itself is written in — the respondent's exact words are the record (spec §15).
What is cited rather than pasted is the material the answer *turns on*: a log, an external
document, a transcript, another document's prose — referenced by ID, path or revision.

**Stage-cost records are the one record identified by path, not by a registry ID (spec §15.2).** A
`stage-cost` record is written for the stage that just ran, before its completion is declared,
from the boundary marker captured at stage entry; it is never cited by another artifact, and is aggregated
by a folder scan into the cost derived views (`cost-summary.md`, `member-usage.md`). Its identity is
its path — `.aidlc/audit/stage-cost/<yyyy-mm>/<scope>-<stage>-<timestamp>.md` — so it reserves no ID
in `registry.md` and adds no §13.4 prefix. Its token figures are a host-sourced estimate, and cost
is **recorded, never gated**: no finding reads a cost record and no gate blocks on it (spec §15.2).

## 3 · Never fabricate · Open — pending {role} (spec §2.1)

Any value that is unknown, unverified, or awaiting a human decision is written
`Open — pending {role}` (e.g. `Open — pending SA`). An item waiting on someone outside
team.md is pending a team.md role and records the outside owner beside it:
`Open — pending PO/PM · external: Foundation` (spec §9.2, §11.1). Never invent identity,
authority, approval, requirements, contracts, SHAs, test/build/deploy results, baselines, or
production state. A gate cannot pass while an applicable artifact holds a blocking
`Open — pending`, an unverified assumption, conflicting canonical sources, an unreconciled
impacted parent, or an unresolved `TBD`/`TODO`/`{{...}}` (spec §2.2). A known deviation
dispositioned at the gate (spec §5) is not a blocking `Open — pending`; it is an open item or a
work item, owned.

## 4 · Applicability — templates never authorise empty files (spec §11.8)

Every template states when the artifact is created. `artifact-index.md` (spec §11.1) records each
logical type in two columns: a **disposition** — `Applicable — Standalone`, `Applicable —
Embedded`, or `Not Applicable` (with reason) — and, for an applicable type, a **freshness** —
`Current`, `Impacted`, or `Superseded`. The two are never written into one cell. Do not create
empty placeholder files; a `Not Applicable` type is recorded with its reason, not stubbed.

## 5 · Stable IDs from registry.md (spec §13.4)

Human-readable sequential IDs are allocated by the Hub `registry.md` and never reused. An ID is
reserved in its own commit before any file cites it, and a cited ID is never renumbered: on a
collision the later writer takes the next number (spec §13.4). A draft may carry `APPR-????`
until its reservation lands.

| Prefix | Type | Prefix | Type |
|---|---|---|---|
| `DISC-NN` | discovery item | `SLICE-NN` | slice |
| `PRD-NN` | PRD capability | `HOTFIX-NN` | hotfix |
| `REQ-NN` | requirement | `CUTOVER-NN` | coordinated cutover |
| `BR-NN` | business rule | `DATA-MIG-NN` | application data migration |
| `EPIC-NN` | epic | `INT-NN` | interaction record |
| `US-NN` | user story | `APPR-NN` | approval record |
| `PERSONA-NN` | persona | `EXC-NN` | exception / waiver |
| `RISK-NN` | risk | `IMP-NN` | impact record |
| `ENT-NN` | data entity | `EVT-NN` | generic event |
| `ADR-NN` | architecture decision | `OI-NN` | open-item register row |
| `NFR-NN` | non-functional requirement | `MET-NN` | metric specification |
| `CTR-NN` | contract | `OBJ-NN` | strategic objective (Charter §2) |
| `TC-NN` | test case | `DELIVERABLE-NN` | deliverable (Charter §5) |
| `CLAIM-NN` | artifact/work claim | `SH-NN` | stakeholder unit (Charter §4) |
| `PP-NN` | painpoint record (spec §15.1) | `UC-NN` | use case |
| `BUG-NN` | bug record (spec §11.4) | `KB-NN` | knowledge source (spec §11.9) |
| `PE-NN` | policy evaluation (spec §14) | `AA-NN` | Architecture Assurance review |
| `AAT-NN` | Architecture Assurance trigger | `SR-NN` | system rule (spec §11.2) |

IDs of the project context store (`<CODE>-BRnn`, `<CODE>-SRnn`, `CT-NN`, `TP-NN`, `WF-nn`,
`ISS-NN`) are allocated by the store, never by `registry.md`; a document cites them as written and
they resolve under `project-context/` (spec §11.9.1, §13.4). A to-be `BR-NN` row or `SR-NN` block
says in its `Change` cell or line what it does to the store's rules: `new`, a store ID it modifies
(`PT-BR03`, `PT-SR02`), `replaces <ID>, <ID>`, or `retires <ID>` (spec §13.4). `Change` is never
edited after approval; a later revision finds its store ID through the store rule whose `Source`
cites the `BR-NN`/`SR-NN`.

IDs are **stable across repos**: one Slice spanning `components/order-svc` and
`components/web` keeps the same `SLICE-NN` in every repo; each repo's `code.md` cites it.

## 6 · Freshness and impact (spec §12)

`Current | Impacted | Superseded`. When an approved upstream artifact changes, downstream
consumers are marked `Impacted`, an impact record (`IMP-NN`) is created, and Technical Done and
activation cannot pass until they are reconciled. Normative content lives in exactly one
artifact; downstream artifacts reference stable IDs and add only scope-specific detail — never
copy-paste norms.

## 7 · Approval binds the body of the exact blob (spec §5.3)

Approval applies to an exact Git blob/content digest plus its exact parent revisions — not a
branch name or dossier path — and stands for every later revision whose body (§1) is
byte-identical to the approved blob's body. When an approved deliverable contains `drafts/` of
non-BA canonical artifacts, the same approval authorises the **promotion commit**: one Hub commit
that applies the approved draft blobs byte-identically to their canonical paths, references the
approval record, and releases the claims. Any byte difference voids the promotion.

## 8 · Claims, drafts, promotion (spec §13.2)

Changing an approved non-BA canonical artifact (design, data model, contracts, NFR, security,
runbooks, guides) is copy-on-write for a Hotfix, cutover or data
migration. A Slice takes the claim of step 1 and then **edits in place** at the canonical path,
which carries `Status: In review` and `Approved: —` until the owning gate approves the body; that
approval is the promotion, and it releases the claim:

1. **Claim** it (`CLAIM-NN` record: user, acting role, dossier, artifact, base revision). One
   active claim per artifact; a second work item cannot draft or promote it, sees a visible
   `held by {work item}`, and continues with everything else.
2. **Draft** — the agent copies the artifact into the dossier's `drafts/` and edits there.
   Canonical paths stay untouched; approved truth stays true.
3. **Promote** — gate approval triggers the atomic promotion commit (§7); it deletes the promoted
   drafts and releases the claims.
4. **Release without promotion** — Request Changes keeps the claim + draft; cancelling the
   work item releases claims, and its drafts move with the dossier into `archive/`.

Drafts live only in a Hotfix's, cutover's or data migration's `drafts/`. Because copy-on-write
copies a whole file, a document several work items change at once is one file per ID
(requirements, stories), with the PRD capabilities, the business rules and the system rules each
kept as one collection per scope (spec §11.11).

**BA documents of a work item take none of the four steps.** A Slice edits the BA documents it
touches in place in the Hub, with no claim; a Hotfix keeps them in its own dossier, under folders
that mirror the Hub's — `discovery/items/<DISC-NN>.md`, `requirements/prd.md` (affected `PRD-NN`
blocks only), `requirements/items/<REQ-NN>.md`, `requirements/user-stories/<US-NN>.md`,
`requirements/business-rules.md` (affected rows only), `requirements/system-rules.md` (affected
blocks only), `requirements/process/` (the `.bpmn` flows the Hotfix changes, with its own
`README.md` process index naming each copied flow in `Supersedes:` as `<path>@<blob>`),
`requirements/use-case/<UC-NN>.md`
(affected cases only), `requirements/metric-spec/<MET-NN>.md`, `requirements/epics/<EPIC-NN>.md`.
For these Hotfix copies, only new and affected IDs are written; an affected one is copied from its
current version and is named in the file's header `Supersedes:` field as
`<ID> @ <source path>@<blob>`, one entry per affected ID separated by ` · `. No claim, no draft, no
promotion: the Requirements gate approves the body where it sits, it never merges back into the
Hub, and the current version of an ID is resolved from `overview/change-log.md` (spec §10.2,
§13.2). The first project-level requirements stay in the Hub `requirements/`.

A brand-new non-BA artifact needs no claim. A Slice writes it at its canonical Hub path and takes
it through its owning gate; the other work types draft and promote it as above. Before a Slice
edits a BA ID, resolve its current source through `change-log.md` (including a Hotfix
dossier), preserve unrelated collection IDs, and record the actual source path and blob. A
Hotfix dossier copy remains current until a later shipped row replaces it.

## 9 · Unified Project Tree — paths are project-root-relative (spec §10.2)

One project folder; the Hub and every mounted repo are **sibling git roots**. All
cross-references use project-root-relative paths:

```text
<project>/
├── project-hub/          docs plane · one git repo · single linear history (no work branches)
├── components/<name>/     code plane · one repo per component (branch-governed)
└── ops/<ci-cd|infra>/     ops plane · SRE-owned repos
```

**Two roots, and every path says which one it means.** A template's own header states where that
artifact lives, and it is always **Hub-relative** — `Lives at `discovery/project-charter.md``
means `project-hub/discovery/project-charter.md`, and `Path: `.aidlc/audit/approvals/<yyyy-mm>/…``
means `project-hub/.aidlc/audit/approvals/<yyyy-mm>/…`. **Cross-references between planes are
project-root-relative**, because they have to leave the Hub: `components/order-svc/...`,
`ops/ci-cd/...`. So a path with a leading plane name is project-root-relative and everything else
is Hub-relative.

Hub dossiers are the only place that link the planes (via `code.md`). The Hub's working branch
`dev` is single and linear — there are **no Hub work branches** (spec §13.1). Slice edits are in place, with a claim for non-BA
artifacts; Hotfix mirrors and other work types' drafts stay in their dossiers (spec §13.2).
Component/ops repos keep protected `main` + the project's Gitflow work branches (`feature/*`,
`bugfix/*`, `hotfix/vX.Y.Z-<n>`) + PRs (spec §13.3).

## 10 · Windows-safe naming (spec §17.4)

- Filenames: portable ASCII, **kebab-case**, `.md`. Content may be UTF-8.
- The one exception outside the project context store is the to-be process in
  `requirements/process/` (spec §10, §11.2): BPMN 2.0 files drawn with `aidlc-next`,
  named `overview.bpmn` for the L0 and `<flow-slug>.bpmn` for each L1, the slug a short kebab-case
  ASCII name of the flow (`nop-tien`).
- Timestamps in filenames and fields use **no `:`** — `2026-07-19T14-30-00Z` — except a bug's
  `Date:`, which keeps the machine clock's UTC offset with its colons (`05-work-item/bug.md`).
- Avoid Windows-forbidden characters and reserved names; no trailing dots/spaces; no
  case-only collisions; do not depend on symlinks. Repository policy normalises Markdown to LF.

### Naming a component or a tree path

Component names and tree paths become directory names on every teammate's machine. A violation
commits cleanly on macOS and Linux and then **fails to check out at all on Windows**.

**Reserved device names.** Windows refuses these as any path segment, with or without an
extension, in any case: `CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`. `con` is also an
ordinary Vietnamese word. Add a role suffix:

| Do not | Use instead |
|---|---|
| `components/con` | `components/con-svc`, `components/con-service` |
| `components/aux` | `components/aux-tools` |
| `ops/prn` | `ops/prn-gateway` |

Also, in any path a person writes:

- forward slashes only — never `\`, and never a drive letter such as `C:`;
- none of `< > : " \| ? *`, and no control characters;
- no segment ending in a space or a dot;
- no two paths that differ only by letter case (`components/Order` and `components/order`).

When in doubt: lowercase, kebab-case, ASCII, and a suffix that says what the component is.

## 11 · Language and domain (spec §11.11)

**The reader decides the language of an artifact.** Documents whose primary readers are PO/PM,
BA, or business users are written in Vietnamese; technical documents in English. `COVERAGE.md`
gives every template its language, and a project may switch its business documents to English
with `Business document language:` in `project.md`. Template text itself — guidance and
placeholders — is English. **Headings and the title line are English only**, in a business document
as in a technical one: `## Screens`, not `## Screens · Màn hình`; `# PRD`, not `# PRD — Đặc tả yêu
cầu sản phẩm`. Existing artifacts are never rewritten to satisfy this rule. **A new document takes its
headings and title line from its template, never from an older document of the same kind.**

**A name is not a heading.** An ID-plus-name heading (`## ENT-03 · Order`) and a product or instance
name in a title (`# Business Rules — Tích Sản`) are names, not translations, and stay as they are.
A persona's name, a component's name, a role as `team.md` spells it, an ID, a path and a field name
are written once, in the form their own source uses, and are never translated or doubled — `PERSONA-01
· Nguyễn Văn A, chuyên viên tư vấn` is one name, not a name in two languages.

Content is declarative, present tense, brief. A technical or domain term stays in English in a
Vietnamese document, with no Vietnamese gloss in parentheses — `margin call`, not `margin call
(lệnh gọi ký quỹ)`; the glossary is where a term is defined, or a requirement's `Glossary` section
for a term that requirement coins (spec §11.2). Every `vi` document the agent writes or
edits gets one self-edit pass against `.aidlc-pkg/core/guide/writing-style.md`, whether or not a
skill is running: one pass over the parts it wrote or changed in this run, never over an untouched
part and never over another document. Example placeholders use a securities domain (FIX order
gateway, margin call, custody fee, VSD settlement). No emojis outside clearly-marked illustration.

**Control-field labels are literal tokens, never translated.** The agent and `check` match
`ID:`, `Type:`, `Scope / Stage:`, `Freshness:`, `Verified against:`, `Timestamp:`, `Scope:`,
`Context refs:`, `Respondent / Acting role:`, `Authority status:`, and `Supersedes:` as exact
ASCII strings, and an approval respondent must separate person from acting role with a middle
dot surrounded by single spaces — `Trần Văn A · PO/PM`, not a hyphen. Prose around a control
block may be written in any language; the labels never are.

## 12 · Contracts — Markdown canonical, projections generated (spec §11.3, §11.6)

Every contract template (`04-design/contracts/`) opens with the shared **contract metadata
wrapper** (version, owner, consumers, breaking-change policy, pinned revisions) then a
type-specific body. The Markdown contract is canonical; native projections
(OpenAPI / AsyncAPI / Protobuf / GraphQL SDL) are **generated** from it and are never
hand-edited authority.

## 13 · Classes, lifecycle, archive, and writing for the reader (spec §10.1, §11.11)

Every template belongs to one class, recorded in `COVERAGE.md`:

| Class | Changes by | Ends |
|---|---|---|
| Record | written once; interaction open until answered | never edited, never moved |
| Control | edited in place | never archived |
| Living | a Slice edits in place; other work types use §13.2 claims/drafts or Hotfix BA mirrors | retired into `archive/` with `Superseded` |
| Work record | edited in place while open | moves once into `archive/` when closed |
| Derived | rebuilt whole | never archived |

A closed work record moves to `archive/<YYYY-MM>/<original path>` through an approved archive
plan — except a closed dossier that still holds the current version of a BA ID, which stays in
`delivery/` until a later `overview/change-log.md` row replaces every BA ID it holds (spec
§11.11). **Links are never rewritten.** A reference to a Hub path that no longer exists resolves
under `archive/*/<same path>`; keeping the original name makes the rule mechanical.

**Two audiences, two standards (spec §11.11).** A business document (vi) is judged on whether
someone who does not read code can act on it: observable behaviour with an example, the business's
own vocabulary, acceptance a person can check by using the product. A technical document (en) is
judged on precision and evidence: exact interfaces and data shapes, `path:line` and revisions,
acceptance a test can assert. Both are short.

**Writing for the reader.** The summary answers what this is, where it stands, and what happens
next, before any identifier. Say what is true now; do not narrate the session, strike through old
text, or recount approvals — git and records hold history. One approval line in the header. Tables
over narrative; one idea per paragraph; explain an ID at its first use. No document carries a word
budget and none is reported for its length (§11.11). A figure a template's guidance names is a
**split trigger given before writing** — at about this size, split by ID, by domain, by entity
group — and where it is compared with a document at all it counts prose, not headings, table
syntax, code fences or Mermaid, calibrated in English with a Vietnamese document measured against
1.6 times the figure. Never cut content to fit, and never merge a table's columns to shorten it.
Never copy a template's guidance into the artifact.
