# Bringing an older store up to date

Only for a store written by an earlier version of this skill. Do the parts that apply, oldest first. The numbers below are
versions of the store's form, not of AI-DLC: AI-DLC 1.4 builds the 4.3 form, AI-DLC 2.0 (calls tables) the 5.0
form, AI-DLC 2.1 the 5.1 form and AI-DLC 2.2 the 5.2 form. For an older store, look at its touchpoint tables: with a Contract column it is 4.x, without one 3.x, which is built anew
(SKILL.md, Building).

## Moving a 4.0 store to 4.1 (Zones, one box per system, L0 links)

A 4.0 store builds once each `.bpmn` holds one flow (step 0 of the 5.0 section below); the warnings below show where it is out of date. Run `ctx.py build` first:
4.1 changes the diagram styles, so `check` reports every view as stale until the views are written
again. Steps 1–3 are judgment, so the Tech Lead approves them; no warning lists every case.

1. **Zone of each system** (output-contract §2): `core` when the project built it, `core-module` when
   the project built a module in a system that also serves other products, `shared` when the project
   built nothing there. A shared system drawn as a lane of the platform pool (W1) and a core system
   drawn as a black-box pool (W2) point to rows to look at; the rest is a decision.
2. **One system per deployment unit**: split a frontend and a backend that run separately, name the
   tier, put the repo in Role, and record the web → backend call as a touchpoint. A lane that names
   no system (W4) points to some of them; a row that still holds both tiers does not show.
3. **Lanes**: every core or core-module system on a flow is a lane of the platform pool, a forwarder
   too; a database is drawn as data stores (W3 lists the systems a named call reaches).
4. **Label rows** for the lines between core systems: the landscape no longer folds them into one box,
   so each pair with touchpoints needs its label (a warning).
5. **L0** (bpmn.md §4): give each independent trigger its own start, route on a result with a gateway,
   hand work to another role from that branch, and make a person's start that picks up a state a
   conditional start that names the data store.

## Writing the calls tables of a store that has none (FC9; a 4.3 store or older)

A flow with no calls table has no sequence: `build` removes the picture an older version guessed from the BPMN, the
Sequences tab names the flow, and FC9 counts them. Run `ctx.py build` first: the page changed, so `check` reports it as
stale.

1. Write `reference/_tables.md` from the code (which tables hold business data, a queue, config, a log) and
   have the Tech Lead approve it (hub-inputs.md §3). Add a Contract and a touchpoint for each `business` and `queue` table, and for a
   `log` table whose read or write decides something; add the label row of each new pair of systems.
2. Trace each flow in the code from its entry point and write its table in the order of the code (SKILL.md,
   Building, "Every call a flow makes"). The TP ids are in the domain page, the step
   ids in the `id=` of the flow's own `.bpmn` (the registry mixes the flows of a domain); do not start from the BPMN, because it lacks exactly what the table is for: the hops, the
   database, the deciding steps, the background work. Begin with the flows other flows call, so they open with their calls.
3. On the BPMN, move each write off a decision (A11) and drop the data stores of `log` tables.
4. `ctx.py build`, `ctx.py check`; read the FC warnings and the FC9 line. Trace at least one flow per domain again with fresh eyes
   (update-and-verify.md §6): no check proves a table complete.

## Moving a 4.x store to 5.0 (you write `reference/`)

A 4.x store builds once each `.bpmn` holds one flow (step 0); the only pictures it loses then are the sequences of flows with no calls table (above). What `extract` wrote for code before 5.0 stays until you clear it, one
domain at a time at its next update:

0. **A file that holds several flows** fails (`holds N flows`); 4.x only warned, and a 3.x `<code>-process.bpmn` holds them all.
   Before you split, show the Tech Lead the start events the error names and which ones you would make separate flows
   (hub-inputs.md §3). A start
   reached from a pool the flow only answered may be a call back of the same flow, which only the code says. Then put
   each flow in `diagrams/<code>/<flow>.bpmn` with its elements and their ids unchanged (the registry and every
   `Applies at` keep working), list each file in the ```bpmn block, and run `ctx.py layout` on each new file.

1. `error-codes.md` and `config.md` are yours now: delete the marker line at the top, delete every table but Key reads (`config.md`)
   and the two of output-contract §6 (`error-codes.md`), drop the rows no Contract, rule or page uses, add from the code the ones that
   are missing, and read each row you keep again: the extractor wrote `—` for defaults it did not see. A page that says PROD does
   not set a key is no proof: the key gets a `không đặt` row in `_prod-config.md` only when SRE confirmed it, or the export it
   comes from is whole (output-contract §6.1); else it stays in Ask SRE and the page carries `⚠ OPEN-n`.
2. Point every link to `reference/api-inventory*`, `api-callers.md`, `screens.md`, `reference-data.md` and `config/*-mentions.md`
   at the Contract, the wireframe entry or the code path instead, then ask the Tech Lead to let you delete those files (hub-inputs.md §3). No page reads them, but
   `llms.txt` lists them to every agent until they are gone.
3. A data model that came from entities (`data-model/<repo>/`, a section of `data-model.md` that is no dump) is yours to edit from
   now on. When a schema dump replaces it, delete that section and folder and run `ctx.py extract --schema <dump>`.
   Run it again on every other dump too: one rebuilt from the catalog had lost its keys and indexes.
4. The table of operations with no Contract is gone from the Contracts page. One that matters gets a Contract; a list of routes does not.
5. On `contracts.md`, `index.md` and `wireframes.md`, write each question of a domain as `⚠ <CODE> OPEN-n` (a warning names
   every bare `⚠ OPEN-n` there); a question that belongs to the screen itself stays in the Open questions of `wireframes.md`.
6. In the BPMN documentation, delete each `TP-NN (response)`: it placed the answer on the sequence guessed from the BPMN. Nothing
   reads it now, the calls table says where a call is answered, and the step's panel shows it as words that mean nothing.

## Moving a 5.1 store to 5.2 (rules said against PROD, the check loop)

5.2 changes how rules are written (rules.md §1c, §2, §6), not the shape of the store: a 5.1 store builds as it is. Rewrite the rule
layer of each domain at its next update, or in one run when the Tech Lead asks; the code, the flows and the screens need not be read again
for it. A rule you change still reaches every place that names its id: `Applies at`, the BPMN documentation, the On failure of a
touchpoint, a card's **Rules:** line, a lifecycle row. Follow each id, or a new case leaves a stale sentence behind.

1. Each BR marked `lệch` or `chỉ tài liệu`: keep the document's sentence and add what PROD does after the lead `PROD`, pointing to the card.
2. Each rule that matches a document only in part: mark it `lệch`; split a BR that holds two policies (new ids, the old one retired).
3. Each `chỉ code`: search the documents released since the list of document rules was made, by the rule's idea, and write where you
   looked in `verification.md`.
4. Each BR with "only", "always" or "every": hold it against every Contract that does the same business job, and name the exceptions.
5. A part you merged or reworded only to make a diagram build under 5.1 (a lifecycle row, a shortened state) goes back as the code has
   it: a drawing problem is a warning now.

The run then goes through the check loop (update-and-verify.md §7) like any run that changed content.
