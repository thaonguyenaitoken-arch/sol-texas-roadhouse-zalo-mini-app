---
trigger: always_on
---
## AI-DLC (Antigravity)

This file is for Antigravity only. A `CLAUDE.md` AI-DLC block, if you see one, is for Claude Code:
do not take its adapter or its trailer.
Follow `.aidlc-pkg/core/kernel.md` for every governed task.
A Hub field's allowed values (`Status:`, `Freshness:`, register cells) are read from the line that
declares them in `.aidlc-pkg/core/templates/` or the spec, never inferred from how other Hub
documents are written; the `aidlc-check` skill does this check.
A new Hub document is written from the template of the installed package, never from an older
document of the same type beside it; where the package has no template for the type, say so, ask
how to proceed, and write nothing until the answer.
Verify identity at `project-hub/project.md`.
The as-is picture of the live product is `project-hub/project-context/` (read its `llms.txt` first);
never write there except the glossary (`shared/glossary.md`) and `issues.md` rows, or while running
the `aidlc-context` skill, which owns the store.
Load host details from `.aidlc-pkg/adapters/antigravity/manifest.json`; `.agents/aidlc.json` is
only the host marker.
The AI-DLC commands are the `aidlc-*` skills in `.claude/skills/`, registered by
`.agents/skills.json`; run their `python .claude/skills/...` commands from the project root.
No install, repair, upgrade, rollback, move, or delete write occurs before the human approves the
plan they were shown.
A root README.md, where the project has one, remains project-owned and is never an install target.
Every commit you make in `project-hub/` carries `AI-DLC-Agent: antigravity`, the `adapter_id` of
that manifest, in its trailer block: the message's last paragraph, beside any other trailer, no
blank line between (spec §13.1).

Before you read or write a file under the paths in a row below, read that row's rule and follow it
(each is also an `.agents/rules/` rule of the same name):

| Rule | File | Read before work under |
|---|---|---|
| AIDLC-R020 | `.claude/rules/aidlc/rules/AIDLC-R020-PROFILE-RESOLUTION.md` | `project-hub/project.md`, `project-hub/components.md` |
| AIDLC-R040 | `.claude/rules/aidlc/rules/AIDLC-R040-HUB-TOPOLOGY.md` | `project-hub/**`, `components/**`, `ops/**` |
| AIDLC-R041 | `.claude/rules/aidlc/rules/AIDLC-R041-HUB-TREE.md` | `project-hub/**` |
| AIDLC-R042 | `.claude/rules/aidlc/rules/AIDLC-R042-DOCUMENT-CLASSES.md` | `project-hub/**` |
| AIDLC-R050 | `.claude/rules/aidlc/rules/AIDLC-R050-CLAIMS-LEASES.md` | `project-hub/.aidlc/audit/**`, `project-hub/delivery/**`, `project-hub/.aidlc/registry.md`, `project-hub/.aidlc/reservations/**` |
| AIDLC-R051 | `.claude/rules/aidlc/rules/AIDLC-R051-DECISION-PASS.md` | `project-hub/.aidlc/audit/**`, `project-hub/overview/open-items.md` |
| AIDLC-R060 | `.claude/rules/aidlc/rules/AIDLC-R060-GIT-COORDINATION.md` | `project-hub/**`, `components/**`, `ops/**` |
| AIDLC-R090 | `.claude/rules/aidlc/rules/AIDLC-R090-MIGRATION.md` | `project-hub/.aidlc/operations/**`, `.aidlc-pkg/release-manifest.json` |
| AIDLC-R100 | `.claude/rules/aidlc/rules/AIDLC-R100-BOOTSTRAP.md` | `.aidlc-pkg/**` |
| AIDLC-R110 | `.claude/rules/aidlc/rules/AIDLC-R110-CONFORMANCE.md` | `.aidlc-pkg/**` |
| AIDLC-R120 | `.claude/rules/aidlc/rules/AIDLC-R120-RELEASE.md` | `.aidlc-pkg/**` |
