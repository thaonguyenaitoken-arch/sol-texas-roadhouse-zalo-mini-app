# BPMN drawing rules for the to-be process

One BPMN 2.0 **collaboration per flow**, plus one **L0** overview when the change has two flows or
more. The diagrams are descriptive BPMN with the meaning the standard gives each symbol — not
executable models. They are the rules of the project-context store
(the `references/bpmn.md` of the store skill, `aidlc-context`), less the parts that need a store and plus
the rules of a change below, so a change's
to-be BPMN reads like the store's as-is BPMN and a Tech Lead can match the two by id. Only here:

- no values in a rule step's documentation or annotation; a store id is cited with its store name (§1,
  §3);
- what a change leaves off the diagram (§1), while the store draws every refusal with its own end;
- a step that checks two rules or more, and a result that gathers causes, carries an annotation (§1);
- work that goes back, and an answer before a notice (§5): a convention for the reader, since the step
  the arrow reaches may already be done in its own pool;
- a yes / no branch is `Y` or `N` only (§5), while the store may add words after the letter;
- the main path has no colour (§6).

## Contents

1. What goes on the diagram
2. One file per flow
3. Ids and documentation
4. Levels: L0, L1, collapsed subprocesses and call activities
5. From a business sentence to a symbol
6. Layout (DI) that passes the checks
7. Skeleton: a change with two flows
8. Sources

## 1. What goes on the diagram

