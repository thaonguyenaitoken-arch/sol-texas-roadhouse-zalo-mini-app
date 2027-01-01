# A release and its production deployment

Part of `aidlc-next`; read it when `SKILL.md` routes you here.

The project context store holds what production runs (§11.9.1). An activation
changes the approved composition, not production; the store changes only after
SRE deploys (§14). The two records below carry the chain from one to the other,
and each reply reminds the person of the step that follows.

## An activation event

Written from `01-audit-records/activation-event.md` when PO/PM activates a
release (§14), under `.aidlc/audit/events/<yyyy-mm>/`. In the same reply, tell
the PM and the Tech Lead the two steps that follow, in this order:

1. When SRE has deployed the release to production, record the deployment
   (§ A production deployment).
2. Then the Tech Lead updates the project context store with `/aidlc-context`.

Until then the store stays as it is, and `status` lists the activation as
waiting for its production deployment.

## A production deployment

Written from `01-audit-records/external-deployment-ref.md` under
`.aidlc/audit/events/<yyyy-mm>/`, with `Environment` `production`, only from
SRE evidence: the SRE system-of-record reference (release ID, ticket or tag),
the component commits in `Deployed composition`, the `Outcome`, and the
`Reported at` time. `Scope` and `Context refs` name the activation event, or
the Hotfix deployed on its own. A statement in chat without that evidence is
not enough: ask the SRE holder in `team.md` through an interaction record
(*Asking the human* in `SKILL.md`), and write nothing about production until
the answer.

In the same reply, propose the store update to the Tech Lead as
`references/proposals.md` § A store update after a production deployment
states, with the list of shipped `BR-NN`, `SR-NN` and flow files. A rollback
(`Outcome: rolled back`) gets the same proposal: the store must return to what
runs again.
