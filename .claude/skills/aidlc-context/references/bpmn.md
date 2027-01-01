# BPMN conventions

One BPMN 2.0 **collaboration per flow**: each flow of a domain (one start event to its end events)
is its own file, `diagrams/<code>/<flow>.bpmn`. The diagrams are descriptive BPMN with the meaning
the standard gives each symbol — not executable models. They show the business process only; the
technical detail lives in the rule and touchpoint tables the diagram links to.

## Contents

1. What goes on the diagram
2. One file per flow
3. Linking elements to rules and touchpoints
4. Levels: L0, L1, collapsed subprocesses and call activities
5. From a business sentence to a symbol
6. Layout (DI) that passes the checks
7. Skeleton
8. Sources

## 1. What goes on the diagram

- **People are pools.** Each role that does a step itself (Khách, Ops, Kế toán, a treasury desk
  that approves) is a pool with its own process; its name is the role's `person` row in the System
  table of `index.md`, which is how the script tells a people pool from a system. The **interface**
  the person uses (the product's app, the customer's own bank, the back office, the accounting
  software) is a **lane** of that pool. A role that only supplies data or a dump has no pool. One
  pool with a lane per person hides what passes between them (OMG §5.1); separate pools show it as
  message flows (OMG §6.3, figure 6.4).
- **Every core or core-module system that takes part in the flow is a lane** of one platform pool
  (the product), at C4 container level: one lane per system, named exactly as its row of the System
  table (output-contract §2). A core or core-module system that only forwards (a bank gateway the
  project built a module in) is a lane too, with a step named after what it forwards, because it is
  part of the solution and the flow does not complete without it. A call between two systems of the
  pool is not a message flow: name its TP in the documentation of the step that makes it. A shared
  system that only passes a call on (an auth gateway) needs no step: the flow's calls table shows it, and
  so does the sequence (output-contract §10). Two exceptions: a database of the project is drawn as data
  stores (§2) in the lane of the system that owns it, not as a lane of its own; and a core frontend a
  person works in (the product's app, the back office web) is the interface lane of that person's pool,
  which counts as its lane.
- **A party outside the organization, and a shared system of the organization, is a black-box
  pool** (participant without `processRef`): the project built nothing in it, so no rule of the
  project runs there.
- **Tasks are business steps**, named with a business verb in the store's language: "Kiểm điều
  kiện đổi quà", not `CanRedeem()`, not `POST /redemptions`, not a job or table name. Do not
  draw a step for a hop inside one system.
- **One interface, one journey.** Work a person can do on two of the product's frontends (log in on
  the Web or in the App) is two flows, one start each, in their own files; a gateway never chooses
  the interface. One flow holds two interface lanes only when one case passes from one to the other,
  and the step that hands it over is drawn (the person receives the e-mail, opens its link on the
  Web: a catch event or a receive task, in either lane). Every screen the
  journey uses has its step. The script warns on both mixes when both lanes are frontends of the
  product (A8); the person's own bank is another interface, not a journey of the product.
- **A person's step names its screen.** The documentation of a user task names its wireframe entry
  and the controls it uses (`WF-20/C01, C03`): the screen, the button and the fields are written once,
  in `wireframes.md`; the step only names them (the script does not check these ids).
- **The steps of a screen's requests** (SKILL.md, Building › Every request a screen sends): one user
  step per action that sends a request, named as the user acts and carrying its TP; actions that send
  the same request (search and paging of one list) share one step. A request whose answer only shows
  data (a list, the values of a dropdown) needs nothing more; a request that changes data or makes the
  system decide (save, delete, a rule) also has a step in the lane of the system that answers (`Lưu
  người dùng`, `Xóa vai trò`), so that system is a lane of the platform pool, as above, and a gateway
  with a named end for each refusal the code returns (`Vai trò đang gán cho người dùng`). A reload the
  screen sends after an action (the list after a dialog saves) is a TP of the step of that action.
- **A list screen with several actions**: the step that opens it (with the TPs that load it) → an
  exclusive gateway `Thao tác?` → one branch per action that sends a request (Thêm, Sửa, Xóa, Xuất),
  each to its own end; an action that opens a dialog goes on to the dialog's steps. A flow past about
  twelve steps splits by sub-journey into a file of its own, keeping its element ids, and the reader
  reaches it from where the user starts it: a call activity at the step that opens it in the parent
  flow, or a step of L0 (`diagrams/overview.bpmn`). A split-off flow nothing reaches is lost to a BA
  who starts from L0.
- **Step names are unique within a domain.** `Applies at` of an SR and `Used in` of a screen find a
  step by its name; two steps called `Chọn vai trò` cannot be told apart (`Chọn vai trò khi tạo người
  dùng`, `Chọn vai trò khi phân quyền`).
