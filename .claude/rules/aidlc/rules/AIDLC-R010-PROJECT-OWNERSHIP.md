# AIDLC-R010-PROJECT-OWNERSHIP

Canonical source: §10.
Load level: always.
The canonical core and approved plan remain authoritative.

## §10 — excerpt from the canonical spec

All AI-DLC-owned governance, state, coordination, audit, and context artifacts use Markdown. External executable configurations keep their native formats (GitHub Actions, OpenAPI/AsyncAPI projections, Protobuf schemas, deployment manifests).

**The project context store is the exception.** Inside `project-hub/project-context/` (§11.9.1) the layout and the formats (`.bpmn`, `.dmn`, `.svg`, `.html`, `.txt`) belong to the `aidlc-context` skill; this rule and the closed tree (§10.2) do not apply there. AI-DLC writes only two things inside it, except while running that skill, which owns the store: the glossary, as a diff the BA prepares and the PO/PM approves (§11.2), and rows appended to `issues.md`.

**The to-be process is the one exception outside the store.** `requirements/process/*.bpmn`, in the Hub and in a Hotfix dossier's `requirements/process/` (§11.4), are BPMN 2.0 files drawn with the BPMN scripts of `aidlc-next` in the store's conventions (§11.2); the agent never hand-writes BPMN XML. The folder's `README.md`, its process index, is Markdown like every other document.

**Nothing AI-DLC writes into a Hub is JSON.** Every record a project holds is a Markdown document written from a shipped template; `COVERAGE.md` lists the templates and their classes. JSON exists only in the installed package, and none of it is a record of anything the project did:

- `.aidlc-pkg/release-manifest.json`, the adapter manifests `.aidlc-pkg/adapters/claude-code/manifest.json` and `.aidlc-pkg/adapters/antigravity/manifest.json`, the host markers `.claude/aidlc.json` and `.agents/aidlc.json`, and `.agents/skills.json`: produced by the release and installed by the bootstrap; the release manifest names the exact bytes of every installed file.
- `.aidlc-pkg/core/registry/*.json`: reference data the agent reads and never writes.

**One digest survives.** Before anything is installed, the SHA-256 of the downloaded release bundle is checked against both `SHA256SUMS` and the GitHub API asset digest (§16). No other digest is recorded, over a plan, an approval, or a view. Do not remove this one.

**Never invent a machine record.** A scan result, a repository analysis, or a set of findings is a Markdown document from its template, with no JSON copy beside it and no digest over it. Everything a gate reads is Markdown, including every approval. Anything a human is expected to read has a Markdown rendering; the package manifests under `.aidlc-pkg/` are the exception, and `check` reports what they mean.

The repository-root `README.md` belongs to the project and describes it, not the methodology. No AI-DLC package, installer, upgrader, repair, or documentation generator may create, overwrite, replace, rename, relocate, back up as an AI-DLC-owned file, or delete it. A release manifest containing root `README.md` is invalid, and a write plan targeting it is refused unless the project owner separately requests an ordinary documentation edit outside the installation transaction.

### 10.1 Precedence

1. `project.md`: profile, governance, and the selected requirements authoring path.
2. `team.md`: project authority.
3. `components.md`: component and scoped-authority map, and the **manifest of the unified project tree** (§10.2): every mounted repo is declared with a `kind` (`service | ops | infra`), its tree path, and its remote.
4. `link.md`: component-to-Hub link and approved pins.
5. Canonical work products: requirements, designs, contracts, work items, decisions.
6. Interaction, approval, exception, and event records: provenance.
7. `state.md`, `context/<id>.md`, the views under `overview/`, indexes, and boards: rebuildable views.

Missing `state.md` is recoverable. Missing or invalid `project.md` is reported first and triggers guided setup with PO/PM.

**Five document classes.** Every Hub file belongs to exactly one class; `COVERAGE.md` names the class of every template.

| Class | What it is | How it changes | How it ends |
|---|---|---|---|
| **Record** | §15 interaction, approval, exception, revocation, impact, claim, activation, and event records | written once; an interaction record stays open until its answer is written into it, once | never edited after completion, never moved; corrected by a superseding record |
| **Control** | `project.md`, `team.md`, `components.md`, `.aidlc/registry.md` and its reservation log, `overview/open-items.md`, `quality-policy.md`, activation policy, `activation/mainstream.md`, `link.md`, the Hub `README.md` | edited in place; git is the history | never archived; a closed register row leaves for `archive/<yyyy-mm>/overview/open-items.md` in the commit that closes it |
| **Living** | what the product is now: Project Charter, requirements, business rules, system rules, the to-be process, glossary, epics and stories, UI/UX specification, design tokens, architecture and component design, data model, contracts, ADRs, NFR and security designs, runbooks and guides | a Slice edits in place, claiming non-BA artifacts; a Hotfix mirrors BA documents, and a Hotfix, cutover, or data migration drafts non-BA artifacts and promotes them (§13.2) | retired into `archive/` with `Freshness: Superseded` and a pointer |
| **Work record** | a dossier (Slice, Hotfix, CUTOVER, DATA-MIG), an archive or refresh plan, an install, upgrade, or repair operation record (closed at `REPORT`) | edited in place while open | moves once into `archive/` when closed (§11.11) |
| **Derived** | `overview/state.md`, `decisions.md`, `traceability.md`; `.aidlc/artifact-index.md`; `.aidlc/derived/context/<id>.md` | rewritten whole from its sources by the agent, never amended, never an approval subject; a disposition the agent must record (§11.8) is part of the rebuild | never archived; rebuilt or deleted |

The project context store is not a document class of AI-DLC: its files are the skill's (§11.9.1), except `shared/glossary.md`, a living document.

Immutability belongs to records only; §13.1's prohibition on editing committed records means §15 records. Correct a control or living document in place: never stack a second `Verified against` line, never leave a closed item `Open` with its closure narrated beside it.

**The set decides what may correct a document (§12.2).** A template's `COVERAGE.md` language is its set. `vi` is the **business set** (Project Charter, requirements, business rules, system rules, the to-be process, glossary, epics and stories, the UI/UX specification and flows): what the business wanted. The code plane never corrects it; a contradiction is a question record to PO/PM, or to the UI/UX authority for a screen. `en` is the **technical set** (architecture, component design, data model, contracts, ADRs, NFR, security and resilience, infrastructure, operations runbooks): what was built, and the code is a source for it. The test plan and a dossier's `design.md` are technical, but an expectation in them cites a story, requirement, or rule: a contradiction between an expectation and the code is a question to the QA authority.

### 10.2 Common project structure — the Unified Project Tree

The declared topology (§6, in `project.md`) is `unified-project-tree` (the default) or `single-repo` (end of this section). Everything else here applies to both.

**A new document follows the installed template**, never the shape of an older document of the same type in the Hub. The one file read before writing into a folder (kernel rule 9) is read for the rules it loads. An older document is left as it is. Where the installed package has no template for the type, say so, ask, and write nothing until the answer.

Under `unified-project-tree`, a project is **one folder** whose Hub and mounted repos are **sibling git roots**. The container is not versioned; it is rebuildable from `components.md`. A repo nested inside another's working tree is prohibited.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
