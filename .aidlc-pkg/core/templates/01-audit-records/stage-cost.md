# Stage cost — {{S14a Implementation · SLICE-012}}

<!-- Applicability: Core. One record per AI-DLC stage the agent runs, including direct skill routes
     (S1–S9), and for the delivery stage one per wave in the dossier's work-log.md (§15.2) — required
     before stage completion. Usage values are best-effort. Class: Record —
     written once, never edited (§10.1). Language: en. Holds its field set and cites rather than
     quotes (§15). Lives at `.aidlc/audit/stage-cost/{{yyyy-mm}}/{{scope}}-{{stage}}-{{timestamp}}.md`,
     the month of `Timestamp:`. Identity is the PATH, not a registry ID: a cost record is never cited
     by another artifact — the derived views (`cost-summary.md`, `member-usage.md`) aggregate the
     folder — so it is not reserved in registry.md and adds no §13.4 prefix.

     Cost is RECORDED, NEVER GATED (§15.2): no finding reads this file, no human gate blocks on it.
     The record is required before stage work is declared complete, including direct requests that
     route around aidlc-next. Prefer provider-reported per-response token usage from the host
     transcript, attributed to a captured stage window; use the host usage panel as fallback. This is
     not billing data. If neither source is available, still write the record with `Open — pending`
     in all four columns. Never skip the record or invent a number (§2.1, §15.2). -->

<!-- Usage source instructions (§15.2): read only transcript usage metadata, never prompt or response
     text. Claude Code uses assistant `message.usage` in its session JSONL and in every
     `<session-id>/subagents/agent-*.jsonl` beside it; retain the latest row per `message.id` because
     streaming updates repeat; skip `<synthetic>` model rows, rows without `usage`, and `isSidechain`
     rows of the session file. Map `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, and
     `cache_read_input_tokens` to the four columns. Count each response once. Antigravity: read
     `ANTIGRAVITY_CONVERSATION_ID`, then `brain/<id>/.system_generated/logs/transcript.jsonl` under
     `~/.gemini/antigravity-cli/` (or `antigravity-ide/`, `antigravity/`) for `created_at` times; it holds
     no token counts, so the four token columns read `Open — pending: Antigravity exposes no
     per-response usage`. Capture the session ID and start marker at stage entry; aggregate only usage events through stage exit. A
     transcript is primary; use the host usage panel only if the transcript cannot be read. -->

- **Timestamp:** {{2026-09-17T14-30-00Z}}    <!-- ISO-like, no colons (§17.4) -->
- **Scope:** {{cost_discovery | project | SLICE-012 | HOTFIX-004 | DATA-MIG-01 | CUTOVER-01}}   <!-- the cost unit (§15.2): S1–S8 `cost_discovery`; S9 `project`; delivery work the work item ID -->
- **Stage:** {{S14a Implementation}}          <!-- the S-id of the stage this covers (§7), not the gate; for a delivery-stage record also name the work-log wave (e.g. S14a · W2 order API) -->
- **Context refs:** {{unit @ rev · context commit}}
- **Respondent / Acting role:** {{name · Dev}}   <!-- the member the cost is attributed to, for member-usage -->
- **Authority status:** n/a                   <!-- a cost record reports; it exercises no authority (§15) -->
- **Supersedes:** —
- **Source:** {{Claude transcript · session-id · start/end marker · provider-reported token counts | Antigravity transcript · conversation-id · created_at window · no token counts}} · stage-window attribution   <!-- host usage panel / pending; not billing data (§15.2) -->

## Agent compute

<!-- One row per segment `[session · model]`. A stage is a loop of many model calls; collect provider
     usage events after the segment's start marker and before the stage ends, with the cache split out. A
     new segment — an interrupted-and-resumed session, or a model change mid-stage — always carries a
     cold `cache_write`, which is recorded on its own row. **If neither transcript nor host usage panel
     is accessible, write the record anyway with `Open — pending` in all four columns — never skip it and
     never invent a number (§2.1).** A subagent's usage is its own row `[session · subagent · model]`;
     a fast-mode stretch (`usage.speed: "fast"`) is its own row marked `fast`. -->

| Segment | input | output | cache_write | cache_read | elapsed |
|---|---|---|---|---|---|
| {{[s1 · claude-opus-5]}} | {{128400}} | {{12050}} | {{96200}} | {{840600}} | {{42m}} |
| {{[s1 · subagent · claude-sonnet-5-5]}} | {{22100}} | {{3400}} | {{18800}} | {{96300}} | {{4m}} |
| {{[s2 · gemini-4-hydrogen-medium] — Antigravity: no per-response usage}} | {{Open — pending}} | {{Open — pending}} | {{Open — pending}} | {{Open — pending}} | {{18m}} |
| {{[s1 · claude-opus-5] — transcript and panel unavailable}} | {{Open — pending}} | {{Open — pending}} | {{Open — pending}} | {{Open — pending}} | {{Open — pending}} |

<!-- `elapsed` is the span from the first to the last timestamp the transcript holds inside the segment's
     window (Claude Code stamps every entry; Antigravity gives every step a `created_at`). It is
     wall-clock, so it includes waiting for a
     person. `Open — pending` when no transcript can be read; never estimated. -->

## Actual time

<!-- One table for the stage and the slice, the columns in this order. A slice record has both
     rows; a record of any other scope has the Stage row only. Times are wall-clock, so they include
     waiting for a person, and read from the transcripts' own timestamps, never estimated:
     `Open — pending` where no transcript can be read, and a sum with an `Open — pending` term is
     `Open — pending`.
     - **Stage:** this record. PIC the name in `Respondent / Acting role:`. Time the sum of the
       segments' `elapsed`.
     - **Slice:** PIC the Members in the `## Assignment` tables of the slice's `index.md` and
       `work-log.md`, comma-separated. Time the sum of the Stage-row time of every stage-cost record of this slice,
       this one included. -->

| Segment | PIC | Time |
|---|---|---|
| {{Stage S14a · W1 order API}} | {{Trần Văn A}} | {{42m}} |
| {{Slice SLICE-012}} | {{Trần Văn A, Lê Thị B}} | {{1h05m}} |

## Human gate

- **Gate:** {{Technical Done}} · **Review time:** {{15m — or Open — pending, until the reviewer records it}}

## Rework

- **Returns:** {{1}} · **Reason:** {{agent-fault | scope-change}}   <!-- tell agent-fault from scope-change apart; they cost the same and mean different things (§15.2) -->
