# Interaction — {{short question summary}}

<!-- Applicability: Core. One record per actionable agent question + user answer, or per gate
     request (spec §15). Actionable = the answer affects a decision, approval, clarification,
     workflow, state, or action. A question addressed to a role, an onboarding answer, a
     delegation, a role declaration, and a gate request are all interaction records — none has a
     folder of its own. Class: Record — append-only; open from the commit that asks until the
     answer is written into it, once. Language: respondent — the respondent's language (§11.11).
     Lives at `.aidlc/audit/interactions/{{yyyy-mm}}/INT-000-{{slug}}.md` — the month of
     `Timestamp:`. Never edited after completion; a correction is a new record with `Supersedes`. Holds its field set and nothing else — no
     account of the session, no renumbering history (§15, conventions §2). -->

- **ID:** {{INT-0007}}
- **Timestamp:** {{2026-07-19T09-42-00Z}}   <!-- no colons (§17.4) -->
- **Scope:** {{project | SLICE-012 | CTR-01}}
- **Context refs:** {{REQ-004 @ rev · context commit SHA}}
- **Respondent / Acting role:** {{name · SA}}
- **Authority status:** {{Pending | Valid | Invalid | Unverified}} <!-- Pending while Status is Open: the authority has not been exercised yet (spec §15). The other three are written with the answer, validated against team.md -->
- **Status:** {{Open | Answered | Withdrawn}}
- **Kind:** {{question | decision | onboarding | delegation | role-declaration | gate-request}}
- **Supersedes:** —

## Waiting outside the team

<!-- Present only when the question is addressed to a team, platform owner, or system that team.md
     does not name (spec §9.2, §15). Omit the whole section otherwise. The respondent above is the
     team.md role who brings the answer in; the outside party is recorded here and holds no
     authority. -->

- **Owner outside the team:** {{Foundation · or: IAM platform}}
- **Channel:** {{chat thread · email · ticket · meeting}}
- **Sent on:** {{2026-09-03}}   <!-- append further dates while Open; never after Answered -->
- **Needed by:** {{2026-09-20 · SRE Handoff Acceptance · SLICE-012}}
- **External reference:** {{ticket or thread id · or —}}

<!-- Written for the person who answers, who has not seen the agent's working or the conversation
     (spec §15). The title above says in plain words what needs deciding. The chat message or host
     prompt that asks this question carries the same text — never a bare one-liner. Explain every
     ID, abbreviation, and term where it first appears. Write in the respondent's language (§11.11).
     Test: someone who opens only this record weeks later can tell what was asked, why, and why the
     answer made sense. -->

## Context

{{Three to eight sentences: what is being worked on; what was found, and where (cite the file or
source); why a person is needed now rather than the agent deciding; what waits on the answer, and
what carries on without it.}}

## Question

{{One decision, in one sentence, answerable by choosing an option below.}}

## Options shown

1. {{Option A — what it means in practice · what follows from it (cost, risk, what else changes)}}
2. {{Option B — what it means in practice · what follows from it}}

## Agent recommendation

<!-- When the evidence does not let the agent recommend, it asks permission to research current
     best practice before writing the options — generic search terms only, no project data (§15).
     Cite what was found; external practice informs and never outranks the project's constraints.
     Declined or offline: say the recommendation is uncertain, and do not pretend to a preference. -->

- **Recommendation:** {{option N — or: none, uncertain because …}}
- **Rationale:** {{why. A recommendation is not a decision (§2.1).}}
- **Rests on:** {{project evidence: file · section | external research, with permission: source ·
  title · date | neither}}

## Answer

<!-- Written ONCE, when Status moves Open → Answered: respondent, acting role, time, and the
     exact words. From that point the record is complete and immutable — a later correction is a
     NEW record with `Supersedes`, never an edit here. While Status is Open, this section and
     "Resulting actions" below are absent, not stubbed. -->

