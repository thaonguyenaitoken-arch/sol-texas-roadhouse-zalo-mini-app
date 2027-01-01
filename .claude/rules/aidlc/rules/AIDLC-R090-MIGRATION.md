---
paths:
  - "project-hub/.aidlc/operations/**"
  - ".aidlc-pkg/release-manifest.json"
---

# AIDLC-R090-MIGRATION

Canonical source: §16.
Load level: progressive.
The canonical core and approved plan remain authoritative.

## §16 — excerpt from the canonical spec

Bootstrap uses this state machine:

```text
DISCOVER → STAGE → VERIFY → PLAN → APPROVE → BACKUP → APPLY → VERIFY_RESULT → REPORT
```

`DISCOVER`, `STAGE`, `VERIFY`, and `PLAN` are read-only with respect to the target project.

- `DISCOVER` resolves the exact project root, Git state, the installed version
  (`.aidlc-pkg/release-manifest.json`), the `CLAUDE.md` managed block, the `.agents/` adapter files, protected project-owned paths,
  and the role the folder holds in the Unified Project Tree (§10.2): the project container or a
  component/ops repository, and whether a Project Hub exists at `project-hub/`. Installation never
  restructures a folder to make the tree fit. When evidence does not settle the role, the agent asks,
  and the answer appears in the plan.
- `STAGE` downloads the release assets into a user-writable temporary directory outside the project.
- `VERIFY` checks the release before any plan is built (§17.3). On any mismatch the agent tells the
  human and installs nothing.
- `PLAN` classifies every target as `Create`, `Update`, `Merge managed block`, `Preserve`,
  `Remove superseded`, `Conflict`, or `No change`, and states the backup location, the checks
  `VERIFY_RESULT` will run, and the approver. `Move` and `Delete` appear only when the human names the
  exact path; they are never defaults. There is **one** plan and it is Markdown: `PLAN` writes
  `plan.md` into the staging directory, outside the project, and the displayed plan states that path.
  On approval the file is copied to `project-hub/.aidlc/operations/<operation-id>/plan.md` when
  `project-hub/` exists, or else to `.aidlc-pkg/operations/<operation-id>/plan.md`, and the install
  creates nothing under `project-hub/`; `## Approval` and `## Result` are added there.
  `aidlc-onboarding` moves such a plan into the Hub's `.aidlc/operations/` in the Hub's first commit. There is no machine rendering of the rows and no plan
  digest: the human approves what the human read.
- `PLAN` emits a `Remove superseded` row for every target the installed release manifest lists and the
  incoming one does not, when the file on disk still matches the digest the installed manifest
  records. Only previously AI-DLC-owned targets at their exact known bytes qualify; an edited
  superseded target is `Conflict`. An upgrade with no such row says so. When `.aidlc-pkg/` has no
  release manifest, the plan says plainly that it cannot know what an earlier install left behind.
- A Project Hub remote supplied with the request is an ordinary `PLAN` input: its clone is one more
  row, approved with the package rows. It carries no release provenance. Supplying it later through
  `aidlc-onboarding` (§8.1) reaches the same outcome.
- `APPROVE` captures the human's approval of the plan just displayed, for every install, upgrade,
  repair, rollback, move, delete, and removal of a superseded target.
- `BACKUP` first revalidates the release and the target snapshot. A changed release digest, Git HEAD
  or status, affected-file digest, managed block, or authority invalidates the approval and returns to
  `PLAN`. It then copies every file a row will change.
- `APPLY` executes only the approved rows, idempotently and without overwriting unrelated work. It
  writes the verified incoming `release-manifest.json`, exact bytes, to
  `.aidlc-pkg/release-manifest.json`, the record the next upgrade subtracts. When
  `project-hub/project.md` exists, its installed identity (§10.4) is updated last, with the previous
  version. Each row's outcome is written into `## Result`. A failure restores the AI-DLC-owned paths
  from the backup and leaves the prior version active.
- `VERIFY_RESULT` proves that every written target equals its manifest digest, the managed block
  equals the incoming one, preserved files are unchanged, and every approved superseded target is
  gone.
- `REPORT` closes the operation and orients the user, in the user's language: the operation ID, the
  version and its source, the verification result; the ten commands with the `/` prefix (§8.5),
  `aidlc-doctor` first; which single command to run next and why; and whether the project is usable
  now or still lacks a bound Hub or a resolved profile (§10.2). A verified install is not a completed
  onboarding: that state is `PACKAGE_INSTALL_VERIFIED_ONBOARDING_REQUIRED`, and the next command is
  `aidlc-onboarding`. `REPORT` is read-only and adds nothing to the approved rows.
- When the operation **created a skills root that did not exist when the session started**, `REPORT`
  says so for each host. Claude Code caches its skill list per session, so the new commands appear
  only after a reload — reload the window in an IDE, exit and reopen in a terminal — and a new chat
  is not a reload. The Antigravity CLI lists new skills on the next message; in the Antigravity IDE,
  start a new conversation. `doctor` reports the same condition as `HOST_SKILL_RELOAD_REQUIRED` whenever the skills on
  disk differ from the skills the running session can see.

**Approval.** An unambiguous affirmative in the user's own words, in any language, approves the plan
when it was displayed in full immediately before, no displayed row has changed since, and the
approving identity holds authority for the operation. Silence, a question, a partial objection, an
approval that arrives after a displayed row changed, and an approval of an earlier plan are invalid.
A bare affirmative approves only when exactly one thing is pending; otherwise the agent lists what is
pending and asks which. `## Approval` records the verbatim affirmative, the identity, the acting
role, and the timestamp. Approval is never inferred from the request that produced the plan, and an
agent never supplies the affirmative on the human's behalf. An approved plan is never edited; a
correction is a new plan and a new approval.

**Ownership.** The bootstrap writes only the targets the release manifest lists, its operation
record (in the Hub, or under `.aidlc-pkg/operations/` before a Hub exists),
`.aidlc-pkg/release-manifest.json`, and the identity section of `project-hub/project.md`. An
upgrade never creates, rewrites, moves, or deletes any other Hub document. The bootstrap never moves
project content to make installation succeed, and never relocates it to resolve a collision. Root
`README.md`, application source, project documentation, CI configuration, and unrelated dotfiles
remain project-owned. Root `README.md` is `Preserve` when it exists and has no row otherwise (§10).

**Conflicts and the managed block.** A target that exists and matches neither the incoming nor the
installed digest is `Conflict`, and a `Conflict` row is not approvable: the agent shows what differs,
asks whether to keep the project's file or take the incoming one, and shows the changed plan again.
`CLAUDE.md` is a project collaboration file. The bootstrap manages only the region between
`<!-- BEGIN AI-DLC MANAGED BLOCK -->` and `<!-- END AI-DLC MANAGED BLOCK -->` and preserves every byte
outside it; it never replaces the file wholesale. A region that differs from the block the installed
release shipped, a duplicated marker pair, or unbalanced markers is `MANAGED_BLOCK_CONFLICT`: the
agent asks and never resolves it silently. The Antigravity files under `.agents/` are whole files
the package owns; a project file at one of their paths that no installed manifest owns is a
`Conflict`.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
