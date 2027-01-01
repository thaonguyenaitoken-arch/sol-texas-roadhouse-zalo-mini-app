---
name: aidlc-feedback
description: Record a painpoint — a moment where following AI-DLC cost this project turns, rework, a wrong artifact, or a person stepping in — as a PP record in the Hub, and send it upstream only when the person asks. Use when someone says "ghi painpoint", "AI-DLC chỗ này khó dùng", "record this as a painpoint", or asks to report a methodology problem.
---

# AI-DLC feedback — painpoint records

A painpoint is where the methodology, not the project, cost somebody something (spec §15.1). This
skill writes the record; it never interrupts the work that produced it and it never posts anything
without the person's approval.

## Sequence

1. **Confirm this is a painpoint.** The cause must trace to AI-DLC text, structure, or a tool
   AI-DLC demands. A defect in the project's own documents or code is not one — say so, and offer
   the open-items register instead.
2. **Reserve the ID.** `PP` is a counter in `project-hub/.aidlc/registry.md`; reserve it as any
   other ID (§13.4): confirm the counter against the highest `PP-` that resolves in the Hub, append
   the reservation line to `.aidlc/reservations/<yyyy-mm>.md`, commit the two together before
   anything cites the number.
3. **Draft the record** from `templates/01-audit-records/painpoint.md` at
   `project-hub/.aidlc/audit/feedback/<yyyy-mm>/PP-NNNN-<slug>.md`, the month of `Timestamp:`:
   - the **verbatim AI-DLC text** involved, with path and section, or `none — gap` and the search
     that found nothing;
   - what happened, for a reader who was not in the session;
   - the cost as measured numbers — `Extra turns`, `Wrong artifact committed` with its SHA,
     `Human unblocked` — and `UNDETERMINED` where nothing was measured. Never write 0 for a cost
     nobody counted;
   - `Occurrences:` with this session's or commit's id.
4. **Check for the same painpoint already recorded** — same AI-DLC anchor, same kind of cost — under
   `.aidlc/audit/feedback/`. If one exists and no release fixed it since, add one line to its
   `Occurrences:` instead of writing a new file; if a release fixed it since, write the new record
   with `Recurrence of: PP-NNNN`.
5. **Show the draft, then write it** once the person confirms. One line in chat says the path.
   Commit it as a record (append-only; never edited afterwards).
6. **Upstream only on request.** When the person asks to report it to the AI-DLC team:
   - the target repository is `upstream_repository` in the installed adapter manifest
     (`.aidlc-pkg/adapters/<adapter_id>/manifest.json`, your host's: `claude-code` or `antigravity`) — never one written here, and never one
     recalled (§15.1). Field absent → keep the Hub record and say the upstream address was not
     available;
   - check `gh auth status` and the account's access to that repository. No access → the Hub
     record is the channel; say so and stop;
   - search its issues, **open and closed**, for the same root cause (anchor and kind of cost, not
     wording);
   - draft the issue body: AI-DLC text, a paraphrase of what happened, the package version, the
     cost numbers. No customer name, project data, screenshot, or credential;
   - show the body and the action you propose, in this order of preference: reopen the closed issue
     with the new occurrence; comment on it when you can comment but not reopen; open a new issue
     linking it as `Recurrence of #N` when you cannot comment; an issue closed as a decision
     (`wontfix`, "by design") is commented on, never reopened. On a version at or after the fix
     say "regression"; on an older version say "upgrade gap";
   - act only after the person approves the exact body, once per issue per project per release;
     then write the outcome into the record's `Upstream:` line.

## What this skill never does

- Blocks or delays the task that surfaced the painpoint.
- Writes a record nobody asked for; there are no automatic triggers (§15.1).
- Posts to GitHub or anywhere else without the person's approval of the exact text.
- Edits a completed record, other than adding a line to `Occurrences:`.