- **Respondent:** {{name}} · **Acting role:** {{role}} · **At:** {{2026-07-19T09-50-00Z}}
- **Exact answer:** {{free text, verbatim, as given}}

## Resulting actions

<!-- Written once, when Status moves Open → Answered (spec §15, §8.4). Fixed
     four-column table — the one place the person who decided sees what their decision moved.
     One row per artifact the bounded pass (§15) touched, whichever of the three outcomes: applied
     directly (a header field, an open-items row, a derived view, or a draft already under the
     deciding work item's own claim); prepared as a draft under claim with a gate request queued
     (an approved body the answer changes); or reported only, because another work item's claim
     holds it — cite the open-items row that names it. -->

| Artifact | What the decision changes there | How | Reference |
|---|---|---|---|
| {{open-items.md row {{NN}}}} | {{e.g. status set to Closed}} | {{applied directly}} | {{—}} |
| {{an approved living document whose body the answer changes, e.g. `US-41` tc13}} | {{e.g. sort behaviour sentence removed; cites `CTR-01 §4.3`}} | {{prepared as draft under `CLAIM-NN`; gate request queued}} | {{INT-00x · CLAIM-NN}} |
| {{an artifact held by another work item's claim, e.g. `delivery/slices/SLICE-041/design.md`}} | {{e.g. client-side sort paragraph}} | {{not moved — held by `CLAIM-NN` ({{WORK-ITEM}}); row added}} | {{open-items.md row {{NN}}}} |
| {{further consumers found in the pass}} | {{headers only}} | {{`Freshness: Impacted ({{this record's ID}})`}} | {{—}} |

## Gate request fields

<!-- Present only when Kind = gate-request — the package a gate authority reads before deciding
     (spec §15). Omit this whole section for every other Kind; do not leave it as an empty
     heading. -->

- **Gate:** {{e.g. Technical Done → Tech Lead}}
- **Exact revisions presented:** {{artifact @ blob SHA · every parent @ rev cited}}
- **Plain-language statement of what is being approved:** {{one paragraph, no jargon, that lets
  the approver decide without opening every linked file}}   <!-- quotes no claim about live
  behaviour (an endpoint answering, a port open, a test passing) from a document's prose: re-measure
  it now and cite evidence and date, or leave it out — the approval freezes this text (spec §15) -->
- **Prepared by:** {{name · role — who directed the drafting and the role they held doing it; may
  differ from the deciding authority (§4.6)}}
- **Preceded the gate:** {{no · or: prototype at design/mockups/ since 2026-07-30 (commit
  abc1234); Stage 6 outputs in delivery/slices/SLICE-01/ since 2026-08-12}}

**Known deviations presented** (omit the table when none)

| # | Where (artifact · section) | Differs from | Disposition | Carried by |
|---|---|---|---|---|
| 1 | {{uiux-spec.md § Screen: Đơn hàng}} | {{design/mockups/order.html — field list}} | {{other side conforms · new work item · revise before approval}} | {{OI-07 · SLICE-044 · — (revised)}} |

<!-- At the request the Disposition cell carries the agent's proposal and reads as exactly one of
     the three values; the approval records the one decided. "Pending this gate" is not a
     disposition — it is the question (spec §5). -->

<!-- Disposition is one of three. other side conforms — the artifact is right; the row's Carried
     by is an open item pending the other side's owner. new work item — the difference is scope;
     Carried by is the Slice opened with this approval. revise before approval — the
     artifact is wrong; fix and re-present, and the row is gone by the time the approval is
     written. A row with Carried by empty at approval is DEVIATION_UNTRACKED. -->

<!-- The decision itself is the approval record (`APPR-NN`, approval.md), which cites this
     request; this record never states an approval outcome on its own. An Invalid or Unverified
     answer stays visible but CANNOT transition gated state (§15). If authority cannot be
     validated, keep the affected gate blocked. This record holds no account of the session:
     it is the question, the options, the recommendation, and the one answer — nothing about how
     the conversation went. -->