- **Message flows** connect pools:
  - between the platform (or any system pool) and a black-box system: a call between systems,
    so a touchpoint — it must carry its `TP-NN` (error otherwise);
  - between a people pool and anything: what a person does on a screen, or with their own bank.
    It needs no TP; its documentation names the screen or route the person uses
    (warning when it has no documentation). It is not an `⚠ OPEN`: OPEN is for
    questions no source answers.
  - **Its name is the data that crosses**, sent or received: `Đơn hàng: mã đơn, số tiền, kho giao`,
    `Kết quả thanh toán, hoặc mã lỗi`; not the act (`Yêu cầu thanh toán`, `Gửi yêu cầu`). A message
    flow out of an end event that reports a failure needs no name: the end event's name says what happened.
- A step done outside the organization by someone without a pool of their own (a customer paying
  into a bank, when the customer has no pool in this flow) joins the flow with a **sequence
  flow**, never a message flow.
- Do not add a legend or explain symbols; readers learn BPMN or ask an AI. A step that checks
  several rules may carry a **text annotation** that lists them, one short bullet per rule (`- Trong
  giờ 08:00–16:00, T2–T6`, `- 0 < số tiền ≤ hạn mức`), linked to the step by an association: it
  tells the reader what the step checks, and is not a legend. The rules themselves stay in the
  domain page; the annotation names no id.
- These rules draw the detailed collaboration of one flow (OMG §6.2, figure 6.2: a pool per
  participant, message flows between them). The L0 process is the high-level model of OMG §6.1
  (figure 6.1: one pool, a lane per role) and has its own rules in §4; the two do not contradict.

## 2. One file per flow

- A **flow** is a top-level start event that no message flow reaches, and everything its walk
  reaches: sequence flows, then message flows into another pool (through a black-box pool and on
  along that pool's own outgoing message flows), until the end events. A start event a message
  flow reaches (Ops gets an e-mail, a bank sends a credit note) continues the flow that sent it; a
  start event reached only from a pool no earlier step wrote to (a partner starts the flow)
  is the flow's own start. What the flow sends back to that partner is an answer, not an earlier step: draw it.
  Two flows the same partner starts look, in one file, like one flow and a call back: give each its own file. A call back
  belongs to a flow only when the flow shows the request it answers (warning when a start event is reached from a pool the
  flow only answered from an end event).
- One file holds exactly one flow and one collaboration: `diagrams/<code>/<flow>.bpmn`, `<code>`
  the domain code in lower case, `<flow>` a short slug of the flow (`diagrams/dep/nap-tien.bpmn`).
  Name the flow on its collaboration after the capability it gives the business, and say what it
  does in one to three sentences as the collaboration's first child:

  ```xml
  <bpmn:collaboration id="Collab_DEP_NapTien" name="Nạp tiền vào VA">
    <bpmn:documentation>Khách chuyển tiền vào VA của mình; hệ thống ghi khoản nạp vào tài khoản đầu tư, hoặc
    giữ lại cho Ops duyệt khi ngoài giờ hay vượt hạn mức.</bpmn:documentation>
    <bpmn:participant … />
  ```

  The Flow picker, the Flows table of the Overview (Flow · Who takes part · What it does) and the
  sequence title use the name; the Flows table and `llms.txt` use the documentation. A missing name,
  a missing documentation is a warning; without a name the flow is
  called after its start event.
  The Process section of the domain page lists every file of the domain, one path per line, in the
  order the view lists the flows:

  ````markdown
  ```bpmn
  ../diagrams/pt/doi-qua.bpmn
  ../diagrams/pt/tich-diem.bpmn
  ```
  ````

- Element ids are unique across the files of a domain (the deep link `#<CODE>/process/<id>`
  lands on one element) and never change when a file is split, merged or redrawn: keep the id of
  every step that survives.
- Two flows that meet through data (one writes a record in a state, another picks it up on a timer
  or a condition) share a **data store** of the same name: the writer has a data output
  association to it; the timer or conditional start event of the reader names it (data
  association or documentation) when the data starts the reader. When a person starts the reader
  and one of its steps uses the data (opening a lot needs the greenhouse and the variety), the start
  stays as it is and that step has a data input association from the store. Two flows that meet
  through a message are one flow (above).
  A person who picks up records that reached a state ("Ops sees a failed collection in the list")
  starts with a conditional start event that names the data store, not a none start: the process
  starts when a data condition becomes true (OMG §5.3 figure 5.4, "Stock level below minimum"). The
  line between the two: conditional when the person's work list is the records in that state (the
  state is why they act); none when the person decides to act and picks a record as input (the record
  is what they act on). A person's start
  whose name holds a state of a `### States of …` table is nearly always conditional. Naming the data store
  is this skill's rule, not OMG's.
