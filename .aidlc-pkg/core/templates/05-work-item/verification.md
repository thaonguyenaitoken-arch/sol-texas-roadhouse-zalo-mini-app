# Technical Done — {{SLICE-012}}

<!-- Applicability: Core at Technical Done (spec §11.4; stage S14c, §7). Class: Work record. Language: en.
     Lives at `delivery/{{slices|hotfixes}}/{{ID}}/verification.md`. The central evidence file and
     the Technical Done package. The test cases are in `test-case.md`; this file records the
     commands run and the results **actually observed** when each one ran — never execution
     evidence that was not observed (§4.4) — and references Git/CI truth (SHAs, PR checks, pipeline
     runs) rather than duplicating it. Gate: Technical Done → Tech Lead (§5.1). -->

> {{What was verified · pass/open state of the evidence and the DoD checklist · the next human
> gate and who acts.}}

- **ID:** {{VER-SLICE-012}}
- **Type:** verification
- **Readers:** SA · Tech Lead · Dev
- **Scope / Stage:** {{components/order-svc}} · S14c Verification (Technical Done package)
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{design.md @ APPR-00 · code.md @ head SHA}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA · component head SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Commands run and observed results

- **Test-case file:** {{test-case.md @ reviewed blob}}

One row per `TC-NN` of `test-case.md`, plus the suite-level checks (build, lint, coverage).

| Test case | Type | Owner | Command / procedure | Where / revision | Observed result | Evidence ref |
|---|---|---|---|---|---|---|
| {{[TC-46](test-case.md)}} | {{unit}} | {{Dev}} | {{npm test -- margin}} | {{CI · SHA}} | {{Open — pending run}} | {{CI run URL / job id}} |
| {{[TC-49](test-case.md)}} | {{contract}} | {{Dev}} | {{contract verify order-api}} | {{CI · SHA}} | {{Open — pending run}} | {{run id}} |
| {{[TC-48](test-case.md)}} | {{e2e}} | {{QA}} | {{npx playwright test order-buy}} | {{staging · SHA}} | {{Open — pending Dev completed}} | {{report URL / screenshot path}} |
| {{—}} | {{build}} | {{Dev}} | {{build}} | {{CI · SHA}} | {{Open — pending run}} | {{artifact/image digest}} |

<!-- Observed result is one of `Pass | Fail | Fail — <what was seen> (BUG-NN) | Excepted EXC-NN |
     Open — pending <role or step>` (`run`, `Dev completed`, `QA review`). Never write a
     pass/fail you did not observe. `Excepted` needs an `EXC-NN` whose respondent is the Tech Lead
     and whose type `quality-policy.md` § Test types marks Waivable; any other `Fail` is fixed.
     Point to the CI/Git record; do not paste full logs or re-state the SHA inventory here.

     Dev completed: every Dev-owned row `Pass` and the Dev says the work is done. Record it in
     work-log.md; `status qa` then lists this work item as ready to test. QA-owned cases get test
     code only after Dev completed and only once `Approved` in test-case.md. -->

## Screenshots

