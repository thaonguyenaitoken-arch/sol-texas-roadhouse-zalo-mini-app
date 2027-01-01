# Approval — {{gate}} · {{artifact/dossier}}

<!-- Applicability: Core. One immutable approval record per gate approval (spec §5, §15). Class:
     Record — append-only, field set only. Language: en. Lives at
     `.aidlc/audit/approvals/{{yyyy-mm}}/APPR-000-{{slug}}.md`. Committed separately without changing the
     reviewed blob. Holds its field set and nothing else: no narration of the review, no
     renumbering history (spec §15, conventions §2).

     Approval binds the BODY (§10.3) of the exact Git blob/content digest cited below, plus its
     exact parent revisions — not a branch or path (§5.3): it stands for every later revision
     whose body is byte-identical to the approved blob's body, and for no other. The header of the
     approved artifact — title, summary, control fields, `Status:`, `Approved:` — may change after
     approval without voiding it, because the header describes the body rather than being part of
     it.

     Small teams / no identity provider (spec §4.6): there is no separation-of-duties field and no
     authority floor. A person holding several roles approves as the role they were acting in —
     write that role on `Respondent / Acting role` and nothing else changes. Where no identity
     provider exists, write what is true rather than fabricating verification: Identity assurance
     status = `Unverified — no identity provider`; Assurance method = `recorded interactive
     approval (§4.6)`; Authenticated principal ID = the authenticated environment identity (e.g.
     the Git author string, which is attribution metadata, not identity assurance); Assurance
     evidence = the verbatim affirmative, quoted. Never write `Verified` because a field expects
     it — a fabricated assurance is worse than a recorded absence, and an `Unverified` identity
     assurance does not stop the work (§5.4). A later authority change does NOT retroactively invalidate a valid
     historical approval; revocation or correction creates a NEW record (§15). -->

- **ID:** {{APPR-0003}}
- **Timestamp:** {{2026-07-19T15-05-00Z}}
- **Scope:** {{Requirements gate · SLICE-012}}
- **Context refs:** {{context commit SHA}}
- **Respondent / Acting role:** {{name · PO/PM}}
- **Authority status:** {{Valid | Invalid | Unverified}}
- **Supersedes:** —

## Approved subject (exact — spec §5.3)

| Field | Value |
|---|---|
| Artifact / deliverable | {{REQ-01.md}} |
| Content digest (blob) | {{git blob SHA}} |
| Parent revisions | {{PRD-01 @ SHA · Project Charter @ SHA}} |
| Identity assurance status | {{Verified | Unverified — reason}} |
| Assurance method | {{authenticated Git-platform review / enterprise identity / signed record / recorded interactive approval (§4.6)}} |
| Authenticated principal ID | {{immutable principal ID}} |
| Assurance evidence | {{external reference or digest, or the verbatim affirmative}} |
| Verified at / by | {{timestamp · verifier identity}} |
| Interaction reference | {{INT-0007}} |
| Known deviations | {{OI-07 · OI-08 · INT-0031 — or "none declared"}} |

<!-- Repeats the Carried by IDs of the gate request's deviation table. An approval binds the body
     as presented (§5.3); this line records what the approver knew differed from it. -->

## Promotion authorised (if drafts present — §5.3, §13.2)

- **Promotes drafts:** {{list drafts/… blobs → canonical paths — or "none"}}
- **Promotion commit:** {{SHA once committed}} <!-- promoted blobs must be byte-identical to approved drafts -->
- **Claims released:** {{CLAIM-00x — or "none"}}

**Consumers marked `Impacted`** (§12 propagation, run in this same promotion commit — one row
per artifact whose `Parents:` cited this artifact at an earlier approval, and, for a rules
file, per document citing a changed `BR-NN` or `SR-NN` (spec §10.3); fixed four-column table,
same shape as `interaction.md` § Resulting actions):

| Artifact | What the decision changes there | How | Reference |
|---|---|---|---|
| {{consumer file, e.g. `contracts/CTR-01.md`}} | {{e.g. Freshness: Impacted (IMP-00x)}} | {{header edit}} | {{IMP-00x}} |
| {{further approved consumer}} | {{Freshness: Impacted (IMP-00x)}} | {{header edit; open-items.md row added, `Open — pending` its approver}} | {{IMP-00x · open-items.md row {{NN}}}} |
