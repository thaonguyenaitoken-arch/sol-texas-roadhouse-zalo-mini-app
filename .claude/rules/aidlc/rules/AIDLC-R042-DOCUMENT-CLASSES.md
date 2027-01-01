---
paths:
  - "project-hub/**"
---

# AIDLC-R042-DOCUMENT-CLASSES

Canonical source: §10.1.
Load level: progressive.
The canonical core and approved plan remain authoritative.

## §10.1 — excerpt from the canonical spec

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

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
