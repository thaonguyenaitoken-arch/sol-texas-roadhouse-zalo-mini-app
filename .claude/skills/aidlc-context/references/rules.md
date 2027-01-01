# Rules: business rules, system rules, reconciliation, decision cards

## Contents

0. Finding rules
1. BR or SR — the test
2. Business rules table
3. System rule block (DMN)
4. Chains, inputs, hit policies
5. Splitting, merging, retiring
6. Reconciliation, confidence, OPEN, decision cards

## 0. Finding rules

Find the domain's rules from its business, not from a document's list of rules or from the code: a
"BR-xxx" in a requirements document and an `if` in code are evidence for an answer, never the list. A document's
label is no authority. Once the domain's code, data model and flows are read, look through the six
lenses below. Skip a lens that does not apply to the domain; build no table of lenses.

| Lens | Ask | Clues in |
|---|---|---|
| Structure and ownership | Who owns what; how many per customer, account or product; what must be unique | data model, relations, keys |
| Eligibility and time | Who, which product or channel may use it and which may not; business hours, calendar, value date | filters, guards, schedules, product checks |
| Behavior and exceptions | When an action is allowed or forbidden; what happens when nothing matches, on cancel, reversal, dispute | state changes, gateways, Ops flows |
| Amounts, limits and priority | How an amount, interest, tax or fee is computed; which threshold; which source, bank or product first | formulas, limit tables, ordering |
| Controls | Who approves when money, rights or personal data change; is the maker someone else than the approver; is the actor recorded | Ops screens, approval tables, alerts |
| Compliance and commitments | Laws, restricted lists, legal signatures, notices the customer must get | blacklists, tax, signing, customer emails |

Ask only about objects a business owner names (customer, account, virtual account, order), not
about technical tables. A candidate becomes a rule only with evidence: a document, code, config, an
owner's answer. With none, write a `⚠ OPEN-n` only when the answer changes who gets money, how much,
or whether something is allowed; otherwise drop it.

## 1. BR or SR — the test

Two questions, asked apart: **what** the rule is (1a, 1b) and **what backs it** (1c). A missing
document never turns a BR into an SR, and a document calling a sentence "BR" never makes it one.

**1a. Take the mechanism out.** Rewrite the rule with a person, money or a contract party as subject
(customer, the company, Ops, a bank as counterparty) and a business outcome as verb (may, may not,
must, at most, is credited, is returned). Take out the names of systems, jobs and screens,
messages, retries, timeouts, error codes, duplicate keys and system replies (rejects the request,
returns a code, answers the bank "success", writes a log). Keep business concepts that exist only
digitally (virtual account, digital signature, eKYC). Replace a config key by its running value, or
by "the level <owner> sets" — never drop it.

- Nothing is left → **SR**; or not a rule at all when it is a field format, an error code or a null
  check.
- What is left says nothing ("auto or manual, by config") → no policy yet: keep the SR, and write a
  `⚠ OPEN-n` for the criterion when it matters to the business.
- What is left is steps someone takes (Ops checks the statement, then…) → a process: it goes in a
  flow, not in a rule.
- A constraint on customer, money or contract is left → go to 1b. What you took out is an SR,
  `Implements:` that BR when 1b says BR.

**1b. Ask who decides to change it.** If the company wanted to change this constraint tomorrow,
whose decision would it be?

- A business owner, Product, Treasury, Operations, Legal or Compliance, a law or a contract → **BR**.
- System architecture, a batch window, a partner's technical limit (a field length, a payment
  network's ceiling), a screen or message choice → **SR**, also when it reads as plain business
  words. A stricter rule a business owner sets on top of a technical limit is a BR.

These tie-breaks take precedence over the two lists of 1b — the same in the copy for a change's requirements (the
guidance of the `02-discovery-requirements/business-rules.md` template), except the last bullet
(there the BA is asked where the store opens an OPEN):

- A business owner choosing among technical options (retry or not, which batch, which network or medium carries it)
  → **SR**, unless the choice changes who gets money, how much, or whether something is allowed.
- A format, prefix or protocol agreed with a partner (a virtual-account prefix, a file layout)
  → **SR**, kept with the partner's Contract; a stricter choice the business sets on top is a BR.
- The customer must be told → **BR** when a law, a contract or a policy requires it; the channel,
  the timing and the wording are an SR.
