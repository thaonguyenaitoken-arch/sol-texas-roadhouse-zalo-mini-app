# Recording cost

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## Recording cost

For **the stage you just ran**, write one `stage-cost` record at
`.aidlc/audit/stage-cost/<yyyy-mm>/` from `01-audit-records/stage-cost.md`:
the scope (S1–S8 `cost_discovery`, S9 `project`, delivery work the work item
ID: SLICE, HOTFIX, DATA-MIG or CUTOVER), the stage, and the four token
classes — one record per stage for S1–S9, and for the delivery stage one per
wave in `work-log.md`. Read its `Timestamp:` with
`python -c "import datetime as d; print(d.datetime.now(d.timezone.utc).strftime('%Y-%m-%dT%H-%M-%SZ'))"`
in the same command that writes the record; this form runs in any shell,
where `date -u` fails in PowerShell.

At stage start, capture a boundary per session (session ID plus the last
transcript line or response ID, or a timestamp). At completion, collect only
usage events after that boundary, one segment per session and model. Read only
usage metadata, never prompt or response text.

- **Claude Code:** assistant `message.usage` in the session JSONL and in every
  `<session-id>/subagents/agent-*.jsonl` beside it (subagent and workflow
  usage is kept only there) — `input_tokens`, `output_tokens`,
  `cache_creation_input_tokens`, `cache_read_input_tokens` — keeping the latest
  row per `message.id` (streaming repeats a message; never sum duplicates).
  Skip rows whose `message.model` is `<synthetic>`, rows without `usage`, and
  `isSidechain` rows of the session file. A subagent is its own segment
  `[sN · subagent · <model>]`; a stretch with `usage.speed: "fast"` is its own
  segment marked `fast`.
- **Antigravity:** read `ANTIGRAVITY_CONVERSATION_ID`, then
  `brain/<id>/.system_generated/logs/transcript.jsonl` under
  `~/.gemini/antigravity-cli/` (or `antigravity-ide/`, `antigravity/`). Each
  line is a step with `created_at` and no token count: take the times from it
  and write the four token columns as `Open — pending: Antigravity exposes no
  per-response usage`; `Source:` `Antigravity transcript · <id> · created_at
  window`.

Use the host usage panel if the transcript is unavailable. If neither can be read,
write `Open — pending` in all four columns; never skip the record or invent a
number (§2.1).

Give each segment an `elapsed`: first to last transcript timestamp in its
window. Fill the template's Actual time table: a Stage row — PIC the name in
`Respondent`, time the sum of the segments' `elapsed` — and, for a slice
record, a Slice row — PIC the Members of the `## Assignment` tables in the
slice's `index.md` and `work-log.md`, comma-separated; time the sum of the Stage-row time of
every stage-cost record of the slice, this one included. Times are wall-clock
from transcripts, never estimated: `Open — pending` where no transcript can be
read, and for any sum with such a term. In `cost-summary.md` a token total
sums the records that hold counts and says how many it leaves out as
`Open — pending` (an Antigravity record, an unreadable transcript); it is
`Open — pending` only when no record holds counts.

Set `Source:` to the source used, distinguishing provider-reported counts from
best-effort stage attribution; these are not billing data. Verify the record
exists at its path with the stage or wave, session and model, the four fields,
the source and the Actual time table. Then rebuild `overview/cost-summary.md`
from every current stage-cost record using `09-derived/cost-summary.md`, with
record counts and the scope and exclusions panel; a figure no record holds
reads `Open — pending: <why>`. If either write fails, say the audit or usage
panel is incomplete. Cost is recorded, never gated: no finding reads it and no
gate waits on it (§15.2).