<!-- Only where a screenshot is the evidence — a UI behaviour a log cannot show. Files live in `design/media/`
     (a Slice has no `media/` of its own; a Hotfix keeps the dossier's `media/`),
     named with the work-item ID, with synthetic or masked data, and each row says what it proves (spec
     §11.11). A screenshot is never the approval subject; it evidences a result stated in text. -->

| What it proves | File | Captured from | Text alternative |
|---|---|---|---|
| {{AC-2 — margin rejection message}} | `design/media/{{SLICE-012-ac2-margin-reject}}.png` | {{commit SHA · UAT · date}} | {{order form showing the margin rejection banner}} |

## Conformance checks

- **Acceptance criteria:** {{each covered AC → met | Open — pending run, with TC-NN}}
- **Test types:** {{each type `yes` in design.md § Types applied → its TC-NN rows above — or Open}}
- **Contract compatibility:** {{CTR-01 — compatible | breaking (triggers Architecture/Integration)}}
- **Mandatory blocking checks (§5.3):** {{safety · integrity · security · build — pass | Open}}

## Coverage

- **Changed-code coverage:** {{observed % vs target from quality-policy.md — or Open — pending run}}

## Residual risk & gaps

- **Known gaps:** {{untested path · Not-Applicable type — or "none"}}
- **Waivers:** {{EXC-NN if any policy-waivable failure — must reference an exception record}}
- **Residual risk:** {{statement for the approver — or "none material"}}

## Documentation impact

Lists this dossier's impact rows — every consumer the change reaches, design documents included,
not only handoff documents (a contract, a data model, another dossier's `design.md` are consumers
too, and each already carries `Freshness: Impacted (IMP-NN)` in its own header per §12). An
impacted consumer is **updated before Done** — for a Slice, in place at its canonical path with a
claim for non-BA artifacts; for a Hotfix, through the §13.2 mirror or claim → draft → gate model.
A header-only update keeps an unchanged body approval. At release activation every consumer is
re-verified against the released composition and UAT behavior. This is a checklist, not the
documents themselves — updates land at each document's canonical path.

| Consumer artifact | Impacted? | Updated? | IMP record |
|---|---|---|---|
| {{contracts/CTR-01.md}} | {{yes — new field}} | {{Open — pending}} | {{IMP-00x}} |
| {{design/data-model.md}} | {{no}} | {{—}} | {{—}} |
| {{delivery/slices/SLICE-014/design.md}} | {{yes — must adopt field}} | {{Open — pending}} | {{IMP-00x}} |
| Operations runbook (deploy, monitoring, troubleshooting, recovery) | {{yes — new alert}} | {{Open — pending}} | {{IMP-00x}} |
| Release notes | {{yes}} | {{Open — pending}} | {{IMP-00x}} |

<!-- "Impacted? yes" + "Updated? Open — pending" blocks Technical Done until resolved, whatever
     the consumer's kind. A genuinely unaffected artifact is "no"; a type that does not apply to
     this product is "Not Applicable" with the reason — neither is stubbed (§11.8). -->

- **Documentation impact clean:** {{yes | Open — pending — no impacted document left un-updated}}

## Definition of Done

The **project baseline** — evidence classes, waivable failures, coverage targets, and the
reusable DoD rubric — lives in `quality-policy.md`; this section tailors it to this work item and
is not a second source of policy. A box cannot be checked on an unverified assumption or a
fabricated result (§2.1, §2.2).

- [ ] Control fields valid on every dossier artifact; `Freshness` accurate
- [ ] All `Parents` resolve (no orphan IDs); no `Impacted` parent left unreconciled
- [ ] No fabricated values — every unknown is `Open — pending {role}` (no unresolved `TBD`/`{{...}}`)
- [ ] Acceptance criteria met for every covered story; each AC, and each validation check of a parent `MET-NN`, traced to a TC-NN in `test-case.md`
- [ ] Every `TC-NN` in `test-case.md` has a row above reading `Pass`, or `Excepted EXC-NN` with the Tech Lead as respondent; QA-owned cases were `Approved` before their test code was generated
- [ ] Automated tests authored **and executed by the agent**; results recorded above
- [ ] Documentation impact clean above — no impacted required doc un-updated
- [ ] Mandatory blocking checks pass; any policy-waivable failure has an `EXC-NN` exception record

<!-- This checklist mirrors the project rubric in quality-policy.md §"Definition-of-Done rubric".
     Add work-item-specific rows only; do not restate or weaken the project policy here. -->

<!-- The decision is the approval record (`APPR-NN`): it holds the verbatim affirmative, identity,
     acting role and time, and the header `Approved:` names it. Never write it in the body: the
     approval binds the body, so writing it there voids it (spec §5.3, §10.3). -->