- The cut-off that decides which business day money belongs to → **BR**, even when it matches a
  batch; a maintenance or batch downtime window → **SR**.
- An exception Ops handles: who is accountable and the money conditions (credit only with the bank
  statement as proof; the maker is not the approver) → **BR**; the steps they take → a process.
- A restriction only a screen applies (the back end does not check it) → **SR**; open a `⚠ OPEN-n` when it
  limits who may act or how much money.

| Example | Type | Why |
|---|---|---|
| 1 point per 10,000 on a paid receipt | BR | Marketing decides |
| Each account has one virtual account at each collecting bank | BR | product structure; the virtual account is a business concept |
| Money paid into an unknown virtual account is credited to nobody and returned | BR | Operations and Product decide |
| A deposit is sent to the core once, never retried | SR | integration design, also when Product picked it (first tie-break); who handles a failure is the BR |
| Up to the fast network's ceiling by the fast network, above it by the high-value network | SR; BR only when Treasury sets a lower threshold | the payment network's ceiling |
| Withdrawals are blocked from 23:30 to 00:30 | SR | the nightly batch window |
| An amount above the balance is cut to the balance on screen | SR | screen choice |
| Only customers who signed the contract see the deposit details | BR "only customers who signed may deposit"; what the screen shows is the SR | eligibility, when the back end also refuses the others; when only the screen hides it, see the last tie-break |
| Payments from 5 billion alert Treasury | BR; the alert channel is an SR | Treasury's control |
| Gift check uses the tier snapshot of the 1st of the month | SR | exists only because of the system |
| `member_code` must be 10 characters | not a rule | field format |

**1c. Record what backs it.**

- A document backs it → Source names the document; Reconciliation as in section 6.
- Code only, and the behavior is what a product or operating rule would intend → still a **BR**,
  Reconciliation `chỉ code`, Source the code path, "chưa có tài liệu ban hành" and
  `confidence: high|medium|low` (the check asks for it). No OPEN just to ask
  who issued it: `chỉ code` already says so. "Code only" is a finding, not a first guess: before you
  write it, look for the rule's idea (not its id, not its words) in every document of a change that has
  reached PROD. A list of document rules made by an earlier run (section 6) does not hold the rules this
  run adds: extend it or search again. Write where you looked in `verification.md`, one line per domain,
  not in Source. A document that quotes the store still backs a rule when its own sentence says it.
- Code only, and the behavior looks unintended or risky for money, rights or compliance (money
  credited to a deleted account; a manual completion nobody approves) → **not a BR**. Keep it in
  the SR (`chỉ code`) and open one `⚠ OPEN-n` asking the business owner which policy holds — a
  decision card when a document says otherwise.
- An invariant nobody issues (a payment is credited once; an amount is above zero) → a BR; `chỉ code`
  is enough.

Both types are written in business language with the value running on PROD. Function, file and
procedure names go only in the Source. A BR that a document says otherwise keeps the document's
sentence and says what PROD does as well (section 2).

An SR "implements" a BR when it is how the system carries the BR out. Many SRs implement no BR
(pure system constraints) — `Implements: —`. When a domain is written, check both ways once:

- each BR no SR implements: a pure policy (fine) or a missing SR (find it);
- each SR with `Implements: —` whose cases choose for the business — who may, how much money,
  which first, who approves, what happens on an exception: lift the policy to a BR (1c), or write a
  `⚠ OPEN-n`. SRs on technical errors, signatures, formats and screens stay `Implements: —`.

No script tells you.

## 2. Business rules table

One table in `## Business rules`:

```markdown
| ID | Topic | Rule | Reconciliation | Source |
|---|---|---|---|---|
| PT-BR01 | Tích điểm | Mỗi 10.000 đ trên hóa đơn đã thanh toán được 1 điểm, làm tròn xuống. | khớp | Chính sách thành viên 2026 §2 (owner: Marketing); `internal/earn/calc.go` |
| PT-BR02 | Tích điểm | Hóa đơn bị hoàn trả thì trừ lại số điểm đã cộng cho hóa đơn đó; PROD chưa trừ lại (QĐ-1). | chỉ tài liệu → QĐ-1 | Chính sách thành viên 2026 §2.4 |
```

- **One sentence**, running value inside the sentence. If you need "if … otherwise …", the
  branches are an SR; the BR keeps the policy sentence.
