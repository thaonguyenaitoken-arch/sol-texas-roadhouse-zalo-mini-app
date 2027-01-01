# Updating after a production deployment, and verifying the store

## Contents

1. Release update
2. Issues between releases
3. PROD configuration and data
4. Flows read across, and the claim sample
5. Self-standing test
6. Independent review
7. The check loop

## 1. Release update

The store follows PROD by being updated after every release; there is no other mechanism, so an
update skipped is a store that silently lies.

1. **Confirm the new PROD ref per repo** (read it from the newest production external deployment
   reference, hub-inputs.md §1) and read exactly that, in a separate worktree. Do not trust the default branch.
2. **Diff from the Freshness commit**: `ctx.py fresh <store> --repo …` warns when a checkout is
   not the PROD ref, prints the diff stat and names the domains that cite each changed file. Read what
   the files nobody cites are for and decide where they belong, then put the map (domain →
   changed files, any new repo) in an interaction record to the Tech Lead and wait for the answer (hub-inputs.md §3): it is
   the scan scope of this update (RF-05). A file you place in a domain is cited on its page, Contract or calls table by the end of the
   update, when the store says something about it. Read the changed files; leave untouched domains alone (their "Last updated"
   stays, which is honest). In the changed files look for
   each kind of thing the store holds: a route added, renamed or removed (a Contract to write, fix or retire), a middleware or guard (every
   Contract behind it), an error code or
   its words (`reference/error-codes.md`), a config key or its default (`reference/config.md`), a scheduled job, a screen of the
   frontend router, a migration (a new schema dump for `ctx.py extract`, or the table in `data-model/_<repo>.md`).
3. **Copy the shipped to-be first** (hub-inputs.md §2), then **re-derive the rules the diff touches** — changed thresholds, new branches, removed paths,
   new calls or fields. Update the SR tables, BR sentences, Contracts (a field or error code
   changes once, in its Contract), touchpoints, BPMN, lifecycles. Trace again in the code every calls
   table `fresh` lists (it cites a changed file) and fix its rows.
   Re-reconcile against documents only where the rule changed. Re-read with the action table every
   screen whose template, component or data code the release changed (SKILL.md, Building › Every
   request a screen sends), and update its Calls line, steps and TPs.
4. **Compare PROD configuration and data** with the previous values (section 3).
5. **Close open issues** (section 2).
6. **Ids**: same meaning keeps its id; otherwise new id + Retired IDs.
7. Update Freshness and the domain rows, `ctx.py build` and `ctx.py check`, then section 4 and the check loop
   (section 7, which runs sections 6 and 5 in each round).

If the Freshness commit is missing or unreachable (history rewritten, repo moved), fall back to
re-reading the domains in scope fully, and say so in the report.

Where an unmapped file goes is the Tech Lead's answer (step 2), never a ruling. How a re-derived rule
splits into BR and SR, which page of a domain in scope a change goes to: when you decide such a
question of the store's shape alone, write it under the update in `verification.md` as
`Ruling: <what> — <why> — <cost if wrong>` and list it in the report (SKILL.md Done step 4). What the
business does or should do is never yours to rule: it is `⚠ OPEN-n` or a decision card.

## 2. Issues between releases

`issues.md` collects gaps BA and PM hit while working on a change — a question the store should have
answered, a value that looks wrong. They are logged, not patched, so the store always describes
one PROD state. At each update, handle every `open` row: fix the page (or explain why not), then
set Status to `resolved <release/date>`. Mention resolved and still-open issues in the report.

## 3. PROD configuration and data

Code is not the only source: limits, time windows, feature flags and whitelists often live in
configuration tables or environment settings, and they change without a commit.

The loop, once `reference/config.md` holds the keys the rules depend on:

1. Run `ctx.py build`. The System parameters page (and `views/params.md`) ends with **Ask SRE**:
   repos with no source, keys with no answer yet, jobs with no schedule. Add what only you can see: an export that lacks a key the
   service cannot start without (a Secret, `envFrom`), a config table with no export, an export older than the release, the
   arguments of each worker. Give that list to the owner, who asks
   SRE. SRE sends whatever format they use; the Tech Lead keeps the files outside git and gives their
   path for this run (hub-inputs.md §1). Never commit them.
