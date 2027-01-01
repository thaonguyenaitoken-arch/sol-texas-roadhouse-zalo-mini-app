---
name: aidlc-doctor
description: Explain why an AI-DLC project is stuck and what clears it. Use when a command did not appear, a skill is missing after install, a check reports something the user cannot act on, the Hub does not look like what the handbook or the templates describe, or the user asks why nothing works. Read-only: never writes.
---

# AI-DLC doctor

One command for "why am I stuck". Read-only. Answer in the order a stuck person
needs, and stop at the first thing that explains the symptom.

## Walk these in order

1. **Is the package installed and intact?** Check, in this order:
   - `.aidlc-pkg/release-manifest.json` exists. Without it there is no install
     to diagnose: the way through is an install with `aidlc-bootstrap`.
   - Both adapter manifests exist: `.aidlc-pkg/adapters/claude-code/manifest.json`
     and `.aidlc-pkg/adapters/antigravity/manifest.json`. A project has both
     hosts' files, whichever host runs this check.
   - Every `copy` row of the release manifest's `files` exists at its `target`
     with the recorded `sha256`. This covers `.claude/skills/aidlc-*/` — one
     folder for each skill the adapter manifests' `intent_mappings` name —
     `.claude/rules/aidlc/`, and `.agents/`: the Antigravity entry file
     `.agents/rules/aidlc.md`, every `rule_mappings` projection of the
     antigravity manifest, `.agents/aidlc.json`, and `.agents/skills.json`.
     Skip a target that the last install, upgrade or repair `plan.md`
     (`project-hub/.aidlc/operations/` or `.aidlc-pkg/operations/`) kept as
     `Preserve`: it is the project's own file and is not compared. For a kept
     `.agents/skills.json`, check its entry (next bullets) instead.
   - `CLAUDE.md` holds the managed block, between
     `<!-- BEGIN AI-DLC MANAGED BLOCK -->` and
     `<!-- END AI-DLC MANAGED BLOCK -->`, unmodified.
   - `.agents/skills.json` has an `entries` row with `"path": ".claude/skills"`
     whose `include_only` names every `aidlc-*` skill folder. A project that kept
     its own `skills.json` at install may lack it; then Antigravity shows no
     AI-DLC command. The repair is to add that row by hand: the file is the
     project's, and `aidlc-bootstrap` can only replace it whole, never merge into it.
   - The session runs at the project folder. If your working folder is
     `project-hub/`, `components/<name>/` or `ops/<name>/`, tell the person to
     reopen at the project folder: Antigravity opened there does not see
     `.agents/`, and AI-DLC is tested only with the host opened at the project
     folder.
   - `project-hub/project.md` records the installed identity (§10.4).

   Name each missing or changed file by its path. The repair is an
   `aidlc-bootstrap` repair: a plan the human approves; a kept
   `.agents/skills.json` is repaired by hand, as above. An identity reading
   `Unverified` is reported as it stands, with the same repair.
2. **Is the host showing the commands?** Report `HOST_SKILL_RELOAD_REQUIRED`
   when it applies. Only the session knows what it loaded, so you evaluate this,
   not the checker: list the `aidlc-*` skill folders under `.claude/skills/` on
   disk (both hosts read them there), compare them with the skills you can
   invoke, and report the condition when
   they differ. This includes a skill of the same name that resolves to a
   different folder — worse than a missing one, because nothing looks wrong.

   A skills folder created mid-session is invisible to a host that cached its
   list at start. Name the action for the host you run in. Claude Code: **a new
   chat is not a reload** — reload the window in an IDE; exit and reopen in a
   terminal. Antigravity: the CLI lists new skills on the next message; in the
   IDE, start a new conversation. This is the most common
   "nothing works" report, and it is not a fault in the project — say so.
3. **Has onboarding run?** A control field or table cell that still holds `{{`
   in a canonical artifact's header or prose is a field nobody chose. Name the
   file and the field. Skip fenced blocks, `.mmd` sources, and
   `discovery/references/`, where `{{` is Mermaid, Go, or JavaScript syntax. An
   undeclared topology is not a corrupt tree; the way through is
   `aidlc-onboarding`.
4. **Is anything waiting on a person?** An interaction record with
   `Status: Open`, or a gate request with no approval record, is the project
   waiting for a human, not a failure. Name who it waits on. A file
   `held by {work item}` is a claim, not a lock: everything else continues, and
   an expired lease is recovered with a recorded event, never taken silently.
5. **Does the Hub look unlike the templates?** Compare it with the handbook at
   `.aidlc-pkg/core/guide/project-handbook.md`, the installed copy and the only
   one a project has. Say where this project keeps the kind of document being
   looked for, rather than reporting each missing path.
6. **Is anything else wrong?** Run the conformance audit (`aidlc-check`) and
   report what it found. Nothing there stops the work: it produces a repair plan
   to offer.

## Report

Lead with one sentence that names the cause. Then the exact next action and who
takes it. Then, only if asked, the full finding list.

Never report a wall without the way through it. A finding that cannot name a fix
is a defect in the audit; say so, rather than give the user something they
cannot act on.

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

The canonical rules are in `.aidlc-pkg/core/`. This skill routes; it does not
restate them.

## Asking the human

Doctor is read-only: it writes no interaction record and no other file. Ask any
question in chat, one at a time, in the person's language, with the options and
what follows from each. An answer the project must record belongs to the skill
that records it (`aidlc-onboarding`, `aidlc-next`); name that skill as the next
action.

## Replying in chat

Every reply has the shape §8.6 gives it:

1. **Overview** — what was found and where. Doctor changes no file.
2. **Detail.** When the turn stops for someone to confirm a table — a plan, the
   test-types draft — the Detail is that table, copied whole from the record that
   asks.
3. **Next action** — something concrete to do: "approve the plan above", "answer
   the question on the deposit cut-off". Never a generic offer of more help.

Stay under 500 words of prose unless the person asks for more; a table the
specification requires in full does not count. Mix Vietnamese and English the
way the person does, and never translate a technical term. Write prose by
`.aidlc-pkg/core/guide/writing-style.md`.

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

`project-hub/overview/state.md` is a regenerated view: read it to resume, and
when it is stale say so and read the records instead; doctor never rebuilds it.
On resume, do not replay onboarding, re-detect the workspace, or repeat the
orientation message — report where the work stands and the next action, then
continue.
