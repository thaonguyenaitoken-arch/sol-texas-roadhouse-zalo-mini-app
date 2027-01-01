# The to-be process (BPMN L0 + L1)

Part of `aidlc-next`; read it when `SKILL.md` routes you here. The drawing rules
are in `references/bpmn-rules.md`: read it before you draw.

The to-be process is `requirements/process/`: BPMN 2.0 files, by default one
L1 `<flow-slug>.bpmn` per flow and, with two flows or more, the L0
`overview.bpmn`; the BA may choose another split (§ Steps, step 3). They are the one exception to the Markdown-only rule (§10).
Draw it before the system rules that apply at it: their `Applies at:` lines
name its elements. Never hand the BA a `.bpmn` file that has not passed both
scripts below.

```text
input ──► agent draws BPMN ──► bpmn.py layout ──► bpmn.py check ──► agent looks at ──► BA reviews the .bpmn ──► approved at Requirements
          (bpmn-rules.md,       (DI from hints)    (errors → fix,    the picture        (in a modeler; hand edit
           col/row hints)                           run again)                           or agent edit → check again)
```

## Where the files go

| Context | Files |
|---|---|
| Hub, two flows or more | `project-hub/requirements/process/overview.bpmn` (L0) and `project-hub/requirements/process/<flow-slug>.bpmn` (each L1) |
| Hub, one flow | Only the L1, `project-hub/requirements/process/<flow-slug>.bpmn` |
| Hub, another choice of the BA at step 3 | The L0, when there is one, is `overview.bpmn`; each other file is `<slug>.bpmn`: the flow's slug, or for a file that holds several flows a slug of what they share (`duyet-chi-lai`) |
| Hotfix dossier | The same names in the dossier's `requirements/process/`, only the flows the Hotfix changes, each copied from its current version (§11.4) |

- `<flow-slug>` is a short slug of the flow name (`nop-tien`), confirmed with
  the BA. A flow copied from the store keeps the store file's slug.
- Ids are unique within each domain group of files (bpmn-rules.md §2).

**The process index.** The folder's `README.md`, written from
`02-discovery-requirements/process-index.md`, is the process index: the header
of the process as a whole (`Status:`, `Freshness:`, `Approved:` …) and one row
per `.bpmn` file, `File · Flow · Level (L0/L1) · Blob · Changes`. `Changes`
names the store flow file a flow is copied from, or `new`. Update the `Blob`
cell whenever a file is redrawn; a changed parent marks the index `Impacted`,
never a `.bpmn` file. The `.bpmn` files carry no control fields: PO/PM approves
them at the Requirements gate through the index, which binds each file's blob
(§11.2). A Hotfix dossier's index names each copied flow in `Supersedes:` as
`<path>@<blob>`.

## Ways in

| Way in | When | What you read |
|---|---|---|
| A description | The BA describes the process in words, or the requirements say it | The approved or drafted requirements, the business rules, the person's answers to the questions below |
| A document | The BA gives a `.md` file or an existing Mermaid diagram | That file |
| Change existing files | Someone asks to add, drop or change steps in files already drawn | Those files and the change asked: § Change existing files, never a fresh drawing |
| Check only | Someone asks to check `.bpmn` files ("check BPMN", "kiểm BPMN") | Those files: run `check` only (step 6), never `layout`; report errors and warnings |

**A document.** Read the file as a description of the process: headings and
numbered steps give the steps, role tables give the people, conditional
sentences give the branches. An existing Mermaid diagram is read the same way —
its boxes and arrows are input, not the drawing — and the rules still choose
every symbol. What the file does not say about who does a step or what starts
the flow, ask (questions below).

**The questions.** Ask one at a time, and only when the input has not answered
it. Each answer that changes the drawing is an interaction record (*Asking the
human* in `SKILL.md`):

