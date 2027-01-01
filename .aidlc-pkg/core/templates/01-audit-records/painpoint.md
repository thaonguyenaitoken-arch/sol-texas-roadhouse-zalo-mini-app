# Painpoint — {{one line: what following AI-DLC cost, in plain words}}

<!-- Applicability: Core. One record per painpoint — a moment where following AI-DLC cost a role
     something measurable and the cause traces to AI-DLC text, structure, or a tool it demands
     (spec §15.1). A problem in the project's own data is not a painpoint. Written only when a
     person asks for it ("ghi painpoint", "record this as a painpoint"); the agent drafts it from
     what just happened, shows it, and writes it once confirmed. Class: Record — written once,
     never edited; only `Occurrences:` may gain a line. Language: the reporter's (§11.11). Holds its
     field set and nothing else, and cites rather than quotes (§15). Lives at `.aidlc/audit/feedback/{{yyyy-mm}}/PP-0000-{{slug}}.md`, the month of
     `Timestamp:`; the `PP` ID is reserved in registry.md before this file cites it (§13.4).
     Never blocks work: written at the end of the task, mentioned in one chat line.

     Privacy: the Hub is private, so project context may appear here. Anything sent upstream as an
     issue carries the AI-DLC text and a paraphrase only — no customer name, no data, no screenshot,
     no credential — and the person approves the exact body first (§15.1). -->

- **ID:** {{PP-0001}}
- **Timestamp:** {{2026-09-16T08-40-00Z}}   <!-- no colons (§17.4) -->
- **Package version:** {{1.0.0}}
- **Reporter · Acting role:** {{name · BA}}
- **Stage / skill:** {{Technical Design · aidlc-next}}
- **Trigger:** ad hoc
- **Source:** {{session 2026-09-16 turn 14 | hub-commit abc1234 | project-hub/…/file.md:line}}
- **Recurrence of:** {{PP-0000 · or —}}
- **Authority status:** n/a   <!-- a painpoint reports; it exercises no authority (spec §15) -->
- **Upstream:** {{none | issue #N | reopened #N | commented #N | declined}}

## AI-DLC text involved

{{Verbatim quote of the rule, skill, template, or specification line the role was following, with
its path and section — or `none — gap` when no text addresses the situation, and the search that
found nothing.}}

## What happened

{{Three to six sentences, present tense, for someone who was not in the session: what the role
tried, what AI-DLC told it to do, and where it stalled, guessed, asked a person, or produced
something that later had to be corrected. Name files by path.}}

## Cost

- **Extra turns:** {{3 · or UNDETERMINED}}   <!-- a count that was measured; never 0 by default -->
- **Wrong artifact committed:** {{no · or path @ SHA}}
- **Human unblocked:** {{no · or who stepped in, and what they had to answer or fix}}
- **Occurrences:** {{session or commit ids, one per line — this list may grow}}

## Suggested fix

{{One line, optional: what AI-DLC text or shape would have prevented this. A suggestion is not a
decision; the AI-DLC team derives the class and severity from the facts above (§15.1).}}
