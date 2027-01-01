# Claim — {{work item or canonical artifact}}

<!-- Applicability: Triggered whenever a work item changes an existing approved non-BA canonical
     artifact, including Slice in-place edits and other kinds' copy-on-write (spec §13.2), and in
     distributed multi-user operation for the work item itself (spec §9.4). A brand-new artifact
     needs no claim. Class: Record — field set only, no narration, complete in the commit that
     writes it (spec §15). Language: en.
     Lives at `.aidlc/audit/events/{{yyyy-mm}}/CLAIM-NNN-{{slug}}.md`.
     A claim is a renewable lease (spec §13.5) kept as a chain of records: the record that
     acquires it, then one new record for each renewal, handoff, stale recovery, promotion, or
     release, each naming the one before in `Supersedes:`. A record is never edited; the newest
     record of the chain says where the claim stands. One active claim per artifact: a second work
     item sees `held by {work item}`. Expiry never permits silent theft; multi-claim acquisition is
     ordered and all-or-none (§13.5). `.aidlc/me.md` local caches are never shared context
     (§9.3, §9.4). -->

- **ID:** {{CLAIM-005}}
- **Timestamp:** {{2026-07-19T10-40-00Z}}
- **Scope:** {{HOTFIX-011}}
- **Context refs:** {{claimed artifact @ base rev — or the dossier, for a work-item claim}}
- **Respondent / Acting role:** {{name · SA}}
- **Authority status:** {{Valid | Invalid | Unverified}}
- **Supersedes:** {{— for the acquiring record · or the previous record of this chain, CLAIM-NNN}}

## Claim

| Field | Value |
|---|---|
| Event | {{Acquired · Renewed · Handed off · Recovered · Promoted · Released}} |
| Claims | {{contracts/order-contract.md (CTR-01) — or, for a work-item claim, the dossier `delivery/slices/SLICE-012/`}} |
| Base revision claimed | {{blob SHA — or the Hub commit, for a work-item claim}} |
| Dossier / draft path | `delivery/hotfixes/HOTFIX-011/drafts/order-contract.md` — or, for a Slice that edits in place, the canonical path itself |
| Affected component branches | {{`components/order-svc` · `feature/SLICE-012-title` @ main SHA — or —}} |
| Held by (work item) | {{HOTFIX-011}} |
| Holder / agent session | {{authenticated user · acting role · adapter · session ID}} |
| Lease expires | {{timestamp}} |
| Recovery policy / authority | {{policy ref · required role}} |
| Handed off to | {{name · acting role — only on a Handed off event · or —}} |
| Promotion / release | {{APPR-NN promotion commit — only on a Promoted or Released event · or —}} |
| Stale recovery evidence | {{the expiry proof and unpublished-work check — only on a Recovered event · or —}} |

<!-- For copy-on-write kinds: Promoted (gate approval → atomic promotion commit, claim released)
     or Released without promotion (Request Changes keeps the claim and the draft, so no record is
     written; cancelling the work item releases the claim and keeps the draft under its cancelled
     status). A Slice edits in place under the claim; the owning gate approval releases it without
     a draft copy (§13.2). -->
