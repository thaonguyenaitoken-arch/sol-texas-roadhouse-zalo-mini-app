---
name: aidlc-context
description: >
  Build and keep fresh the as-is project context store, `project-hub/project-context/`: what runs
  on PROD today, written so a BA or PM who cannot read code can find every touchpoint of a change,
  with pointers into the code for Dev and the Tech Lead and compact text for AI. One page per
  business domain (business rules as one-sentence table, system rules as DMN decision tables,
  touchpoints that point to Contracts, decision cards for code-vs-document mismatches), one BPMN
  collaboration per business flow, one Contract per operation a system provides, and a table of
  error codes and the messages users see. A bundled script checks the store and generates the
  views: an interactive HTML page, one .dmn per domain, process steps as text and llms.txt. Use it
  after every production deployment (an external deployment reference, `CONTEXT_STORE_STALE`,
  "đã deploy PROD"), to build the store the first time (brownfield S3, or after a greenfield
  project's first production deployment) or add a domain, to log a gap a BA or PM hit
  (issues.md), to finish a store BPMN the owner edited by hand, or to run the self-standing test.
  Triggers: 'update project context', 'cập nhật project context sau release', 'cập nhật store',
  'dựng as-is store', 'khởi tạo project context', 'thêm domain vào store', 'store còn tươi không',
  'ghi issue cho store', 'test store tự đứng được', 'BPMN của store đã chỉnh tay'. Not for Hub
  documents or the to-be process (`aidlc-next`), and not for specifying a new API.
---

# aidlc-context — the as-is project context store

The store answers one question for people about to change a live product: **what does the
system do on PROD today, and what will a change touch?** Its readers are BA, PM, Dev, Tech Lead and
AI. BA and PM cannot read code, and they specify every change, so the store must let them name
every step, system, call and field a change touches — and from that, every task it creates —
without opening a requirements document, the code or a spreadsheet. If they have to ask the
Tech Lead, the store failed.

Three ideas shape everything below:

- **Truth is PROD.** Code on the branch that is deployed, configuration and configuration data on
  PROD, and operational knowledge. Requirements documents and hand-over notes are hypotheses to check against it;
  where they disagree, a person who owns the business decides, not you.
- **The output contract is fixed; the structure of each product is yours to infer.** Page
  skeleton, rule formats, ids, diagram types and the HTML view never change. Which domains, which
  flows, how rules group, which pools to draw — every product differs, so you decide that at run
  time and the Tech Lead approves it.
- **Checked by results, not by procedure.** `scripts/ctx.py` fails the build when the output
  breaks the contract, and a fresh agent playing BA and PM tests whether the store stands on its
  own. The reading lists below say where to look; ticking them is not being done.

**In an AI-DLC Hub.** The store is the as-is plane of the Hub. The Hub's living documents are the
approved intent: what runs, plus the to-be in progress. Before you build, update or record
anything, read **[references/hub-inputs.md](references/hub-inputs.md)**: which repositories,
which commit, which shipped work items, which records, and what never to read. Only this skill
writes in the store; outside it, people add `issues.md` rows and change `shared/glossary.md`
through its approval.

## What the store looks like

The store lives in the Hub, in `project-hub/project-context/` (spec §11.9.1). Sources are Markdown, `.bpmn` and (rarely) hand-drawn `.svg`, all in
git; everything under `views/`, plus `index.html` and `llms.txt`, is generated.

```
project-hub/project-context/
├── index.md            L0 Overview: why, products and domains, business process, system landscape, freshness (repo · PROD ref · commit · date)
├── shared/glossary.md  one term, one meaning — owned by BA/PM, the store reads it
├── issues.md           gaps BA/PM found between releases (ISS-NN)
├── contracts.md        one Contract (CT-NN) per operation a system provides: fields, error codes, once
├── wireframes.md       every screen running on PROD, once, with its controls reconciled against the code
├── verification.md     claims sampled against code, self-standing test results, independent review record
├── domains/<CODE>.md   one page per domain, fixed skeleton
├── diagrams/overview.bpmn         the L0 process; tasks are call activities into the domains' flows
├── diagrams/<code>/<flow>.bpmn    one BPMN collaboration per flow: people pools, the platform pool, black boxes
├── diagrams/<code>/<flow>.calls.md  every call of that flow in the order of the code; its sequence is drawn from it
├── reference/          technical lookup layer: data-model* and db-routines* from schema dumps (`ctx.py extract`); the rest you write from the code: config.md (keys a rule or page depends on), error-codes.md (codes the Contracts return, with their words), _relations.md, _prod-config.md (PROD values SRE sent), _tables.md (what each database table holds)
├── views/              generated: <CODE>.dmn, *.svg (landscape, ERD, lifecycles, sequences), *.steps.md, id-registry.txt
├── llms.txt            generated: router for AI (the package's entry files point to it)
└── index.html          generated: the view for people (open it locally)
```

Read **[references/output-contract.md](references/output-contract.md)** before writing any page:
it has the page skeleton, every table header the script expects, and a worked synthetic example.
Rule formats are in **[references/rules.md](references/rules.md)**, BPMN conventions in
**[references/bpmn.md](references/bpmn.md)**, touchpoints and the other diagrams in
**[references/touchpoints-and-diagrams.md](references/touchpoints-and-diagrams.md)**.

## Script and judgment

| The script does (repeatable) | You do (judgment) |
|---|---|
| Check the contract: skeleton, ids, SR tables against their declaration, links from diagrams to rules / cases / TPs, message flows between systems carry a TP, collapsed subprocesses have planes, SR chains without cycles, ids never vanish or come back, secrets and customer data; warn on BPMN that says the wrong thing (task kinds, gateways, uncaught errors, systems drawn in the wrong place) | Domain list and scope; which flows there are and where one ends; pools; how rules group into BR and SR; what is a mismatch and what is open |
| Generate every view from the sources: `.dmn` per domain, HTML, sequence and lifecycle SVG, the System landscape, the lifecycles and the product-wide ERD (the script places the boxes and routes the lines), the Flows table of each domain, the data dictionary, the Wireframes page, steps as text, `llms.txt` | Read code, config and documents; reconcile; write sentences a BA understands |
| Fail when a view no longer matches its sources | Decide what a Dev or the Tech Lead needs that the code does not say |
| Compare the checkouts with PROD and name the domains that cite each file a release changed (`fresh`) | Decide which domain a file nobody cites belongs to |
| Read a PostgreSQL schema dump into `reference/` (tables, columns, keys, routine signatures) | Read the code: operations, fields, error codes, callers, config keys, jobs, screens, and the tables of a system with no dump |
| Check that every Contract, touchpoint, field used and id a page names exists, and list the Contracts nobody calls (*Chưa rõ ai gọi*) | Write each Contract (what it does, field meanings, the error codes it returns and their chain across systems); point every touchpoint to its Contract with what differs and the fields it uses |

```bash
python .claude/skills/aidlc-context/scripts/ctx.py build <store-dir> [--repo <path> ...]   # check, then write all views (only if no error)
python .claude/skills/aidlc-context/scripts/ctx.py check <store-dir> [--repo <path> ...]   # check, and fail if any view is stale; with --repo, every cited `<repo>/<path>` must exist
python .claude/skills/aidlc-context/scripts/ctx.py fresh <store-dir> --repo <path> ...     # checkout vs PROD ref, CURRENT / STALE, changed files by domain
python .claude/skills/aidlc-context/scripts/ctx.py extract <store-dir> --schema <dump.sql> ... [--dry-run]   # data model and routines of PostgreSQL schema dumps into reference/
python .claude/skills/aidlc-context/scripts/ctx.py layout <file.bpmn> ...   # once on a new BPMN: the DI from its lane, column and row hints (replaces the whole layout)
```

Exit 0 means the contract holds (warnings are printed and worth reading); exit 1 lists each
violation with file and line. Fix the source and run again — never edit a file under `views/`,
`index.html`, `llms.txt`, or what `extract` writes from a schema dump (`reference/data-model*`, `reference/db-routines*` with its
marker on the first line); the next run overwrites it and `check` flags the drift. A `config.md` or `error-codes.md` that still
carries the marker of an older version is yours to rewrite (older-stores.md). `extract` reads a plain-format dump (`pg_dump --schema-only`: tables,
views, function and procedure signatures, never bodies) and writes only the sections of the dumps it is given.
The script is standard-library Python 3.9+; the HTML loads bpmn-js 17.11.1 and dmn-js 17.12.2
from a CDN at fixed versions. What each check means and how to fix it:
[references/checks.md](references/checks.md).

**No script reads the code; you do.** Earlier versions extracted routes, error codes, config keys, screens and callers
per language. Their list lacked a third to a half of the error codes the Contracts of two real stores return, and a clean run was taken for a complete
store. So `check` compares the store only with itself: a run with no warning says the pages agree with each other, never
that they say everything. Completeness comes from reading by the lists below, the claim sample and the review. Read
within the domain's approved scope and what a change there would touch; what lies beyond it goes in the report or becomes
`⚠ OPEN-n`, not hours of reading. A warning names a place to read: when the code says it is wrong, leave it and say why in
the report. Never write a script of your own that fills pages.

Run reads and commands in batches — many files or repos in one turn. A re-run costs about context
× turns, so fewer turns is what makes the skill cheap.

## Building the store (first time, or a new domain)

Two gates come before any page is written, because both caught real failures in an earlier store build; a third,
`reference/_tables.md`, comes before the first calls table (Every call a flow makes, below):

1. **Confirm the checkout is what runs on PROD.** For each repository `components.md` declares,
   read the commit production runs from the newest production external deployment reference;
   with none (a first build in S3), ask the Tech Lead which branch or tag is deployed, as an
   interaction record (hub-inputs.md §1, §3). Compare it with what is checked out (`git -C <repo> log -1`; once the store
   exists, `ctx.py fresh` compares it with the Freshness table); in that build 4 of 5 repos were on
   a UAT or DEV branch. Record repo · PROD ref · commit · date in the Freshness table of
   `index.md` — the next update diffs from that commit.
2. **The Tech Lead approves the domain list and the scan scope.** Look through every repo
   first (`git -C <repo> ls-files`, its manifests, its router and scheduler files), so the plan rests on what is there. Propose
   domains as stable business capabilities (a domain takes many changes; one change may touch several domains — never one domain
   per change or per screen). For each: in / out of scope, repos and modules to read, config and data
   needed from PROD, documents to reconcile. Write it as a short plan in an interaction record to the
   Tech Lead (hub-inputs.md §3), show it in chat, and wait for the answer; a wrong cut is expensive to undo once ids exist.

**A store written before 4.0 already in the folder** (2.x: `codebase/`, `business/`; 3.x: touchpoint tables with no Contract
column, which `build` refuses): do not convert it, build a new one from the code.

1. Build in an empty folder beside the old store (`project-context-new/`), one domain after the other. Copy `issues.md` and
   `verification.md` from the old store first: their `ISS-NN` and their history go on.
2. Read the old pages like any other document — a hypothesis to check against PROD, never a source of truth. What has not changed
   its meaning keeps its id, because documents and links cite it: a rule, a case, a `TP-NN`, a `CT-NN`, a BPMN element, a screen
   `WF-NN`, a card `QĐ-n`. A new one takes a number the old store never used.
3. When every domain is written, copy the old `views/id-registry.txt` over the new one and run `ctx.py build`: it names each old id
   that is gone. Keep the thing under its old id, or write the id under Retired IDs with its replacement or a reason. It also warns
   for each old id that now carries another name: when it is another rule, Contract or touchpoint, give that one a number never
   used and retire the old id, because requirements documents and BPMN that cite the old id would silently point at the new meaning. The next build does not repeat this warning: settle each one now. The registry
   holds no screen and no card: compare those with the old pages by eye.
4. When it builds clean, propose to the Tech Lead (hub-inputs.md §3) that the new folder take the place of the old one, and that
   the old one be deleted; do neither yourself.

Then, per domain, gather and write. Order the reading so the cheap, certain sources come first:

- **Code** — read it from its ways in, not from the pages you expect to write. For each repo in scope list every way in:
  the routes of its routers and controllers, the RPC handlers, the consumers of a queue or topic, the scheduled jobs,
  the screens of its frontend router. Find them with `git ls-files` (a plain file listing when the checkout has no git) and a search in the repo's own
  idiom, and open the files: a search finds a place to read, never an answer. Where they hide:

  | Way in | Look at |
  |---|---|
  | Route | router and controller files (`@GetMapping`, `r.POST(`, `scope "/"`), groups that add a prefix, routes registered by a loop or a macro |
  | RPC, queue, topic | handler modules, `consumer`, `subscriber`, `listener`, the topic names in the config |
  | Scheduled job | `@Scheduled`, Quartz, Oban and Quantum config, a GenServer that arms a timer in `init`, `cmd/worker` and cobra commands, node-cron, Kubernetes CronJobs |
  | Screen | the frontend router, `GoRoute(`, `Navigator.push`, `live "/"`, and every dialog or bottom sheet the code opens |
  | Data that changes behaviour | SQL seeds and migrations that insert settings, permissions or lists |

  Keep this list in the run folder, the screens of every frontend that shows this domain's records included, and at the end write behind each line
  the id it became: a line with nothing behind it is what nobody looked at. Each way in ends as a Contract, a flow, a screen, or a few words with the reason under **Not here** on the domain page
  ([output-contract.md](references/output-contract.md) §3), so a BA and the next run see it was left out on purpose. For each one you read:
  - **What runs before the handler** — read the route's whole chain: the middleware, interceptor, filter, guard, plug or annotation
    on the route, its group and the application. Each may require a header, choose a tenant or a channel, check a permission or
    refuse with a code of its own; all of it is part of the Contract. Say too how the caller proves who it is, or that nothing checks it.
  - **The operation** — open the handler and the types it takes and returns, then write the Contract with the names the
    code uses ([output-contract.md](references/output-contract.md) §9).
  - **Its error codes** — follow every branch that refuses or fails, into the functions it calls, to the place that
    declares the code: a constant, a message catalog, an exception class, a map from a partner's codes; for a procedure, its body in
    the dump and those of the procedures it calls (`RAISE`, or a literal assigned to an `errnum_out`-like variable). The code and when it happens go in the Contract; the words the user sees go in `reference/error-codes.md`,
    copied as the code has them. Search the code value in **every** frontend too (its translation files, `.arb`, a map keyed by code): that
    is often the text the user really sees. Write the HTTP status with each code (output-contract §9): a partner acts on the status.
  - **Who calls it** — search **every** repo you have for the last segments of the path, for the name of the environment
    variable or host that holds the base address, and for the RPC or topic name; then the routes of the gateway. One caller
    per touchpoint. A caller you cannot find is `chưa thấy bên gọi trong code; cần log gateway` on the Contract's Source
    and a question for the owner, never "nobody calls it": a path built at run time is found by no search. How to draw a flow whose
    caller is unknown: [touchpoints-and-diagrams.md](references/touchpoints-and-diagrams.md) §1. Go up from caller to caller until a
    person's click or an outside party, then stop; a second system that comes through one of those callers is found only this way.
  - **What a failure leaves behind** — which columns tell a refusal from no answer at all, what a repeated request does after a first
    one that stopped half way, and whether the work goes on when the caller hangs up (the caller's own request context passed to the
    next call cuts that call too). Support reads it to find a customer's money.
  - **Each limit of time or number** — a lock that expires, a timeout, a look-back window, a batch size: what happens when the work takes
    longer, comes later or is more than that, and what then stops a second run: a unique key in the data model, a second look at the
    state, or nothing. A lock of 30 seconds around a call with no timeout can let two clicks take the same payments.
  - **A consumer** — what message it takes, when it confirms it, what it does with a repeated or an old one, what makes it stop (a
    missing key often only logs a line), and what it writes.
  - **The config keys it depends on** — a limit, a window, a flag, an address that changes what happens goes in
    `reference/config.md` with where it is read and the default **the code falls back to** (follow the value to where it is used; `—` only
    when there is none), and the rule names it. A key that changes nothing a
    reader cares about (a pool size, a log level) is left out.
  - **Scheduled jobs** — each one is a flow with a timer start, or a line of the domain's Operations when no business flow
    depends on it ([bpmn.md](references/bpmn.md) §2).
- **Tables** — ask for a schema dump of each database and run `ctx.py extract`. With no dump, write the tables the domain's
  Key data concepts name in `reference/data-model/_<repo>.md`, from the entities or migrations
  ([output-contract.md](references/output-contract.md) §6).
- **The domain's main records, from the other side** — for each main table, and for the value of it a person sees (an account
  number, an order code), search the table name, the column and the field names that carry it in **every** repo, other domains' code
  and every frontend included. No way in leads to these places: in a trial, this search alone found a second screen showing the
  same number from another system, and a list of another domain reading the table. Each is a touchpoint, a screen, or a line of **Not here**.
