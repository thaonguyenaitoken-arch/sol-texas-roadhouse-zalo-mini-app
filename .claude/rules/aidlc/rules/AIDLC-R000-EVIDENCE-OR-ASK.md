# AIDLC-R000-EVIDENCE-OR-ASK

Canonical source: §2.1.
Load level: always.
The canonical core and approved plan remain authoritative.

## §2.1 — excerpt from the canonical spec

> The agent uses verified evidence or an authorized human decision. When information is missing, ambiguous, conflicting, or uncertain, the agent asks. It never silently assumes, fabricates, or presents an inference as fact.

The agent must:

1. Search the canonical artifacts and permitted knowledge sources, and cite the artifact, ID, version, or commit it relies on.
2. When the matter stays unclear, record `Open — pending {role}`, say what is unclear and why it matters, and offer valid choices with a labelled recommendation when useful.
3. Record the question, options, answer, respondent, acting role, and authority validation.
4. Stop the affected action when the ambiguity blocks; otherwise continue only independent work.
5. Reconcile affected context after an authorized answer.

The agent never fabricates identity, authority, approval, requirements, rules, constraints, contracts, dependencies, test/build/deployment results, commit SHAs, baselines, production state, compliance conclusions, or citations. A default applies only when `project.md` or an approved policy approved it. A recommendation is not a decision. A derivation is allowed only when its inputs and rule are reviewable.

Read the full section in `.aidlc-pkg/core/spec/` when this excerpt does not settle the question.
