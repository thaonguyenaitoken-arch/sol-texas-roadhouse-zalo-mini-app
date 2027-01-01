# Event — {{what happened}}

<!-- Applicability: Core fallback. Any auditable action that is not an interaction, approval,
     exception, revocation, impact, activation, external-deployment, or claim record uses this
     generic append-only event (spec §15). Class: Record — field set only, no narration. Language:
     en. Examples: ID reservation conflict resolved, Git promotion
     completed, pin updated. Lives at
     `.aidlc/audit/events/{{yyyy-mm}}/EVT-000-{{slug}}.md`. Immutable. -->

- **ID:** {{EVT-0042}}
- **Timestamp:** {{2026-07-19T12-00-00Z}}
- **Scope:** {{project | WORK-ITEM | artifact}}
- **Context refs:** {{relevant IDs @ rev · commit SHA}}
- **Respondent / Acting role:** {{name · role — or "agent" for system actions}}
- **Authority status:** {{Valid | n/a}}   <!-- Valid when a named role acted, validated against team.md; n/a for a system action with no role behind it (spec §15) -->
- **Supersedes:** —

## Event

- **Type:** {{promotion-commit | id-conflict-resolved | pin-updated | …}}
- **Description:** {{exact, factual — one action, one event (§13.1)}}
- **Resulting commit / record:** {{SHA / linked record ID}}

<!-- One action → one commit referencing its record (§13.1). Records may be batched into a
     checkpoint commit, but an approval record is persisted before subsequent execution commits. -->
