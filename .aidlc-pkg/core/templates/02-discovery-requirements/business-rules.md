# Business Rules — {{Product / Project name}}

<!-- Template guidance, never copied into the artifact: Triggered when the scope carries
     domain/business logic. One collection file per project or affected work-item scope (spec
     §10.2), lives at `requirements/business-rules.md`; a Slice edits it in place; a Hotfix keeps
     `delivery/<kind>/<ID>/requirements/business-rules.md` in its dossier instead, holding only the new and affected `BR-NN` — each affected one copied from
     its current version and named in that file's `Supersedes:` field as
     `BR-NN @ <source path>@<blob>` — never merged back (spec §13.2). Class: living.
     Language: vi. Keep all project BR-NN rows in this collection; a dossier collection contains
     only new and affected rows, not the whole Hub collection. Cited by requirements and by functional design — a rule is defined here once and referenced, never
     restated (§12 no-copy rule). The file is NAMED, not numbered: §13.4 numbers rules (`BR-NN`)
     and nothing else in this file, so it carries no `ID:` line and nothing reserves one for it.

     Form: the collection is a TABLE in the project context store's format, so the store update
     after release copies the rows instead of translating them (spec §11.2, §14): one table, one row
     per `BR-NN`, columns `ID · Topic · Rule · Change · Source`. A rule is never a bullet list, a
     heading per rule or prose; a source that lists three rules becomes three rows, and a sentence
     that holds two rules is two rows. A dossier copy keeps the same columns and holds only the new
     and affected rows.

     Finding the rules (spec §11.2). Find them from the business, never by copying a source's own
     list of "rules": a "BR-xxx" in a source document and an `if` in code are evidence, never the
     list. Look through the six lenses; skip one that does not apply, and build no table of lenses:
     | Lens | Ask |
     |---|---|
     | Structure and ownership | who owns what; how many per customer, account or product; what must be unique |
     | Eligibility and time | who, which product or channel may use it; business hours, calendar, value date |
     | Behaviour and exceptions | when an action is allowed or forbidden; what happens when nothing matches, on cancel, reversal, dispute |
     | Amounts, limits and priority | how an amount, fee or tax is computed; which threshold; which source or product first |
     | Controls | who approves when money, rights or personal data change; is the maker someone else than the approver |
     | Compliance and commitments | laws, restricted lists, legal signatures, notices the customer must get |
     Ask only about objects a business owner names (customer, account, order), not technical
     tables. A question whose answer changes who gets money, how much, or whether something is
     allowed is asked before drafting; ask once who issues these policies, not once per rule.

     The BR test, two questions asked apart:
     - 1a. Take the mechanism out: rewrite the rule with a person, money or a contract party as
       subject and a business outcome as verb (may, may not, must, at most, is credited, is
       returned); keep business concepts that exist only digitally (virtual account, digital
       signature, eKYC); take out systems, jobs, screens, messages, retries, timeouts, error codes and
       system replies; replace a config key by its value or "the level <owner> sets". Nothing left
       → an `SR-NN`, or no rule at all (a field format, an error code, a null check belongs to its
       contract). Only "auto or manual, by config" left → no policy yet: an `SR-NN` and an open
       item for the criterion. Only steps someone takes left → a process, drawn in
       `requirements/process/`. A constraint on customer, money or contract left → 1b; what was
       taken out is an `SR-NN` that `Implements:` it.
     - 1b. Who decides to change it? A business owner, Product, Finance, Operations, Legal or
       Compliance, a law or a contract → `BR-NN`, and `Source` names that authority. The system
       architecture, a batch window, a partner's technical limit (a field length, a payment
       network's ceiling), a screen or message choice → `SR-NN`, also when it reads as plain
       business words; a stricter rule a business owner sets on top of such a limit is a `BR-NN`.
     A missing document never makes a rule an `SR-NN`; a source calling a sentence "BR" never makes
     it a `BR-NN`; a policy nobody has decided is an open item, never an invented `BR-NN`. A branch
     ("nếu … thì …, ngược lại …") is an `SR-NN` in `requirements/system-rules.md`; the BR keeps the
     policy sentence the branch carries out.

     Cases that read either way, decided the same way as in the project context store:
     - a business owner choosing among technical options (retry or not, which batch or network) →
       `SR-NN`, unless the choice changes who gets money, how much, or whether something is allowed;
     - a format, prefix or protocol agreed with a partner → `SR-NN`, kept with the partner's
       contract; a stricter choice the business sets on top is a `BR-NN`;
     - the customer must be told → `BR-NN` when a law, a contract or a policy requires it; the
       channel, the timing and the wording are an `SR-NN`;
     - the cut-off that decides which business day money belongs to → `BR-NN`, even when it
       matches a batch; a maintenance or batch downtime window → `SR-NN`;
     - an exception Ops handles: who is accountable and the money conditions (credit only with the
       bank statement as proof; the maker is not the approver) → `BR-NN`; the steps they take → a
       process;
     - a restriction only a screen applies (the back end does not check it) → `SR-NN`; ask the BA
       whether it limits who may act or how much money, since then the back end must enforce it.

     Cells:
     - `Rule`: ONE sentence, in business language, the value inside the sentence ("Mỗi 10.000 đ …
       được 1 điểm"). No function, table or endpoint name.
     - `Topic`: groups related rules; rows with the same Topic stand together.
     - `Change`: what the row does to the store's rules, store IDs as the store writes them
       (spec §13.4): `new`; `<CODE>-BRnn` or `<CODE>-SRnn` (it modifies that rule, e.g. `PT-BR03`);
       `replaces <ID>, <ID>` (a split, a merge or an SR → BR type change; the store retires the old
       IDs); `retires <ID>` (the rule is removed: the `Rule` cell says it is dropped, and the row is
       archived once its release ships, spec §11.11). Never edit `Change` after approval. To edit a
       shipped `BR-NN`, find the store rule whose Source cites this `BR-NN` and write that store ID
       in the new revision's `Change`. After release the store records the rule under its own ID and
       cites this `BR-NN` in its Source.
     - `Source`: the business authority (policy section, contract, owner, `KB-NN` item, `INT-NN`
       decision), and the owner when another system or team owns the rule and this project only
       consumes it. Ground every value; never invent one (Rule 0). A decision is cited as its
       `INT-NN`, and only when that record holds the person choosing this value; "look in document X"
       is no decision: open X and cite what it says, or leave an open item. A design document written
       from the requirements is never the `Source` of a rule (an `ADR-NN` an `SR-NN` cites is a
       decision, not such a document): a value found only there is an open item, and where the two
       disagree an open item asks for the design to follow.

     Where two sources disagree, write the CONFLICT row form shown at BR-03: the Rule cell states
     both values and `chưa chốt`, the Source cell names both sources, and an open item names who
     resolves it. Never pick one silently.

     One file, one table: every BR-NN of the scope is a row of this single file — never a file per
     rule or per domain. Open items are TEXT, never table rows or cells: each unresolved point is one
     bullet under `## Open items`, naming the BR-NN it concerns.

     A `BR-NN` says what is approved. A rule as it runs on PROD today is in the project context
     store (`<CODE>-BRnn`, `<CODE>-SRnn`): cite its ID, followed in quotes by the name the store
     gives it (a BR by the start of its Rule), for current behaviour, never restate it; a store rule
     is not a `BR-NN` (spec §11.9.1, §13.4). -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **Type:** business-rules
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PRD-NN @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved. Never a `REQ-NN`, `US-NN` or `UC-NN`: they cite the rules they apply, so the edge is theirs (spec §10.3). The glossary is cited by term in the rows, not here: it carries no registry ID (§13.4) -->
- **Supersedes:** —
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Rules

| ID | Topic | Rule | Change | Source |
|---|---|---|---|---|
| BR-01 | {{Ký quỹ}} | {{ví dụ: Margin call được phát hành khi tỷ lệ vốn chủ sở hữu trên dư nợ ký quỹ xuống dưới ngưỡng duy trì X %.}} | {{new · <CODE>-BRnn · replaces <ID>, <ID> · retires <ID>}} | {{chính sách ký quỹ mục … (owner: …) · KB-NN · INT-NN}} |
| BR-02 | {{Ký quỹ}} | {{ví dụ: Khách hàng nhận thông báo margin call trong vòng N phút kể từ khi tỷ lệ vi phạm.}} | {{new}} | {{hệ thống X sở hữu quy tắc · dự án này chỉ hiển thị kết quả · KB-NN}} |
| BR-03 | {{Phí}} | {{ví dụ — dòng MÂU THUẪN NGUỒN: Tỷ lệ hoa hồng chưa chốt: bảng A ghi 0,20 %, bảng B ghi 0,25 %.}} | {{new}} | {{bảng A (ngày) · bảng B (ngày) — hai nguồn không thống nhất}} |

## Open items

- Open — pending BA: {{quy tắc có nguồn hoặc ngưỡng chưa được xác nhận}}
- Open — pending PO/PM: {{BR-03 — bảng A hay bảng B đúng; ai chốt, khi nào}}
