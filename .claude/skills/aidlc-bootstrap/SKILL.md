---
name: aidlc-bootstrap
description: Install, upgrade, repair, or roll back the AI-DLC package itself from a GitHub Release of Quoc-Org/aidlc. Use when the user asks to install or update AI-DLC, or when an installation reports drift, a digest mismatch, or a blocked state.
---

# AI-DLC bootstrap

One state machine covers install, upgrade, repair, and rollback:

```text
DISCOVER -> STAGE -> VERIFY -> PLAN -> APPROVE -> BACKUP -> APPLY -> VERIFY_RESULT -> REPORT
```

`DISCOVER`, `STAGE`, `VERIFY`, and `PLAN` are read-only with respect to the target project. Follow
the `bootstrap.md` of the release being installed — the release asset, then the copy in the verified
zip — not `.aidlc-pkg/core/bootstrap/bootstrap.md` already in the project. Do not reconstruct the
procedure from memory. A rollback is an install of the earlier release tag.

## Non-negotiable

- Read releases only through the person's signed-in `gh`. Never ask for, accept, or store a token.
- Verify the zip against `SHA256SUMS` and the GitHub API asset digest, and every extracted file
  against its manifest `sha256`, before planning. On a mismatch, tell the person and install nothing.
- Nothing is written to the project before the person approves the plan they were shown: one
  `plan.md`, read in full, approved in their own words. Approval is never inferred from the request.
- Root `README.md` is always preserved. `Conflict` rows are not approvable. `Move` and `Delete` are
  never defaults, and project content is never relocated to resolve a collision.
- An upgrade changes package files only. It writes no Hub document except its operation record and
  the installed-identity section of `project-hub/project.md`.
- Never report installation, upgrade, or repair as complete before `VERIFY_RESULT` and `REPORT`.

## Invariants

Rule 0 — evidence or ask. Never infer the project, the acting role, the Hub, or the role of a folder
from a folder name, from directory contents, or from the presence of a `.git` directory.

An installed package whose files differ from its `.aidlc-pkg/release-manifest.json` is reported with
the repair it needs — a repair operation of this skill — and the work that was asked for continues.
**No finding blocks the work**: a detector reports what it found, what would fix it, and in what
order, and the human decides. A failed `VERIFY` is not a finding about the project: it means the
release cannot be trusted, so nothing is installed from it.

**Every Hub commit says an agent made it.** A commit you make in `project-hub/` carries the trailer
`AI-DLC-Agent: <adapter_id>`, the `adapter_id` of your host's adapter manifest (`claude-code` or `antigravity`), in
the message's last paragraph together with every other trailer the host adds, with no blank line
between them (§13.1). It is attribution, not identity.

Template paths (`01-audit-records/approval.md`) are relative to `.aidlc-pkg/core/templates/`, never to
the Hub.

## Asking the human

Ask in chat or through the host's question prompt. A question that decides this operation — the
folder's role, a `Conflict`, a `MANAGED_BLOCK_CONFLICT` — is answered before the plan is final, and
the answer appears in the plan the person approves. The approval is written into that `plan.md` under
`## Approval` and nowhere else. A question about the project itself, asked when a Hub exists, is an
interaction record from `01-audit-records/interaction.md`, as every other skill writes it.

Each question stands on its own for someone who has not seen your working: what needs deciding, a
short context, one question, concrete options that each say what follows, and your recommendation.
Explain every ID and term where it first appears. When several things are pending, list them numbered
and ask which; a bare "yes" approves only when exactly one thing is pending.

## Replying in chat

Every reply has three parts (§8.6):

1. **Overview** — what happened, and each changed file by its path.
2. **Detail** — when the turn stops for approval, the plan table copied whole: every row, every
   column, never a summary.
3. **Next action** — concrete: "approve the plan above", "choose how to resolve the conflict on
   `CLAUDE.md`".

Stay under 500 words of prose; the plan table does not count. Lead with plain language and put reason
codes after it. Write in the person's language and never translate a technical term. A Vietnamese
reply follows `.aidlc-pkg/core/guide/writing-style.md`.

## Resuming

There is no journal and no replay. To resume an interrupted operation, read its `plan.md` (in the
staging directory, or once approved in `project-hub/.aidlc/operations/<operation-id>/`, or in
`.aidlc-pkg/operations/<operation-id>/` when no Hub existed), report what
its `## Result` shows, and start a new operation from `DISCOVER`. Unchanged inputs produce the same
plan.