2. Read what SRE sent (file or chat). **Compare its key names with the code**: search the repo for each one. A key the code reads
   under another name (`KAFKA_BATCH_TIMEOUT_SECONDS` on PROD, `KAFKA_BATCH_TIMEOUT` in the code) or no longer reads does nothing on
   PROD, so the code runs on its default: record it with a Note saying so, and give the rule it was meant to change a decision card
   or an `⚠ OPEN-n`. Then record every key of `config.md` and every row of a config table in `reference/_prod-config.md`
   (output-contract §6.1): one Sources row per thing sent, then the Env, DB config and Jobs rows.
   Write every value as SRE sent it, credentials taken out (output-contract §6.1: a key that names a
   credential, a password in a URL or connection string, a token or PEM block is `đã che`); one SRE masked is `đã che bởi SRE`.
   A key SRE did not send gets no row: it may sit in a Secret. Write `không đặt` only when SRE confirms it, or the export is known
   to be whole.
3. Run `ctx.py build` again and read the Mismatches tab: each M1 and M4 is a fact for the domain pages
   (a Running value, a decision card, an OPEN) or a question for the Tech Lead; M7 is a `check` error —
   the domain page and `_prod-config.md` disagree, so one of them is wrong.

- Until SRE answers, the store is built anyway: unchecked values carry `⚠ OPEN-n` (the Open
  questions table says what was asked and of whom). When SRE answers, fill the values at once —
  do not wait for the next release.
- At each update, compare the new values with the store's Running values; changes go in like a
  code change. A Running value on a domain page is written `` `KEY` = `value` `` so `check` can keep
  it equal to `_prod-config.md`. Write the key as `reference/config.md` names it, whatever its shape
  (`MAX_AMOUNT`, `application.security.jwt.expiration`); the key SRE sends may be spelled otherwise
  (`APPLICATION_SECURITY_JWT_EXPIRATION` for a Spring key): you match the two, the script does not.

**WARNING:** Never copy a file SRE sent into the store, a fixture, a log or chat, and never record
anything that identifies a customer (a per-account config table is named only). Write each value
through the rule of output-contract §6.1, one row at a time. A ConfigMap holds real private keys and
client secrets; one copied line exposes them to everyone who reads the repo.

## 4. Flows read across, and the claim sample

**First read each flow across its tables.** One fact stands in several places (the SR case, the Contract, the calls table, the BPMN, the
lifecycle), written at different hours. `check` was green on three trial stores in which a BA found 15 to 23 contradictions, nearly all of these
kinds. When a domain is written, take its flows one by one, put the places side by side, and settle each difference in the code:

1. **Each refusal**: the same condition and the same code in the SR case, the Contract's error table and the `end` row, for every version of
   the route and every level that shares the rule. The Contract's When cites the case (`PT-SR03/C1, không đủ điểm`) instead of saying it again.
2. **The order**: the cases of the SR, the rows of the calls table and the steps of the BPMN run in the order of the code. With two faults in one
   request, the order decides the code the caller gets; when the service stops between two steps, it decides what is left.
3. **Each state**: go through the SR cases and the `(write)` rows; each one that leaves a record in a state is a row of the lifecycle table, also
   when the record comes from another path (a batch, a second attempt). A state a rule reaches that the lifecycle does not show is a missing row.
4. **Each BR** against the cases of its SRs: an exception the sentence does not name, or a `khớp` that a card or a case contradicts.
5. **Each field**: the Contract, the touchpoint and the screen agree on whether it is sent, who fills it and what it means.
6. **Each id** you cite says what the sentence says: open the rule, the card, the Contract it points to. A card
   and its rules point at each other: every rule on the card's **Rules:** line names the card (in its Reconciliation,
   or, for a second card of the same rule, in its sentence or Effective behavior), and every rule that names a
   card is on its **Rules:** line. A card no rule names is a card nobody will find: give it its rules, or close it.
7. **Each table Contract**: every field it lists is a column of that table in the data model (`reference/`), under
   the same name.
8. **Lists that sound complete** ("ba chỗ có thể chi hai lần", "chỉ khi"): search for the others, or write where the full list is.

**Then the claim sample.** Agents write plausible wrong claims; a random sample catches them (in an earlier store build, 18 claims found
one claim the previous version had wrong). After each build:

- Pick ~15 claims at random among what this update wrote or touched: a Running value, a case
  condition, a touchpoint field list, a call order, a lifecycle transition, an operational fact.
- Cover every kind of file the update wrote: at least 3 screens of `wireframes.md`, each compared
  control by control with its template (count, required marks, conditional controls, buttons) and
  request by request with its code (each request on the Calls line, as a step and as a TP);
  2 flows against the routes and screens they use (each journey of its own, no step missing between
  two screens); 2 calls tables against the code, from the entry point to the last call (every call, hop and
  database write has its row, in the right order); 2 Contracts against the handler and what runs before it (field names, error codes). A store build of 2026-12
  sampled 15 backend claims, all right, while 16 of its 30 screens pointed to files that did not exist.
