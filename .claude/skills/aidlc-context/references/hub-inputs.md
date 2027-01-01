# Reading the Hub

Part of `aidlc-context`; read it when `SKILL.md` routes you here: before you build or update the
store, record an issue, or ask anyone a question.

The store describes what production runs. The Hub around it, `project-hub/`, holds the approved
intent: what runs, plus the to-be in progress — a Slice edits its requirements in place long
before production runs them. Read from the Hub only what production runs and what a production
deployment shipped. One file read from the wrong work item puts a rule into the store that no
user can meet yet.

## Contents

1. What to read, for each input
2. What a deployment shipped
3. Questions, approvals and commits

## 1. What to read, for each input

| Input | Read | Never |
|---|---|---|
| Repositories | `project-hub/components.md`: each repository with its `kind` and tree path. Pass each tree path as `--repo`. A `single-repo` project (`project.md` › Topology) has no `components.md`: the one repository is the one that holds `project-hub/`. A repository the Hub does not declare is out of scope until the Tech Lead says otherwise (§3). | A path that `components.md` does not name |
| The commit production runs | The newest external deployment reference whose `Environment` is `production`, under `project-hub/.aidlc/audit/events/<yyyy-mm>/`: its `Deployed composition` gives each repository's commit. A first build with no such reference (S3): ask the Tech Lead (§3). Whenever that commit is not the one checked out, read it in a separate worktree (`git -C <repo> worktree add <scratch>/<repo folder name> <commit>`) and pass that path as `--repo`: the scripts know a checkout by its folder name, so the worktree's last folder is the repository's own name; never check it out in the working tree people use, nor in the repository that holds `project-hub/` — an older commit there rewinds the Hub too. Remove the worktree when the run is done | The default branch; a commit no reference or answer names |
| The to-be the deployment shipped | §2 | The `requirements/`, `design/` or dossier of a work item the deployment does not include |
| Answers to decision cards (`QĐ-n`) | The interaction records under `project-hub/.aidlc/audit/interactions/` that cite `domains/<CODE>.md QĐ-n` and are `Status: Answered`. Apply the answer at this update and cite the record in the card's Source | An answer given only in chat |
| Documents to reconcile | The Hub's living documents (`requirements/`, `design/`, `contracts/`) and the files of `knowledge-source/` that `discovery/knowledge-sources.md` registers. Each is a hypothesis to check against production, never a source of truth | — |
| Production configuration | The files SRE sends, at a path the Tech Lead gives for this run. They stay outside git; only masked values reach `reference/_prod-config.md` (update-and-verify.md §3) | Copying a file into the Hub, `knowledge-source/`, a commit, a log or chat |
| Glossary | `project-context/shared/glossary.md` | A change without the approval of §3 |
| Who holds a role | `project-hub/team.md`: Tech Lead, SA, BA, PO/PM, SRE | A name from memory |
| What runs today, as a source | Never the store's own `views/`, `index.html` or `llms.txt` | — |

## 2. What a deployment shipped

1. **The work items.** Read the `Scope` and `Context refs` of the production external deployment
   reference. A release names its activation event; that event's `Release:` line lists the Slices
   and Hotfixes. A Hotfix deployed on its own names the Hotfix. A rollback (`Outcome: rolled
   back`) names the composition that runs again.
2. **The rows.** For each work item, take its row in `project-hub/overview/change-log.md`: `New
   IDs`, `Replaces (ID ← source)`, and the `requirements/process/*.bpmn` paths under `Other
   documents affected`. A work item with no row shipped nothing for the store; say so in the
   report.
3. **The text, at the right commit.** Read each named `BR-NN` row, `SR-NN` block and flow file as
   it stood at the Hub commit that added the work item's change-log row:
   `git -C project-hub log -S "<work item ID>" --format=%H -- overview/change-log.md` finds it (the
   oldest hit), and `git -C project-hub show <commit>:<path>` reads the file. The current file may
   already hold a later work item's to-be. A Slice's BA documents are the Hub's
   `requirements/business-rules.md`, `requirements/system-rules.md` and `requirements/process/`; a
   Hotfix's are in its dossier's `requirements/` (`Replaces` gives the path). Take only the IDs and
   flows the row names, never the rest of the file.
4. **The mapping.** Spec §14: each `BR-NN` row becomes a store BR row (drop `Change`, add
   `Reconciliation`; `Source` keeps its authority and cites the `BR-NN`); each `SR-NN` block
   becomes a store SR block (rewrite `Implements:` and every `← SR-NN` chain input to store IDs,
   drop `Change:`, add `— Annotations: Running value · Effective behavior · Reconciliation` with
   those three columns; `Source:` cites the `SR-NN`). `Change` says where the rule lands: `new`
   adds a store rule, a store ID is that rule's new text, `replaces <ID>, <ID>` adds the new rules
   and retires the old IDs, `retires <ID>` retires that ID. A flow keeps its element IDs. Then
   reconcile each copied rule and flow with the code at the deployed commit (rules.md).
5. **A rollback.** Diff from the Freshness commit back to the commit that runs again. A rule or
   flow element the rolled-back work items added goes under Retired IDs as `- <id> → rolled back
   (<reference ID>)`; a rule they changed returns to the text the code shows.

## 3. Questions, approvals and commits

- **A question whose answer changes the store** — the production commit of a first build, the
  domain list and scan scope, the scan scope of an update, a repository `components.md` does not
  name, which side of a decision card is right, the groups of `reference/_tables.md`, how to split
  a `.bpmn` that holds several flows, replacing or deleting an older store or the files of
  `reference/` it no longer reads — is an interaction record before it is a chat
  question. Write and answer it as *Asking the human* in `.claude/skills/aidlc-next/SKILL.md`
  says, then act on the recorded answer. A question that only chooses what you do next ("shall I
  open `index.html` locally?") is a chat message.
- **The glossary.** Propose the diff to the BA, each line with its source. The BA takes it through
  `aidlc-next` for PO/PM approval (spec §11.2). Apply it only when the approval record exists.
- **The Current-State Baseline.** After a first build in S3, the SA approves the store at a Hub
  commit through `aidlc-next` (spec §5.1). Later updates do not reopen that gate.
- **Commits.** Every commit in `project-hub/` carries `AI-DLC-Agent: <adapter_id>` in its trailer
  block (your host's entry file). Write only inside `project-hub/project-context/`, plus the interaction records, the ID
  reservations they need (`.aidlc/registry.md`, `.aidlc/reservations/`) and the stage-cost record
  every run makes.