- **Say what PROD does when it differs.** A BR marked `lệch` or `chỉ tài liệu` keeps the policy the
  document states and adds what PROD does, after the fixed lead `PROD`, pointing to the card:
  `…; PROD <what the code does> (QĐ-n)`. The value running on PROD sits in that part, the document's value in the
  first. Keep that part short, the details stay on the card. A BA who
  reads the row alone must not believe PROD carries out the document.
- **Name the exceptions**, or where they are: a sentence with "always", "every" or "only" that an SR case contradicts misleads the BA
  who reads the BR alone. "Dưới 500 triệu đi kênh nhanh" is wrong when a bank with no fast-channel code goes by the slow channel: add
  `trừ ngân hàng không có mã kênh nhanh (GC-SR03/C3)`. Check each BR against the cases of every SR that implements it and against the flows that go round it,
  and a sentence with "always", "every" or "only" against every Contract whose **What it does** is the same business job: a forwarding
  route, a partner's own path, an old route still served, an admin screen. One that does not apply the rule is an exception, named with its TP.
- **Topic** groups related BRs; rows with the same Topic stand together (the script checks).
- **Source** names the authority (policy section, contract, owner) and where it shows in code.

## 3. System rule block (DMN)

Every SR is a DMN decision table — also a rule with one branch: write the "otherwise" row so the
reader sees what happens in every case (the script requires at least two rows).

```markdown
### PT-SR03 — Kiểm điều kiện đổi quà

Applies at: "Kiểm điều kiện đổi quà"
Implements: PT-BR03
Inputs: Hạng ← PT-SR02 · Số dư điểm · Hạng yêu cầu của quà — Outputs: Kết quả · Thông báo — Annotations: Running value · Effective behavior · Reconciliation

| F | Hạng | Số dư điểm | Hạng yêu cầu của quà | Kết quả | Thông báo | Running value | Effective behavior | Reconciliation |
|---|---|---|---|---|---|---|---|---|
| C1 | - | < giá quà | - | Từ chối | Không đủ điểm | — | — | khớp |
| C2 | Thấp hơn hạng yêu cầu | - | - | Từ chối | Hạng chưa đủ | — | Hạng xét theo ngày 1 của tháng, không theo hôm nay | lệch → QĐ-2 |
| C3 | - | - | - | Cho đổi | — | — | — | khớp |

Source: `points-core/internal/redeem/check.go` › `CanRedeem`; Chính sách thành viên §3.
```

| Line | Rule |
|---|---|
| Heading | `### <CODE>-SRnn — <name>` (level 3; level 4 also accepted) |
| `Applies at:` | BPMN element names in double quotes, comma-separated, exactly as labelled in the domain's BPMN: the steps that apply the rule. The script resolves them; those elements' documentation should also name the SR, and an element that only acts on its result (the gateway after it, the write) does not name it |
| `Implements:` | BR ids, or `—` |
| `Inputs: … — Outputs: … — Annotations: …` | `·`-separated column names. Annotations are always exactly `Running value · Effective behavior · Reconciliation` |
| Table | corner cell = hit policy; then one column per input, per output, per annotation, in declaration order; first cell of each row = case `Cn` |
| `Source:` | code path › function, config key, document — plus `confidence: high/medium/low` when the rule rests on code alone |

Cells: `-` means "any value" in an input; `—` means "nothing to say" elsewhere. Keep each cell
short; if a condition needs a paragraph, split it into two inputs.

- **Running value** — the value on PROD (a threshold, a time window), with `⚠ OPEN-n` when not yet
  checked against PROD data.
- **Effective behavior** — what actually happens given current config, when it differs from what
  the rule seems to say (for example: a branch that can never fire because one limit is above
  another). This column is the reason SRs exist as tables: write it whenever it is not obvious.
- **Reconciliation** — see section 6.

## 4. Chains, inputs, hit policies

An input that is the output of another SR is written `<name> ← <CODE>-SRnn` in the declaration
(the table header may repeat just `<name>`). The DRD then shows SR → SR, and the script fails on
an unknown SR or a cycle. Cross-domain chains are allowed.