- **Start from the code too.** A claim taken from a page never shows what the page leaves out. For each domain this
  update touched, open the code first and pick at random at least one screen of the router, one route or consumer, one
  error branch of a handler, and one scheduled job or config key that changes behaviour; then look for each in the store.
  One you cannot find is a gap, not a detail: add it, then read the whole group it came from again (every screen of that
  module, every error branch of that handler, every job of that repo), because the others were missed the same way.
  Something left out on purpose stands under **Not here** on the domain page, with the reason.
- **And from the documents.** Open each document about the domain, pick at random three of its rules or acceptance criteria, and look at what the
  store says and what the code does. Then take three rules marked `khớp` and open the sentence they cite. One wrong `khớp` means the
  documents were not read rule by rule (rules.md §6): go back to that step.
- Re-read each in code, config or data — not in the store, not in your memory of the session.
- Record in `verification.md`: claim, where checked, result (`đúng` / `sai → fixed` / `không xác
  nhận được → OPEN-n`); and for what you took from the code, where the store says it (`có` / `thiếu → <what was added and
  re-read>` / `ngoài phạm vi: <why>`). Fix what was wrong before reporting.
- **A wrong claim is wrong in more than one place.** A rule, its touchpoint's On failure, the Contract, the calls table, the BPMN
  documentation, Good to know and a decision card often say the same thing in other words, and `check` does not see it. After each
  correction search the store for the rule id, the TP, the CT, the key and the word itself, read every hit, and fix it or replace it by a link.
  Change each place within its own block (its `## CT-NN`, its rule row, its case): text repeated across
  Contracts, such as the same error row, makes a replace that matches several places write one block's
  note into another.
- **An open question is open everywhere.** For each `⚠ OPEN-n`, search the store for what it asks about: no sentence, card, diagram or
  Role may state the answer as a fact. Write what the code shows (`PayHub trả thành công`) apart from what is only expected
  (`nên ngân hàng có thể không gửi lại, ⚠ OPEN-4`). A rule marked `khớp` that another row says the code does not guarantee is not `khớp`.
  Do this once, before round 1 of the check loop (section 7), over every OPEN and every card of the domains the run touched.

## 5. Self-standing test

The store is for people who cannot ask the Tech Lead. The test: a fresh agent that reads **only** the
store does real BA and PM work and marks every guess or dead end.

- **When**: in every round of the check loop (section 7), after the independent review and its fixes,
  so it reads pages a reviewer has already checked against the code.
- **Yardstick**: if a document written by the store's real users exists (a PM's hand-over plan, a
  BA's impact analysis), derive the questions from it: everything it knows, the store must answer.
- **Pass**: zero `[GAP]` among questions the sources can answer. A GAP whose answer is genuinely
  unknown should already be an `⚠ OPEN`.

**What a BA asks in every domain.** Three trials asked a fresh BA to plan changes and answer support; these are the questions the store
could not answer. Go through them while you write the domain, and use them in the test:

| Question | Written in | Who knows |
|---|---|---|
| To add one more bank, partner, channel or state, which places change, in every repo on the path? Which order or choice between them is fixed in the code for two and open for three? | Technical pointers, one row per kind | code |
| A limit, opening hour or decision that another system keeps: what value, per order, day or customer, set in which table or screen, changed by whom? A caller with no limit: say so | the SR case that meets it | that system's code; else `⚠ OPEN-n` |
| What does the customer read at each outcome, waiting and refused included, and for each code with no words of its own? Which field carries those words to the caller? | `error-codes.md`, the touchpoint's fields | code; `⚠ OPEN-n` for a caller with no code |
| Where does this domain meet its neighbours: which key joins an order and the bank statement, which screen shows both? | Not here, `_relations.md` | code |
| Where do I look up one record, with which key, and what trace does a refused request leave? On which screen does the customer follow it? | Operations, the touchpoint | code; who may run a query: `⚠ OPEN-n` |
| How is each step undone: a batch already approved, one bad record in it, money that comes back after "done"? | the SR; Operations, also when there is no way | code |
| Is a number in a rule a setting or fixed in the code, and where exactly is its edge (48 hours, or today and yesterday)? | the SR's Running value | code |
| Can it happen twice? Each way, and what stops it: a unique key, a second look at the state, a lock, nothing? | the SR | code and data model |
| What is lost when the service stops half way? Does it finish its background work before a new version replaces it? | the SR; Operations | code |
| How does each caller prove who it is, and is that tied to the channel or tenant it names? | the Contract | code; the gateway: `⚠ OPEN-n` |
| What does the partner do on an error, on no answer, with a repeat, and in which hours does it work? | the touchpoint's On failure | the partner's document, or `⚠ OPEN-n` |
| How many a day, how many stuck, who looks for the stuck ones and how often? | Operations | `⚠ OPEN-n` |
| Who receives each alert, holds each permission, decides each card? | Operations, the card | `⚠ OPEN-n` |