- **Data the project keeps** is drawn where a reader needs it to follow the business: transactions,
  business data, requests waiting for approval, a queue a worker picks up. Never audit tables or copies
  of requests: say their effect in words on the step ("mã yêu cầu coi như đã dùng, gửi lại bị báo trùng").
  - The data store hangs on the step that **writes** it, never on a gateway or a `businessRuleTask` (A11): a
    step that decides and writes is two steps.
  - It shows the state written (`Lệnh chi [Khởi tạo]`) when the object has a `### States of …` table.
  - A read is drawn only when the data decides the next step.
  - Steps that only move a record through in-between states share one write, in the state the reader
    needs to know.
- A **scheduled job** (a `@Scheduled` method, a Quartz or node-cron trigger, an Oban crontab entry, a Quantum job, a
  GenServer that arms its own timer, all found by reading the code; a Kubernetes CronJob or a worker
  Deployment is a row of Jobs in `reference/_prod-config.md`) is a flow that starts on time: draw a **timer start
  event** and name the job in its name or documentation, by the handler (method, module, or its last dotted part:
  `MailWorker` for `MyApp.Workers.MailWorker`), the deployed job's name (or its last words: `retry-sync`), or the
  schedule text; a time expression equal to the schedule names it too. A job that runs by calling an operation of the
  platform (a CronJob that sends an HTTP request) may instead be a scheduler pool whose message flow, with its TP,
  reaches a **message start event** that names the job the same way. Every job you find is in one of two places: a
  timer or message start of a flow, or, when no business flow depends on it (a vendor token refresher, a cache sweep),
  a line of the `## Operations` section of the domain page. No script looks for the jobs you left out.

## 3. Linking elements to rules and touchpoints

Put ids in `<bpmn:documentation>`, after a short business sentence:

```xml
<bpmn:businessRuleTask id="BRT_Check" name="Kiểm điều kiện đổi quà">
  <bpmn:documentation>Xét đủ điểm và đủ hạng. PT-SR03, PT-BR03. Calls: TP-02.</bpmn:documentation>
</bpmn:businessRuleTask>
<bpmn:messageFlow id="MF_Give" name="Phát mã quà" sourceRef="T_Give" targetRef="Part_POS">
  <bpmn:documentation>TP-02. POS in mã quà cho khách.</bpmn:documentation>
</bpmn:messageFlow>
<bpmn:messageFlow id="MF_Choose" name="Chọn quà" sourceRef="UT_Choose" targetRef="SE_Request">
  <bpmn:documentation>Màn Quà của App Lá Xanh, route /gifts.</bpmn:documentation>
</bpmn:messageFlow>
```

- Rule ids (`PT-BR03`), SR ids (`PT-SR03`) and single cases (`PT-SR03/C2`) can sit on tasks,
  gateways, events, sequence flows (branch conditions) and data objects.
- `TP-NN` on a message flow between systems is mandatory; on a task it means "this step makes
  that call". The sequence diagram is not drawn from either: it comes from the flow's calls table (output-contract §10).
- The response of a call is a message flow back along the same TP (receiver to caller; to a people pool it may name no
  TP, §1). Draw it where the result decides what happens next, the refusal and error paths too. How each call is answered,
  step by step, belongs to the calls table.
- An end event of a refusal says in its sentence the error code as the code returns it, then the ids:
  `Mã lỗi ERR_000914. CT-11.` An id is not a value: the steps text drops every id, so `Mã lỗi: CT-11` reads as nothing
  (warning). The same code stands in the SR case and in the Contract.
- A message flow naming two TPs or more with the same From → To (`TP-72, TP-74`) means one of them, never both; with
  different From → To it is a chain (`TP-22, TP-146`: PartnerBank → PayHub, then PayHub → CoreBank). Two calls that both happen
  with the same From → To are two message flows.
- Every id must exist in some page (the script fails otherwise). An SR named on an element should
  list that element in its `Applies at:` (warning otherwise). `Applies at` names elements of the
  domain's own flows, `"Kiểm điều kiện đổi quà"`; an element of another domain is written
  `"WDR › Element name"` (the code, `›`, the name), and must exist in that domain's flows.
- A rule or case named in the Rules column of a lifecycle table (`### States of …`) is named by
  some element of the domain too — the step that decides that change of state by the rule, not the write that only records
  it, which names no rule (rules.md §3, `Applies at`) (warning otherwise;
  a case counts when its SR is named, a BR when an SR implementing it is named; `—` rows are exempt).
- The HTML badges each task with the number of BRs and SRs named on it, and outlines it in red
  when one of them (or one case of a named SR) is `lệch` or `chỉ tài liệu`.

## 4. Levels: L0, L1, collapsed subprocesses and call activities

