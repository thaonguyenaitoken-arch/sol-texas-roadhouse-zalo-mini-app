# Project — {{Project name}}

<!-- Applicability: **Core, always required.** One per project, at `project-hub/project.md` — the Hub
     root, beside `README.md`, never under `.aidlc/`. Missing or invalid `project.md` is blocking and
     triggers guided setup with PO/PM (spec §10.1). -->

> {{Summary ≤5 lines: which profile and governance the project runs, and anything still open in its setup.}}

- **ID:** {{PROJECT-key}}
- **Type:** project
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · S1 Workspace Detection
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

<!-- project.md is precedence #1 (spec §10.1): canonical profile and governance. It is a protected
     coordination hotspot — updates are optimistic + protected (§9.4). -->

<!-- **Who fills what.** Onboarding proposes every field the repository already witnesses and asks
     you to confirm it in one pass; the *Installed AI-DLC identity* block is filled from the install
     operation's records (spec §10.4) and its digests are computed, never typed. Only these need a human answer, and only
     when nothing witnesses them (spec §8.1): **Entry** for a new product, **Scope**, **Initial work
     type**, **Requirements authoring path**, **Topology**, the **Applicable contract types**, **Human QA required**, the
     approver rows, and the **Design System baseline** when the scope includes UI. Roles, the Hub
     remote, and pre-existing content are asked too and recorded outside this file.
     Being asked for anything else is a defect — say so rather than answering twice. -->

## Profile

- **Entry:** {{greenfield | brownfield}}
- **Scope:** {{full-product | backend | frontend | data | infrastructure | component-internal}}
- **Initial work type:** {{slice | hotfix | data-migration | coordinated-cutover}}
- **Requirements authoring path:** {{user-story | use-case}} <!-- PO/PM chooses at S1; user-story is the default and selects the S4 authoring path -->
- **Topology:** {{single-repo | unified-project-tree}}

## Governance defaults

- **UI/UX final approver:** {{Designer | PO/PM}} <!-- §4.3; omit if backend-only -->
- **Business document language:** {{vi (default) · en — reason}} <!-- spec §11.11: business
  documents (Project Charter, PRD, requirements, business rules, glossary, epics/stories, UI/UX spec,
  dossier index.md, UAT report, release notes, Hub README) default to Vietnamese; a project may
  switch them to English here. Technical documents are always English. -->
- **Design System baseline:** {{`acme-ds@2.1.0` · or: `acme-ds@<full commit SHA>` · or: none — no Design System covers this product yet}} <!-- §6.2, §10.3; asked only when the scope includes UI. A released version, or the full commit SHA when the Design System publishes no version — never a range or a branch. `none` is a complete answer and blocks nothing -->
- **Human QA required:** {{no — agent automates | yes — trigger: regulatory/financial/blast-radius}} <!-- §4.4 -->
- **Approved defaults:** {{any configured default the agent may apply without asking (§2.1)}}
- **Activation policy:** {{manual PO/PM | policy-based for low-risk work — see activation-policy.md}}

## Applicable contract types

{{REST, async, FIX, data — resolved at onboarding; drives which contract templates apply}}

## Installed AI-DLC identity (spec §10.4)

- **Methodology version:** {{1.0.0}}
- **Source:** {{Quoc-Org/aidlc · vX.Y.Z | installed from local files: <directory>}}
- **Bundle verification:** {{SHA-256 verified against SHA256SUMS and the GitHub API | verified against SHA256SUMS only (local files)}}
- **Adapter:** {{claude-code, antigravity}}
- **Last operation:** {{operation ID · install | upgrade | repair · status}}
- **Previous version:** {{version | none}}

<!-- Root README.md remains project-owned and is never an AI-DLC installation target (spec §10). -->

## Open items

- Open — pending {{role}}: {{...}}