- **People are pools.** Each role that does a step itself (Khách, Ops, Kế toán, a treasury desk
  that approves) is a pool with its own process. The **interface** the person uses (the product's
  app, the customer's own bank, the back office, the accounting software) is a **lane** of that
  pool. A role that only supplies data has no pool. One pool with a lane per person hides what
  passes between them (OMG §5.1); separate pools show it as message flows (OMG §6.3, figure 6.4).
  The script must know which pools are people:
  - **without a store**, mark the participant in its `extensionElements`:
    `<bpmn:extensionElements><ctx:pool kind="person" /></bpmn:extensionElements>`;
  - **with a store**, name the pool exactly as a `person` row of the System table (below); a flow
    copied from the store already is; the marker does no harm.
- **The store's System table.** In `project-hub/project-context/index.md`, section `## System landscape`, the
  table `| System | Role | Status | Zone |`. Its `Zone` says how a row is drawn: `person` (a user
  role) is a people pool; `core` (a system the project built for itself) and `core-module` (a system
  that also serves other products, in which the project built at least one module) are lanes of the
  platform pool; `shared` (a system of the organization in which the project built nothing) and
  `external` (outside the organization: partners, banks) are black-box pools.
- **Every system the change's flow runs through is a lane** of one platform pool (the product), at C4
  container level: one lane per system, named after the system — with a store, exactly as its
  `core` or `core-module` row of the System table; without one, the name the input uses (`Core Banking`,
  `Payment Gateway`). A system that only forwards (a bank gateway the project built a module in) is a lane
  too, with a step named after what it forwards. A call between two systems of the pool is not a message flow: name it in the
  documentation of the step that makes it (§3). Two exceptions: a database of the project is drawn
  as data stores (§2) in the lane of the system that owns it, not as a lane of its own; and a
  frontend a person works in (the product's app, the back office web) is the interface lane of that
  person's pool.
- **A party outside the organization, and a shared system of the organization, is a black-box
  pool** (participant without `processRef`): the project builds nothing in it, so no rule of the
  change runs there.
- **Altitude.** L1 may show system lanes at C4 container level and message flows between systems,
  each named by the data it carries ("Số tài khoản, số tiền cần trích", not `POST /debit`). No label carries an API
  name, route, table, job or class name. L0 stays at business level: roles and the product, no
  system lanes.
- **Tasks are business steps**, named with a business verb in the change's language: "Kiểm điều
  kiện đổi quà", not `CanRedeem()`, not `POST /redemptions`, not a job or table name. Do not
  draw a step for a hop inside one system.
- **One interface, one journey.** Work a person can do on two of the product's frontends (log in on
  the Web or in the App) is two flows, one start each; a gateway never chooses the interface. One
  flow holds two interface lanes only when one case passes from one to the other, and the step that
  hands it over is drawn (the person receives the e-mail and opens its link on the Web: a catch event
  or a receive task). The store's check warns on both mixes (A8); this skill's script does not.
- **Message flows** connect pools:
  - between the platform (or any system pool) and a black-box system: a call between systems, with
    a name (below) and one sentence of documentation. A change does not own touchpoints: the store's
    `TP-NN` rows are the Tech Lead's, written after PROD. A flow copied from the store keeps the `TP-NN` it
    has; a call the change adds names none;
  - between a people pool and anything: what a person does on a screen, or with their own bank.
    It needs no TP; its documentation names the screen the person uses (warning when it has no
    documentation). It is not an `⚠ OPEN`: OPEN is for questions no source answers.
  - **Its name is the data that crosses**, sent or received: `Đơn hàng: mã đơn, số tiền, kho giao`,
    `Kết quả thanh toán, hoặc mã lỗi`; not the act (`Yêu cầu thanh toán`, `Gửi yêu cầu`). A message
    flow out of an end event that reports a failure needs no name: the end event's name says what happened.
- A step done outside the organization by someone without a pool of their own (a customer paying
  into a bank, when the customer has no pool in this flow) joins the flow with a **sequence
  flow**, never a message flow.
- **Unknown actor.** When the BA cannot say which system or interface does a step (asked first,
  process.md › The questions), put the step in a lane named `⚠ OPEN-n` (n from 1 in the run) and write
  the question in the lane's `<bpmn:documentation>`. The check warns on it; it is not an error.
- Do not add a legend or explain symbols; readers learn BPMN or ask an AI. A step that checks two
  rules or more carries a **text annotation** that lists them, one short bullet per rule (`- Trong
  giờ giao dịch`, `- Số tiền hợp lệ, trong hạn mức`), linked to the step by an association, unless the
  branches after it already show each one; so does an end event whose name gathers causes the drawing
  does not show ("Không ghi được"). For a branch, link the note to its gateway or to the step the branch
  reaches: a note linked to a sequence flow is not drawn. It tells the reader what the step checks, and
  is not a legend. Like the documentation (§3), it names what is checked, never the value. The rules
  themselves are written in the change's requirements; the annotation names no id.
- These rules draw the detailed collaboration of one flow (OMG §6.2, figure 6.2: a pool per
  participant, message flows between them). The L0 process is the high-level model of OMG §6.1
  (figure 6.1: one pool, a lane per role) and has its own rules in §4; the two do not contradict.

**Leave off the diagram**, among the elements **the change adds**, what a reader does not need to
follow the business; the change's requirements still hold it. A flow copied from the store keeps every
step it has. An element of the change also stays when the BA drew it or asked for it, whatever the list
says. Left off:

- a purely technical check or result: did the save succeed, do two of our systems hold the same value.
  A timeout or fault of an internal call joins the step's failure branch;
- a case the screen already prevents, or that only two people clicking at once can cause: an SR case,
  no branch;
- the absence of data or configuration that is loaded before go-live;
- a flow another change draws: name that change in the summary;
- screen navigation before the one step the person does, unless opening the screen sends a request the
  flow answers.

Results with the same consequence share one end event when the reader does not need to tell the
reasons apart. An unanswered call to an outside party that may have moved money is business: draw it.

## 2. One file per flow

- A **flow** is a top-level start event that no message flow reaches, and everything its walk
  reaches: sequence flows, then message flows into another pool (through a black-box pool and on
  along that pool's own outgoing message flows), until the end events. A start event a message
  flow reaches (Ops gets an e-mail, a bank sends a credit note) continues the flow that sent it; a
  start event reached only from a pool no earlier step wrote to (a partner starts the flow)
  is the flow's own start. What the flow sends back to that partner is an answer, not an earlier step: draw it.
  Two flows the same partner starts look, in one file, like one flow and a call back: give each its own file, or mark the
  file `flows="many"` (below). A call back belongs to a flow only when the flow shows the request it answers.
- One file holds one collaboration, and by default one flow. File names: process.md › Where the files go
  (one flow → only an L1, no L0). The BA may choose one file for several L1 flows instead (process.md ›
  Steps, step 3): mark it `<ctx:flow level="L1" flows="many" />`, and the check no longer warns that the
  file holds several flows (the mark on a file that holds one flow warns). Each flow keeps its own start
  event, so an L0 step still calls it by that start's id.
- Name the flow on its collaboration after the capability it gives the business, say what it does
  in one to three sentences as the collaboration's first child, and mark its level after it:

  ```xml
  <bpmn:collaboration id="Collab_Nop" name="Nạp tiền vào ví">
    <bpmn:documentation>Khách nhập số tiền trên App Lá Xanh; Ví Lá Xanh kiểm hạn mức, trích tiền
    từ ngân hàng đối tác và giữ khoản nạp chờ Ops duyệt.</bpmn:documentation>
    <bpmn:extensionElements><ctx:flow level="L1" /></bpmn:extensionElements>
    <bpmn:participant … />
  ```

  `level` is `L0` on the overview and `L1` on a flow (the default when the marker is missing). A flow
  copied from a store domain also says `domain="<CODE>"` (`<ctx:flow level="L1" domain="DEP" />`),
  the code of the store folder `diagrams/<code>/` it came from (`check --store` fails on any other);
  a new flow has no `domain`. A missing name, a missing documentation or more than three sentences is
  a warning; without a name the flow is called after its start event.
- **Element ids are unique across the files of one domain group**: the files with the same `domain`
  form a group, and the files with no `domain` form one more group; the L0 is in no group, since
  nothing links to its elements by id. Sequence flow ids count too. Two groups may share an id
  (a store's ids are unique only within a domain, and a change may copy flows of two domains); two files
  of one group may not (error). Keep the id of every element that survives from the store's flow;
  give a new element a new, readable id that no file of that domain uses. With `--store`, the check
  warns on an id a copy shares with another store flow of its domain, on a copy with no `domain`,
  and on a `domain` given to a file that copies no store flow of it (process.md › With a
  project context store).
- Two flows that meet through data (one writes a record in a state, another picks it up on a timer
  or a condition) share a **data store** of the same name: the writer has a data output
  association to it; the timer or conditional start event of the reader names it (data
  association or documentation) when the data starts the reader. When a person starts the reader
  and one of its steps uses the data, the start stays as it is and that step has a data input
  association from the store. Two flows that meet through a message are one flow (above).
  A person who picks up records that reached a state ("Ops sees a failed collection in the list")
  starts with a conditional start event that names the data store, not a none start: the process
  starts when a data condition becomes true (OMG §5.3 figure 5.4, "Stock level below minimum"):
  conditional when the person's work list is the records in that state; none when the person decides
  to act and picks a record as input.
  The check warns when a timer or conditional start picks up a data store that no other flow of the
  run writes. Naming the data store is this skill's rule, not OMG's.
- **Data the project keeps** is drawn where a reader needs it to follow the business: transactions,
  business data, requests waiting for approval, a queue a worker picks up. Never audit tables or copies
  of requests: say their effect in words on the step ("mã yêu cầu coi như đã dùng, gửi lại bị báo trùng").
  - The data store hangs on the step that **writes** it, never on a gateway or a `businessRuleTask`: a
    step that decides and writes is two steps.
  - It shows the state written (`Lệnh chi [Khởi tạo]`) when the object has states.
  - A read is drawn only when the data decides the next step.
  - Steps that only move a record through in-between states share one write, in the state the reader
    needs to know.

## 3. Ids and documentation

Documentation is one or two business sentences on what the step does and its outcome, then the
ids, if any:

```xml
<bpmn:businessRuleTask id="BRT_Check" name="Kiểm điều kiện đổi quà">
  <bpmn:documentation>Xét đủ điểm và đủ hạng. PT-SR03 "Kiểm điều kiện đổi quà", PT-BR03 "Khách chỉ đổi được quà khi số dư điểm đủ". Calls: TP-02 "Yêu cầu đổi quà".</bpmn:documentation>
</bpmn:businessRuleTask>
<bpmn:messageFlow id="MF_Give" name="Mã quà" sourceRef="T_Give" targetRef="Part_POS">
  <bpmn:documentation>TP-02 "Yêu cầu đổi quà". POS in mã quà cho khách.</bpmn:documentation>
</bpmn:messageFlow>
<bpmn:messageFlow id="MF_Bank" name="Số tài khoản, số tiền cần trích" sourceRef="ST_Debit" targetRef="Part_Bank">
  <bpmn:documentation>Trích tiền từ tài khoản ngân hàng khách đã liên kết.</bpmn:documentation>
</bpmn:messageFlow>
```

`MF_Give` and `BRT_Check` come from a flow copied from the store, so they keep its ids and add the
store's names to its bare ids; `MF_Bank` is a call the change adds.

In a change, the documentation of a step that applies a rule says what it decides ("Xét số tiền nạp
hợp lệ"), never the values it decides on — threshold, amount, time window, error code: those live
in the SR of the change's requirements, and a second copy drifts (one file says "less than 1", the
other "more than 0"). A store id cited there stays, since the store holds the value, and is followed
in quotes by the name of the thing meant, as the store named it when the flow was copied: `PT-SR03
"Kiểm điều kiện đổi quà"`, `TP-13 "Đặt quà với đối tác"`, a BR by the start of its Rule; a case or a
range of cases (`PT-SR01/C1–C4`) next to its named SR needs no name of its own. A store rebuilt later
may give the number to another thing; `check --store` warns when a name is not one the store gives
that id today, and lists the ids cited without a name. Then find the id that carries the thing now;
never copy today's name onto the old id, which hides the change for good. A file drawn before names
were cited takes them from the registry of the store build it was drawn against (`git show
<commit>:project-hub/project-context/views/id-registry.txt`). The check compares an SR's name, not
its cases: for a cited case, look at its row on the store page.

- **Store ids** — `TP-NN`, `CT-NN`, `<CODE>-BRNN`, `<CODE>-SRNN` and single cases
  (`<CODE>-SRNN/C2`) — come only from the store. With `check --store` each one must exist in the
  store (error otherwise); without a store the check warns that it cannot be checked.
- **No Hub ids** (`US-NN`, `UC-NN`, `REQ-NN`, `BR-NN`, `SR-NN`) in the BPMN. The documents point to
  the process, never the reverse: a system rule names the elements it applies at in its `Applies at:`
  line, by element name, and a story names its L1 file and steps (AI-DLC spec §11.2).
- A change names no touchpoint of its own (§1): no `TP-NN` is made up, and a call the change adds has none.
  In a flow copied from the store, `TP-NN` on a task means "this step makes that call", which is how
  a call inside the platform pool (no message flow) is named; keep it as the store has it.
- The response of a call is a message flow back along the same TP (receiver to caller). A message
  flow naming two TPs or more with the same From → To (`TP-72, TP-74`) means one of them, never
  both; with different From → To it is a chain (`TP-22, TP-146`: Bank A → Payment Gateway, then Payment Gateway →
  Core Banking). Two calls that both happen with the same From → To are two message flows.

## 4. Levels: L0, L1, collapsed subprocesses and call activities

- **L0** (`<ctx:flow level="L0" />`, one per run; two is an error): the happy path of the whole change
  for quick understanding, left to right (OMG §6.1); lanes by role plus one lane for the product;
  each step is a **call activity** whose `calledElement` is the id of the start event of an L1 flow
  of the same run — `<start event id>` when that L1 has no `domain`, `<CODE>#<start event id>` when it
  has one. A call activity that targets a task, gateway or subprocess inside a flow warns: a call
  activity calls a process, not a step of one (OMG §7.2.3). An unknown id is an error. Mark the
  main path with `main="true"` (§6).
  - The call activity is the link from an L0 step to an L1 flow, so that a reader goes from the step
    to the flow. It is not the BPMN call of a reused process: a called process starts with a plain
    start event and only its caller starts it (OMG §5.3, figure 5.5; §7.2.3), while an L1 flow keeps
    its own trigger.
  - A step is a business capability at a high level, named after the business ("Chi hộ", "Thu hộ
    qua VA"), not after one caller's call or one system's job (OMG §6.1: abstract tasks, the main
    steps only). Keep L0 to one screen: a step the change's main case does not need stays off it.
  - The lanes are the internal roles plus one lane for the product. A customer, a partner, and a
    shared system that starts a flow, is a black-box pool: its message flow reaches the start event
    of the flow it triggers, and a message flow may go back to it at the end (OMG figure 6.1: VIP
    customer → "question received", "Explain solution" → VIP customer). When the party starts a later
    step of the case, its message flow reaches that step. Callers that make the same
    business call are one pool, named with the systems it stands for. A message flow on L0 names
    who starts the flow and needs no documentation: the detail is in the L1 flows.
  - Each independent trigger has its own start event, of the type the trigger is: message (a party
    sends), timer (a schedule), conditional (a data condition becomes true, OMG §5.3 figure 5.4), none
    (someone inside the organization decides to start). A trigger is independent when its flow does
    not work on a record an earlier step of this case made. Never chain the steps of unrelated cases.
  - A sequence flow A → B means the same case goes on: B happens because A ended that way, or a
    person goes on with the record A made for this case (B reads it) (OMG §5.1). When only one result of A leads to B, put an exclusive gateway after A that routes on A's
    result and draw B on that branch: the gateway only routes, the decision is in the flow A calls
    (OMG §5.1). Work that passes to another role is a sequence flow from that branch into the role's
    lane (OMG figure 6.1, "can handle myself? — No" → 1st level support). A parallel gateway is for
    work of the same case done at the same time. The order on L0 is the order the data forces: when
    B needs only what an earlier step C made, B branches from C; data B can do without is a data
    store on L0, not a sequence flow or a join.
  - Work done once for many cases (set-up: catalogues, templates, standards) is not the case: it gets
    a chain of its own, and each of its steps has a data output association to a data store on L0
    named after what it makes, with its state when it has one, under the same name as the L1 store; the case step that uses it has a data input
    association from that store. Never a sequence flow from set-up to the case.
  - The check tests each link against the L1 flows, because two separate flows meet only through
    data (§2). For a sequence path A → B, the flow B calls reads a data store that flow A writes: its
    start event names it (the data starts the flow), or one of its steps has a data input association
    from it (a person starts the flow and the step uses what A made). A data store on L0 is written by
    the flow of each step with an association to it and read by the flow of each step with an
    association from it, and only a call activity writes or reads one there. Warning L0-a otherwise.
    Never turn a none start into a conditional start to make a link hold. L0-a is necessary, not
    enough: draw A → B only when B works on the record A made for this case and needs it. A step whose
    called start is a none or conditional start that names a data store, but that follows a start
    event of L0 directly, does not show where its work comes from (warning L0-b, one per store), unless
    L0 draws that store as its input and another step that writes it; a timer start is exempt.
- **L1** (one file per flow, §2) is the detailed collaboration of one flow (OMG §6.2): the people
  pools, the platform pool with its system lanes, the black boxes, and the message flows between them.
- A **collapsed subprocess** is optional. Split one out of a flow when the flow has 8 or more
  activities, or has an exception path of its own (error, cancel, reverse), or the part is reused
  elsewhere. It is the same process drawn on two diagrams (OMG §7.2.2): give it its **own
  `BPMNDiagram`/`BPMNPlane`** whose `bpmnElement` is the subprocess id, and mark its shape
  `isExpanded="false"`; without a plane it cannot be opened — the check fails. `bpmn.py layout`
  draws that plane.
- A **call activity** inside a flow calls another flow (a separate process that really is reused,
  OMG §5.3, §7.2.3). Do not use it for a step that merely looks like one in another flow: draw the
  step.
- **Error and escalation end events** tell a parent: they are caught by an error / escalation
  boundary event on the subprocess that holds them, or on a call activity that calls their flow
  (OMG §5.3). With no catcher, use a none end event named after the result (warning otherwise).

## 5. From a business sentence to a symbol

Write the business sentence first, then draw the symbol it needs. The script checks the rows marked ✓.

| The sentence says | Symbol | Example |
|---|---|---|
| A person does something in software | `userTask` in the person's pool, in the lane of that interface ✓ | Ops duyệt tại màn Thu hộ |
| A person does something outside software | `manualTask` in the person's pool ✓ | Kế toán đối chiếu sổ |
| The system does something by itself | `task` or `serviceTask` in the system's lane | Tra khách theo VA |
| The system decides by conditions | `businessRuleTask`, its documentation saying the rule in one sentence; when the step applies a rule the store already has, also its SR ✓ (`--store`); then a gateway on its result | Xét phiên, hạn mức (DEP-SR02) |
| Send to / receive from another pool | `sendTask` / `receiveTask` with the message flow ✓ | Email cho khách, báo đối tác |
| "When X happens, start" | a typed start event: message (another party sends), timer (time, calendar), conditional (a data condition: a person picks up records that reached a state, OMG §5.3 figure 5.4) naming the data store it reads ✓ | Có báo có từ ngân hàng · Có giao dịch thu hộ Thất bại |
| "Wait until time X" | timer intermediate event | 08:00 mở phiên |
| "Wait for X **or** Y, whichever comes first" | event-based gateway + catch events | 08:00 hoặc Ops duyệt sớm |
| "In state S only A is allowed, not B" | no B branch at the gateway of that state; the rule in its documentation | Ngoài giờ không có nhánh Từ chối |
| "While waiting or running, if X then …" without stopping | non-interrupting boundary event or event subprocess | Khách rút từ khoản đang chờ |
| "If it fails or times out, stop and do Y" | interrupting boundary event (error, timer) on the task or subprocess | Lỗi chi tiền |
| "The result is" | an end event named after the resulting state | Khoản nạp đã vào ví |
| Two flows meet through data | data store written by one, named by the timer / conditional start of the other when the data starts it, else read by the step of the other that uses it (data input association) ✓ | Khoản nạp [Chờ duyệt] |
| "At the same time" | parallel gateway | — |
| "Repeat until" | loop marker, or a gateway that goes back | — |
| What a step reads and writes, with state | data object with `<bpmn:dataState>`, data store | Mã quà [Đã phát] |
| A broadcast (cut-off, product closed) | signal event | — |
| "It goes back to X to redo" | to the step where X redoes it, not to the pool border: a message flow when X is in another pool, a sequence flow in the same pool | Người duyệt từ chối → "Tạo yêu cầu đẩy lại" của người lập |
| "Answer the caller, then notify" | the answer first (a throw event or send task with the message flow), then the background work | Trả đối tác đã ghi khoản nạp → Gửi email |

Gateways only route; a decision is a task (OMG §5.1). The branches of a yes / no gateway are named
**Y** and **N**, never `Có` / `Không`, and nothing after the letter: the reason goes in a note linked to
the gateway (§1). The other branches are named after the result they route (`Thất bại`, `Thủ công`). The
layout paints Y green and N red (§6). Inside one diagram, **never use a link event** (a throw and
catch pair that jumps across the drawing): draw the sequence flow to where it goes, however long. The
script warns on:

- a diverging gateway right after a start event, or right after another diverging gateway — two
  decisions in a row usually are one rule: one business rule task, then one gateway on its result;
- an activity with more than one incoming sequence flow (implicit merge): join first with a gateway;
- a gateway with one incoming and one outgoing sequence flow (it routes nothing: join the two flows);
  a diverging gateway whose only way out is a named branch (the other branch is lost); a branch named
  `Có`, `Không`, `Yes`, `No`, `Đúng`, `Sai`, `y` or `n`;
- a link event; a sequence flow into a link catch event is an error, because nothing may flow into
  one;
- a `userTask` or `manualTask` outside a people pool; a `sendTask` / `receiveTask` with no message
  flow. A plain `task` in a system lane is fine;
- with `--store` only: a `businessRuleTask` that names no SR, for a step that applies a rule the
  store already has — name that SR.

A rule the change adds has no store SR (store ids exist only in a store, and Hub ids stay out of the
BPMN, §3): its `businessRuleTask` says the rule in words and names no SR. That is not a defect. With `--store`
the check cannot tell a new rule from a missing SR and still warns on it: leave it. Never make up an
SR id.

## 6. Layout (DI) that passes the checks

You write the logical position; `bpmn.py layout` computes the geometry. Never write coordinates by
hand on a new diagram. The `.bpmn` file is the source from the moment it is written, DI included:

- The lane of a node is its `flowNodeRef` in the `laneSet`. A data object or data store needs
  none (BPMN 2.0 puts only flow nodes in a lane): it goes to the lane of the node it is associated
  with, else the first lane. Its column and row (counted from 0,
  left to right and top to bottom inside the lane) go in `extensionElements`:

  ```xml
  <bpmn:userTask id="UT_Approve" name="Duyệt yêu cầu">
    <bpmn:extensionElements><ctx:layout col="3" row="0" /></bpmn:extensionElements>
  </bpmn:userTask>
  ```

  with `xmlns:ctx="urn:project-context:layout"` on `bpmn:definitions`. Columns count across all
  pools of the file: put a receiver in the column of its sender, so the message flow runs straight
  down. A black-box pool may say `side="top"`; `main="true"` on a node or sequence flow marks the
  main path: the store paints it once the Tech Lead moves the flow there, a change's file shows no colour for it.
- A column is a whole number or ends in `.5` (`2.6` is refused), to sit between two columns: the gateway that joins the error branches of
  two steps side by side goes under them, in the middle (`col="7.5"`).
- A branch can go above the main path as well as below it: rows count inside the lane, so give the
  main path row 1 and the branch row 0. Split the branches of one gateway up and down rather than
  stacking them all below.
- A path that runs back to the left (an approval loop drawn under the main path, from right to left)
  takes columns that decrease along the flow; `bpmn.py layout` draws a sequence flow to a node on its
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
- `bpmn.py layout <file>…` writes the DI (sizes, waypoints) from these hints and sets
  `exporter="aidlc-next"` on `bpmn:definitions`.
- `layout` refuses a file that already has a picture. When `--force` is allowed, and how to change such
  a file: process.md › After a hand edit. After a hand edit, run `check`.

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
- Flows, or paths of one flow, that exchange no message use the same columns instead of following one
  another: this is the first way to make a picture narrower. A path still too long to read on one
  screen may wrap into 2–3 rows: break it after a decision or a hand-over and give the next part a free
  row of the lane and columns from the left again. Keep it in one row when its later steps exchange
  messages with a pool the wrapped row would hide: a message flow runs straight through every shape in
  its column. L0 keeps its own rule (§4, and the next bullet).
- On L0, put the chains (one start event each) side by side in groups of columns, not one chain per
  row: a set-up chain first, from column 0, then the case chain, then any chain that starts on its
  own trigger, a free column between two chains. Put each data store of the set-up chain in the first
  row of its lane that the chain leaves empty, in the column of the step that writes it, and leave
  that row empty further right: `bpmn.py layout` routes a store's data input association along it. `bpmn.py layout` draws a message flow straight down (or up) from its black-box pool to the
  start event, so starts in one column draw their message flows over one another and through the
  other chains' starts; and a stack of rows makes the picture taller than the screen. A branch to
  another role's lane takes the next row of that lane, in the column of the step it reaches.
- In an L1 flow too, `bpmn.py layout` draws a message flow straight up or down from its step to the
  other pool, through every shape between them in that column. Give a step that sends or receives a
  message flow a column the other rows of its lane leave empty, or put it in the row of its lane
  nearest the other pool (the bottom row when that pool lies below).
- Keep ids unique and readable (`BRT_Check`, `MF_Give`, `Sub_Redeem`).

## 7. Skeleton: a change with two flows

A change to a made-up wallet, "Ví Lá Xanh", with no store: the
customer tops up the wallet (flow `nop`), and Ops approves the top-up (flow `duyet`). The two flows
meet through the data store "Yêu cầu nạp tiền [Chờ duyệt]", so the L0 links them through a gateway.
No DI: `bpmn.py layout` writes it.

`nop.bpmn` (L1):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:ctx="urn:project-context:layout"
  id="Defs_Nop" targetNamespace="urn:aidlc:vi-la-xanh">
  <bpmn:collaboration id="Collab_Nop" name="Nạp tiền vào ví">
    <bpmn:documentation>Khách nhập số tiền trên App Lá Xanh. Ví Lá Xanh kiểm hạn mức, trích tiền từ ngân hàng đối tác và giữ khoản nạp chờ Ops duyệt.</bpmn:documentation>
    <bpmn:extensionElements><ctx:flow level="L1" /></bpmn:extensionElements>
    <bpmn:participant id="Part_Nop_Khach" name="Khách hàng" processRef="Proc_Nop_Khach">
      <bpmn:extensionElements><ctx:pool kind="person" /></bpmn:extensionElements>
    </bpmn:participant>
    <bpmn:participant id="Part_Nop_Core" name="Ví Lá Xanh" processRef="Proc_Nop_Core" />
    <bpmn:participant id="Part_Nop_Bank" name="Ngân hàng đối tác" />
    <bpmn:messageFlow id="MF_Nop_Gui" name="Số tiền nạp, tài khoản ngân hàng" sourceRef="UT_Nop_Nhap" targetRef="SE_Nop_Nhan">
      <bpmn:documentation>Màn Nạp tiền của App Lá Xanh.</bpmn:documentation>
    </bpmn:messageFlow>
    <bpmn:messageFlow id="MF_Nop_Trich" name="Số tài khoản, số tiền cần trích" sourceRef="ST_Nop_Trich" targetRef="Part_Nop_Bank">
      <bpmn:documentation>Trích tiền từ tài khoản ngân hàng khách đã liên kết.</bpmn:documentation>
    </bpmn:messageFlow>
  </bpmn:collaboration>
  <bpmn:process id="Proc_Nop_Khach" isExecutable="false">
    <bpmn:laneSet id="LS_Nop_Khach">
      <bpmn:lane id="L_Nop_App" name="App Lá Xanh">
        <bpmn:flowNodeRef>SE_Nop_Start</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>UT_Nop_Nhap</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_Nop_DaGui</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="SE_Nop_Start" name="Khách muốn nạp tiền">
      <bpmn:extensionElements><ctx:layout col="0" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:startEvent>
    <bpmn:userTask id="UT_Nop_Nhap" name="Nhập số tiền nạp">
      <bpmn:documentation>Khách chọn tài khoản ngân hàng đã liên kết và nhập số tiền muốn nạp.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="1" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:userTask>
    <bpmn:endEvent id="EE_Nop_DaGui" name="Đã gửi yêu cầu nạp">
      <bpmn:extensionElements><ctx:layout col="2" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="F_Nop_1" sourceRef="SE_Nop_Start" targetRef="UT_Nop_Nhap">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Nop_2" sourceRef="UT_Nop_Nhap" targetRef="EE_Nop_DaGui">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
  </bpmn:process>
  <bpmn:process id="Proc_Nop_Core" isExecutable="false">
    <bpmn:laneSet id="LS_Nop_Core">
      <bpmn:lane id="L_Nop_Wallet" name="Wallet Core">
        <bpmn:flowNodeRef>SE_Nop_Nhan</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>BRT_Nop_HanMuc</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>GW_Nop_HanMuc</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_Nop_VuotHanMuc</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>T_Nop_Ghi</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_Nop_ChoDuyet</bpmn:flowNodeRef>
      </bpmn:lane>
      <bpmn:lane id="L_Nop_Pay" name="Cổng thanh toán">
        <bpmn:flowNodeRef>ST_Nop_Trich</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="SE_Nop_Nhan" name="Nhận yêu cầu nạp">
      <bpmn:extensionElements><ctx:layout col="1" row="0" main="true" /></bpmn:extensionElements>
      <bpmn:messageEventDefinition />
    </bpmn:startEvent>
    <bpmn:businessRuleTask id="BRT_Nop_HanMuc" name="Kiểm hạn mức nạp">
      <bpmn:documentation>Tổng số tiền nạp trong ngày không vượt hạn mức theo hạng của khách.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="2" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:businessRuleTask>
    <bpmn:exclusiveGateway id="GW_Nop_HanMuc" name="Trong hạn mức?">
      <bpmn:extensionElements><ctx:layout col="3" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:exclusiveGateway>
    <bpmn:endEvent id="EE_Nop_VuotHanMuc" name="Từ chối: vượt hạn mức">
      <bpmn:extensionElements><ctx:layout col="4" row="1" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:sendTask id="ST_Nop_Trich" name="Trích tiền từ ngân hàng">
      <bpmn:documentation>Gửi lệnh trích số tiền nạp tới ngân hàng đối tác.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="4" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:sendTask>
    <bpmn:task id="T_Nop_Ghi" name="Ghi khoản nạp chờ duyệt">
      <bpmn:documentation>Khoản nạp chờ Ops duyệt trước khi vào ví.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="5" row="0" main="true" /></bpmn:extensionElements>
      <bpmn:dataOutputAssociation id="DOA_Nop_Ghi"><bpmn:targetRef>DS_Nop_YeuCau</bpmn:targetRef></bpmn:dataOutputAssociation>
    </bpmn:task>
    <bpmn:dataStoreReference id="DS_Nop_YeuCau" name="Yêu cầu nạp tiền [Chờ duyệt]">
      <bpmn:extensionElements><ctx:layout col="5" row="1" /></bpmn:extensionElements>
    </bpmn:dataStoreReference>
    <bpmn:endEvent id="EE_Nop_ChoDuyet" name="Khoản nạp chờ duyệt">
      <bpmn:extensionElements><ctx:layout col="6" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="F_Nop_3" sourceRef="SE_Nop_Nhan" targetRef="BRT_Nop_HanMuc">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Nop_4" sourceRef="BRT_Nop_HanMuc" targetRef="GW_Nop_HanMuc">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Nop_5" name="Y" sourceRef="GW_Nop_HanMuc" targetRef="ST_Nop_Trich">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Nop_6" name="N" sourceRef="GW_Nop_HanMuc" targetRef="EE_Nop_VuotHanMuc" />
    <bpmn:sequenceFlow id="F_Nop_7" sourceRef="ST_Nop_Trich" targetRef="T_Nop_Ghi">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Nop_8" sourceRef="T_Nop_Ghi" targetRef="EE_Nop_ChoDuyet">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
  </bpmn:process>
</bpmn:definitions>
```

`duyet.bpmn` (L1): Ops picks up what flow `nop` wrote, so its start is a conditional
start that names the data store in its documentation.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:ctx="urn:project-context:layout"
  id="Defs_Duyet" targetNamespace="urn:aidlc:vi-la-xanh">
  <bpmn:collaboration id="Collab_Duyet" name="Duyệt khoản nạp">
    <bpmn:documentation>Ops duyệt hoặc từ chối khoản nạp đang chờ trên Back office Lá Xanh. Duyệt thì tiền vào ví của khách.</bpmn:documentation>
    <bpmn:extensionElements><ctx:flow level="L1" /></bpmn:extensionElements>
    <bpmn:participant id="Part_Duyet_Ops" name="Ops" processRef="Proc_Duyet_Ops">
      <bpmn:extensionElements><ctx:pool kind="person" /></bpmn:extensionElements>
    </bpmn:participant>
    <bpmn:participant id="Part_Duyet_Core" name="Ví Lá Xanh" processRef="Proc_Duyet_Core" />
    <bpmn:messageFlow id="MF_Duyet_QD" name="Quyết định, lý do" sourceRef="UT_Duyet_Duyet" targetRef="SE_Duyet_Nhan">
      <bpmn:documentation>Màn Duyệt nạp tiền của Back office Lá Xanh.</bpmn:documentation>
    </bpmn:messageFlow>
  </bpmn:collaboration>
  <bpmn:process id="Proc_Duyet_Ops" isExecutable="false">
    <bpmn:laneSet id="LS_Duyet_Ops">
      <bpmn:lane id="L_Duyet_BO" name="Back office Lá Xanh">
        <bpmn:flowNodeRef>SE_Duyet_Start</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>UT_Duyet_Duyet</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_Duyet_DaQD</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="SE_Duyet_Start" name="Có khoản nạp chờ duyệt">
      <bpmn:documentation>Đọc kho Yêu cầu nạp tiền [Chờ duyệt]: Ops thấy khoản nạp trong danh sách chờ duyệt.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="0" row="0" main="true" /></bpmn:extensionElements>
      <bpmn:conditionalEventDefinition>
        <bpmn:condition xsi:type="bpmn:tFormalExpression">Yêu cầu nạp tiền Chờ duyệt</bpmn:condition>
      </bpmn:conditionalEventDefinition>
    </bpmn:startEvent>
    <bpmn:userTask id="UT_Duyet_Duyet" name="Duyệt khoản nạp">
      <bpmn:documentation>Ops đối chiếu khoản nạp với sao kê ngân hàng rồi duyệt hoặc từ chối.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="1" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:userTask>
    <bpmn:endEvent id="EE_Duyet_DaQD" name="Đã quyết định">
      <bpmn:extensionElements><ctx:layout col="2" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="F_Duyet_1" sourceRef="SE_Duyet_Start" targetRef="UT_Duyet_Duyet">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Duyet_2" sourceRef="UT_Duyet_Duyet" targetRef="EE_Duyet_DaQD">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
  </bpmn:process>
  <bpmn:process id="Proc_Duyet_Core" isExecutable="false">
    <bpmn:laneSet id="LS_Duyet_Core">
      <bpmn:lane id="L_Duyet_Wallet" name="Wallet Core">
        <bpmn:flowNodeRef>SE_Duyet_Nhan</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>T_Duyet_GhiQD</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>GW_Duyet_QD</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>T_Duyet_GhiCo</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_Duyet_VaoVi</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_Duyet_TuChoi</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="SE_Duyet_Nhan" name="Nhận quyết định của Ops">
      <bpmn:extensionElements><ctx:layout col="1" row="0" main="true" /></bpmn:extensionElements>
      <bpmn:messageEventDefinition />
    </bpmn:startEvent>
    <bpmn:task id="T_Duyet_GhiQD" name="Ghi quyết định duyệt">
      <bpmn:documentation>Ghi người duyệt và thời điểm duyệt vào khoản nạp.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="2" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:task>
    <bpmn:exclusiveGateway id="GW_Duyet_QD" name="Quyết định?">
      <bpmn:extensionElements><ctx:layout col="3" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:exclusiveGateway>
    <bpmn:task id="T_Duyet_GhiCo" name="Ghi có vào ví">
      <bpmn:documentation>Cộng số tiền nạp vào số dư ví của khách.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="4" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:task>
    <bpmn:endEvent id="EE_Duyet_VaoVi" name="Tiền đã vào ví">
      <bpmn:extensionElements><ctx:layout col="5" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:endEvent id="EE_Duyet_TuChoi" name="Khoản nạp bị từ chối">
      <bpmn:extensionElements><ctx:layout col="4" row="1" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="F_Duyet_3" sourceRef="SE_Duyet_Nhan" targetRef="T_Duyet_GhiQD">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Duyet_4" sourceRef="T_Duyet_GhiQD" targetRef="GW_Duyet_QD">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Duyet_5" name="Duyệt" sourceRef="GW_Duyet_QD" targetRef="T_Duyet_GhiCo">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_Duyet_6" name="Từ chối" sourceRef="GW_Duyet_QD" targetRef="EE_Duyet_TuChoi" />
    <bpmn:sequenceFlow id="F_Duyet_7" sourceRef="T_Duyet_GhiCo" targetRef="EE_Duyet_VaoVi">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
  </bpmn:process>
</bpmn:definitions>
```

`overview.bpmn` (L0, §4): one pool with a lane per role and a lane for the product; the
customer as a black-box pool on top; each step a call activity into one L1 of the run; a gateway on
the result of "Nạp tiền" hands the case to Ops.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
  xmlns:ctx="urn:project-context:layout" id="Defs_L0" targetNamespace="urn:aidlc:vi-la-xanh">
  <bpmn:collaboration id="Collab_L0" name="Nạp tiền vào ví Lá Xanh — toàn cảnh">
    <bpmn:documentation>Khách nạp tiền vào ví từ tài khoản ngân hàng đã liên kết. Khoản nạp trong hạn mức chờ Ops duyệt rồi mới vào ví.</bpmn:documentation>
    <bpmn:extensionElements><ctx:flow level="L0" /></bpmn:extensionElements>
    <bpmn:participant id="Part_L0" name="Ví Lá Xanh" processRef="Proc_L0" />
    <bpmn:participant id="Part_L0_Khach" name="Khách hàng">
      <bpmn:extensionElements><ctx:layout side="top" /></bpmn:extensionElements>
    </bpmn:participant>
    <bpmn:messageFlow id="MF_L0_Nop" name="Số tiền nạp, tài khoản ngân hàng" sourceRef="Part_L0_Khach" targetRef="SE_L0_Nop" />
  </bpmn:collaboration>
  <bpmn:process id="Proc_L0" isExecutable="false">
    <bpmn:laneSet id="LS_L0">
      <bpmn:lane id="L0_Ops" name="Ops">
        <bpmn:flowNodeRef>CA_L0_Duyet</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_L0_DaXuLy</bpmn:flowNodeRef>
      </bpmn:lane>
      <bpmn:lane id="L0_Core" name="Ví Lá Xanh">
        <bpmn:flowNodeRef>SE_L0_Nop</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>CA_L0_Nop</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>GW_L0_KetQua</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>EE_L0_TuChoi</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="SE_L0_Nop" name="Khách yêu cầu nạp tiền">
      <bpmn:extensionElements><ctx:layout col="0" row="0" main="true" /></bpmn:extensionElements>
      <bpmn:messageEventDefinition />
    </bpmn:startEvent>
    <bpmn:callActivity id="CA_L0_Nop" name="Nạp tiền" calledElement="SE_Nop_Start">
      <bpmn:documentation>Ví Lá Xanh kiểm hạn mức và trích tiền từ ngân hàng của khách.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="1" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:callActivity>
    <bpmn:exclusiveGateway id="GW_L0_KetQua" name="Kết quả?">
      <bpmn:extensionElements><ctx:layout col="2" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:exclusiveGateway>
    <bpmn:endEvent id="EE_L0_TuChoi" name="Từ chối: vượt hạn mức">
      <bpmn:extensionElements><ctx:layout col="3" row="0" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:callActivity id="CA_L0_Duyet" name="Duyệt khoản nạp" calledElement="SE_Duyet_Start">
      <bpmn:documentation>Ops duyệt hoặc từ chối khoản nạp; duyệt thì tiền vào ví.</bpmn:documentation>
      <bpmn:extensionElements><ctx:layout col="3" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:callActivity>
    <bpmn:endEvent id="EE_L0_DaXuLy" name="Khoản nạp đã xử lý">
      <bpmn:extensionElements><ctx:layout col="4" row="0" main="true" /></bpmn:extensionElements>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="F_L0_1" sourceRef="SE_L0_Nop" targetRef="CA_L0_Nop">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_L0_2" sourceRef="CA_L0_Nop" targetRef="GW_L0_KetQua">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_L0_3" name="Vượt hạn mức" sourceRef="GW_L0_KetQua" targetRef="EE_L0_TuChoi" />
    <bpmn:sequenceFlow id="F_L0_4" name="Chờ duyệt" sourceRef="GW_L0_KetQua" targetRef="CA_L0_Duyet">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
    <bpmn:sequenceFlow id="F_L0_5" sourceRef="CA_L0_Duyet" targetRef="EE_L0_DaXuLy">
      <bpmn:extensionElements><ctx:layout main="true" /></bpmn:extensionElements>
    </bpmn:sequenceFlow>
  </bpmn:process>
</bpmn:definitions>
```

The same change with a store, where flow `nop` changes the store's `dep/nap-tien.bpmn`: the L1 is a copy
of that file with `<ctx:flow level="L1" domain="DEP" />`, its surviving elements keep their store
ids, and the L0 step calls it as `calledElement="DEP#<start event id>"`.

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
