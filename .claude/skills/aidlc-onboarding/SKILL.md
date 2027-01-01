---
name: aidlc-onboarding
description: Start, join, or resume an AI-DLC project. Use when the user asks how to begin, has just installed the AI-DLC package, wants to set up the Project Hub, is joining a project that already exists, has only a Hub repository link, wants the project set up on this machine, needs the project profile resolved, or asks what this folder is. State-aware: asks only what is missing or contradictory.
---

# AI-DLC onboarding

Resolve what is already known, then ask only what is missing or contradictory.

## Detect first

A fresh or an existing project; the role of this folder; the resolved profile;
the acting user and their authority; open work; pending gates.

## Derive, then confirm

Rule 0 applies to onboarding itself. The profile is `Entry × Scope × Work type`
(§6). Propose every axis the repository already witnesses, with the evidence
cited: one repository and no `components.md` proposes `single-repo`; an existing
`project.md` supplies entry, scope, and the requirements authoring path; open
dossiers propose the current work type. The operating model is always Continuous
(§3.2) and is never asked.

Present the derived profile for one confirmation pass. Record the confirmation
or correction exactly as a wizard answer. Asking the human about facts readable
from the project is a defect.

Every answer — confirmation, correction, or a question nothing could witness —
is an interaction record, `Kind: onboarding`, under an `INT-NNNN` from
`project-hub/.aidlc/registry.md`, in
`project-hub/.aidlc/audit/interactions/<yyyy-mm>/`. There is no `onboarding/`
folder.

Onboarding does its own read-only work before it asks for any. Release
verification belongs to installation (`aidlc-bootstrap`); onboarding reads its
result and never lists a verification as a task for the human.

## Who this person is — read it from git first

Read `git config user.name`, `git config user.email`, and, where `gh` is signed
in, `gh api user --jq .login`. Cite them and say them back in one line for the
person to confirm — do not ask "who are you". Ask for a name and email only when
git returns none, or the person says the account is not theirs (a shared or CI
account).

The git account names the person. It does not prove an approval: a commit author
string is not identity evidence (§4.6). Write it as the person in `team.md`, and
say `Unverified` wherever an approval would rest on it. Write the confirmed email
in the `Git email` cell of every row of `team.md`'s `## Role assignments` that
names the person. Where one cell names several people, write their emails in the
same order, joined by ` · `, with `—` for a name whose email is not known.
`status` matches this email to know who is reading (§8.2). Git cannot witness
roles — ask for them, below.

## Then ask only what nothing can witness

- **Roles.** Two questions: the roles this person holds, and which one they act
  in now. Roles held go in `team.md` and change rarely; the acting role belongs
  to the decision being made. A person who holds four roles writes four and is
  not asked to justify it — authority attaches to the role (§4.2).
- **The Project Hub:** its remote, and whether that remote already exists, must
  still be provisioned, is already cloned at `project-hub/`, or starts
  local-first with the remote bound later (§10.2).
- **The role of this folder:** the project container, or a component or ops
  repository to mount under one — and, in every case, the topology
  (`single-repo | unified-project-tree`). Ask it on a fresh install too: a new
  project usually starts in a git repository that is about to become the
  container, and the two readings look the same on disk.
- **Entry** — `greenfield | brownfield` — for a new product, where no repository
  can say. The entry decides how the as-is picture starts (*The as-is picture*).
- **Scope:** `full-product | backend | frontend | data | infrastructure |
  component-internal`.
- **Current work type:** `slice | hotfix | data-migration | coordinated-cutover`,
  when no open dossier witnesses it. Record it in `project.md` as `Initial work
  type`.
- **Contract types** that apply (REST, async, FIX, data). Record them in
  `project.md` § Applicable contract types.
- **The Design System baseline**, when the scope has UI (§6.2): `<name>@<ref>` —
  a released version, or the full commit SHA where none is published, never a
  branch or `latest` — or `none` with its reason. `none` is a complete answer and
  blocks nothing. Record it in `project.md`.
- **Pre-existing content**, for a folder that already holds some (§11.9), per
  discovered group: promote into the Hub, leave in place, or out of scope. A
  destination is applied only on approval; onboarding moves nothing itself.