**Walk two changes through the store yourself before the check loop starts**: one that stops or limits something, one that adds one more of a kind.
Open only the store, write the steps, rules, fields, screens, settings and messages the change touches, and answer the table above for them,
each answer with the id where it stands. A question you can answer only because you remember the code is a gap: write it into the store. This is
no replacement for the fresh agent below, which does not know the code.

Prompt template (fill the brackets; give the agent the store path only):

```text
You are a BA, then a PM, on <product>. You may read only the files under <store path>
(start with llms.txt). Do not open code, Hub documents or anything outside that folder.

Task as BA: a stakeholder asks for "<a realistic change in a built domain>". Write the impact:
business steps affected, rules (ids) that change, systems, calls and fields touched, data and
states affected, operational effects, open decisions. Then list the tasks this change creates per
system.

Task as PM: list what must be decided before the change starts, who decides, and what could slip the
release.

Every time you have to guess or cannot find something, write a line `[GAP] <question> — <where you
looked>`. When the store marks the question as open, write `[OPEN] <the OPEN id> — <question>` instead.
When the question is one the change itself must decide (a new limit, a new time window) and the store
tells you how things stand today, write `[DECISION] <question> — as-is: <what the store says, with the
id>`; if you cannot fill the as-is part, it is a GAP. Every time two places disagree, or a sentence has
two meanings, write `[CLASH] …`. At the end list all GAPs, CLASHes, OPENs and DECISIONs.
```

Score each GAP: answerable from sources (a store defect: fix it now; only what the run cannot reach,
such as a repo it was not given, goes to `issues.md`, and such a GAP still makes the round not clean)
vs. truly unknown (should be an OPEN). A CLASH is a store defect, fix every place that says it, unless it comes
from the wording of the change you gave or from the glossary BA/PM own (log that one in `issues.md`).
`[OPEN]` and `[DECISION]` lines with their as-is part are not defects. Write down, in `verification.md`,
a reason for every GAP and CLASH you do not count as a defect, so the Tech Lead can overturn it. Record the
counts on one line that starts with the date, `Self-standing test: <date> (round n) — <result>`.

## 6. Independent review

The claim sample (section 4) is the writer checking its own work. A fresh agent that did not write the
pages catches what the writer's habits hide: a screen whose controls were read from the wrong file, a
flow with a step missing between two screens, a Contract that lists a field the handler does not read.

- **When**: first in every round of the check loop (section 7), before the self-standing test.
- **Scope, round 1**: the screens (`wireframes.md` entries), flows (`.bpmn` files and their steps),
  Contracts (`contracts.md` entries), BRs, SR cases, decision cards and OPENs this run wrote or changed,
  no others; name them in the brief by id and file. A store built for the first time: every one of
  them, split between reviewers by domain when there are many.
- **Scope, round 2 and later**: only the blocks the store diff shows changed since the mark of the last
  round (section 7), whoever made the change, plus, for each block, every other place of the store that
  says the same thing. Take the list from the diff, never from your own notes: a fix that overwrote the
  wrong block (the same error table pasted into another Contract) is found only there. The random
  picks of the brief below belong to round 1 only: a later round that reads new ground never ends clean.
