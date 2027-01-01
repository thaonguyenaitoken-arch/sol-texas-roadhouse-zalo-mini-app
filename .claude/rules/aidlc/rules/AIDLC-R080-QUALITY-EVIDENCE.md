# AIDLC-R080-QUALITY-EVIDENCE

Canonical source: §5.3.
Load level: always.
The canonical core and approved plan remain authoritative.

## §5.3 — excerpt from the canonical spec

Approval binds an exact Git blob plus its exact parent revisions — never a branch, HEAD, or path — and is committed without changing the reviewed blob. `state.md` and `artifact-index.md` derive status from approval records.

Approval binds the **body** (§10.3): it stands for any later revision whose body is byte-identical, and no other. Header changes (title, summary, control fields, status, approval references) do not void it. To show an approval still stands, the agent extracts the body from the approved blob and from the current file and compares them. `next` does this before relying on an approved document, `status` shows a difference to the owning role, and `check` reports it with its commits (§8.2–§8.4). Where header and body disagree, the body wins.

When the approved deliverable includes drafts of non-BA canonical artifacts (§13.2), the approval also authorizes one **promotion commit** that applies the approved draft blobs, byte-identical, to their canonical paths, cites the approval, and releases the claims; any byte difference voids it. A Hotfix's BA documents are approved in its dossier's `requirements/` and never promoted; a Slice's are edited and approved in place (§13.2).

Automated evidence is required, policy-waivable, verified pre-existing, or Not Applicable. Safety, integrity, critical security, contract compatibility, build, required migration, and required recovery checks are never bypassed. A waivable failure is valid only when `quality-policy.md` permits it and an immutable exception record holds evidence, impact, alternative verification, authority, expiry, and remediation reference; for a failing test case the authority is the Tech Lead (§4.4). The agent never offers a generic `Continue anyway`.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
