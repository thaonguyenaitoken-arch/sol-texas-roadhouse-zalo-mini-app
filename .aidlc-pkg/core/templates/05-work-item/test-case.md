# Test cases — {{SLICE-012}}

<!-- Template guidance, never copied into the artifact: Core for every delivery work item —
     Slice, Hotfix (spec §11.4). Class: Work record. Language: en. Lives at
     `delivery/{{slices|hotfixes}}/{{ID}}/test-case.md`.
     Technical Done → Tech Lead approves this body together with verification.md (§5.3).
     TC-NN IDs are reserved through registry.md (§13.4). The file moves with its dossier on archive.
     This file states what each case checks. Results observed when a case runs are recorded in
     verification.md, never here. -->

> {{What this work item verifies · which cases wait for review or a run · next gate and authority.}}

- **Type:** test-case
- **Readers:** QA · Dev · Tech Lead
- **Scope / Stage:** {{SLICE-012}} · Technical Done
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-001 @ APPR-00 · US-07 @ APPR-00 · MET-01 @ APPR-00 · design.md @ APPR-00}}
- **Supersedes:** —
- **Decisions:** {{ADR-00x · INT-00 (QA review) — or None}}
- **Verified against:** {{Hub commit SHA · component revision — or Open — pending run}}
- **Approved:** {{APPR-00 · YYYY-MM-DD — or —}}

## Test cases

<!-- Which types to write: only the types `design.md` § Types applied marks `yes`, which the
     Tech Lead (SA by impact) approved at Technical Design. That table is drawn from
     `quality-policy.md` § Test types, which also names each type's Owner. A type not applicable
     there gets no case and no body here; adding a type revises design.md first.

     Every case, e2e included: one `### TC-NN — <short title>`, the common head, the body for its
     Type, the common foot. Delete the body blocks of the types this work item does not use. TC-NN
     is the registry ID (§13.4).

     Derive cases from each covered `REQ-NN` acceptance criterion and the covered story or use
     case: the main flow and the edge and error paths, one path per case. A case cites its source
     by ID; it does not copy the requirement's Description, business rule, or UI/UX table. A case
     for a metric spec cites `MET-NN VC-NN-NN` and has Type `data-reconciliation`. A case a policy
     trigger brings in (security, regression) cites the criterion whose behaviour it protects, or an
     `NFR-NN` — never quality-policy.md itself; with nothing to cite, it is an Open item. An operations
     runbook or a design is never cited: a behaviour only it states waits for an NFR-NN or a requirement.

     Owner QA (by default e2e): the case carries a `Status` row after its head. The agent writes
     `Draft` and, when it hands the cases to the reviewer, `Submitted`; it never writes `Approved`
     itself. `Approved · vN (INT-NN)` is written from the reviewer's answer, recorded as an
     interaction record (`INT-NN`, Kind: decision) naming the reviewer and acting role (§4.6) — the
     QA holder in team.md, else the Tech Lead; vN counts the approved versions of the case. A case
     review is not a gate: an Unverified answer still approves it, written
     `Approved · vN (INT-NN, Unverified)`; only Invalid leaves it Submitted. Owner Dev: no review
     status; the Tech Lead approves the case with this body at Technical Done.

     Status is a table row, never a `- **Status:**` bullet, so it cannot be read as this file's
     header control field. -->

### TC-46 — {{insufficient margin is rejected}}

- **Verifies:** {{BR-003 · REQ-001 AC-2}}
- **Type:** {{unit}}            <!-- unit | integration | contract | e2e | security | regression | data-reconciliation -->
- **Owner:** {{Dev}}            <!-- Dev | QA — from quality-policy.md § Test types -->
- **Priority:** {{P1}}          <!-- P1 blocks release · P2 important · P3 nice to have -->
- **Preconditions:** {{MarginPolicy isolated; repository and FIX gateway mocked}}
- **Test data / fixture:** {{buyingPower=0 · order {BUY, VNM, 100} — never production data}}
- **Environment:** {{unit runner}}

**unit — Arrange · Act · Assert**

- **Arrange:** {{OrderService(repo=mock, fix=mock); buyingPower=0}}
- **Act:** {{orderService.place(BUY, VNM, 100)}}
- **Assert:**
  - {{raises MarginError MARGIN_INSUFFICIENT (422)}}
  - {{fixGateway.submit called 0 times}}
  - {{repo.save called 0 times}}

- **Pass criteria:** {{all three assertions hold}}
- **Postconditions / Cleanup:** {{none — no state outside the test}}

### TC-47 — {{a replayed order is not submitted twice}}

- **Verifies:** {{REQ-001 AC-3}}
- **Type:** {{integration}}
- **Owner:** {{Dev}}
- **Priority:** {{P2}}
- **Preconditions:** {{test DB seeded; order clientOrderId=X exists PENDING}}
- **Test data / fixture:** {{fixture `orders-pending`}}
- **Environment:** {{CI · DB test container}}

**integration — steps through the real layers**

