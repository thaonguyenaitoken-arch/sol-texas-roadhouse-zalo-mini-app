# Touchpoints and the script-drawn diagrams

## Contents

1. Touchpoint table
2. Sequence diagrams (derived)
3. System landscape (derived)
4. Lifecycles
5. ERD (derived)

## 1. Touchpoint table

A touchpoint is every call between two systems **and** every system reading another system's data,
when at least one of the two is a core or core-module system (output-contract §2: the "we" of the
store). A system's call to its own database for business data is one too (output-contract §10). A call
between two shared or external systems is not a touchpoint, even on the product's path, unless a calls
table names it (a bank fetching a token from a shared gateway, then calling the product through it);
otherwise, when the reader needs that step, say it in the documentation of the BPMN step. A touchpoint
row with no core or core-module end that no calls table names is a warning. It is what lets a BA list the tasks a change creates: which system, which call,
which field.

**Contract first (4.0.0).** The operation a system provides — a route, an RPC, a procedure, a table or
view another system reads, a topic, a file, a mail — is written once, as a Contract in `contracts.md`
(output-contract §9): its fields and the error codes it returns. A touchpoint is one caller's use of a
Contract and keeps only what is its own. So when a change touches an operation, the Contract lists
every caller, in every domain; when it touches a field, the field shows the callers that use it.

```markdown
### POS cửa hàng → Points Core
| ID | From → To | Contract | Business message | Differs from contract | Fields used | On failure | Source |
|---|---|---|---|---|---|---|---|
| TP-01 | POS cửa hàng → Points Core | CT-01 | Hóa đơn đã thanh toán | — | `receipt_no`, `amount`, `member_code`, `points_added` | POS gửi lại sau 5 phút, tối đa 3 lần | `pos/sync/receipt_sender.go` |

### Sale app → Points Core
| TP-04 | Sale app → Points Core | CT-01 | Ghi hóa đơn bán qua Sale | `channel` = `sale` | `receipt_no`, `amount`, `channel` | Sale nhập lại | `sale-app/receipt.ex` |

### Kho dữ liệu BI reads Points Core
| TP-03 | Kho dữ liệu BI → Points Core | CT-03 | Số dư điểm hằng đêm | — | `member_code`, `balance`, `tier` | Báo cáo sáng hôm sau thiếu số | Tài liệu bàn giao §4 |
```

- **Contract**: the `CT-NN` of the one operation this caller uses. A caller that uses two operations
  has two touchpoints. Two callers of one operation are two touchpoints under one Contract, never
  one touchpoint.
- **Differs from contract**: only what this caller does differently — a flag it always sets, a
  subset of the operation, its own timeout; `—` when nothing differs. Never repeat the Contract.
- **Fields used**: the field names this caller sends or reads, each one in backticks and in the
  Contract's field table; no meaning in brackets — the meaning stays in the Contract. When the
  caller's code is not in the store's sources, `⚠ OPEN-n`.
- Header exactly as above; every cell filled (`—` when there is nothing).
- `From → To` uses system names from the System table in `index.md` (an error otherwise: the
  landscape needs the system's Zone). To is the Provider of the Contract (a Kafka, File or Email
  message may run the way the data flows, From = Provider). For a data read, From is the reader.
- **Field lists make impact analysis possible**: name every field, never "customer info". A
  Contract gives each field its business meaning.