- **Configuration and configuration data on PROD** — limits, windows, flags often live in tables,
  not code. Ask SRE for a dump or the values. If they are not available yet, build anyway: every
  value not yet checked carries `⚠ OPEN-n`, and you fill it in as soon as SRE answers rather than
  waiting for the next release. Database objects that exist only on PROD (a procedure or table
  found only in the schema dump) belong in the store when they take part in the business flow.
- **Documents** (the Hub's living documents, the `knowledge-source/` files, hand-over and ops
  notes, deployment plans; hub-inputs.md §1) — hypotheses. Go through their rules and acceptance criteria one by one
  against the code; [rules.md](references/rules.md) §6 says how, and when a rule may say `khớp`. A "BR-xxx" of a document is evidence
  for one of the store's rules, never its BR as written: classify it by §1.
- **Operational knowledge** (accounting entries, tax, intraday timings, incidents that changed a
  rule) — goes into the store under its own source label; it does not need to pass through a requirements document.
  Tax and intraday timings become BR or SR rows; Operations keeps the rest. Look here too for the screens of other systems where
  Operations checks or repairs this domain's records (a reconciliation screen of the core, say) and name them.
- **What a BA asks in every domain** — answer the list of [update-and-verify.md](references/update-and-verify.md) §5. The code answers
  about half of it; the rest is `⚠ OPEN-n` from the start, with whom to ask, never silence.