- **Model**: at least as capable as the one that wrote the pages; name it where the host lets you choose.
- **Brief**: give the reviewer the store path, the repositories at the PROD ref, the scope, and the
  purpose the reader needs: a BA must be able to find every step, call, field and screen of a change
  from these pages alone, and the pages must say what the code does. Include at least one check it must
  make against the code, for example "open the template of three screens and compare their controls
  with the entry" or "follow the journey of one flow through its routes and note each screen it passes".
  Always include this one: for every screen the run wrote or changed, and a few more at random, trace in
  the code every action of the screen to the request it sends, and say whether the pages show each one
  as a step with its TP, and each request that changes data as a system step with its outcomes.
  And this one: for at least one flow of each domain in scope, follow the code from its entry point to
  its last call and compare call by call with the flow's calls table: a call, a hop, a database write or
  a deciding step the table misses, a wrong order, two exclusive calls written as if both ran. No script
  can see these.
  And this one, from the code to the store: for each domain in scope the reviewer itself picks in the code, at random,
  a screen, a route or consumer, an error branch and a scheduled job, and says where the store shows each, or that it does
  not. Do not pick them for the reviewer.
  And, when the scope holds rules, these, put as what the reader needs, not as the rules you applied:
  a BA who reads one business rule alone must learn what PROD does, and whom to ask before changing it;
  a rule marked as matching a document must match the sentence it cites, so open that sentence for every
  such business rule and for a sample of the cases; a rule that says only, always or every must hold on
  every operation that does the same business job (a forwarding route, a partner's own path, an admin
  screen), or name the one where it does not; and the reviewer picks in the code, at random, conditions
  that stop money or grant a permission, and finds each in the store.
  Do not hand it the list of rules you applied while writing, nor the ledger or the rulings: a reviewer
  who only compares the pages with your rules or your reasons cannot find a flaw in them. Hand the
  scope as a file in the round's own folder (`review/round-n/`) inside the run folder (SKILL.md, Keeping a long run
  on track), and give the reviewer that folder's path only: one line per item of the scope,
  with its file, not pasted into the prompt.
- **Report format**: written to a file in that folder; a verdict for every item of the scope
  (`correct`, `wrong` or `could not settle`), so an item it skipped shows as skipped, not as passed,
  for each screen traced `complete` or `missing: <the requests the pages do not show>`, for each
  flow traced `complete` or `missing: <the calls the table does not show>`, and for each item picked in the code the
  place in the store, or `missing`;
  then one line per finding, `<file or id> — <what is wrong> — <where in the code>`; findings it could
  not settle are marked as such, not guessed. It answers you with a status line and the path.
- **After it**: fix each finding that the code proves, and open each that the code cannot answer as
  `⚠ OPEN-n`; re-run `ctx.py build` and `ctx.py check`. A finding the code proves wrong, or one that
  repeats a ruling already written in `verification.md` with no new evidence, is not fixed: write why,
  and leave the ruling to the Tech Lead.
- **Record** in `verification.md`, one line or small table per review: `Independent review: <date>
  (round n)`, the reviewer (the model and that it was a fresh agent), the scope (what it read), the
  findings, and for each whether it was fixed, opened as `⚠ OPEN-n` or set aside with its reason, and
  the share of traced screens that were complete (`screens complete: 9 of 12`). A run that could not
  start the agent writes `Independent review: <date> — not run: <why>`, so the next run sees it was
  not done.

## 7. The check loop

Both checks end with fixes, and a fix nobody has read since is where the last errors stay: on one
store, every finding of the review was fixed after the self-standing test had read the pages, and no
fresh agent read the final version. So the two checks run in rounds, until a round changes nothing.

- **Runs when**: the run changed the content of a page (a rule, a case, a Contract, a flow, a screen, a
  fact). A run that only logs an issue, lays out a BPMN the owner moved, or answers whether the store is
  fresh does not run it; a user who asks only for the self-standing test gets only that. The user
  started the run, which is their consent to the agents of the loop: do not stop to ask again. Where
  the host cannot start a fresh agent, say so in the report and record the check as not run.
- **Before round 1**: everything else of the run is done: the claim sample, an open question made open
  everywhere (section 4), the two changes walked through the store (section 5), and the warnings of
  `ctx.py build` and `check` settled. After a clean round only mechanical fixes may follow (a link, an
  id, a typo); a fix of content makes the round not clean.
- **One round**: mark the store (the commit, or a copy when nothing is committed yet); the independent
  review (section 6) and its fixes; the self-standing test (section 5) on the fixed pages, with the
  same change in every round so the counts compare, and its fixes; `ctx.py build` and `check` exit 0.
  Each round keeps its reports in a folder of its own inside the run folder (`review/round-n/`); a run
  that sent no readers makes the run folder for the loop (SKILL.md, Keeping a long run on track).
- **Clean**: a round is clean when no finding of either check led to a change of content, and no
  finding the code or a document proves was left unfixed. Not counted: a finding opened as `⚠ OPEN-n`
  because the code cannot answer it, a finding the code proves wrong, one that repeats a ruling with no
  new evidence, `[OPEN]` and `[DECISION]` lines, and a GAP or CLASH set aside with its reason (section 5).
  A clean round has no fix of content, so no change is left that a fresh agent has not read.
- **At most three rounds.** When the third is not clean, stop: write in `verification.md` one line
  `Not re-read: <date> — <the ids of the blocks the last fixes changed>`, say it in the report, and the
  next run puts those blocks in the scope of its round 1. They are not open questions: do not open them
  as `⚠ OPEN-n`.