| Policy | Use when |
|---|---|
| `U` Unique | exactly one row matches any input (cases partition the space) |
| `F` First | rows are checked top-down, first match wins — the usual reading of code with early returns |
| `P` Priority | several may match; output priority decides |
| `A` Any | several may match, all give the same output |
| `C` Collect | all matching rows apply (e.g. several alerts) |
| `R` Rule order / `O` Output order | collect in row / output order |

Under `U` the script warns when two rows have identical inputs. Under `F` a row below one that already matches never applies: put the exception
above the general case (a second attempt with the name the bank gave, above "name differs → hold"), in the order the code checks them.

## 5. Splitting, merging, retiring

- Keep an id while the rule keeps its meaning; edit text and values in place.
- Merge, split, or BR ↔ SR change → new id(s), and add `- old → new` under `### Retired IDs`
  (last subsection of System rules). Several on one line are separated by `·`.
- A block with both BR and SR cases splits into one BR and one SR; the SR keeps its case numbers.
- Retired ids are never reused, and mentioning one in text gives a warning — point to the new id.

## 6. Reconciliation, confidence, OPEN, decision cards

Every BR and every SR case carries **Reconciliation** — the result of comparing code, PROD
config/data and documents. (Not "status": that word belongs to transactions and systems.)

| Value | Meaning | Must point to a card |
|---|---|---|
| `khớp` | code and documents agree | no |
| `lệch → QĐ-n` | they disagree | yes |
| `chỉ code` | only the code has it; add confidence in Source | no |
| `chỉ tài liệu → QĐ-n` | documented but not found in code | yes |

**From the documents to the code.** Do this when the rules are written, with the document and the code both open; a first reading, before you know
the code, marked five cases `khớp` that were not. List every business rule and acceptance criterion of each document about the domain (the list stays in
the run folder), and find for each what the code does. It ends as one of the four values above, or as a word on why it is no rule of this domain.

- `khớp` needs both sides open: you read the document's own sentence, and the code does the same **in the details** — the whole period or
  one batch, cut or refused, per order or per day. In a trial two rules said `khớp` where the requirements document cuts a long text and the code holds the order,
  and where it checks the balance for the period and the code for one batch. With no document to open, the value is `chỉ code`.
- A rule that matches in part is `lệch`: it points to the card of the part that differs. When a second part differs too, its card
  lists the rule on its **Rules:** line and the rule names that card in its sentence (the `PROD` part) or, for a case, in Effective
  behavior; the Reconciliation keeps one card.
- A rule whose document covers only one of its parts is not `khớp`. Split it into one BR per policy, which is usually right since
  two policies in one sentence are two rules (new ids, section 5), or give it the value of the part with the least support and say
  which part has no document.
- Two documents that disagree (the requirements and the design, say) are a card too, whichever of them the code follows.
- A document that says "source: X" may quote X wrongly: open X.
- A document of a change not released yet describes the future: no mismatch. Look for its release date before you decide.
- A deployment plan or a release script says which settings, channels and jobs PROD was **meant** to get, and when. It is no PROD value, but the
  `⚠ OPEN-n` that asks for the value names it ("kế hoạch triển khai 2026-12-14 thêm kênh này; chờ SRE xác nhận").

You do not decide whether a `lệch` is a bug or a wrong document: that is the business owner's
call. Write a **decision card**:

```markdown
### QĐ-2 · Hạng dùng để xét đổi quà
- **Documents say (tài liệu):** xét theo hạng hiện tại của khách.
- **PROD does (code):** xét theo hạng chốt ngày 1 của tháng.
- **Rules:** PT-SR03/C2.
- **Evidence:** `internal/redeem/check.go` đọc `tier_snapshot`; chính sách §3.
- **Recommendation:** what happens if each side is right; who should decide; what changes either way.
- **Question:** Khách vừa lên hạng giữa tháng có được đổi quà của hạng mới ngay không?
```

All five labels (Documents say, PROD does, Evidence, Recommendation, Question) are required; ask exactly one
question, phrased so a business person can answer it.

`⚠ OPEN-n` is for what neither code, config/data nor documents answer — typically a PROD value
not yet provided by SRE, or a caller you cannot find. Record where you looked in the Open
questions table so nobody repeats the search. OPEN and Reconciliation are independent: a `khớp`
rule whose PROD value is unchecked carries both. In an earlier store build, 247 OPENs on one store hid the few
that mattered, many answerable from code — before writing an OPEN, look again.