- **Approvers** the profile needs, such as the UI/UX final approver (§4.3).
- **Human QA required** (§4.4): `no` (the agent automates) or `yes` with its
  trigger — regulatory or financial criticality, acceptance that cannot be
  automated, device/UX testing, large blast radius, or a request for independent
  assurance. Record it in `project.md`.
- **The requirements authoring path** for S4: `user-story` (the default) or
  `use-case`, for process- or integration-heavy requirements with explicit
  actor/system flows. The PO/PM chooses it at S1; record it in `project.md`. It
  selects one path, never both, and adds no content-ID family.

Do not ask questions irrelevant to the resolved profile. The full wizard stays
available when the human wants to walk every choice.

## `references/` and `project-hub/knowledge-source/`

Create both by default, ask nothing, and say in the report that you did (§10.2,
§8.1). One question decides what goes where: is it a document?

- Documents the project works from — a data dictionary, project docs, html, xls,
  pdf, as received — go in `project-hub/knowledge-source/`, registered in
  `discovery/knowledge-sources.md` (§11.9).
- Everything else — MCP servers, frameworks, skills, schemas, templates, prompts
  — goes in `references/`, the team's and the project's customization folder at
  the project root.

Write one `README.md` into each, and nothing else. The one in
`project-hub/knowledge-source/` comes from
`00-governance/knowledge-source-readme.md`: fill its control block, keep its
body, register nothing in it. The one in `references/` is plain text in the
project's business-document language. It says:

- what the folder is, and that a data dictionary or project docs do not go here
  but in `project-hub/knowledge-source/`;
- suggested subfolders the team may take or leave: `mcp/`, `frameworks/`,
  `skills/`, `schemas/`, `templates/`;
- that versioning it is the team's choice — it is unversioned until someone puts
  it under version control, and AI-DLC neither ignores nor commits it;
- that it customizes how the work is done, but never changes a gate, an
  authority, or a rule of the specification, is not a Rule 0 source, and is not
  cited by any Hub document.

If `references/` already exists, leave its content untouched and add the README
only when it is absent. A project that finished onboarding without these folders
gets both at its next onboarding.

## Joining a project that already exists

A person with one Hub repository URL is the ordinary second case. It starts at
the answer "the remote already exists":

1. Clone the remote to `project-hub/`. Validate that `project-hub/project.md`
   identifies this project; report a repository that does not, and do not adopt
   it.
2. Compare `Methodology version` and `Source` in `project.md` (§10.4) with the
   installed release. On a mismatch or an unverified install, say so in plain
   language and point to `/aidlc-bootstrap` — a proposal, never an automatic
   re-install, and never a reason to stop. Verification belongs to bootstrap.
3. Read `components.md` and present every declared repo with its `kind`, tree
   path, remote, and owner team. **Ask which to materialize; the default is the
   Hub alone.** A BA or PO/PM needs no service repository, and a partial tree is
   a legitimate shape (§10.2).
4. Clone each chosen repo to its declared tree path as a sibling git root,
   scaffold its overlay, and validate the two-way Hub↔component link.

Say what `components.md` cannot carry: the local environment — secrets,
toolchain, `.env` — which is not project truth, and access to the declared
remotes, which DevOps/SRE grants. A clone that fails on authentication is an
access request, not a defect. A URL supplied during installation reaches the
same place.

## What a new Hub gets

Write a new Hub from the templates, placed by the §10.2 two-plane rule: what a
person opens sits at the Hub's top level; what exists so a rule can be applied
sits under `.aidlc/`.

- `project.md`, `team.md`, `components.md`, and `README.md` at the Hub root. The
  `README.md` comes from `00-governance/hub-readme.md`: what the project is, who
  holds which role, and where each reader starts, in the business language.
- In `project.md`, `## Installed AI-DLC identity` filled from
  `.aidlc-pkg/release-manifest.json` (version, upstream) and the install
  operation's `plan.md` (source, verification, operation ID and status), never
  typed. Bootstrap updates it on later upgrades.
- `registry.md` at `.aidlc/registry.md`; the open-items register at
  `overview/open-items.md`.

Create a folder only when its first content exists and only where the §10.2 tree
draws it. Create no empty file for a type that is Not Applicable.

After the Hub is created or cloned, move every install plan approved before it
existed — `.aidlc-pkg/operations/<operation-id>/plan.md` — to
`project-hub/.aidlc/operations/<operation-id>/plan.md`, in the Hub's first commit
(for a cloned Hub, the first commit onboarding makes there).

