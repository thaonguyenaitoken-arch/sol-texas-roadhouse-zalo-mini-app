# Agreeing before writing, reviewing after

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

It covers the documents under `requirements/`, `design/` and `contracts/` of the Hub, and a work
item's own copies and drafts of them in its dossier, when the document is **new** or the change is
**large**. Everything else, a Slice's `design.md` included, and a small change, follow `SKILL.md`
alone.

## Small or large

Say which one it is, and why, in one sentence.

- **Small:** the document exists, and the change touches only wording, layout, or one value the
  person has already given while every case stays the same.
- **Large:** a new document; a change of who does something, when, the result, a state, a right, or
  what a screen has; a step or branch added to or dropped from the process; a contract, an entity or
  a component that others build on; a recorded decision reversed; or you are not sure.

Judge by meaning, not by the number of files. A limit changed to the number the person just gave is
small, money included, while every case stays the same: a new value for an old one is not a reversed
decision, and writing it in every document that states it is still the same small change. Its approval
is needed again all the same (`references/change-log.md`). A small change that turns out to add, drop
or change a case goes on as large. When the person only asks a question, answer it and edit nothing.

## Critical questions

A question is **critical** when its answer changes one of these:

- *in a requirements document:* the scope; the flow; money or an amount; who may do what; a state; a
  screen or a message a user sees; what another system has to do; a legal duty or a commitment to a
  customer or a partner; which customer data is kept or shared; what must be in place before go-live;
- *in a design document or a contract:* a choice that is costly to reverse; which component owns a piece of data; a
  contract another team or a partner builds on; which personal data is stored, where and for how
  long; who may call or see what; what happens to money or a waiting request when a part fails; a
  target with a number (load, response time, availability); how the old and the new run side by side.

Look for them before you ask, and never ask what the sources, the project context store, a record or
another document already answers. Look first at:

- **Who handles each fault.** For every way the work can stop with money or a request waiting: does
  the system try again by itself, who takes it, on which screen, who approves, and which final state
  does each action lead to?
- **The old thing goes away: who does its work now?** For each case, state, right, screen, message,
  field or operation dropped or changed: what it does today is done from now on by whom, and where?
- **A decision is reversed.** Name the record, its date and its reason, and ask whether the person
  really means to change it.
- **The sibling.** Read the closest feature or component that already solved this, and start from its
  choice; say where this one differs and why.
- **What others are writing.** Before you say that a screen, an operation or a decision does not exist,
  look at the other open work items, their branches included.
- **Today is no reason by itself.** When what runs today makes no business sense, propose the to-be
  that does and name the difference. The store describes only the systems it covers: for a system that
  is not on PROD yet, another system's rules are a reference, never its as-is.

Everything else you choose yourself; the choices that matter go into the understanding below.

**How to ask.** One critical question at a time, as an interaction record (`SKILL.md`, *Asking the
human*), to the role that owns the answer (spec §5.1). The options state answers, never the edits you
would make. After each answer, ask on when it is vague (ask for the number, the condition or an
example), contradicts a source or an earlier answer (show both), rests on an assumption nobody has
said aloud, or opens a new critical question.

**When to stop.** Each critical question is settled in one of three ways: the person answered it;
someone else must answer it, named by role; or the person, having seen it, chose to leave it open. The
last two stand in the document as `Open — pending <role>`, never as a value you filled in.

## Say back what you understood

When no critical question is left to ask, and before the plan of step 5, say back in a few lines, also
when you had nothing to ask:

- the goal, in the person's words, and what they will have when it is done;
- what you will do, and what you will not do;
- each choice of yours that touches the list above, and each question left open.

Ask whether that is what they mean, and wait. It is one interaction record (`Kind: decision`), whose
`Context` holds the text; the confirmed text is what the plan and the review measure against. A
correction, also one inside a yes, is the answer of that record: say the corrected text back in a new
record that `Supersedes` it, and ask again. A yes covers the understanding only:
it is not the go-ahead of step 5, and never an approval of the document. The plan names whatever it
adds to the understanding or does differently.

**A go-ahead given in the request** ("làm luôn", "không cần hỏi") skips this confirmation and the plan
when no critical question is open: write, and put the understanding in the reply. While one is open,
show the open ones once, together, and ask whether to leave them open. Record what the person
answers, and check each answer as above. Silence on one of them does not leave it open: name that one
again and wait. When each one is answered or left open by the person's own word, go on in the same
way, without the confirmation and the plan, and write what they left open as `Open — pending <role>`.

## Review in two roles

After the document is written and before its gate is presented, review it once in two roles, in this
order. Someone who has seen the plan fills the gaps of a document without noticing, so the reader
comes first.

1. **The reader**: whoever builds or tests from the document. Open only the document and what it links
   to. Could you do your part from it today: write each test, build each operation, draw each screen?
   For each decision and each place the work can stop: who handles it, where, which final state, where
   is the money? Write down every place where you have to guess, or where two places disagree, before
   you go on.
2. **The controller**: now open the confirmed understanding, the records, the sources and the
   template. Does the document say what was agreed, and nothing that nobody agreed or no source holds?
   Does each block you wrote or changed have the form its template gives?
   Settle each guess of the reader: already decided, the document must say it; decided by nobody, it
   is a question for the role that owns it.

**Who reviews.** A **fresh agent** that took no part in the writing, when the document touches money,
rights, customer data or a legal duty, or when two systems or more are involved (two
services of the project that run separately count as two, a screen and its own back end as one); the
plan of step 5 says so, because it costs time and tokens. Any other document you review yourself, in the same two
roles. Give a fresh agent the two roles, their order and the files under review; name the rest as
paths to open only after the reader's notes are written; never give it your conclusions or the points
you expect it to find. What the controller needs and no Hub file holds, such as the request, or an
understanding a go-ahead left unconfirmed, goes in a temporary file outside the Hub, named among the
paths to open later. When the host cannot start one, review it yourself.

Weigh each finding, since a reviewer can be wrong or ask for more than was agreed. Fix the accepted
ones, and review again only what changed: at most three rounds, then say what is still in the way. The
review passes when no accepted finding is left, and no guess is left that would change a result,
money, a right or a state, except what is marked `Open — pending <role>`. The reply and the gate
request say who reviewed (a fresh agent, or you alone) and which findings you did not accept, with the
reason; the document itself says nothing about it.