- **L0** (`diagrams/overview.bpmn`): the happy path of the whole product for quick understanding,
  left to right (OMG §6.1); lanes by role plus one lane for the product; each step is a **call
  activity** whose `calledElement` is `<CODE>#<start event id>`: it calls a whole flow of that
  domain, resolved across all its flow files. A call activity that targets a task, gateway or
  subprocess inside a flow resolves but warns: a call activity
  calls a process, not a step of one (OMG §7.2.3). A lane, flow or unknown id is an error. The
  main path has the accent colour. A daily cycle is not a node: it is a rule or a system process,
  drawn as a timer event when the process needs one.
  - The call activity is the skill's link from an L0 step to an L1 flow, so that a click on the step
    opens the flow. It is not the BPMN call of a reused process: a called process starts with a
    plain start event and only its caller starts it (OMG §5.3, figure 5.5; §7.2.3), while an L1 flow
    keeps its own trigger.
  - **L0 is the journey of the product's main case.** Before drawing, name the case the product
    carries through several flows, from the first step to the last (một vụ canh tác from planting to
    the consumer's scan, một khoản vay from application to payout, một đơn hàng), and draw its steps in
    order on the main path, a lane per role that does them. A product whose flows a person starts at
    will (each a none start) still has a journey: a later step uses what an earlier one made. Name
    the collaboration after the case ("Lá Xanh Rewards — một hội viên, từ tích điểm đến nhận quà").
    Side-by-side chains of one step each tell a BA nothing the domain list does not: draw them only
    for flows that really start on their own trigger (a partner's message, a schedule).
  - **Set-up is its own chain.** Work done once for many cases (set up units, accounts, catalogues,
    templates, standards, stock) is not the case: it gets its own chain with its own start, placed
    before the case chain, and each of its steps has a data output association to a data store on
    L0 named after what it makes, with its state when it has one (`Danh mục quà [Đang mở]`), under the
    same name as the data store of the L1 flow. The case step that uses it has a data input
    association from that store. Never a sequence flow from set-up to the case: A → B says the same
    case goes on, and a store many cases share (a unit, a catalogue) is not this case's record.
  - A step is a business capability of the product at a high level, named after the business
    ("Chi hộ", "Thu hộ qua VA"), not after one caller's call or one system's job (OMG §6.1: abstract
    tasks, the main steps only). When several L1 flows make one capability (a payout one order at a
    time and by batch), the call activity points to its main flow; the reader finds the others in the
    domain. Keep L0 to one screen: a step the case does not need (log in, reset a password, edit a
    profile, read notifications, export a report, maintain a catalogue no case step reads) and a
    background job or sync that no main step needs stay in their domain. List the flows you leave out of L0 in the report,
    so the Tech Lead sees the omission.
  - The lanes are the internal roles plus one lane for the product. A customer, a partner, and a
    shared system that starts a flow, is a black-box pool: its message flow reaches the start event
    of the flow it triggers, and a message flow may go back to it at the end (OMG figure 6.1: VIP
    customer → "question received", "Explain solution" → VIP customer). When the party starts a later
    step of the case ("Chọn quà" after "Tích điểm"), its message flow reaches that step. Callers that make the same
    business call are one pool, named with the systems it stands for ("Hệ thống nghiệp vụ của công ty
    (Core qua cổng tích hợp, Sale app, Mobile app)"). A message flow on L0 needs no TP: the touchpoints are in the L1
    flows.
  - Each independent trigger has its own start event, of the type the trigger is: message (a party
    sends), timer (a schedule), conditional (a data condition becomes true, OMG §5.3 figure 5.4), none
    (someone inside the organization decides to start). A trigger is independent when its flow does
    not work on a record an earlier step of this case made; a later step of the case has no start
    event of its own on L0. Never chain the steps of unrelated cases.
  - A sequence flow A → B means the same case goes on: B happens because A ended that way, or a
    person goes on with the record A made for this case (B reads it) (OMG §5.1). When only one result of A leads to B, put an exclusive gateway after A that routes on A's
    result and draw B on that branch: the gateway only routes, the decision is in the flow A calls
    (OMG §5.1). Work that passes to another role is a sequence flow from that branch into the role's
    lane (OMG figure 6.1, "can handle myself? — No" → 1st level support). A parallel gateway is for
    work of the same case done at the same time. The order on L0 is the order the data forces: when
    B needs only what an earlier step C made (the lot, the order), B branches from C, even if people
    usually do it after A; write the usual order in the collaboration's documentation. Data B can do
    without (a diary a scan shows when there is one) is no reason for a sequence flow or a join: draw
    it as a data store on L0, written by the steps that make it and read by B.
  - Check each link against the L1 flows, because two separate flows meet only through
    data (§2): no script does. For a sequence path A → B, the flow B calls reads a data store that flow A writes:
    its start event names it (the data starts the flow: a conditional or timer start), or one of its
    steps has a data input association from it (a person starts the flow and the step uses what A
    made: "Ghi nhật ký" reads `Lô canh tác`, which "Mở lô" writes). A data store on L0 is written by
    the flow of each step with an association to it and read by the flow of each step with an
    association from it, and only a call activity writes or reads one there. Never turn a none start into a
    conditional start to make a link hold: a conditional start says the data starts the flow; when a
    person decides, the start stays none and the step that uses the data reads the store.
  - That is necessary, not enough: it shows only that B reads something A writes, on any branch of
    B's flow. Draw A → B only when B works on the record A's run made for this case (this lot, this
    order) and needs it; a shared store (a unit, a catalogue), data B can do without, or two steps
    that each update the same record in either order are no reason for an arrow.
  - A step whose called start is a none or conditional start that names a data store, but that
    follows a start event of L0 directly, does not show where its work comes from, unless L0 draws that store as its input and another step that writes it; a timer
    start is exempt,
    because a scheduled run that reads what many flows wrote has its own start.
- **L1** (one file per flow, §2) is the detailed collaboration of one flow (OMG §6.2): the people
  pools, the platform pool with its system lanes, the black boxes, and the message flows between them.
- A **collapsed subprocess** is optional. Split one out of a flow when the flow has 8 or more
  activities, or has an exception path of its own (error, cancel, reverse), or the part is reused
  elsewhere. It is the same process drawn on two diagrams (OMG §7.2.2): give it its **own
  `BPMNDiagram`/`BPMNPlane`** whose `bpmnElement` is the subprocess id, and mark its shape
  `isExpanded="false"`; without a plane it cannot be opened — the script fails.
- A **call activity** inside a flow calls another flow (a separate process that really is reused,
  OMG §5.3, §7.2.3). Do not use it for a step that merely looks like one in another domain: draw
  the step, and let the rule's `Applies at` name both places.
- **Error and escalation end events** tell a parent: they are caught by an error / escalation
  boundary event on the subprocess that holds them, or on a call activity that calls their flow
  (OMG §5.3). With no catcher, use a none end event named after the result (warning otherwise).
- Sequence diagrams (touchpoints-and-diagrams.md §2): one per flow, from its calls table, never from the BPMN.

## 5. From a business sentence to a symbol

Write the business sentence first, then draw the symbol it needs. The script checks the rows marked ✓.

| The sentence says | Symbol | Example |
|---|---|---|
| A person does something in software | `userTask` in the person's pool, in the lane of that interface ✓; one step per action that sends a request, named as the user acts, carrying its TP | Ops duyệt tại màn Thu hộ · Bấm Xóa vai trò (TP-46) |
| A person does something outside software | `manualTask` in the person's pool ✓ | Kế toán đối chiếu sổ |
| The system does something by itself | `task` or `serviceTask` in the system's lane | Tra khách theo VA |
| The system decides by conditions | `businessRuleTask` naming the SR in its documentation ✓, then a gateway on its result | Xét phiên, hạn mức (DEP-SR02) |
| Send to / receive from another pool | `sendTask` / `receiveTask` with the message flow ✓ | Email cho khách, báo đối tác |
| "When X happens, start" | a typed start event: message (another party sends), timer (time, calendar), conditional (a data condition: a person picks up records that reached a state, OMG §5.3 figure 5.4) naming the data store it reads | Có báo có từ ngân hàng · Có giao dịch thu hộ Thất bại |
| "Wait until time X" | timer intermediate event | 08:00 mở phiên |
| "Wait for X **or** Y, whichever comes first" | event-based gateway + catch events | 08:00 hoặc Ops duyệt sớm |
| "In state S only A is allowed, not B" | no B branch at the gateway of that state; the rule in its documentation | Ngoài giờ không có nhánh Từ chối |
| "While waiting or running, if X then …" without stopping | non-interrupting boundary event or event subprocess | Khách rút từ khoản đang chờ |
| "If it fails or times out, stop and do Y" | interrupting boundary event (error, timer) on the task or subprocess | Lỗi chi tiền |
| "The result is" | an end event named after the resulting state | Khoản nạp đã vào ví |
| Two flows meet through data | data store written by one, named by the timer / conditional start of the other when the data starts it, else read by the step of the other that uses it (data input association) | Khoản nạp [Chờ duyệt] |
| "At the same time" | parallel gateway | — |
| "Repeat until" | loop marker, or a gateway that goes back | — |
| What a step reads and writes, with state | data object with `<bpmn:dataState>`, data store | Mã quà [Đã phát] |
| A broadcast (cut-off, product closed) | signal event | — |

Gateways only route; a decision is a task (OMG §5.1). The branches of a yes / no gateway are named
**Y** and **N**, never `Có` / `Không`; a branch with more to say keeps it after the letter (`N, kể
cả gửi lại`); the other branches are named after the result they route (`Thất bại`, `Thủ công`). The
layout paints Y green and N red (§6). Inside one diagram, **never use a link event** (a throw and
catch pair that jumps across the drawing): draw the sequence flow to where it goes, however long. The
script warns on:

- a diverging gateway right after a start event, or right after another diverging gateway — two
  decisions in a row usually are one SR: one business rule task, then one gateway on its result;
- an activity with more than one incoming sequence flow (implicit merge): join first with a gateway;
- a gateway with one incoming and one outgoing sequence flow (it routes nothing: join the two flows);
  a diverging gateway whose only way out is a named branch (the other branch is lost); a branch named
  `Có`, `Không`, `Yes`, `No`, `Đúng`, `Sai`, `y` or `n` (A7);
- a link event (A10); a sequence flow into a link catch event is an error, because nothing may flow
  into one;
- a `businessRuleTask` that writes a data store (A11);
- a `userTask` or `manualTask` outside a people pool; a `businessRuleTask` that names no SR; a
  `sendTask` / `receiveTask` with no message flow. A plain `task` in a system lane is fine.

## 6. Layout (DI) that passes the checks

You write the logical position; `ctx.py layout` computes the geometry. The `.bpmn` file is the
source, DI included:

- The lane of a node is its `flowNodeRef` in the `laneSet`. A data object or data store needs
  none (BPMN 2.0 puts only flow nodes in a lane): it goes to the lane of the node it is associated
  with, else the first lane. Its column and row (counted from 0,
  left to right and top to bottom inside the lane) go in `extensionElements`:

  ```xml
  <bpmn:userTask id="UT_Approve" name="Duyệt yêu cầu">
    <bpmn:extensionElements><ctx:layout col="3" row="0" /></bpmn:extensionElements>
  </bpmn:userTask>
  ```

  with `xmlns:ctx="urn:project-context:layout"` on `bpmn:definitions`. A black-box pool may say
  `side="top"`; `main="true"` on a node or sequence flow paints the main path.
- A column is a whole number or ends in `.5` (`2.6` is refused), to sit between two columns: the gateway that joins the error branches of
  two steps side by side goes under them, in the middle (`col="7.5"`).
- A branch can go above the main path as well as below it: rows count inside the lane, so give the
  main path row 1 and the branch row 0. Split the branches of one gateway up and down rather than
  stacking them all below.
- A path that runs back to the left (an approval loop drawn under the main path, from right to left)
  takes columns that decrease along the flow; `ctx.py layout` draws a sequence flow to a node on its
  left out of the source's left side (or its bottom) into the target's right side.
- Pools are drawn in the order of the participants in the collaboration, the black-box pools after
  the others (or first with `side="top"`). Each pool is as wide as its own steps and the message flows
  that reach it, and a pool takes the row of the pool before it when the two do not overlap and no
  message flow joins them; every node keeps the x of its column, so message flows stay vertical. To put
  the people who approve under the system they approve in, list their participants after the system's.
- A run of empty columns is cut to one, and empty columns before the first are dropped: leave one free
  column where a gap helps the reader (between two chains of L0), never more.
- `tone="bad"` on a sequence flow paints it red, `tone="ok"` green: mark the exception branches
  (failure, refusal, a case that waits for a person) bad. A sequence flow named Y is green and one
  named N red without a hint.
- A text annotation (§1) takes `<ctx:layout col row/>` in the lane of the step it is linked to, and
  `w="<columns>"` for its width (default 2); its height follows its text. Give it cells no node and no
  other note uses (error otherwise). Put it in the step's column, the row above or below the step, so
  its association runs straight, on the side no message flow of the step leaves by: a message flow runs
  straight up or down its column and would cross the note (no check sees that). A step with message flows
  both ways takes its note in the next column. Without the hint it gets no DI, with a warning.
- `ctx.py layout <file>` writes the DI (sizes, waypoints) from these hints. Run it on a new
  diagram, or after a structural change when the Tech Lead agrees: it overwrites the DI already there.
- `ctx.py build` and `ctx.py check` never regenerate the DI, so an edit made with *Edit diagram*
  (the bpmn-js modeler) stays. When the owner says they edited a BPMN by hand, follow SKILL.md
  "After a hand edit of a BPMN" (check first, Retired IDs, no `layout`).

The script checks the diagram interchange because a diagram that does not render is a broken
link for the reader.

- Every flow node, data object, pool and lane needs a `BPMNShape`; every sequence flow, message
  flow and data association a `BPMNEdge` with at least two waypoints.
- Shapes on one plane must not overlap (error); edges should be orthogonal (warning on diagonal
  segments) and should not run through other shapes (warning). A message flow between two steps that
  bends although their columns overlap could run straight: put the two steps in one column (warning).
- Work on a grid: tasks 100×80, events 36×36, gateways 50×50; 40–60 px between shapes; one row per
  path, or 2–3 rows for a long one (below). Pools in rows, 40 px apart; message flows vertical between
  pools.
- Paths of one flow that exchange no message use the same columns instead of following one
  another: this is the first way to make a picture narrower. A path still too long to read on one
  screen may wrap into 2–3 rows: break it after a decision or a hand-over and give the next part a free
  row of the lane and columns from the left again. Keep it in one row when its later steps exchange
  messages with a pool the wrapped row would hide: a message flow runs straight through every shape in
  its column. L0 keeps its own rule (§4, and the next bullet).
- On L0, put the chains (one start event each) side by side in groups of columns, not one chain per
  row: the set-up chain first, from column 0, then the case chain, then any chain that starts on its
  own trigger, a free column between two chains (§7: set-up in 0–2, the case from 4). Put each data store of the set-up
  chain in the first row of its lane that the chain leaves empty, in the column of the step that
  writes it, and leave that row empty further right: `ctx.py layout` routes a store's data input association along that row to the case
  step that reads it. `ctx.py layout` draws a message flow straight down (or up) from its black-box pool to the
  start event, so starts in one column draw their message flows over one another and through the
  other chains' starts; and a stack of rows makes the picture taller than the screen, so Fit shrinks
  its text. A branch to another role's lane takes the next row of that lane, in the column of the
  step it reaches.
- In an L1 flow too, `ctx.py layout` draws a message flow straight up or down from its step to the other
  pool, through every shape between them in that column. Give a step that sends or receives a message
  flow a column the other rows of its lane leave empty, or put it in the row of its lane nearest the
  other pool (the bottom row when that pool lies below).
- Keep ids unique and readable (`BRT_Check`, `MF_Give`, `Sub_Redeem`).

## 7. Skeleton

L1, one flow:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
  xmlns:di="http://www.omg.org/spec/DD/20100524/DI" id="Defs_PT_DoiQua" targetNamespace="urn:project-context:PT">
  <bpmn:collaboration id="Collab_PT_DoiQua" name="Đổi quà">
    <bpmn:participant id="Part_Khach" name="Khách hàng" processRef="Proc_Khach" />   <!-- people pool -->
    <bpmn:participant id="Part_Core" name="Lá Xanh Rewards" processRef="Proc_Core" /> <!-- platform -->
    <bpmn:participant id="Part_POS" name="POS cửa hàng" />                            <!-- black box -->
    <bpmn:messageFlow id="MF_Choose" name="Chọn quà" sourceRef="UT_Choose" targetRef="SE_Request">
      <bpmn:documentation>Màn Quà của App Lá Xanh.</bpmn:documentation>
    </bpmn:messageFlow>
    <bpmn:messageFlow id="MF_Give" name="Phát mã quà" sourceRef="T_Give" targetRef="Part_POS">
      <bpmn:documentation>TP-02.</bpmn:documentation>
    </bpmn:messageFlow>
  </bpmn:collaboration>
  <bpmn:process id="Proc_Khach" isExecutable="false">
    <bpmn:laneSet id="LS_Khach">
      <bpmn:lane id="L_App" name="App Lá Xanh"><!-- flowNodeRef: SE_Redeem, UT_Choose, EE_Sent --></bpmn:lane>
    </bpmn:laneSet>
    <!-- SE_Redeem → UT_Choose (userTask) → EE_Sent -->
  </bpmn:process>
  <bpmn:process id="Proc_Core" isExecutable="false">
    <bpmn:laneSet id="LS_Core">
      <bpmn:lane id="L_Points" name="Points Core"><!-- flowNodeRef: SE_Request … --></bpmn:lane>
    </bpmn:laneSet>
    <!-- SE_Request (message) → BRT_Check (PT-SR03) → gateway → T_Give (sendTask) → EE_Given -->
  </bpmn:process>
  <bpmndi:BPMNDiagram id="Dia_PT_DoiQua">
    <bpmndi:BPMNPlane id="Plane_PT_DoiQua" bpmnElement="Collab_PT_DoiQua">
      <!-- shapes for pools, lanes, nodes; edges for sequence and message flows (ctx.py layout) -->
    </bpmndi:BPMNPlane>
  </bpmndi:BPMNDiagram>
</bpmn:definitions>
```

L0, `diagrams/overview.bpmn` (§4): the journey of the main case. One pool with a lane per role and a
lane for the product; the callers that make the same business call as one black-box pool; set-up in
its own chain, joined to the case by the data stores it writes; the case on the main path; a gateway
on a result hands the case to a role; a flow with its own trigger in a chain of its own. Chains sit
side by side in groups of columns (§6).

```xml
  <bpmn:collaboration id="Collab_L0" name="Lá Xanh Rewards — một hội viên, từ tích điểm đến nhận quà">
    <bpmn:documentation>Hội viên thường đổi quà sau vài lần tích điểm; hệ thống chỉ cần đủ điểm.</bpmn:documentation>
    <bpmn:participant id="Part_L0" name="Lá Xanh Rewards" processRef="Proc_L0" />
    <bpmn:participant id="Part_L0_Kenh" name="Kênh bán (POS cửa hàng, App Lá Xanh)">   <!-- callers, grouped -->
      <bpmn:extensionElements><ctx:layout side="top" /></bpmn:extensionElements>
    </bpmn:participant>
    <bpmn:messageFlow id="MF_L0_Bill" name="Hóa đơn" sourceRef="Part_L0_Kenh" targetRef="SE_L0_Bill" />  <!-- no TP on L0 -->
    <bpmn:messageFlow id="MF_L0_Gift" name="Chọn quà" sourceRef="Part_L0_Kenh" targetRef="CA_L0_Redeem" />
  </bpmn:collaboration>
  <bpmn:process id="Proc_L0" isExecutable="false">
    <bpmn:laneSet id="LS_L0">
      <bpmn:lane id="L0_Admin" name="Quản trị quà"><!-- SE_L0_Setup, CA_L0_Catalog, EE_L0_Ready; a data store has no flowNodeRef (§6) --></bpmn:lane>
      <bpmn:lane id="L0_Quay" name="Nhân viên quầy"><!-- CA_L0_Manual, EE_L0_Manual --></bpmn:lane>
      <bpmn:lane id="L0_Core" name="Lá Xanh Rewards"><!-- every other node --></bpmn:lane>
    </bpmn:laneSet>
    <!-- set-up, columns 0–2:  SE_L0_Setup (none) → CA_L0_Catalog "Mở đợt quà" (PT#SE_Catalog) → EE_L0_Ready;
                               CA_L0_Catalog writes DS_L0_Gifts "Danh mục quà [Đang mở]" (col 1, row 1) -->
    <!-- the case, columns 4–9, main="true":
                               SE_L0_Bill (message) → CA_L0_Earn "Tích điểm" (PT#SE_Earn)
                               → CA_L0_Redeem "Đổi quà" (PT#SE_Redeem; reads DS_L0_Gifts) → GW_L0_Gift "Kết quả?"
                                  "Đã phát" → EE_L0_Given
                                  "Lỗi phát mã" → CA_L0_Manual "Phát quà tại quầy" (lane Nhân viên quầy) → EE_L0_Manual
         each link holds: the step "Kiểm điểm" of Đổi quà reads data store "Điểm [Khả dụng]", which
         Tích điểm writes (the customer starts Đổi quà in the App: its start is a none start of the
         customer's pool, not a condition, and the L0 message flow "Chọn quà" reaches the step);
         the step "Kiểm quà còn" reads "Danh mục quà [Đang mở]", which Mở đợt quà writes; Phát quà tại quầy
         starts on a conditional start naming "Yêu cầu đổi quà [Lỗi phát mã]", which Đổi quà writes on that end -->
    <!-- own trigger, columns 11–13: SE_L0_Night (timer, 01:00) → CA_L0_Expire "Hết hạn điểm" (PT#SE_Night) → EE_L0_Expired -->
    <bpmn:dataStoreReference id="DS_L0_Gifts" name="Danh mục quà [Đang mở]">
      <bpmn:extensionElements><ctx:layout col="1" row="1" /></bpmn:extensionElements>
    </bpmn:dataStoreReference>
    <bpmn:callActivity id="CA_L0_Catalog" name="Mở đợt quà" calledElement="PT#SE_Catalog">
      <bpmn:documentation>Quản trị mở đợt quà và số lượng mỗi quà.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="1" row="0" /></bpmn:extensionElements>
      <bpmn:dataOutputAssociation id="DO_L0_Gifts"><bpmn:targetRef>DS_L0_Gifts</bpmn:targetRef></bpmn:dataOutputAssociation>
    </bpmn:callActivity>
    <bpmn:callActivity id="CA_L0_Redeem" name="Đổi quà" calledElement="PT#SE_Redeem">
      <bpmn:documentation>Khách đổi điểm lấy quà; POS in mã quà.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="6" row="0" main="true" /></bpmn:extensionElements>
      <bpmn:dataInputAssociation id="DI_L0_Gifts"><bpmn:sourceRef>DS_L0_Gifts</bpmn:sourceRef></bpmn:dataInputAssociation>
    </bpmn:callActivity>
  </bpmn:process>
```

Draw a store flow with `ctx.py layout` and the rules of this file. The BPMN scripts and rules of
`aidlc-next` are for the to-be process and differ on purpose (no main-path colour, steps left off the
diagram); a to-be flow taken into the store after release is brought to this file's rules.

## 8. Sources

- Symbol meaning: Camunda BPMN reference, <https://camunda.com/bpmn/reference/>.
- Levels, pools and lanes, splitting a process, subprocess vs call activity: OMG, *BPMN 2.0 by
  Example*, dtc/10-06-02 — §5.1 (one pool with a lane per person hides their communication;
  gateways route, tasks decide), §5.3 (two processes sharing a called process; errors and
  escalations caught by the parent; figure 5.4 a conditional start; figure 5.5 a called process
  starts plain), §6.1 and figure 6.1 (high-level model for quick understanding: one pool, a lane per
  role, the customer a black-box pool, hand-over from a gateway branch), §6.2
  (detailed collaboration), §6.3 and figure 6.4 (human-driven and system-driven pools), §7.2
  (a subprocess is one process on several diagrams; a call activity calls a separate process).