1. Who does each step: a person (which role, on which interface) or a system
   (which system)? → pool / lane, `userTask` / `manualTask` / `task`. Steps that
   likely share the answer go into one question ("Do steps 2–4 all run in Core
   Banking?"), not one question per step.
2. What starts the flow: another party sends something, a schedule, data
   reaching a state, or a person deciding to start? → type of the start event.
3. Which results does the flow end with? → end events named after the results.
4. What happens on an error, a timeout or a cancel that changes the money, the
   state or who acts next? → boundary events, error branches.
5. Which parties outside the organization take part? → black-box pools, message
   flows.

Question 1 is asked on every way in when the input does not say which system or
interface does a step. Only when the BA cannot answer does the step go to a lane
`⚠ OPEN-n`, with the question in the lane's documentation (bpmn-rules.md §1);
the check warns on it, and an open item `Open — pending BA` carries it.

## Steps (new files)

1. **Read the input** (way in above). With a store, find the as-is flows first
   (§ With a project context store).
2. **Ask** what changes a symbol and the input does not say (question 1
   always).
3. **Count the flows** (a flow: one start event no message flow reaches, and
   all it leads to, bpmn-rules.md §2), then **tell the BA before drawing**, in
   one message: how many L1 flows there are (each by name), whether each L1 is
   a file of its own or several share one file, and whether there is an L0.
   Propose the default: one flow → one L1 file, no L0; two flows or more → one
   L0 plus one L1 per flow. Draw what the BA chooses; a file that holds several
   flows is marked `<ctx:flow level="L1" flows="many" />` (bpmn-rules.md §2).
   File names: § Where the files go.
4. **Draw** each file by bpmn-rules.md: elements, `<ctx:flow>` on the
   collaboration, `<ctx:pool kind="person"/>` on people pools,
   `<ctx:layout col row/>` on nodes; no DI. Each element has a basis in the
   input. You may add a symbol the input implies (a timer boundary event when
   the input says the bank may not answer in time, never one for a fault inside
   our own systems; a branch condition) and
   documentation of one or two business sentences per task; what stays off the
   diagram is in bpmn-rules.md §1; list every element
   you **inferred** — the input implies it but does not say it — for the
   summary.
5. **Layout**: `python .claude/skills/aidlc-next/scripts/bpmn.py layout <file>…`
   on the new files. It refuses a file that already has a picture; when
   `--force` is allowed (a copy just taken from the store, a file of yours the
   BA has not received): § After a hand edit.
6. **Check**: `python .claude/skills/aidlc-next/scripts/bpmn.py check <file>…
   [--store project-hub/project-context]`, all files of the folder in one call
   (the call activities of L0 and the data stores between flows are checked
   across files). Exit 1 = errors: fix them and run `check` again (run `layout`
   again only if you changed structure, by § After a hand edit).
   Fix the warnings you can; keep the rest for the summary.
7. **Look at the picture.** `check` does not see labels: open every file you
   drew or changed in a BPMN renderer and look for labels over shapes, lines or
   other labels, gaps left by removed steps, and arrows that cross without
   need. Settle the structure and run `layout` first, labels last: `layout`
   draws the whole picture again. Fix, then `check` again. When the session has
   no way to render, say in the summary that nobody has looked at the picture.
8. **Update the process index** (§ Where the files go), then present the
   summary (§ Summary for the BA). The BA opens the files in a modeler.

## With a project context store

A store exists when `project-hub/project-context/llms.txt` exists (built by the
`aidlc-context` skill). A `project-hub/project-context/` with only
`shared/`, as onboarding creates it for the glossary, is **not** a store: no
`--store` flag, no as-is flow search, no "Compared with as-is" column. Never
write inside the store.

- **Names.** The System table is under `## System landscape` in
  `project-hub/project-context/index.md`, columns `System | Role | Status |
  Zone`. A `person` row is a people pool; a `core` or `core-module` row is a
  lane of the platform pool; a `shared` or `external` row is a black-box pool.
  Use the names exactly as the rows write them (bpmn-rules.md §1).
- **As-is flows.** Before drawing, find the flows the change touches:
  `llms.txt` → `domains/<CODE>.md` (its Process section lists the flow files) →
  `diagrams/<code>/<flow>.bpmn`.
- **Copy, then change.** A store flow the change touches and the Hub does not
  hold yet is copied into `requirements/process/` first: set
  `<ctx:flow level="L1" domain="<CODE>"/>`, and change the copy into the to-be.
  An element that stays keeps its id; a new element gets a new id; an element
  removed is listed in the summary. The L0 calls it as
  `<CODE>#<start event id>`. The copy brings the store's picture with it: after
  your changes run `layout --force` on it, since the store keeps the original
  (§ After a hand edit). The Tech Lead matches the
  elements with the store by id after release (§14).
- **Ids.** Store ids (`TP-NN`, `<CODE>-SRNN`, …) only as the store has them, in
  the flows copied from it, each followed in quotes by the name the store
  gives it (`TP-13 "Đặt quà với đối tác"`); a call or rule the change adds
  names none (bpmn-rules.md §3).
- **Check** with `--store project-hub/project-context`: store ids must exist
  (error otherwise), each cited with its store name, which must still be one
  the store gives it (warnings, read from `views/id-registry.txt`;
  bpmn-rules.md §3); an L1 `domain` must be a store folder `diagrams/<code>/`
  (error otherwise). A file is a copy of a store flow when it keeps that flow's
  start event id or at least half of its ids. Warnings: a file with a `domain`
  that is a copy of no store flow of it (a new flow has no domain); a copy with
  no `domain`; an id a copy shares with another store flow of its domain (a new
  element: new id; an element taken over in a merge: keep the id, list the
  merge in the summary); a system lane missing from the System table (a system
  the change adds: list it in the summary). Without `--store`, `check` names a
  store it finds above the files.
- **Store layout.** A store file without a `<ctx:flow>` marker takes its domain
  from its folder, `diagrams/<code>/<flow>.bpmn` (`diagrams/overview.bpmn` is
  the L0). An older store with one `diagrams/<code>-process.bpmn` per domain is
  split by `aidlc-context` first.

## Summary for the BA

First one line with the choice of step 3: `<n> L1 flows · <one file per flow |
flows X, Y in one file> · L0: <yes | no>`. Then one row per file, in the Hub's
business-document language:

| File | Flow | What it does | People · Systems · Outside | Check | Inferred | Compared with as-is |
|---|---|---|---|---|---|---|
| `nop-tien.bpmn` | Nạp tiền vào ví | the 1–3 sentences of the collaboration's documentation | pools and lanes by kind | errors · warnings | elements you inferred (step 4) | with a store: steps added / removed / changed |

Under the table, list the warnings left, every `⚠ OPEN` lane with its
question, each flow left out because another change draws it (with that change),
and, when it is so, that nobody has looked at the picture. Drop the last column
when there is no store.

## Change existing files

The `.bpmn` is the source from the moment it is written: a change edits it, it
never draws the flow again from the requirements or the input.

1. Edit the files in place. Every element that stays keeps its id; a new
   element gets a new id that no file of its domain group uses
   (bpmn-rules.md §2); a removed element is listed in the summary. A change
   that touches a store flow not yet copied: copy that flow first (§ With a
   project context store), then change the copy; never draw it new.
2. A change that adds or removes a flow changes the file set (§ Where the files
   go). Tell the BA the new count and the default split first, as in step 3 of
   § Steps, and draw what the BA chooses. By default, one flow becoming two: the
   L1 keeps its file with its ids, and a new L0 `overview.bpmn` is added; two
   flows becoming one: the remaining L1 stays, and the L0 and the other L1 go.
3. Give each new node a `<ctx:layout col row/>` hint, then draw it by § After a
   hand edit: edit the picture in place, or `layout --force` where that section
   allows it.
4. Run `check` on all files of the folder, look at the picture (step 7 of
   § Steps), update the index's `Blob` cells, then
   present the summary again. Under the table, add **Changed since the approved
   version**: per file, the elements added, removed and changed by this
   request. The "Compared with as-is" column still compares with the store, not
   with the approved version.

## After a hand edit

The BA edits a file in a modeler, or asks you to edit it (§ Change existing
files); either way, run `check` after.

- `layout` refuses a file that already has a picture. Pass `--force` without
  asking only for a picture nobody has placed by hand: a file you drew yourself
  that the BA has not received yet, or a copy just taken from the store (the
  store keeps the original). For any other file edit the XML in place, or ask
  the BA which of the two ways below. The `exporter` attribute does not tell: a
  modeler may keep the one this skill wrote.
- The two ways to add or change steps on such a file:
  1. `layout --force` again — a clean picture, but every hand-dragged position
     is lost. Only after the BA, told so, chooses it;
  2. you write the DI of the new elements only, next to the existing shapes,
     and keep the hand edits; `check` reports overlaps and diagonal edges. This
     is editing in place: it needs no question. Ask when the change is too large
     to fit beside the shapes that stay.
- A file saved in a modeler can keep its `<ctx:layout>` hints (seen on a real
  file). Before way 1, look for them in the file; nodes without a hint need one
  first.

## Commands

Python 3.9 or later, standard library only. Run from the project root:

```bash
python .claude/skills/aidlc-next/scripts/bpmn.py layout <file>… [--force]       # write DI from <ctx:layout> hints; sets exporter
python .claude/skills/aidlc-next/scripts/bpmn.py check <file>… [--store <dir>]  # exit 0 = no errors, 1 = errors; prints warnings
```

`<dir>` is the store folder, `project-hub/project-context`. `--force` lets
`layout` draw again a file that already has a picture (§ After a hand edit). Where
Python is missing, say so and record an `OI` row in `overview/open-items.md`;
never write BPMN XML by hand.