| # | Step | Expected |
|---|---|---|
| 1 | {{POST /orders with X a second time}} | {{controller routes to the service}} |
| 2 | {{service checks for a duplicate}} | {{the existing order is found}} |
| 3 | {{response returned}} | {{409 with the prior order}} |
| 4 | {{read the DB}} | {{order count unchanged}} |

- **Pass criteria:** {{409, no duplicate, no second FIX submit}}
- **Postconditions / Cleanup:** {{test container discarded}}

### TC-49 — {{order-api honours its contract}}

- **Verifies:** {{CTR-01}}
- **Type:** {{contract}}
- **Owner:** {{Dev}}
- **Priority:** {{P1}}
- **Preconditions:** {{consumer pact published}}
- **Test data / fixture:** {{pact `web-order-svc`}}
- **Environment:** {{CI}}

**contract — interactions**

- **Consumer:** {{web}} · **Provider:** {{order-svc}} · **Contract:** {{CTR-01 @ rev}}

| Interaction | Request | Expected response | Matching |
|---|---|---|---|
| {{order accepted}} | {{POST /orders {VNM,100,BUY}}} | {{201 {orderId, status: PENDING}}} | {{orderId by type}} |

- **Backward compatibility:** {{no field removed or retyped}}
- **Pass criteria:** {{the provider replay matches every field the consumer declares}}
- **Postconditions / Cleanup:** {{none}}

### TC-48 — {{a BUY order is placed from the order screen}}

- **Verifies:** {{US-07 · REQ-001 AC-1}}
- **Type:** e2e
- **Owner:** {{QA}}
- **Priority:** {{P1}}
- **Preconditions:** {{user_std can log in; the account has buying power for 100 VNM}}
- **Test data / fixture:** {{fixture `logged_in_client` — never a hard-coded account}}
- **Environment:** {{staging · web}}

| Field | Value |
|---|---|
| Status | {{Draft \| Submitted \| Approved · v1 (INT-00)}} |

**e2e — steps through the user interface**

| # | Step | Expected |
|---|---|---|
| 1 | {{log in as user_std}} | {{the order screen opens}} |
| 2 | {{choose VNM, 100, press ĐẶT LỆNH and confirm}} | {{the success banner shows}} |
| 3 | {{open the order book}} | {{the order is listed as PENDING}} |

- **Pass criteria:** {{order PENDING in the order book; no buying power → SKIP with the reason, not a failure}}
- **Postconditions / Cleanup:** {{cancel the PENDING order}}

### TC-50 — {{another account's orders are not readable}}

- **Verifies:** {{NFR-03 · REQ-001 AC-4}}
- **Type:** {{security}}
- **Owner:** {{Dev}}
- **Priority:** {{P1}}
- **Preconditions:** {{accounts A and B; logged in as A}}
- **Test data / fixture:** {{fixture `two-accounts`}}
- **Environment:** {{CI}}

**security — attack vectors**

| Vector | Malicious input | Expected block | Risk |
|---|---|---|---|
| {{IDOR on the order book}} | {{GET /orders/{B's id}}} | {{403, no data of B}} | {{High}} |
| {{missing authorization}} | {{POST /orders without a token}} | {{401, no order created}} | {{High}} |

- **Pass criteria:** {{every vector blocked with the expected code; nothing leaks}}
- **Postconditions / Cleanup:** {{none}}

### TC-51 — {{SELL behaviour is unchanged}}

- **Verifies:** {{SLICE-009 SELL behaviour}}
- **Type:** {{regression}}
- **Owner:** {{Dev}}
- **Priority:** {{P2}}
- **Preconditions:** {{baseline result of TC-32 recorded before this change}}
- **Test data / fixture:** {{as TC-32}}
- **Environment:** {{CI}}

**regression — the original case**

- **Original case:** {{TC-32 (SELL order)}}
- **Assert:** {{TC-32 re-run; result equals its baseline}}

- **Pass criteria:** {{TC-32 passes with unchanged behaviour and response}}
- **Postconditions / Cleanup:** {{as TC-32}}

### TC-52 — {{daily turnover equals the source checksum}}

- **Verifies:** {{MET-01 VC-01-01}}
- **Type:** {{data-reconciliation}}
- **Owner:** {{Dev}}
- **Priority:** {{P1}}
- **Preconditions:** {{source table loaded for period P}}
- **Test data / fixture:** {{period P · UAT-safe data}}
- **Environment:** {{CI · warehouse test schema}}

**data-reconciliation — the validation check**

- **Check:** {{MET-01 VC-01-01 — total equals the source checksum}}
- **SQL test:** {{components/dwh/tests/met_01_vc_01.sql}}

- **Pass criteria:** {{difference = 0}}
- **Postconditions / Cleanup:** {{none}}

## Coverage and open items

- **Acceptance coverage:** {{each covered REQ/US/UC criterion and MET validation check → TC-NN; unmapped ones stay Open}}
- **Types covered:** {{each type `yes` in design.md § Types applied → TC-NN; a type with no case is Open}}
- **Open items:** {{Open — pending {role} — or None}}