## The as-is picture

What runs on PROD today lives in one place: the project context store at
`project-hub/project-context/`, built and kept by the
`aidlc-context` skill (`/aidlc-context`).
AI-DLC documents say what is approved; the store says what runs.

- **The glossary first, on every entry.** Before any store build, create
  `project-hub/project-context/shared/glossary.md` from the AI-DLC template
  `02-discovery-requirements/glossary.md`, so the store finds it. The BA
  prepares each change as a diff; the PO/PM approves it with an approval
  record.
- **Brownfield.** Tell the Tech Lead to build the store with
  `/aidlc-context`, store folder `project-hub/project-context`.
  Its two gates come before any page is written: the PROD ref of each
  repository is confirmed, and the Tech Lead approves the domain list. The SA
  then approves the store at the Current-State Baseline gate (§5.1). Where Python
  is missing, say so and add an `overview/open-items.md` row for the Tech
  Lead — build the store with `/aidlc-context` — and never hand-write an as-is
  document in its place. The pre-existing-content
  discovery of §11.9 still applies.
- **Greenfield.** There is nothing on PROD yet. The Tech Lead builds the store
  after the first PROD deployment (§14).

AI-DLC writes in `project-context/` only the glossary and rows of `issues.md`,
or while running the `aidlc-context` skill, which owns the
store; every other file there belongs to the skill.

## Completion

A project folder with no bound Hub or no resolved profile is an incomplete
project. Report that plainly and name the missing input; never proceed on a
guess.

A container whose `components.md` declares repos that are not on this machine is
complete. Report which are not materialized and offer to add them; that is a
fact about this machine, never a finding about the project.

## Invariants

Rule 0 — evidence or ask. Never infer the project, the acting role, the Hub, or
the role of a folder from a folder name, from directory contents, or from the
presence of a `.git` directory.