- Every request a screen sends is a touchpoint of the step where the user acts: a delete, a save, an
  export, a dropdown whose change loads the next list. A call that loads the values a user picks from,
  or the figures the user decides on, when the screen opens, is a touchpoint of the step that shows the
  screen. The screen's action table (SKILL.md, Building) is where these calls are found; the entry's
  `- **Calls:**` line names each TP (output-contract §8).
  - **One TP per caller system and Contract**, shared by every screen and step of that system that
    sends the request (the user form and the account page both load the country list through one TP);
    a second TP only when a caller uses the Contract differently (other fields, another outcome shown).
  - **A screen that reads another domain's data** (a dashboard that loads lots of the crop domain) stays
    in the domain of the flow the user is in; its TP names the other domain's Contract, which is written
    once wherever it already is.
  - **An action that only opens another screen** (a list's Sửa button opening a dialog) sends nothing of
    its own: the opened screen's requests belong to that screen's entry and steps; the list's `Used in`
    names the step that opens it.
  - **A request every route sends** (a route guard, an interceptor or a session check that loads the
    account and its permissions on any page) is written once, on the login or session flow, with its TP
    and Contract; it is not repeated on each screen's Calls line, and a review does not count it missing
    there.
  - **A request to a route PROD does not have** (the code calls `/api/tb-forms/create`, the API has no
    such route, so the button always fails) is a defect the BA must see: no TP and no Contract, but the
    entry's row says what the user sees (`luôn báo lỗi`), the Calls line says
    `<action> → không vẽ: route không có trên API`, and the report lists it. A screen no link or route
    opens on PROD keeps its entry with `không vẽ: không có đường mở trên PROD` for its requests.
- **A caller no source names.** When something hints at it (a channel code, a key name, a document), use that system and say it is
  a guess wherever a reader meets it: the Business message, the pool's documentation, the label row, `⚠ <CODE> OPEN-n` as Source. With no hint, use one
  system row `Bên gọi chưa rõ` (Zone `external`, Role `⚠ <CODE> OPEN-n của từng touchpoint`) as From. Either way the flow starts with that TP. An operation
  with no sign of use at all gets its Contract only, and no flow.
- Record both directions: who we call, and who calls or reads us. For each core and core-module
  system, read: its outgoing calls in the code; the routes, RPCs and topics it serves; and the
  accounts, views and connection settings other systems use to read its database. Readers that
  pull data straight from the database are the ones most often forgotten.
- A system gets a row in the System table when it is an end of a touchpoint, the Provider of a
  Contract, or a pool or lane of a BPMN. A row that is none of these is a box with no line (warning).
- One heading per system pair, written as the value of `From → To` (`### POS cửa hàng → Points Core`).
  Put a TP under `### <Reader> reads <System>` when it is a data read: the map and sequences draw
  it dashed. A pair that has both calls and reads gets one heading of each kind. The one TP of a system
  that reads and writes a table of its own database goes under `→`; its rows say `(read)` or `(write)`.
- `TP-NN` is unique in the store. A call shared by two domains is written once, in the domain that
  owns the call, and linked from the other.
- Name the TP in the calls table of each flow that makes the call, and in the BPMN where it draws the
  step: on the message flow, or in the documentation of the step that makes the call. A TP that no
  calls table and no element names gets a warning: no flow of the store makes that call.

## 2. Sequence diagrams (derived)

The script draws one sequence diagram per flow (one flow file, bpmn.md §2) from its calls table
(output-contract §10), row by row, whatever the BPMN mentions; you never draw one by hand. Its file is
`views/<CODE>-seq-<start event id>.svg`. A flow with no calls table has no sequence: the Sequences tab and
`check` (FC9) name it. A collapsed subprocess has none of its own; its calls are rows of its flow's table.

- **A called flow opens in a frame** that carries its name (click it: that flow's own sequence), with the
  rows of its table inside, several levels deep. Its `start` rows are left out: the caller's row is the
  call. A called flow with no table is an empty frame. When no call opens it, the
  title also says when it runs, and `ends here` when the caller stops after it.
- **Alternatives** (`or`) are the compartments of one `alt` frame, each named by its When, with its return
  inside. **A background strand** is a dashed box whose title says it runs in parallel with what follows;
  two threads are two boxes.
  A row that stops the flow (`end`) says `ends here` under its arrow.
- **Returns**: a call comes back after the calls made inside it, with the received fields; a call whose
  answers are rows of the table gets those instead, `<What> [<When>]`, each where it stands. An answer to
  several callers is one line with a head at each. A write to a table has no return; a read has one.
- **`via`** draws each hop and takes the answer back through them; callers who came over the same hops hear
  one answer. The landscape has a line From → To and one for each label row of a pair of hops.
- **A processing step** (`self`) is a loop on its own lifeline; a system that really calls itself (its own
  API, a topic it also reads) is a touchpoint with the same From and To, and a loop too.
- An arrow reads `CT-NN · <What>` with its condition under it, two lines at most; the panel shows all of it:
  What, When, how it runs, the Source of the row, the BPMN step when there is one.
- **What a touchpoint gives its arrow**: the received fields of its Contract that Fields used names (every received
  field when it names none) label the return; the Contract's Kind followed by Differs from contract says how it runs.
  A call is asynchronous, with no return, when those words start with Kafka, CDC, a topic, a queue or a webhook, or
  say `async` or `bất đồng bộ` outside code spans, or name Spring's `` `@Async` ``; write `(async)` in Differs from
  contract for any other fire-and-forget call. Kind alone (Email, File) does not make a call asynchronous: a file
  download answers its caller. Write `(ack)` there for a call the callee answers at once and then goes on (`000000
  ngay, gửi tiếp sau`): its return is drawn right after it, and the callee's next calls are not inside it.
- **Lifelines** stand in order of first appearance; their header boxes repeat at the bottom, and hovering a lifeline
  shows the system's name. An activation bar spans each open call.
- In the HTML, clicking an arrow opens the panel of the call, then its Contract with that touchpoint first; the step
  button jumps to the element in the process, and an element's "in sequence" button jumps back to the arrow. Tab
  reaches each call and Enter opens it.

The page shows no calls table of its own: the sequence is how people read it. AI reads the file
(`llms.txt` lists it). To change a sequence, change the calls table.

## 3. System landscape (derived)

A C4 picture: one box per system, filled with the colour of its Zone (`core`, `core-module`,
`shared`, `external`; people are person boxes), and a legend line that names the colours. Only the
outside parties sit in a frame (External); the core and core-module systems are not folded into one
box, so the picture shows which system does which part of the solution and the calls between them.
Drawn from the System table (`| System | Role | Status | Zone |`; people are rows with Zone `person`)
and every touchpoint of every domain: one line per pair of systems, core–core pairs included, with
arrowheads for the directions used and the number of touchpoints; dashed when all of them are data
reads; retired systems dashed and faded. The label of a line is written by you, one per pair of
systems, in the label table (`| From | To | Label |`) under the System table, and the Tech Lead approves it;
it is not built from the touchpoints. A box shows the system's name; its Zone and Role are in the
tooltip, the Role also in the side panel. A box with more than six lines grows, so its lines leave room
for their labels. Clicking a system lists its own touchpoints.

The script places every box and routes every line, and warns on text or a line it cannot place; the build still passes. Shorten
a label only when no meaning is lost; otherwise keep the text as the code has it and report the warning: the content is never
bent to fit the picture. There is no system picture per domain; the domain's Overview shows its Flows
table, generated from the BPMN.

If the product needs a picture the table cannot express (zones, network boundaries), draw an SVG
by hand in `diagrams/`, start it with `<title>` and `<desc>`, and reference it with
`![…](../diagrams/x.svg)`; keep it as a supplement, not a replacement.

## 4. Lifecycles

Anything with states (an order, a contract, a code, a request) gets a lifecycle table in
`## Data & states`; the script draws the state diagram:

```markdown
### States of Mã quà

Where in data: `gift_codes.status`

| From | Event | To | Value | Rules |
|---|---|---|---|---|
| (start) | Đổi quà thành công | Đã phát | `ISSUED` | PT-SR03/C3 |
| Đã phát | Khách dùng tại quầy | Đã dùng | `USED` | — |
| Đã phát | Quá 30 ngày | Hết hạn | `EXPIRED` | — |
| Đã dùng | — | (end) | — | — |
| Hết hạn | — | (end) | — | — |
```

`(start)` and `(end)` are the pseudo-states. Use the state names the business uses (and that the
glossary defines). Rules cell: ids of the rules that cause the transition, or `—`. Write the table from the code's writes of that column,
every one of them: a transition left out is the one support asks about.

**Where in data** (the line between the heading and the table) names the `` `table.column` `` that
holds the state, so a reader can find the rows in a given state. When the state is whether a row
exists (a client is on a list or not), name `` `table` `` and say so after it, in the store's
language: `` Where in data: `allowed_client` (mỗi khách một dòng) ``. **Value** is the value of
the To state there: a stored value in backticks (`` `0` ``, `` `completed` ``), or words when the
state is the presence of a row (`có dòng`, `không có dòng`); `—` for `(end)`. A From state takes the
value of the row that leads to it, so each state's value is written where the state is first
reached; one state has one value. The values come from Key data concepts of the same page (the value
rows of that field). When the store cannot say where the state is kept, write
`Where in data: ⚠ OPEN-n` with an Open question, and `—` as every Value; never guess. The HTML shows
the table under the state diagram, with `state = value` in From and To.

The script draws the state diagram like the landscape. An event too long to place is a warning, handled as above.

## 5. ERD (derived)

One ERD for the product (`views/erd.svg`, the ERD page of the view). Its tables are the tables the
domains' Key data concepts name (output-contract.md §3); you never list them twice. Its lines come
from what is declared, never guessed:

- **Solid**: a relation the code or the database declares — an Ecto association, a JPA relation, a
  foreign key of a schema dump — read from the relation tables of `reference/data-model*`.
- **Dashed**: a logical reference the application keeps without a key, which you write in
  `reference/_relations.md` with the place that states it (output-contract.md §8). Look for them in
  joins in the code (`join(... on: a.x == b.y)`), in inserts that copy an id, in column comments.
  No source, no row.

Ends are drawn crow's foot (many) and bar (one); the label is the joining column. The script
places it; a label with no free stretch is left out (the line keeps the tooltip), and tables with no relation sit under the others.
`#ERD/<CODE>`, also the *Show on ERD*
link of a domain's Data & states, fades every table that domain does not name.
