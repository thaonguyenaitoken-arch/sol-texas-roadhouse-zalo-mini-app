# Fixing a bug

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

## A bug: `aidlc-next BUG-NN`

A bug recorded by `aidlc-bug` (§11.4) is fixed through `next`: the request
names it (`/aidlc-next BUG-03`, "sửa BUG-03"), or the person picks it from
`status`. You find the cause; the Dev reviews it and approves the fix. This
replaces Sequence steps 2 to 9, except step 1 (identity) and step 7 (cost) as
said below; no context view, `work-log.md` wave or change-log row is
written. In order:

1. **Read the record** `project-hub/delivery/bug/BUG-NN.md`, its `Parents:`
   and the work item in `Scope / Stage:`. A `Resolved` or `Cancelled` record is
   reported, not reopened. The person runs this as Dev; a record with
   `Owner: Open — pending …` becomes theirs on the go-ahead, written
   `Dev · <Person as team.md writes it>`; one owned by someone else is said,
   and continued only when they confirm.
2. **Find the root cause through the 5 Whys**, read-only: change no file and
   make no commit in any repository.
   - *Find the code.* The carrying work item's `code.md` names each component
     repo, branch and SHA; a repo beside `project-hub/` is read there. Follow
     the path from what the reporter saw to where the value is made (screen →
     API → function → data).
   - *Reproduce.* Run the failing test, or the function or steps with the
     report's values; keep the command and its output.
   - *Ask why, one link at a time*, each answer citing what you read or ran:
     `file:line @ short SHA`, a commit (`git log`, `git blame`), a test output,
     a log line, a document ID. Stop at the first cause whose fix keeps the bug
     from coming back — usually a change that broke the rule, plus why review
     and tests let it through — at most five links.
   - *Why not caught earlier*, the same way: read the tests covering the path
     and the work item's `test-case.md`, and name what is missing.
   - A link you cannot support ends the chain: write it as
     `Giả thuyết — chưa xác nhận`, say what would confirm it, and write no
     further links — never pad the Whys with `Open — pending`. `RCA status:` is
     `Đã xác nhận` only when the bug was reproduced and every link cites
     evidence. With no code and no `code.md` in reach, the chain starts and
     stops at the hypothesis and says what the Dev must make reachable.
3. **Present the root cause and fix plan, and wait for the Dev's review.**
   Show the 5 Whys table with evidence; the plan — the smallest change at the
   layer that causes the bug, on the carrying work item's branch or
   `bugfix/<carrying work item ID>-BUG-NN-<tên-ngắn>` (§13.3), and the
   regression test that fails before the fix; and a file · action · why
   table: the bug record, the component files and branch, the carrying item's
   `code.md`, the stage-cost record, `overview/cost-summary.md`.
   For each contract, design or data model under Trace `Design:`, compare it
   with what the code does **now** at the confirmed cause: if the code breaks
   it, it joins `Parents:` with its approval; if not, it stays under
   `Design:`. Nothing is written until the Dev says go ahead; a request that
   only names the bug is not the go-ahead. If the fix needs an approved
   document changed, it is not a bug: propose `Status: Cancelled` with
   `Cancelled because:` and `aidlc-cr`, and change no code.
4. **After the go-ahead**, in order, each committed:
   - the record: `Owner:` the Dev, `Status: In progress`, the root cause and
     plan as shown, `Parents:` as decided; a work item opened since (`—`
     before) goes into `Scope / Stage:` and Trace `Work item:`. One Hub commit.
     `Verified against:` keeps the reporter's value; the fix commit goes in
     `Commit:`;
   - the code: branch `bugfix/<carrying work item ID>-BUG-NN-<tên-ngắn>` cut
     from the branch `code.md` names, or the carrying work item's own delivery
     branch when it is not `main` or `dev` — never `main`; regression test, fix, tests run; commits
     made as the Dev (`git -c user.name="<Person>" -c user.email="<Git email>"`
     from `team.md`'s `## Role assignments`, unless the repo has its own
     identity); never pushed without the Dev's word; the branch and any
     cherry-picks recorded in the carrying item's `code.md` (§13.3);
   - Resolution & verification: branch, commit, files, command and output,
     `Verified by:` `agent run, approved by Dev · <Person>`; test outputs
     before and after in `Verification method:`; `Result:` the one token `PASS`
     or `FAIL` (§10.3). `PASS` sets `Status: Resolved` with `Closed on:`;
     otherwise it stays `In progress` and the reply says what failed. QA's
     re-test is not a condition of `Resolved`: it is an `## Open items` line,
     `Open — pending QA: re-test …`. One Hub commit. The record stays in
     `delivery/bug/` until the archive plan moves it (§11.11);
   - a hypothesis outside the chain (another layer that may be wrong) goes to
     `## Open items`, never beside `RCA status:`;
   - step 7 records the cost once, in the go-ahead turn, for every turn of the
     bug run, read from the transcript: `Scope:` the work item carrying the fix
     (`SLICE-001`), or `project` while none is open; `Stage:`
     `S14a Implementation · BUG-NN`. Turn 1, before the go-ahead, writes
     nothing — not even the cost.
5. **Hand over.** Say where the fix is (branch, commits), that it is not
   pushed, and what QA re-tests (the failing steps or `TC-NN`), every human
   step above the last line. The last line is the one command run next (§8.6):
   `/aidlc-status qa`, or `/aidlc-next BUG-NN` again when the fix failed. A
   turn waiting for the go-ahead ends with the go-ahead it waits for and no
   command: the Dev answers in this conversation; `/aidlc-next BUG-NN` in a new
   session is not a go-ahead.