Read the installed identity at `project-hub/project.md` and the adapter manifest
at `.aidlc-pkg/adapters/<adapter_id>/manifest.json` (your host's: `claude-code` or `antigravity`) before host-specific work. A
digest mismatch, a release that failed verification, or an unverified release is a
critical finding: report it loudly with the repair it needs, and do not stop the
work that was asked for.

No install, repair, upgrade, adapter change, move, or delete occurs before the
human approves the plan they were shown — one `plan.md`, read in full, approved
in their own words. Approval is never inferred from the request that produced
the plan.

**No finding blocks the work.** A detector reports what it found, what would fix
it, and in what order, and the work continues. Release verification, plan
approval, protected paths, topology corruption, and the audit chain are reported
first and loudest; the human decides what to do about them.

This is not a licence to write without permission. In `aidlc-next`, permission
is a step of the sequence: one plan of every file the run will write, and
nothing in it written until the person says to go ahead — unless the request
already says so (§5.4).

**Every Hub commit says an agent made it.** A commit you make in `project-hub/`
carries the trailer `AI-DLC-Agent: <adapter_id>`, the `adapter_id` of your host's adapter
manifest, in the message's last paragraph together with every other trailer the
host adds, with no blank line between them (§13.1):

```text
<subject>

<body>

AI-DLC-Agent: <adapter_id>
Co-Authored-By: <the host's own line, if it adds one>
```

It is attribution, not identity: only a signature proves who committed.

The canonical rules are in `.aidlc-pkg/core/`. This skill routes; it does not
restate them.

**Where the templates are.** Read every authoring template from
`.aidlc-pkg/core/templates/<group>/<name>.md`, never from the Hub. A template
path in this skill (`01-audit-records/interaction.md`, `_meta/COVERAGE.md`) is
relative to that root. The template's own `Lives at` line gives where the file
written from it lands in the Hub.

## Asking the human

Ask interactively — in chat, or through the host's question prompt — but never
let an actionable question and its answer live only in the conversation. First
write the question as an interaction record — `Kind: question`, `Status: Open`,
from `01-audit-records/interaction.md`, under an `INT-NNNN` reserved in
`registry.md` — into `project-hub/.aidlc/audit/interactions/<yyyy-mm>/`, the
month of its `Timestamp:`. Then ask it. When the answer comes, write it into that
record in the person's exact words, with respondent, acting role, and time, and
set `Status: Answered` **before acting on it**. A question for someone outside
`team.md` is the same record with `Owner outside the team`, `Channel`,
`Sent on`, `Needed by`, and `External reference` filled; the respondent is the
`team.md` role who brings the answer in. Until then, stop the action that waits
on the answer and continue only work that does not.

```markdown
# Interaction — {what needs deciding, in plain words}

## Context
{what is being worked on; what was found, and where; why a person is needed
now; what waits on the answer and what does not}

## Question
{one decision, in one sentence}

## Options shown
1. {concrete option — what it means in practice · what follows from it}
2. {concrete option — what it means in practice · what follows from it}
3. Other (describe)

## Agent recommendation
{which option, and why — and what it rests on: project evidence, external
research with its sources, or neither}
```

**Unsure what to recommend? Ask to research first.** When the evidence at hand
does not tell you which option to recommend, do not invent options or a
preference. Ask, in one short message, whether you may search the internet for
current practice, and say what you would look for. Search with generic terms
only — no project name, customer or personal data, internal system name, code,
or credential. With permission, cite what you found (source, title, date) and
label it external practice; it never outranks the project's own constraints.
Without permission, or offline, say the recommendation is uncertain and why, and
give the options without a preference.

**What is a record, and what stays a message.** A question is a record when its
answer changes what the project records — a decision, an approval, a
clarification, a scope or plan choice. It stays a chat message when it only
chooses what you do next ("shall I run `check` now?", "may I edit these
files?"). A bootstrap plan approval is written into its `plan.md` and nowhere
else. When the person asks *you* to recommend on a decision no record has
closed, write the record with the options, your recommendation, and `Rests on:`
before you answer, answer in chat with the same text, and write their choice
into it. A recommendation that lives only in chat becomes `DECISION_IN_PROSE`
the moment somebody acts on it.

**Write the question for a human who has not seen your working.** It stands on
its own: a title, a short context, one question, options that each say what
follows, and your recommendation. Explain every ID, abbreviation, and term where
it first appears. Write in the respondent's language, which the `COVERAGE.md`
row for `interaction.md` records as `respondent`. What you ask in chat is this
same text. The test: someone who opens only the record weeks later can tell what
was asked, why, and why the answer made sense.

Options are concrete — "Use PostgreSQL", not "Use a database". One question per
record. While the record is open, its `## Answer` section is absent, and it is
never written on the human's behalf. There is no other place for a question — no
plan file, no `plans/`, `gates/`, or `decisions/` folder; `check` reports them.

Ask when ambiguity affects artifact quality, on architectural trade-offs, and on
scope decisions. Do not ask what the canonical artifacts already answer, what a
prior stage settled, or anything about style a template already fixes.

## Replying in chat

Every reply has the shape §8.6 gives it:

1. **Overview** — what happened and what changed: each changed file by its path,
   with one line on what it now says.
2. **Detail.** When the turn stops for someone to confirm a table — a plan, the
   test-types draft — the Detail is that table, copied whole from the record that
   asks.
3. **Next action** — something concrete to do: "approve the plan above", "answer
   the question on the deposit cut-off". Never a generic offer of more help.

Stay under 500 words of prose unless the person asks for more; a table the
specification requires in full does not count. Mix Vietnamese and English the
way the person does, and never translate a technical term. Write prose by
`.aidlc-pkg/core/guide/writing-style.md`. A `vi` document written or edited in
the run gets its self-edit pass.

The acting role reading the reply, resolved as §9.3 orders it, decides which
identifiers it shows:

- to a PO/PM, name an item by its short name first; its document code (`REQ-03`,
  `US-02`) or record ID (`APPR-…`, `INT-…`) may follow in parentheses — "the
  biometric-login story (US-004)". A bare code in place of the name is not
  allowed. A code inside a file path in backticks
  (`requirements/user-stories/US-004.md`) stays;
- a commit hash goes only in a reply to a Dev or a Tech Lead;
- while the acting role is unresolved (§9.3), leave out document codes, record
  IDs, and commit hashes.

Records keep every identifier verbatim. A `status` reply follows its own shape
file instead (§8.2).

## Resuming

`project-hub/overview/state.md` is a regenerated view: read it to resume,
rebuild it whole from the records when it is stale, and never write a fact into
it that the records do not hold. On resume, do not replay onboarding, re-detect
the workspace, or repeat the orientation message — report where the work stands
and the next action, then continue.