- **Independent evidence** when it exists — tests, read-only DB data, incident logs. Key data
  concepts is the domain's data dictionary: every field a BA meets, its values with their meaning,
  each value marked from a read-only query (defined and present, defined but absent, present but
  undefined) and the query recorded on the `Marks:` line. Each `States of …` table names where in
  the data the state is kept (`Where in data:`) and the value of each state there (Value), read
  from the same dictionary; when the store cannot say, `⚠ OPEN-n`, never a guess. Logical references
  between tables go in `reference/_relations.md` with their source; the ERD draws them dashed.
- **Screens** — every screen running on PROD (list them first from the frontend's router and the dialogs its code opens), once, in
  `wireframes.md`, each control of its template one row, read from the template itself and reconciled
  against the code (the UI/UX specification is the assumption); a screen whose code is not in your sources carries
  `⚠ OPEN-n`. For each action that needs a permission, find where it is enforced: the server, the gateway, or only a hidden button.
  Type and Data type use the English terms whatever the store's language. Never generate entries from templates with a script: a store answered one that way with class names for titles and cut-off code in its rows.
- **Every request a screen sends** — the calls between systems a BA must see, and the user actions that
  start them. A store that checked clean had 52 of 102 web screens sending requests (delete a role, change
  a password, load the role list of a dropdown) that no step, touchpoint or sequence showed. Read each
  screen in scope this way, yourself or through readers:
  - **The action table.** Open the template and the code behind it (component, service, Bloc,
    repository, whatever the stack uses) and write one row per action:
    `| Action the user takes | Handler (file:line) | Request (method path, or "không gọi") | System that answers | What the user sees |`.
    Every event the template binds is a row: opening the screen, each button and link, each dropdown or
    field whose change does something, submit, delete, export, upload, refresh, paging. An action that
    sends nothing is `không gọi`, so a handler left out shows as a missing row. Follow a URL built at run
    time to its value; mark one you cannot resolve. Then search **every** repo in scope for that path: each one that declares it
    (a gateway, an internal bridge) is a hop of the call. In a trial, hops assumed by analogy were wrong in two flows. A request no template event starts is a row too,
    with what starts it as the action: a route guard or resolver (`mở màn (resolver)`), a reload after a
    dialog saves (`sau khi hộp thoại lưu`), a push or a timer that refreshes the screen. A guard or
    session call that every route shares is written once, on the login or session flow, not per screen.
  - **From the table to the pages.** Each request is a step of the screen's flow named as the user acts
    (`Bấm Xóa vai trò`, `Chọn vai trò`), with its TP and the Contract the TP uses (fields, error codes);
    a request sent on opening is a TP of the step that shows the screen. A request that saves, deletes
    or makes the system decide also gets a step in the lane of the system that answers, and a gateway
    with a named end for each refusal the code returns (`Vai trò đang gán cho người dùng`), so what the
    system decides is on the flow, not only in a sentence. The entry's `- **Calls:**` line
    says which action sends which TP (`mở màn → TP-40 · Chọn vai trò → TP-44 · Lưu → TP-05`), and its
    `Used in` names those steps. A request you decide not to draw is `<action> → không vẽ: <why>` on
    that line and in the report. How to write the line, one TP per caller system and Contract, list
    screens, requests to a route PROD does not have, screens no link opens, and a screen that reads
    another domain's data: [references/touchpoints-and-diagrams.md](references/touchpoints-and-diagrams.md)
    and [references/output-contract.md](references/output-contract.md) §8; the shape of the flow:
    [references/bpmn.md](references/bpmn.md) §1–§2.

- **Every call a flow makes** — read the code of each flow from its entry point to its last call and write
  its calls table beside its `.bpmn` ([output-contract.md](references/output-contract.md) §10): each call in
  the order it runs, the hops it passes through, the reads and writes of business data, what runs in the
  background, which calls exclude each other, where a branch stops, and the steps whose result decides
  what happens next. The sequence is drawn from this table, not from the BPMN, so a call you leave out is
  a call no BA will find. Start at the first line of the outermost caller, not at the function you have in mind, and open every
  helper it runs before the main call (`lookup…`, `resolve…`, `get_one`, a macro around an RPC): five calls and a whole system
  were missed there while `build` was green. When the table is written, go through the functions you traced once more and match
  every call that leaves them (an HTTP or RPC client, a queue, a repository method, a job started on its own
  thread) to a row, or to the reason it has none; follow each gateway and forwarder to the system that
  answers. No warning of `check` says that a call is missing. Sort the database tables in `reference/_tables.md` and have the Tech Lead approve
  it (hub-inputs.md §3) before the first table is written: it says which reads and writes are worth a row, and a table written before is written twice.

**Write flow by flow, with the code open.** First fix on one list the flows, their step names and the ids of rules, Contracts and
touchpoints: five files cite them, and read the questions of update-and-verify §5 then, not at the end: limits, double payment and undo
are rules to write while the code is open. Then take one flow and write all of it while its functions are open: SR cases, Contracts, touchpoints,
calls table, BPMN, lifecycle rows, screens. Then the next flow. Writing one kind of table for the whole domain, then the next kind, from notes,
gave 9 wrong claims of 18 in one trial and 23 contradictions between tables in the same store. A long run loses its context: what you no longer
have open, open again. The parts that sum up come last: Overview, Good to know, Operations, cards, open questions, pointers.

When the domain is written, read each flow across its tables, then walk two changes through it
([update-and-verify.md](references/update-and-verify.md) §4, §5). When others read for you (subagents),
write a domain only once every report on it has arrived; a report sent twice (a run restarted)
is merged, not skipped. A subagent that reads code for the store runs on a model at least as capable as the one that writes the pages; name the model where the host lets you choose. Write a screen, a Contract or a path only from a file you or a report read. Write `index.md` (Overview) and
`diagrams/overview.bpmn` once the domains exist, because its steps call their flows. Run
`ctx.py layout` once on each new BPMN to draw its DI from your lane, column and row hints
([references/bpmn.md](references/bpmn.md)). Then look at the picture: `ctx.py check` does not see labels,
so open every diagram you drew or changed in a BPMN renderer (the store's HTML page shows it after a
build) and look for labels over shapes, lines or other labels, gaps left by removed steps, and arrows
that cross without need. Settle the structure and run `layout` first, labels last: `layout` draws the
whole picture again. Fix, then `check` again. When the session has no way to render, say in the report
that nobody has looked at the picture. Run `ctx.py build` early and often; the
errors are cheaper to fix one at a time than at the end.

**Keeping a long run on track.** A build reads for hours and outlives a context window; without a
record, a resumed run sends readers again for domains it already wrote. Keep these working aids in
one run folder, `context-store-run/`, in the folder that holds `project-hub/` and the repos side by
side (the parent of `project-hub/`); in a single-repo project, at a path the Tech Lead gives (the host's
temporary folder is a last resort: a reboot may clear it). Check it is outside every git repository:
`git -C <run folder> rev-parse` must fail. The folder is not the store: `ctx.py` never reads it, Done
never waits on it, and it holds no secret value and no customer data, as the store does not (RS-01).

- `progress.md`, the ledger: its first line names the store, the run (build, new domain, update) and
  the date; then one line per change of state: readers sent for a domain, a report arrived, a page
  written, `ctx.py build` exit 0, a gate answered, a ruling (Done step 4). After a restart or a compacted
  context, read it before anything else and compare it with the store as it stands (`git status` in the
  Hub, the pages on disk; pages are committed only at Done); a domain marked written is not read again.
- One brief file per reader: the domain, the repositories at the PROD ref, the files or modules to
  read, the questions, and the report it owes: every claim with its `file:line`, for each flow its calls in
  the order they run (background, exclusive and stopping branches marked, and the steps that decide the
  result), and what it could not settle marked as such. The reader writes its report to a file beside the brief and answers with a
  status line and the path, so the reports wait on disk instead of filling your context. Send readers
  of a kind that can write a file; one that cannot answers with a status line and a short list.
- Many readers, one writer: readers only read the code and write their own report; only you edit store
  files, take ids and run `ctx.py build`, so two readers never write the same page or the same id.

Keep the run folder until the Tech Lead has answered the report (Done step 4): the readers' reports are
the evidence for undoing a ruling. Then delete it.

## Updating after a production deployment

Updating after every production deployment is the only thing that keeps the store true to PROD, so it is the
normal mode:

1. In each repository, read the commit the newest production external deployment reference
   gives, in a separate worktree (hub-inputs.md §1), and run `ctx.py fresh <store> --repo …`: it diffs from
   the Freshness commit and names the domains that cite each changed file; a file the store cites nowhere,
   every new one included, is listed apart.
   Read what those are for and decide where they belong. Put the map (domain → changed files, any new repo) in
   an interaction record to the Tech Lead (hub-inputs.md §3) and wait for the answer before you
   write — this is the scan scope of the update (RF-05).
   Touch only the domains the release touched. Run `ctx.py extract` when you have a new schema dump.
   An update that sends readers keeps a run folder and ledger as a build does (Keeping a long run on track).
   Re-read with the action table (Building › Every request a screen sends) every screen whose code the
   release changed, and its service or data code; an issue that names a screen re-reads that screen.
2. **Copy the shipped to-be.** Read what the deployment shipped (hub-inputs.md §2) and map each
   `BR-NN` row, `SR-NN` block and flow into the store as spec §14 states, then reconcile each
   with the code at the deployed commit. A copied rule the code does not bear out is a decision
   card, never a silent edit.
3. Ask SRE (or check the dump) for configuration and configuration data again and compare with the
   values in the store — those changes never show in a git diff. `ctx.py build` prints what to
   ask (System parameters › Ask SRE); record what SRE sends in `reference/_prod-config.md`, with
   credentials taken out (the files stay outside git, hub-inputs.md §1), then build again and read the mismatches
   ([update-and-verify.md](references/update-and-verify.md) §3).
4. Handle every open row in `issues.md`: fix the page, then mark the row resolved with this
   update's date or release. Apply every answered decision card (hub-inputs.md §1), citing its
   record.
5. Rules derived from code follow the diff like everything else; never treat them as a one-off
   snapshot. Changed rule keeps its id; a merged, split or re-typed rule gets a new id and the old
   one goes under **Retired IDs** (the script refuses an id that silently disappears). BPMN
   element ids follow the same rule: a renamed or removed step goes under Retired IDs as
   `- <old id> → <new id or reason>`; a step of the L0 process goes under `### Retired IDs` of
   Business process (L0) in index.md.
6. Update Freshness, the domain rows' "Last updated", run `ctx.py build`, then verify (below).

There is no separate deep-dive per change. A BA or PM who finds a gap while working on a change does not
patch the store: they (or you, on request) add a row to `issues.md` and the next update handles
it. This keeps the store consistent with one PROD state instead of half-patched by change.

## A store written by an earlier version

A 4.x store builds once each `.bpmn` holds one flow (a file with several fails); what it misses (zones, calls tables,
`reference/` written by hand) and how to add it, step by step:
[references/older-stores.md](references/older-stores.md). A 3.x store or older is built anew (Building, above).

## Recording an issue

When asked to log a gap: append `| ISS-NN | date | who | domain | what is missing or wrong | open |`
to `issues.md` (next free number), run `ctx.py build` (the views list the issues), then `ctx.py check`, done. Do not edit the domain page in this
mode.

## After a hand edit of a BPMN

The owner edited `diagrams/overview.bpmn` (L0) or `diagrams/<code>/<flow>.bpmn` (L1), with *Edit
diagram* or in the XML, and says so. Finish it; do not run the release update.

1. Run `ctx.py check`. It compares the element ids with `views/id-registry.txt` of the last build,
   so a renamed or removed step shows as an error, next to any BPMN error.
2. For each id that disappeared, ask the owner: renamed, or removed? Write
   `- <old id> → <new id or reason>` under Retired IDs — of the domain page for L1, under
   `### Retired IDs` of Business process (L0) in `index.md` for L0.
3. Check what depends on the diagram: each L0 call activity still targets a start event of an L1
   flow; each message flow between two systems names a `TP-NN` that the touchpoint table has; the
   collaboration's name and documentation still say what the flow does.
4. Never run `ctx.py layout` unless the owner asks: it rewrites the whole layout and the positions
   the owner dragged are lost.
5. Run `ctx.py build`, then `ctx.py check`; report the ids retired and the warnings left.

## Writing for the reader

- **Business first.** The main layer is business language. The technical layer holds exactly what
  locates a change: systems, calls (API, RPC, procedure), fields sent and received with their
  business meaning, key data concepts. Do not restate code logic.
- **Business rule or system rule?** Find the rules through the six lenses of
  [rules.md](references/rules.md) section 0, not from a document's list of rules. A BR is what is left once
  the mechanism is taken out, and a business owner, a law or a contract decides it; a missing
  document does not make it an SR (§1). Everything else that shapes behaviour is an SR. Field formats and error codes are not rules: a field lives in the Contract of the operation
  that carries it, an error code in that Contract's error table and its words in
  `reference/error-codes.md` ([references/rules.md](references/rules.md) §1).
- **Current state, merged.** No "phase 1 / phase 2", no as-is vs to-be; history, if kept, goes in
  a last `## History` section. A reader must understand the page without knowing any work item id —
  sources go in the Source column or line, never inside the sentence.
- **One fact, one place.** Other places link to it; a release then changes one line, not three
  that drift apart. Links out of the store (code, Hub documents) are only for tracing a source; a reader
  must never need to open one to understand the page.
- **Diagram before text.** L0 process (the journey of the product's main case, set-up in a chain of its own;
  [references/bpmn.md](references/bpmn.md) §4) and system landscape → one BPMN per flow (people are pools,
  the interface they use is a lane, core and core-module systems are lanes of the platform pool; a
  collapsed subprocess only when the flow has 8 or more activities, an exception path of its own,
  or a reused part); lifecycles for anything with states; sequences per flow. Write the business
  sentence, then pick the symbol it needs ([references/bpmn.md](references/bpmn.md) §5). Do not
  explain BPMN symbols or standards — readers learn them or ask an AI.
- **Cut repetition.** The domain page says why in one sentence; the script draws the Flows table
  (flow, who takes part, what it does) from the BPMN — name each collaboration after its capability
  and describe it in one to three sentences in its documentation — so the page never restates
  flows, triggers or actors; Good to know keeps at most 5 bullets the table and BPMN do not show, with no numbers (link
  the rule id); Operations keeps accounting, manual Ops actions, incidents and volumes (tax and
  intraday timings are BR or SR); Technical
  pointers keep only rows with a trap or a reason, and one row for each kind of thing the business adds more of
  ([output-contract.md](references/output-contract.md) §3); an empty touchpoint section is not written.
- **Length follows the decisions a reader must make, not the size of the code.** Every extra
  paragraph makes both people and agents read worse.
- **Language.** Page titles, headings, table headers and diagram titles in English; cell content,
  sentences and BPMN task labels in the store's language; identifiers verbatim. One term, one
  meaning across the store ([output-contract.md](references/output-contract.md) §5). The glossary is `shared/glossary.md`, which BA/PM own: when a word
  could mean two things, show them a proposed diff (each line with its source) and apply it only
  after PO/PM approves it with an approval record (hub-inputs.md §3). Never keep a second glossary inside the store.
- **Every claim has a source** (code path, document id, data). No source, no fact: write it as
  `⚠ OPEN-n`. A rule inferred from code states its confidence in the Source.
- **Disagreements are decision cards, not verdicts.** When code and documents differ you do not
  decide which one is the bug: write a card (two sides, evidence, recommendation, one question)
  and let the business owner decide. `⚠ OPEN` is only for what code, config and documents cannot
  answer, and it is independent of the Reconciliation value (a `khớp` rule can still carry an
  OPEN when its PROD value is unchecked).
- **No secrets, no real customer data** — no account ids, customer names, account numbers, and no
  table names that embed customer account ids. Examples are synthetic. The script scans, but you
  are the first line.

## Done

Before you report the store as updated:

1. `ctx.py build` exits 0, then `ctx.py check --repo <path> …` (every repo the store cites, at the
   PROD ref) exits 0. Read the warnings; fix the ones that are real. No number the script prints says the store is
   complete: that comes from steps 2 and 3.
2. **Flows read across, then the claim sample** — as [update-and-verify.md](references/update-and-verify.md) §4 says: about 15 claims re-read in the code or data,
   then the other way, from the code and from the documents to the store. Record them in `verification.md` with where you looked and
   the result; fix what was wrong, **everywhere it is said**. Then make every open question open everywhere and walk two changes
   through the store (§4, §5).
3. **The check loop** — when the run changed the content of a page, it runs without asking: the user
   started the run, which is their consent. Each round: an **independent review** (a fresh agent that did
   not write the pages reads what this run wrote or changed against the code; its brief states what a BA
   needs and checks it must make itself, never the rules you applied, because a reviewer who only
   compares pages with your rules misses a flaw in them) and its fixes; then the **self-standing test**
   (a fresh agent that reads only the store works as BA and PM on a realistic change and marks every
   guess as `[GAP]`, every contradiction as `[CLASH]`) and its fixes; `ctx.py build` and `check` again.
   From round 2 the review reads only what the store diff shows changed. Rounds go on until one changes
   no content, at most three; blocks the third round still changed are listed in `verification.md` as
   `Not re-read`, and the next run reviews them first. Protocol, prompt, what counts and how to record
   each round: [references/update-and-verify.md](references/update-and-verify.md) §5 to §7.
4. Report to the Tech Lead in chat: domains touched, ids added / retired, decision cards and OPENs
   opened or closed, issues resolved, warnings left, claim-sample results, each round of the check
   loop (review findings and the share of complete screens, GAP and CLASH counts, whether it was
   clean, and the `Not re-read` blocks if the loop stopped at three), every request marked `không vẽ`
   with its reason, and every ruling. A ruling is a
   decision on the shape of the store you took alone (how a domain's flows split into files, how rows
   group into BR and SR, which page of an approved domain a change goes to, a name), written under the
   update in `verification.md` as `Ruling: <what> — <why> — <cost if wrong>` so the Tech Lead can undo
   it. What the Tech Lead must approve (the domain list, the scan scope, where an unmapped file goes) is
   asked, never ruled. A business fact, value or rule is never a ruling: if a BA would specify a
   different change depending on the answer, or the cost if wrong is a business effect, it is
   `⚠ OPEN-n` or a decision card. Offer to open
   `index.html` locally. The HTML stays in the Hub; publishing it anywhere else is the
   owner's separate decision, because the store holds internal information.
5. Commit the store in the Hub with the `AI-DLC-Agent:` trailer (your host's entry file). After a first
   build in S3, the SA approves the Current-State Baseline through `aidlc-next` (spec §5.1).

## References

| File | Read when |
|---|---|
| [hub-inputs.md](references/hub-inputs.md) | Before you build, update, record an issue or ask a question: what to read in the Hub, what never to read, how to record a question or an approval |
| [output-contract.md](references/output-contract.md) | Before writing any page: layout, `index.md`, domain skeleton, Key data concepts (data dictionary), ids, issues, verification, ERD and logical references, wireframes, Contracts (`contracts.md`) and error codes, calls tables and `_tables.md` |
| [rules.md](references/rules.md) | Writing or changing rules: BR vs SR, BR table, SR DMN block, chains, retired ids, Reconciliation, OPEN and decision cards |
| [bpmn.md](references/bpmn.md) | Drawing or changing the process |
| [touchpoints-and-diagrams.md](references/touchpoints-and-diagrams.md) | Touchpoint tables (each a use of a Contract), system table (landscape), lifecycles, how sequences are derived |
| [update-and-verify.md](references/update-and-verify.md) | Release updates, issues, claim sampling, self-standing test, independent review, the check loop |
| [older-stores.md](references/older-stores.md) | Only for a store written by an earlier version: zones, calls tables, `reference/` by hand, the rule layer of a 5.1 store |
| [checks.md](references/checks.md) | A build error or warning you do not understand; what each code means; how to read `layout`, `fresh`, `extract` |
