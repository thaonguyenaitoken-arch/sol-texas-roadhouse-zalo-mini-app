# Output contract

Everything in this file is fixed: the script parses it, and readers learn it once and use it on
every product. What it does not fix — the domain list, the flows, the pools, how rules group —
you infer for each product.

Examples use a made-up product (a tea-shop loyalty program, store language Vietnamese).

## Contents

1. Files
2. `index.md` (L0)
3. Domain page skeleton
4. Ids
5. `shared/glossary.md`, `issues.md`, `verification.md`
6. Technical lookup layer (`reference/`)
7. Generated views
8. Product-wide pages: ERD and Wireframes
9. Contracts (`contracts.md`) and error codes
10. Calls tables (`<flow>.calls.md`) and `reference/_tables.md`

## 1. Files

| Path | Source or view | Notes |
|---|---|---|
| `index.md` | source | L0 page (Overview) |
| `diagrams/overview.bpmn` | source | the L0 business process, referenced from `index.md`; its tasks are call activities into the domain diagrams |
| `shared/glossary.md` | source owned by BA/PM | the store's glossary; created from the AI-DLC glossary template; changed only through a diff BA/PM approve |
| `issues.md` | source | required, may have no rows |
| `verification.md` | source | claim sample, the agent's rulings, self-standing test results and the independent review record |
| `domains/<CODE>.md` | source | `<CODE>` = 2–4 capitals, stable for the life of the store; not a Windows device name (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`), which git on Windows cannot index |
| `diagrams/<code>/<flow>.bpmn` | source | one collaboration per flow of the domain, all listed in the page's Process block (see bpmn.md §2) |
| `diagrams/<code>/<flow>.calls.md` | source | the calls table of the flow in `<flow>.bpmn`: every call it makes, in the order of the code (§10); its sequence is drawn from it. A flow without one still builds, with no sequence (FC9) |
| `wireframes.md` | source, optional | L0 page Wireframes: every screen running on PROD, once, with its controls (§8) |
| `contracts.md` | source, optional | one Contract per operation a system provides: its fields and error codes, once; touchpoints point to it (§9) |
| `reference/_relations.md` | source, optional | logical references between tables, written by you (`extract` never touches it); drawn dashed on the ERD (§8) |
| `reference/_tables.md` | source, once a flow with a calls table uses a database | what each database table holds, approved once by the Tech Lead (§10) |
| `reference/_prod-config.md` | source, optional | the PROD values of the system parameters, written by you from what SRE sent (§6.1) |
| `reference/error-codes.md` | source, optional | the codes the Contracts return, with the words users see (§6) |
| `reference/config.md` | source, optional | the config keys a rule or a page depends on (§6) |
| `reference/data-model/_<repo>.md` | source, optional | the tables of a system with no schema dump (§6) |
| `diagrams/*.svg` | source | only for a picture no table can generate; must start with `<title>` and `<desc>` |
| `reference/data-model*`, `reference/db-routines*` | `ctx.py extract` output | tables, columns, keys, views and routine signatures of PostgreSQL schema dumps; a file that comes from dumps only carries a body hash and is never edited by hand |
| `views/<CODE>.dmn` | view | DMN 1.3, decision tables + DRD |
| `views/system-map.svg`, `views/<CODE>-lifecycle-*.svg`, `views/<CODE>-seq-<start event id>.svg` | view | drawn by the script, which places every box and routes every line: the L0 System landscape, one diagram per `States of …` table, one sequence per flow that has a calls table. The same sources always give the same picture. There is no system map per domain |
| `views/<bpmn-name>.steps.md` | view | the process as text, for AI; `<bpmn-name>` is the path under `diagrams/` with `/` as `-` (`diagrams/pt/doi-qua.bpmn` → `pt-doi-qua.steps.md`) |
| `views/erd.svg` | view | the product-wide ERD (§8), drawn with the landscape's placement, router and labels |
| `views/id-registry.txt` | view | every id ever issued, with its name (a BR: its Topic and its Rule): BR, SR, TP, CT, and every BPMN element id of the domains' flows as `<CODE>#<id>` (steps, events, gateways, data, message flows); the script uses it to refuse vanished or reused ids |
| `llms.txt`, `index.html` | view | router for AI; the page for people |

No PNG, no Mermaid, no hand-written HTML: a picture must be code that can be diffed and
re-rendered, and the HTML is always regenerated.

## 2. `index.md` (L0)

```markdown
# <Product> — Overview

Một câu: sản phẩm tồn tại để làm gì.

## Products and domains

### Products
- **Tích điểm thành viên:** chương trình điểm cho khách mua tại cửa hàng và trên app.
- **Đổi quà:** đổi điểm lấy quà, nhận tại quầy.

### Domains

| Code | Domain | Main content | Status | Last updated |
|---|---|---|---|---|
| PT | [Points — earn & redeem](domains/PT.md) | Tích điểm, hạng, đổi quà, hết hạn điểm | built | a1b2c3d · 2026-10-10 |
| MB | Membership | Đăng ký, hồ sơ, đồng ý nhận tin | not built | — |

## Business process (L0)

```bpmn
diagrams/overview.bpmn
```
*One-line caption.*

## System landscape

| System | Role | Status | Zone |
|---|---|---|---|
| Khách hàng | Mua hàng, đổi quà trên app | — | person |
| POS cửa hàng | Thu tiền tại quầy, báo hóa đơn đã thanh toán | đang chạy | core |
| Points Core | Giữ tài khoản điểm, tính điểm, xét đổi quà | đang chạy | core |
| Kho dữ liệu BI | Báo cáo hằng đêm | đang chạy | shared |

| From | To | Label |
|---|---|---|
| Khách hàng | Points Core | Xem điểm, đổi quà |
| Kho dữ liệu BI | Points Core | Đọc giao dịch điểm hằng đêm |

## Freshness

| Repo | PROD ref | Commit | Checked on |
|---|---|---|---|
| points-core | release/2026.10 | a1b2c3d | 2026-10-10 |
```

- Order is fixed: the lead sentence (no heading: why the product exists, one sentence, directly
  under the H1), Products and domains, Business process, System landscape, Freshness.
  Products are `name: description` lines.
- Each task of `overview.bpmn` is a call activity whose `calledElement` is `<CODE>#<Id>`: the
  domain code and the id of the start event of one of that domain's flows (`diagrams/<code>/<flow>.bpmn`).
  A daily cycle is not a node (it is a rule or a system process); use a timer event when the
  process needs one.
- The script draws the landscape from the System table (nodes) and every touchpoint row of every
  domain (edges), and places the boxes itself by their Zone. You write the label table under the
  System table; the Tech Lead approves it. The label table has one row per pair
  of systems, in either order; the script fails when a row names something that is not in the
  System table, and when a pair with touchpoints and no core or core-module end has no label row.
  A pair with touchpoints and a core or core-module end that has no label row is a warning in 4.1
  (its line shows only the number of touchpoints):
  a 4.0 store folded every core row into one box, so its label rows do not cover the lines between
  core systems yet. A line to a person comes only from a label row, because no touchpoint reaches a
  person.
- Zone of a row:
  - `person`: a user role, drawn as a person box; Status `—`; in BPMN a person row names a people pool.
  - `core`: a system the project built for itself (code, screens, APIs, tables), in the project's scope.
  - `core-module`: a system that also serves other products, in which the project built at least one
    module (code, a screen, an API or a table). It is in the project's scope like `core`; a change to
    it needs its owning team and a regression test of the other products.
  - `shared`: a system of the organization the product needs to run, in which the project built
    nothing. Configuration in a shared tool (an accounting mapping, a scheduler job) does not count
    as built: accounting, BI, e-mail.
  - `external`: outside the organization: partners, banks.

  The core and core-module systems are the "we" of the store (touchpoints-and-diagrams.md §1). In
  BPMN a core or core-module system is a lane of the platform pool; a shared or external system is
  a black-box pool (bpmn.md §1).
- A system is one deployment unit: a repo or service that runs on its own and calls other systems
  over the network, RPC, a queue or a database (C4 container level). A frontend and a backend that
  run separately are two systems; a shared library (a models package) is not a system. When a
  product has both tiers, the name says the tier (`web`, `engine`). The call from
  a frontend to its own backend is a touchpoint like any other, and so is a system's call to its own
  database for business data (§10), so the sequence shows web → backend → database.
- Role of a system: what it does for this product, in one or two sentences, and the repo(s) it runs
  from. For a core-module system, Role describes only the part built for the project; say once that
  the rest is outside the store ("repo `core-depo` also runs the scheduled jobs, outside the store").
  Freshness lists the repos of every core and core-module system whose code is in the store's
  sources.
- Status of a system: `running` / `đang chạy`, or `retired` / `đã ngừng` (drawn dashed). Keep
  retired systems while anything still reads their data.
- Status of a domain: `built` or `not built` (`chưa dựng`). Listing domains not built yet tells
  readers where the store is silent.
- Commit is a git hash (7–40 hex), Checked on is `YYYY-MM-DD`; both are checked.

## 3. Domain page skeleton

Sections are level-2 headings in this exact order (numbering like `## 3.` is optional). Their
names are fixed so a BA can copy the current state into a requirements document; there is
no User Story or AC here, and no wireframe: screens live once, product-wide, in `wireframes.md` (§8).

~~~markdown
# <Domain name>

## 1. Overview
One sentence, why this domain exists (a plain paragraph, no label).
(The HTML adds the Flows table here, generated from the flow files: Flow · Who takes part · What it
does. Do not write it.)
**Not here:** … one line: what belongs to other domains, each part with the domain that owns it; then what you read in the code
and left out on purpose, in business words, each with why (`dựng lại chỉ mục tìm kiếm: việc vận hành, không đổi nghiệp vụ`).
### Good to know
- At most 5 bullets, only what the Flows table and the BPMN do not show: surprising behaviour,
  mismatches (QĐ-n), operational traps. Never restate a flow, trigger or actor. No numbers: link
  the id of the rule or touchpoint that holds the value.

## 2. Process
```bpmn
../diagrams/<code>/<flow-1>.bpmn
../diagrams/<code>/<flow-2>.bpmn
```
*One-line caption.*

## 3. Business rules
| ID | Topic | Rule | Reconciliation | Source |

## 4. System rules
### <CODE>-SRnn — <name>        (one block per SR, see rules.md)
…
### Retired IDs
- <old id> → <new id(s)> · <old id> → <new id>
- <old BPMN element id> → <new element id>          (or → a reason, in words)

## 5. Data & states
### States of <object>
Where in data: `<table.column>`        (or ⚠ OPEN-n; see touchpoints-and-diagrams.md §4)
| From | Event | To | Value | Rules |
### Key data concepts
Marks: read-only query on <database> (<environment>), YYYY-MM-DD.
| Where in data | Values | Description | Mark | Defined in |
(the domain's data dictionary, see below)

## 6. Integrations & touchpoints
### <From> → <To>
| ID | From → To | Contract | Business message | Differs from contract | Fields used | On failure | Source |
(one heading per system pair; every row under it has exactly that pair in From → To; the operation,
its fields and error codes are in the Contract, contracts.md §9 — touchpoints-and-diagrams.md §1)
### <Reader> reads <System>
(same header; rows here are drawn dashed: another system reads our data)
(A heading with no row under it is not written.)

## 7. Operations
Only: accounting entries, manual actions of Ops, incidents that changed a rule, volumes, a scheduled job no business flow depends on (named by its handler or job name).
(Tax and intraday timings are not here: they are BR or SR rows, by the test in rules.md.)

## 8. Decision cards
### QĐ-n · <title>
- **Documents say (<source>):** …
- **PROD does (<source>):** …
- **Rules:** <ids>
- **Evidence:** …
- **Recommendation:** …
- **Question:** one question for the business owner

## 9. Open questions
| ID | Question | Where looked |
| ⚠ OPEN-n | … | what you searched, so nobody repeats it |

## 10. Technical pointers
| Task | Repo | Entry point | Notes, traps |
(For Dev and the Tech Lead: only rows that carry a trap or a reason — why it is built that way, policies, tech
debt; what the code does not tell. An entry point anyone can find is not listed.
Always here: one row for each kind of thing the business adds more of (a bank, a partner, a channel, a state), with every place that
changes: the lists and branches in the code, settings, worker arguments, columns, filters of the screens. A BA cannot gather it from the rules.
Repo: the repo name, or several separated by commas; a note on a repo goes in brackets after it.
The HTML groups the rows of every domain by repo from this cell.)

## History        (optional, always last)
~~~

**Write every code path in full**, `` `<repo>/<path of the file>` ``, in a Source, a pointer or a sentence. After a release `fresh`
names the domains that cite each changed file — on the page, in a Contract their touchpoints use, in a calls table, on a screen —
and lists the changed files nobody cites. A folder or a bare file name cites nothing.

The Flows table lists the domain's capabilities, one row per flow: **Flow** — the `name` of the file's
`<bpmn:collaboration>` (the capability, in the store's language), or the start event's name when it
has none; a link (Tab reaches it, Enter opens it) that opens the flow in Process · **Who takes part**
— `role › interface` for each people pool and lane the flow reaches (a black-box people pool it
exchanges messages with: the role alone); systems are not listed, the sequence and the landscape
show them · **What it does** — the collaboration's `<bpmn:documentation>`, one to three sentences
(bpmn.md §2). A collaboration with no name or no documentation is a
warning. `llms.txt` lists each flow as `Flow: <name> — <what it does>`.

**Key data concepts** is the domain's compact data dictionary, enums included. One group of rows per
field. The **field row** names it in Where in data — `` `table.column` ``, or `` `table` `` for a
concept that is a whole table — leaves Mark empty, says in Description in one sentence what it holds
(a column holding personal data says so with the label `**Dữ liệu cá nhân**`, in the store's
language), and says in Defined in where its values are defined (code file and constant or enum, a DB
comment). When the field has a list of values, one **value row** per value follows: Where in data
empty, the value in Values, one sentence on what it means, and a Mark from a read-only query on the
data — `✓` defined and present, `○` defined, no row has it, `⚠` in the data, defined nowhere, `?` defined, not looked up in the data yet (no access, or no query run; say so in an
`⚠ OPEN-n`, and write no `Marks:` line when every mark is `?`). Never copy marks from another document. Defined
in of such a field is `—` only when every value is `⚠`. The field row of a field with a list of
values leaves Values empty; a field with no list writes its value type there (`số tiền (VND)`, `ngày`,
`chuỗi dạng BANK_<request_id>`, `đúng / sai`), never `—`. The `Marks:` line under the heading
records the query: database, environment, date. Example:

```markdown
### Key data concepts

Marks: read-only query on points_admin (UAT), 2026-10-20.

| Where in data | Values | Description | Mark | Defined in |
|---|---|---|---|---|
| `reward.min_tier` | | Hạng tối thiểu để đổi quà. | | `points-admin/…/Tier.java` (enum `Tier`) |
| | `NORMAL` | Hạng Thường, mọi thành viên đổi được. | ✓ | |
| | `GOLD` | Chỉ hạng Vàng đổi được. | ○ | |
| | `PLATINUM` | Có trong dữ liệu nhưng enum không có. | ⚠ | |
| `reward.points_cost` | số điểm, số nguyên lớn hơn 0 | Giá của quà tính bằng điểm. | | — |
| `member.display_name` | chuỗi, tối đa 100 ký tự | Tên hiển thị của thành viên. **Dữ liệu cá nhân** | | — |
```

A value that is customer data is never listed (count it, do not copy it).

Prose before the first table in "Business rules", "System rules" and "Integrations &
touchpoints" is shown above the generated tables in the HTML; keep it to one or two lines (for
example where the values came from).

## 4. Ids

| Id | Scope | Example |
|---|---|---|
| `<CODE>-BRnn` | store | `PT-BR03` business rule |
| `<CODE>-SRnn` | store | `PT-SR02` system rule (one DMN block) |
| `<CODE>-SRnn/Cn` | store | `PT-SR02/C3` one case (row) of an SR |
| `TP-NN` | store | `TP-14` touchpoint; unique across all domains, defined in the domain that owns the call |
| `CT-NN` | store | `CT-07` Contract (§9): one operation a system provides; retired under `## Retired IDs` of `contracts.md` |
| `QĐ-n` | page | decision card |
| `OPEN-n` | page | open question, written `⚠ OPEN-n` in text. Only a domain page and `wireframes.md` hold Open questions; `contracts.md`, `index.md` and `wireframes.md` cite a domain's question with its code, `⚠ PT OPEN-9`, because a bare `OPEN-1` there reads as any page's (warning) |
| `ISS-NN` | store | row of `issues.md` |
| BPMN element id | domain | `UT_Choose`; unique across the flow files of a domain, kept in `views/id-registry.txt` as `PT#UT_Choose` |
| `WF-nn` | store | `WF-02` one screen of `wireframes.md`; its controls are `C01`, `C02` … within the screen |

Ids are never reused and never renumbered. When a rule is merged, split, or changes type (BR ↔ SR),
it gets a new id and the old one is listed under **Retired IDs**. When one block mixes BR and SR
cases, split it into a BR and an SR and keep the case numbers (an SR may then have C2, C4, C5).
The script compares every build with `views/id-registry.txt` and fails if a live id vanished
without being retired, or a retired id came back. BPMN element ids count too: an element id that
existed in the last build must still be in the domain's flows or be listed under that page's
`### Retired IDs` as `- <old id> → <new id>` (or `→` a reason in words; a word with `_` or a digit
is read as an element id, with a warning when no flow has it); `→ —` is an error, and so
is an id listed there that is still an element. The L0 process counts too (`L0#<id>` in the
registry): a gone element of `diagrams/overview.bpmn` goes under `### Retired IDs` inside
`## Business process (L0)` of index.md. An id also keeps its meaning: a BR (its Rule), SR, TP or CT whose name
differs from the registry's is a warning, because a document that cites the old number would now
point at another thing; a new meaning takes a number never used, and the old id is retired.

Write an id anywhere in text and the HTML makes it clickable; the script fails on an id that does
not exist.

## 5. `shared/glossary.md`, `issues.md`, `verification.md`

The glossary is the project's `shared/glossary.md`, which BA and PM own. The script reads its first
table (first column = the term). A missing file or a duplicate term is a warning: propose the fix to
BA/PM as a diff, each line with its source. Read the ids it cites too: one that names another rule today is a line of that diff.

**One word, two meanings.** The state names of two objects may be the same word: `Chờ xử lý` is an order that is stuck on one side and a
withdrawal that only waits for its result on the other. Write the object's name with it every time (`lệnh chi Chờ xử lý`, `lệnh rút Chờ xử
lý`), give both meanings in the glossary diff, and say it in Good to know. The same for one thing with two names (`Mới` on the screen, `Khởi tạo`
on the page): the Key data concepts row gives both.

When you propose a new file, use:

```markdown
# Glossary
| Term | Meaning | Not to be confused with |
```

```markdown
# Store issues
| ID | Date | Reported by | Domain | Description | Status |
| ISS-01 | 2026-10-12 | BA An | PT | Chưa rõ quà nào yêu cầu hạng Vàng | open |
```
Status: `open` / `mở`, or `resolved <release or date>` / `đã xử lý <…>`. Reported by is a team
member, never a customer.

`verification.md` (free form, one table per update):

```markdown
## Update 2026-10-10 (a1b2c3d)
| # | Claim | Where checked | Result |
| 1 | PT-SR01/C3: 1 điểm cho mỗi 10.000 đ | `internal/earn/calc.go` › `PointsFor` | đúng |

| # | Taken from the code | Where in the store | Result |
| 1 | `internal/earn/handler.go` › trả `ERR_DUP` khi hóa đơn đã có | CT-01, bảng mã lỗi | có |
| 2 | `cmd/expire/main.go`, job 00:05 mỗi ngày | — | thiếu → thêm luồng Hết hạn điểm, đọc lại mọi job của repo |

Left out: `GET /healthz`, mọi repo — không thuộc domain nào

Ruling: PT-SR04 and PT-SR05 stay two SR, not one — they read different tables — cost if wrong: one SR more to read

Independent review: 2026-10-10 (round 1), fresh agent (<model>), 5 screens, 3 flows, 4 Contracts, 6 rules — 2 findings: 1 fixed, 1 ⚠ OPEN-3

Self-standing test: 2026-10-10 (round 1) — 1 GAP fixed, 1 CLASH fixed, 3 DECISION, 2 OPEN / 12 questions (BA), 8 (PM) — not clean

Independent review: 2026-10-10 (round 2), fresh agent (<model>), the 2 blocks round 1 changed — 0 findings

Self-standing test: 2026-10-10 (round 2) — 0 GAP, 0 CLASH — clean
```

`Left out:` is only for a way into the code that belongs to no domain; what a domain leaves out stands on its page, under **Not here**.
One `Ruling:` line per decision on structure the agent took alone (SKILL.md Done step 4): what, why,
and what it costs if wrong; never a business fact, which stays `⚠ OPEN-n` or a decision card.
Each round of the check loop (update-and-verify.md §7) writes one `Independent review:` and one
`Self-standing test:` line with its date and round, and each finding set aside writes its reason. A check
that could not run is written `<check>: <date> — not run: <why>`. A loop stopped after three rounds writes
`Not re-read: <date> — <the ids of the blocks its last fixes changed>`; the next run reviews those first.

## 6. Technical lookup layer (`reference/`)

What a page would otherwise repeat: the tables, the words of each error code, the config keys. One fact, one place.
Files are short because they hold what the store uses, not what the code contains.

| File | Written by | Holds |
|---|---|---|
| `data-model.md` (+ `data-model/<dump>/<group>.md` when long) | `ctx.py extract --schema <dump.sql>` | a PostgreSQL schema dump (`pg_dump --schema-only`, plain format): tables with columns, types, defaults, NOT NULL, primary, unique and foreign keys, indexes, comments; views with their columns and the tables they read |
| `db-routines.md` (+ `db-routines/<dump>/part-NN.md` when long) | the same run | functions and procedures: name, arguments, return type, language. Bodies are never copied: read them in the dump |
| `data-model/_<repo>.md` | you | the tables of a system with no dump, only those a Key data concepts names |
| `error-codes.md` | you | one `## <repo>` section each: the codes a Contract returns or names in a Chain, and those a domain page names |
| `config.md` | you | one `## <repo>` section each: the config keys a rule or a page depends on |

What `extract` writes starts with a hash marker: `check` fails on a hand edit of a file that comes from dumps only. A run writes the sections and sub-files of the
dumps it is given and leaves every other one as it is, so to replace a dump by a newer one with another name, delete the old
section and its folder first. Tables of one name in two schemas stay apart (`schema.name`). Obvious backup or snapshot copies (a
`_bk`/`_backup` marker, a date tail, an existing name plus a suffix with 3+ digits; partitions excluded) are counted, never named,
and an identifier that names one is printed `<backup copy>`; a name, comment, default or literal shaped like an account or customer
number is printed `<id-like value>`. A long data model is split by schema, or by `reference/_groups.md`, which you write and the Tech Lead
approves: one `` - `<table or pattern *>` → `<group>` `` line each, the first match wins.

The files you write, with exactly these headers:

```markdown
# Data model — `points-admin`

| Table | Relation | To table | Field | Via |
|---|---|---|---|---|
| `redemption` | N-1 | `member` | `member_id` | — |

### `redemption`

Entity `Redemption` · `points-admin/src/main/java/…/Redemption.java:8`

| Column | Type / reference | Declared constraints | Notes |
|---|---|---|---|
| `member_id` | → `member` (N-1) | nullable=false | — |
```

```markdown
# Error Codes

## core_bank_go

| Code | Name | Title (vi) | Message (vi) | Message (en) | Source |
|---|---|---|---|---|---|
| `2003` | `ErrBankNotFoundOrInactive` | — | — | Bank not found or inactive | `internal/common/error/error.go:62` |

| From | To | Source |
|---|---|---|
| `PB004` | `PB-PB004` | `internal/common/error/map.go:20` |
```

```markdown
# Config

## points-worker

### Key reads

| Key | Kind | Type | Default | Required | Reader | Source |
|---|---|---|---|---|---|---|
| `EXPIRE_BATCH_SIZE` | env | int | `100` | no | `cfg.Get[int]` | `internal/config/config.go:28` |
```

- **Error codes**: copy the words exactly as the code has them, in each language it has; one row per repo that declares the code or
  words it differently. The From → To table is for a code one system turns into another.
- **Headers are checked**: a table of `error-codes.md`, `config.md` or `data-model/_<repo>.md` with another header, or under no
  `## <repo>` (a column table: under no `` ### `<table>` ``), is an error, because nothing would read it.
- **Config**: Kind is `env`, or `db` when the key is a row of a config table; Type is `int`, `float`, `bool`, `duration`, `string` or
  `không rõ`; Default is the code's own, `(hidden)` when it is a credential (§6.1; `check` fails on one that is shown).
- Link to `reference/` from the Technical pointers or from a touchpoint's Source.


### 6.1 PROD values: `reference/_prod-config.md`

The code says which keys it reads; only PROD says their values. You write this file from what SRE
sends — a ConfigMap, a CSV export of a config table, a CronJob, a screenshot, a chat message; the
format is theirs. `ctx.py build` joins it with `config.md`, so a new answer from SRE needs only
`build`. Four sections, each one table with exactly this header:

```markdown
## Sources
| ID | Kind | Deployment | Repo | From | Export date | File |
## Env
| Deployment | Key | PROD value | Source | Note |
## DB config
| Table | Scope | Key | PROD value | Source | Note |
## Jobs
| Job | Kind | Deployment | Schedule | Time zone | Suspend | Calls | Headers | Body keys | Source |
```

- **Sources** names each thing SRE sent; `Repo` (one or more, comma-separated) ties a deployment to
  the code, and `Export date` is the day of the export: compare it yourself with the date of the
  last release (update-and-verify.md §3).
- **PROD value** holds the value as SRE sent it — e-mail addresses, hosts, IPs, RPC nodes, user
  names, connection strings, JSON and business values included — and hides only credentials:
  - **A key that names a credential** (a password, secret, token, API or private key, PIN, OTP, salt, certificate, signature,
    cookie…) holds `đã che`. A key that only says something about one shows its value: `TOKEN_TTL`, `PASSWORD_MIN_LENGTH`,
    `AUTH_ENABLED`, `*_CLIENT_ID`.
  - **A credential inside a value** is taken out, the rest stays: no `user:password@`, no `?token=…`, `password=đã che` in a
    connection string or a flag, `"đã che"` in a JSON field that names one.
  - **A value that is itself a credential** (a PEM block, a token) is `đã che`, whatever the key.
  - When unsure, hide it. `check` applies the full rule and names each line that shows too much.

  Otherwise write one word: `đã che`, `đã đặt`, `rỗng`, `không đặt` or `đã che bởi <team>` (`đã che bởi SRE`). `không đặt` means
  someone confirmed that PROD does not set the key, or the export is known to be whole (the ConfigMap **and** its Secret and
  `envFrom`); a key that is only missing from what SRE sent has no row. `check` applies the same rules to
  every line of this file, prose too, and to every `` `KEY` = `value` `` in any store file (there a
  business value of any key may stand — `ACCOUNT_STATUS` = `ACTIVE`, `TOKEN_TTL` = `3600` — but never a
  value the rules above hide). Account numbers, CIF and client ids are written as they are (owner
  2026-10-23); still, an account-shaped value or a long digit run anywhere but a bare-number PROD value
  or a JSON number is an error (write `đã che` in that JSON field), and a table kept per account or
  customer is named only. The Business parameters tab leaves out a key that names a credential.
- **Note**: `trạng thái` for a row that is run-time state, not configuration (M7 does not compare it); else what a reader
  must know, such as `code đọc tên khác: KAFKA_BATCH_TIMEOUT`. The page shows it under the value.
- **Jobs**: one row per thing that runs on a schedule, of one of two kinds.
  - Kind `CronJob` — a Kubernetes CronJob that calls the app: Calls is `METHOD /path`; Headers lists
    names only, except the values of `x-channel`, `Content-Type`, `Accept`; never a `Cookie` or
    `Authorization` value.
  - Kind `Deployment` — a worker that runs all the time and reads its schedule from its arguments
    (a cobra command, robfig/cron): Deployment is the real Deployment name (one row per Deployment:
    one binary often runs as several, with other arguments, as PayHub `order-inquiry` runs for
    `retail` and for `trade`); Calls is the entrypoint path in the repo (`command/worker/order-inquiry`),
    which ties the row to the code; Schedule is the schedule argument; Body keys holds the other
    arguments, under the rules of PROD value; Headers is `—`. Add a Sources row for the Deployment
    (Kind `Deployment args`, its Repo).

  A schedule nobody sent yet is `chưa có`; its Ask SRE line says where SRE finds the live arguments;
  add their syntax from the code (the `Use:` of a cobra command) when you send the question. The page shows each schedule's
  format next to it: `cron 5 trường` or `cron 6 trường, có giây`.

The join gives the **System parameters** page (§7), `views/params.md` and these mismatches, matched
per repo over all its deployments: **M1** a key of `config.md` has no PROD value in the file for it or says
`không đặt` · **M4** the value does not parse as the type the code reads · **M7** a domain page writes `` `KEY` = `value` ``
(or `` `KEY` [scope] = `value` ``) and no row of the key has that value — a `check` error, because the value lives in two
places. (M2, M3, M5 and M6 of earlier versions needed the list of every key and route of the code; the numbers are not used
again.) The page also lists **what to ask SRE**: repos with no source and keys with no answer yet, both only for the keys
of `config.md`, and jobs whose schedule was not sent — names only, never a value. What else to ask is yours: an export that lacks a key the service
cannot start without (a Secret, `envFrom`), a config table with no export, a source older than the release.

**WARNING:** Never copy a file SRE sent into the store, a fixture, a log or chat. Read it, then
write only what the rule above allows; in chat, name keys and their state only. A copied ConfigMap
puts real bank credentials into a repo many people read.

## 7. Generated views

- `index.html` — one self-contained page for people: the L0 pages (Overview, System landscape, Contracts, Tech pointers, System
  parameters, Error codes, Data model, Wireframes) and one page per domain (Overview, Process, Rules, Data & states, Sequences,
  Operations, Decisions & open). Every id, step and arrow opens a side panel. It needs the network for bpmn-js and dmn-js.

  Deep links you may write in a message or a page:

  | Link | Opens |
  |---|---|
  | `#PT/process/SE_Redeem`, `#PT/process/Sub_Redeem` | a flow, a step or a subprocess, in the file that holds it |
  | `#PT/sequences/SE_Redeem`, `#PT/sequences/TP-02@T_Give` | the sequence of a flow, one of its arrows |
  | `#PT/drd/PT-SR03` | a rule |
  | `#L0/tp/PT`, `#L0/tp/TP-02`, `#L0/pointers/repos` | the touchpoints a domain uses, one touchpoint, Tech pointers by repo |
  | `#CT/CT-07`, `#CT/unknown`, `#ERR/<code>`, `#PARAMS/<KEY>` | a Contract, the ones nobody calls, an error code, a key |
  | `#ERD`, `#ERD/PT`, `#ERD/<table>`, `#WF/WF-02` | the data model, a domain's tables, one table, one screen |
- Process tab · *Edit diagram…*: the bpmn-js modeler (loaded only then) edits a copy of the flow
  shown and downloads it as `.bpmn`. The page never writes the store: save the file over the path
  the editor names, then run `ctx.py build` and `ctx.py check`. `build` and `check` never
  regenerate the DI, so the edits stay; only `ctx.py layout` rewrites it (see bpmn.md).
- `llms.txt` — what an agent reads first; it never reads the HTML.
- The package's entry files (the `CLAUDE.md` block and `.agents/rules/aidlc.md`) send any agent to
  `llms.txt` first, so a teammate's AI reads the store even when no skill is running. The skill writes
  no `CLAUDE.md`, `AGENTS.md`, or `.agents/` file.
- `views/*.steps.md` — the BPMN as numbered steps with ids, messages, data and branches.

## 8. Product-wide pages: ERD and Wireframes

Both sit next to the L0 Overview, one for the product, so a table or a screen is described once
however many domains use it.

**ERD** (`views/erd.svg`, page `#ERD`). Tables: every table any domain's Key data concepts names.
Lines: **solid** for a relation the code or the database declares — an Ecto association, a JPA
relation or a foreign key of a schema dump, read from the relation tables of `reference/data-model*`
(`| Table | Relation | To table | Field | Via |`) — and **dashed** for a logical
reference the store states in `reference/_relations.md`. Ends: a crow's foot for many, a bar for one;
the label is the joining column. Placement, router and labels are the landscape's; a label with no
free straight stretch is left out (its line keeps the tooltip) and counted in the build report.
`#ERD/<CODE>` fades every table that domain does not name. Clicking a table opens its side panel:
the domains that name it, its columns read from the column tables of `reference/data-model*` (Column,
Data type, Description; `NOT NULL` and `default <value>` show as labels in Description, only when they
say something), its relations (declared or logical) and the file it was read from. When a table name
is declared in several files (two databases can hold a table of the same name), the file that has the
most of the columns the domains' Key data concepts name for it wins: that is the table they describe.
On a tie, or when no domain names a column of it, a schema dump wins (it has not null and default),
and among dumps the one of the most tables. A table no file declares shows an OPEN note in the panel
and is listed in the build report (ℹ).

`reference/_relations.md` holds the references the application keeps without a key in the database,
each with the place that states it (code path or document); no source, no line:

```markdown
# Logical references

| Table | Relation | To table | Field | Source |
|---|---|---|---|---|
| `point_ledger` | N-1 | `member` | `member_code` | `points-core/internal/ledger/ledger.go` › `Append` (tra thành viên theo mã) |
```

Relation reads from Table to To table: `1-1`, `1-N`, `N-1` or `N-N`; Field is the column of Table
that holds the reference. A row whose tables no domain names, or whose pair the data model already
declares, is a warning and is not drawn.

**Wireframes** (`wireframes.md`, page `#WF`). Every screen running on PROD, once, with its controls.
The code is the source of truth; the UI/UX specification is an assumption to reconcile with it. A screen whose code is
not in the store's sources (an app another team builds, such as a partner's mobile app) still gets its entry, with
`⚠ OPEN-n` as its Code and every control `chỉ tài liệu`.

```markdown
# Wireframes

Các màn hình đang chạy trên PROD và control của chúng; code là nguồn đúng, đặc tả UI/UX là giả định.

## WF-01 · Tạo quà mới

- **Used in:** GC › UT_Create · PT
- **Code:** `points-admin/…/RewardController.java` › `create`
- **Spec:** UI/UX spec, Screen: Tạo quà mới

| ID | Component | Type | M/O | Data type | Validation | Rule | Behavior | Reconciliation | Source |
|---|---|---|---|---|---|---|---|---|---|
| C01 | Giá điểm | Number input | M | integer | Lớn hơn 0 | GC-BR01 | Báo lỗi ngay dưới ô | khớp | Spec, Screen: Tạo quà mới · `RewardController.java` › `create` |
| C02 | Hạng tối thiểu | Dropdown | O | NORMAL, SILVER, GOLD | — | GC-SR01/C2 | Để trống thì lưu hạng Thường | lệch → GC QĐ-1 | Spec, Screen: Tạo quà mới ghi bắt buộc · `RewardController.java` › `create` |

## WF-02 · Chọn quà trên app

- **Used in:** PT › UT_Choose
- **Code:** ⚠ OPEN-1

| ID | Component | Type | M/O | Data type | Validation | Rule | Behavior | Reconciliation | Source |
|---|---|---|---|---|---|---|---|---|---|
| C01 | Danh sách quà | List | M | rewards in stock | — | PT-SR03 | Quà chưa đủ hạng hiện mờ | chỉ tài liệu | Spec, Screen: Quà trên App Lá Xanh |

## Open questions

| ID | Question | Where looked |
|---|---|---|
| ⚠ OPEN-1 | Mã nguồn App Lá Xanh không có trong nguồn của store | repo `points-core`, `points-admin` |
```

- One `## WF-nn · <screen name>` per screen; the same name twice warns.
- **Used in** names the domains (`CODE`) or flow steps (`CODE › <element id or name>`) that use the
  screen; each must exist, several separated by ` · ` with the code each time (`GC › UT_Create · GC › UT_Edit`). **Code** is the screen's code (file › function), or `⚠ OPEN-n` from the
  page's Open questions. **Spec** (the UI/UX specification's screen) is optional. Write the path as
  `<repo>/<path>` from the template or widget you read: `check --repo` fails on a file the checkout
  does not have.
- **Calls** (`- **Calls:** mở màn → TP-40 · Chọn vai trò → TP-44 · Lưu → TP-05`) names, for each action
  of the screen that sends a request, the TP of that request, from the screen's action table (SKILL.md,
  Building); a request not drawn is `<action> → không vẽ: <why>`. An action that sends several requests
  lists their TPs with commas (`mở màn → TP-52, TP-54`); a screen that behaves differently when it adds
  and when it edits names the mode in the action (`mở màn thêm → TP-52 · mở màn sửa → TP-51, TP-52`); a
  request no template event starts names what starts it (`sau khi hộp thoại lưu → TP-50`). A screen that sends nothing has no
  Calls line, and one whose code is `⚠ OPEN` is not asked for it. A screen with a Calls line names in
  Used in the steps where its actions happen, not only the domain. `check` errs on a TP id the store
  does not define; whether the line holds every request is read in the code (claim sample, review),
  never checked by the script.
- **Every screen, every control.** Each screen running on PROD has an entry, or is named
  (its route, its class or its file) in the entry that covers it: list the screens from the frontend's router and the dialogs its
  code opens before you write, and tick them off; no script tells you which one is missing. Each control the
  template draws is one row: every input, dropdown, date picker, upload and button, a control shown
  only under a condition (its condition goes in Behavior), and the actions (`Lưu`, `Hủy`).
- **Never merge two fields into one row**: `Từ ngày` and `Đến ngày` are two.
- **An action on a list says on what it works** in Behavior: the rows ticked, the rows the filter shows, or everything of the period. Compare what
  the user sees selected, the number the dialog shows and what the request sends; a difference is a card. Read the words of a shared dialog for each action that opens it.
- **A frontend of another product** read only for the requests it sends to this product has no entries: its requests are
  touchpoints of the flows that answer them. A screen the project built inside it, or one where the user sees this domain's records, does
  have an entry: without it a BA cannot find the screen.
- **M/O is what the screen enforces**: `M` when the template marks the control required (`required`,
  a required validator, `*` in its label), else `O`. A backend constraint the screen does not enforce
  is not `M`: write the screen's value, and the backend's check in Validation.
- A list screen's columns are one row each, `Table column`.
- **Type** and **Data type** use the English terms for a control and a data type, whatever the
  store's language (`Text input`, `Number input`, `Dropdown`, `Date picker`, `File upload`,
  `Button`, `Table column`, `Dialog`; `string`, `integer`, `date`, `amount (VND)`, `boolean`). The
  product's own words stay as written: a list of values (`NORMAL, SILVER, GOLD`), a status, a code
  format (`code 049C…`), a product name.
- **Written for a BA, by reading the screen.** A screen's name is what a BA calls it (`Danh sách sản phẩm`), never a class
  or file name (`SanPhamDetail`, `PolicyPage`); a Component is the label the user sees, never a property
  (`startDate`, `otpCode`: two or more lowercase letters followed by capitalised parts; labels such as `pH`, `eKYC`, `iPhone` are fine); a cell never holds code cut off mid-expression (an odd number of backticks, brackets that
  do not close outside the code spans). No script sees these: read your rows
  again as a BA. Never generate entries
  from templates with a script.
- Every cell is filled (`—` when there is nothing). M/O is `M` or `O`. Rule holds BR, SR or case ids
  of the store. Reconciliation is `khớp` · `lệch → QĐ-n` (a card of a domain in Used in, or
  `lệch → <CODE> QĐ-n`) · `chỉ tài liệu` · `chỉ code`.

## 9. Contracts (`contracts.md`) and error codes

A Contract is one operation a system provides to others — an HTTP or SOAP route, an RPC, a database
procedure or function, a table or view another system reads, a topic, a file, a mail. It is written
once, with its fields and the error codes it returns; every caller is a touchpoint that points to it
(touchpoints-and-diagrams.md §1). Two routes the same handler serves are one operation. When a change
touches an operation, the reader opens its Contract and sees every caller in every domain.

```markdown
# Contracts

## CT-01 · Ghi nhận hóa đơn đã thanh toán

- **Provider:** Points Core
- **Kind:** HTTP
- **Operation:** `points-core · http · POST /v1/receipts`
- **What it does:** Nhận một hóa đơn đã thanh toán và cộng điểm theo PT-SR01.
- **Source:** `points-core/api/receipts.go`

| Field | Direction | Type | M/O | Meaning |
|---|---|---|---|---|
| `receipt_no` | sent | string | M | Số hóa đơn |
| `points_added` | received | integer | — | Điểm vừa cộng |

| Error code | When | Chain |
|---|---|---|
| `ERR_000919` | Khách bị chặn rút về ngân hàng | `PB004` → `PB-PB004` → `ERR_000919` |

## Retired IDs

- CT-05 → CT-01
```

- One `## CT-NN · <name>` per operation, the five bullets, then the field table and the error-code
  table (either may be left out). `## Retired IDs` is last.
- **Provider** is a system of the System table. **Kind**: HTTP, SOAP, RPC, Procedure, Function, Table,
  View, Kafka, File, Email.
- **Operation** is `<repo> · <kind> · <name>`, several separated by `;` when one handler serves several
  routes. For HTTP the name is `METHOD /path`, the full path joined over every group or scope of the router. `check`
  fails on a procedure or function the schema dumps do not declare (a partner's Contract excepted); it compares no other kind
  with the code, so after a release read the router again: a route that was renamed or removed is an Operation to fix or a
  Contract to retire. `check --repo` still fails when the file of the Source is gone.
- A touchpoint that points to the Contract calls or reads its Provider: its To is the Provider. A
  message (Kind Kafka, File, Email) may be written the way the data flows, from the Provider that
  publishes it to the system that receives it: then its From is the Provider.
- An operation of a domain that is not built yet gets its Contract here, with the fields this domain uses; the owner domain completes it later.
- A Contract no touchpoint uses is listed on the Contracts page under *Chưa rõ ai gọi*: you read the operation and found no
  caller (SKILL.md, Building › Who calls it). An operation nobody needs to know about gets no Contract; the domain page says so under **Not here** (§3).
- **Field**: every field a caller sends or reads, one per row, its business meaning in the store's language. **Direction** is `sent`,
  `received` or `both`. A field sent to a partner says where its value comes from (the column, the catalogue, the caller's own field). A
  touchpoint's `Fields used` names only fields of this table. Write the name the code uses, from the type
  the handler reads and the one it returns, parents included.
- **Error code**: the codes this operation returns to its caller, one per row (a cell `` `430`, `530` `` is read as two rows; a condition
  such as `` `STATUSCODE` khác `000000` `` is a `—` row with the condition in When). When says when it happens, and for HTTP the status that
  comes with it (`Chữ ký sai (HTTP 401)`). When an SR case decides it, When names the case. Each one, and each link of
  **Chain** (the codes across systems, from where the error starts to what the caller receives), has
  its row in `reference/error-codes.md` with the words the user sees (a partner's own code needs none). `check` prints one warning
  with the codes a Contract of the product returns that have no row: a typo, or words not copied yet. One code may carry other
  words on one branch (the handler replaces the text): give that branch its own row. When those words say something else than the
  rule they come from (`ERR_000919` tells a blocked customer to complete their contracts), write a
  decision card. An HTTP operation of the product needs this table. When the operation returns no code of its own
  (only a timeout or a transport error), write one row `| — | <when> | — |`.

## 10. Calls tables (`<flow>.calls.md`) and `reference/_tables.md`

A flow's sequence must show every call between systems, the middle hops and the database included.
The BPMN cannot carry that: it draws the business process and leaves the technical hops out. So each
flow has a calls table beside its `.bpmn`, under the same name, read **from the code**, one row per
call in the order the code makes them.

```markdown
# Calls: Tích điểm

Trace: `points-core/api/receipts.go` › `Create`

| Runs | Call | What | When | Step | Source |
|---|---|---|---|---|---|
| start | TP-01 | — | — | SE_Receipt | `points-core/api/receipts.go` › `Create` |
| then | TP-02 (read) | Đọc hóa đơn đã nhận theo số | — | — | `points-core/internal/earn/service.go` › `exists` |
| then | self Points Core | Kiểm trùng số hóa đơn | — | — | `points-core/internal/earn/service.go` › `exists` |
| end | start (response) | Lỗi 409 | số hóa đơn đã có | — | `points-core/api/receipts.go` › `Create` |
| then | self Points Core | Tính điểm của hóa đơn (PT-SR01) | — | BRT_Earn | `points-core/internal/earn/calc.go` › `PointsFor` |
| then | TP-03 (write) | Ghi giao dịch điểm | — | T_Add | `points-core/db/txn.go` › `Insert` |
| then | start (response) | Số điểm vừa cộng | — | — | `points-core/api/receipts.go` › `Create` |
```

A flow with two callers, a gateway, an answer that decides, work on other threads and a flow it opens:

```markdown
# Calls: Nạp tiền vào ví

Trace: `payhub/api/topup.go` › `Create` → `payhub/internal/topup/service.go` › `Run`; `payhub/api/branch.go` › `Create` → `payhub/internal/topup/service.go` › `Run`

| Runs | Call | What | When | Step | Source |
|---|---|---|---|---|---|
| start | TP-21 via Partner Gate | Yêu cầu nạp tiền | khách nạp trên app | SE_Topup | `payhub/api/topup.go` › `Create` |
| or | TP-22 | Yêu cầu nạp tiền | giao dịch viên nạp tại quầy | SE_Topup | `payhub/api/branch.go` › `Create` |
| then | TP-24 | Giữ tiền trên tài khoản ngân hàng | — | T_Hold | `payhub/internal/corebank/client.go` › `Hold` |
| then | TP-24 (response) | Mã giữ tiền, hoặc lỗi | — | — | `payhub/internal/corebank/client.go` › `Hold` |
| end | start (response) | Lỗi PB004 | ngân hàng không giữ được tiền | — | `payhub/internal/topup/service.go` › `Run` |
| then | TP-25 (write) | Ghi lệnh nạp | — | T_Save | `payhub/db/topup.go` › `Insert` |
| background | TP-26 | Gửi thông báo cho khách | — | — | `payhub/internal/notify/push.go` › `Send` |
| background (new) | TP-27 → ACC#SE_Posting | Hạch toán lệnh nạp | — | — | `payhub/internal/ledger/post.go` › `Post` |
| then | start (response) | Mã lệnh nạp | — | — | `payhub/internal/topup/service.go` › `Run` |
```

Here the app's request passes Partner Gate and the branch's does not, so only that row carries `via`; the rows below
run for both callers. `TP-24 (response)` has a row because the `end` under it depends on what came back. The notice and the
posting run in parallel with each other and with the answer, and the posting opens the flow `ACC#SE_Posting` in a frame.

**`Trace:`** is the path you followed through the code: each function, from what runs before the handler (a middleware, a guard) to
the last one that calls out, joined by `→`; two entry points of one flow are two paths separated by `;`. A check in a middleware that
can refuse the request is a `self` row with its `end` row, like one in the handler.

**Runs**

| Value | Meaning |
|---|---|
| `start` | the call that starts the flow, one row: the request of a screen (a person clicks, the app calls), of a scheduler, of another system, or an event. Another caller of the same flow is an `or` row right under it. Only a flow that no system call starts (a timer inside the system itself) has none. What the caller does first (fetch a token, load the screen) is a `then` row **above** it |
| `then` | after the row above. A later call from outside that goes on with the same flow (the bank reports the transfer the customer made after reading the screen) is a `then` row too, with its When; its answer is `TP-NN (response)` |
| `or` | instead of the row above: one run makes one of these calls. Every row of the group has a When |
| `background` | on its own thread. Consecutive `background` rows run in order with each other and in parallel with the `then` rows below |
| `background (new)` | the first row of one more thread, in parallel with the `background` rows above it too: a box of its own |
| `end` | when When holds, this row, then the flow stops: the rows below do not run |

`or` and `end` belong to the strand of the row above. A branch of several calls that stops: the same
When on each row, `end` on the last. In a flow opened by another, `end` ends only that flow.

**Call**

| Form | Meaning |
|---|---|
| `TP-NN` | the call of that touchpoint |
| `TP-NN (read)`, `TP-NN (write)` | required when its Contract is a Table or a View, and only then; a Procedure or Function is an ordinary call |
| `TP-NN via Auth Gate, Bridge` | the call passes through these systems, **all** of them, in this order: the touchpoint runs from the caller to the last system, and the ones between forward it. Use it even when a hop has a touchpoint of its own (one that covers every call through the gateway): it counts as shown. In a group of callers, only the rows that pass a gateway carry `via` (`start` `TP-22 via Partner Gate`, `or` `TP-23`). When the store has a touchpoint per hop and none from end to end, make the first one run from the caller to the last system, with that system's Contract, and write `via`. A hop gets a row of its own only when it does more than forward (it changes the content, or answers by itself; another path, method or header is still forwarding, said in Differs from contract), and then its own `(response)` row before `start (response)`. Give each pair of hops a label row, so the landscape has the line |
| `TP-NN → <CODE>#<start event>` | this call starts another flow, opened here in a frame; that flow's `start (response)` answers this call |
| `→ <CODE>#<start event>` | another flow starts here with no call (the process goes on by itself): nobody is answered, and an answer that ends that flow is drawn as a step that ends it. Its What and When are on the title of the frame. When this system does call (the flow's table starts with that TP), write the form above |
| `TP-NN (response)` | the answer to the last TP-NN above, when its place matters or it comes back with different results |
| `start (response)` | the answer to whoever started the flow |
| `self <system>` | a processing step inside that system; needs a What |

- **What** labels this very call in some 60 characters (80 for `self`), with When in brackets behind it: the sequence has two lines
  for both and cuts the rest with `…`. `—` uses the touchpoint's Business message. One TP `<system> → <its
  database>` per table serves every read and write of it: What tells them apart.
- **When** is the condition, in words of the business; `—` is always.
- **Step** is the id of the BPMN element, `—` when the BPMN draws no such step: normal for a hop.
- **Source** is the file and function, the document, or `⚠ OPEN-n` of this row; never "as above". A path
  starts with the name of its repo (`points-core/db/txn.go`): `fresh` finds the tables to read again by it.
- **Processing steps** (`self`): a step that uses what was just read or received **and** whose result
  decides to accept, refuse, branch or how much money moves: check for a duplicate, compare the balance,
  pick the source bank. Name its SR in What. Not a format change, a log line or a default value. The
  refusal is the row under it: `end`, `start (response)`, the code in What, the condition in When.
- **A technical failure** (the database or a partner cannot be reached) gets its `end` row when the caller receives a code for it, and
  a row saying what happens instead when the run goes on in spite of it; otherwise it stays in the touchpoint's On failure.
- **A loop** is a `self` row that says where it goes back to ("Đổi sang ngân hàng kế tiếp, làm lại từ bước
  kiểm nội dung"). A retry of one call stays in the touchpoint's On failure.
- **A token** is one row before the first call that uses it; when the code keeps it until it expires,
  When says so.
- **A cache or a lock** is no system and gets no row; a step it decides is a `self` row ("Không ai khác đang
  duyệt yêu cầu này"), a call it saves says so in When.
- The header is fixed; a `|` inside a cell is written `\|`.

**The database.** A system is a database when every Contract it provides is a Table, View, Procedure,
Function or Email and at least one is not Email. Each table worth drawing has a Contract (Kind Table,
Provider the database) and one touchpoint per system that uses it. Its field table lists the columns the flows of the store read or
write, not the whole table; a flow written later adds its own. Which tables those are is said once:

```markdown
# Database tables

Approved: <who>, 2026-10-10

| Table | Group | Why |
|---|---|---|
| `point_txn` | business | Giao dịch điểm |
| `receipt_log` | log | Bản ghi hóa đơn đã nhận; đọc lại để kiểm trùng |
```

| Group | What it holds | On the sequence | On the BPMN |
|---|---|---|---|
| `business` | transactions, business data, requests waiting for approval | yes | yes |
| `queue` | work a worker picks up, even when the table looks like a log | yes | yes |
| `config` | settings, catalogues | only in the flow that edits them, and in one that L0 draws as reading that set-up (bpmn.md §4); elsewhere the `self` row that uses one names it in What | only in the flow that edits them |
| `log` | audit, copies of incoming requests | a read or a write only when its result decides what runs next (a failed write that refuses the request), with the `self` row or the `end` row of that result right under it | no: say the effect a BA must know in words on the step |
| `temp` | scratch tables | no | no |

You sort the tables from the code; the Tech Lead approves the file once. When a `log` table is the only place
that holds money nobody has booked yet, say so in Operations too. A later update of a log row that decides nothing gets no row; when a reader needs
to know it, say it in the What of the row it follows (`Ghi kết quả; yêu cầu báo có cũng sang Thất bại`).

**A shared gateway** (a token, then the call through it) is drawn when it leads into a system of the
project: its touchpoints between two outside systems are allowed once a calls table names them. The BPMN
need not draw it.

`check` compares the table with the BPMN, the touchpoints and `_tables.md` (checks.md, FC1–FC10). It
cannot prove a table complete: a call that neither the BPMN nor a touchpoint mentions is found only by
reading the code (update-and-verify.md §6).
