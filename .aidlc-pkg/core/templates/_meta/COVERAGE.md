# Template Coverage — classes, languages, lifecycle

This file is the one place the template count is stated (spec §10, §11.8). It maps every
shipped template to its document class (spec §10.1), its language (spec §11.11), and how a file
written from it ends (spec §11.11).

**Total: 82 Markdown templates**

No template is YAML frontmatter or JSON (spec §10.3, §10). An applicability decides whether a file
is created; this inventory never authorises an empty one. The to-be process files
`requirements/process/*.bpmn` have no template: `aidlc-next` (`references/process.md`) owns their
format, and the folder's `README.md`, written from `02-discovery-requirements/process-index.md`,
carries their header and blobs (spec §11.2).

Language: `vi` — primary readers are PO/PM, BA, or business users; `en` — technical readers. A
project may switch its business documents to English in `project.md`; technical documents stay
English. Labels, IDs, paths, and headings are ASCII in both.

## Governance / control — `00-governance/` (13)

| Template | Class | Language | Ends |
|---|---|---|---|
| `00-governance/activation-policy.md` | control | en | never archived |
| `00-governance/change-log.md` | living | en | never archived — the project's change log; split by year if it grows |
| `00-governance/components.md` | control | en | never archived |
| `00-governance/hub-readme.md` | control | vi | never archived |
| `00-governance/knowledge-source-readme.md` | control | vi | never archived |
| `00-governance/link.md` | control | en | never archived |
| `00-governance/open-items.md` | control | vi | never archived — a closed or superseded row leaves for archive/YYYY-MM/overview/open-items.md in the commit that writes that status |
| `00-governance/policy-evaluation.md` | record | en | never moves |
| `00-governance/project.md` | control | en | never archived |
| `00-governance/quality-policy.md` | control | en | never archived |
| `00-governance/registry.md` | control | en | never archived — counters only; the reservation log is monthly under .aidlc/reservations/ |
| `00-governance/team.md` | control | en | never archived — current authority only; approvals pin the commit they read |

## Audit records — `01-audit-records/` (11)

| Template | Class | Language | Ends |
|---|---|---|---|
| `01-audit-records/activation-event.md` | record | en | never moves |
| `01-audit-records/approval.md` | record | en | never moves |
| `01-audit-records/artifact-claim.md` | record | en | never moves |
| `01-audit-records/exception-waiver.md` | record | en | never moves |
| `01-audit-records/external-deployment-ref.md` | record | en | never moves |
| `01-audit-records/generic-event.md` | record | en | never moves |
| `01-audit-records/impact.md` | record | en | never moves |
| `01-audit-records/interaction.md` | record | respondent | never moves |
| `01-audit-records/painpoint.md` | record | reporter's | never moves; `Occurrences:` may gain a line |
| `01-audit-records/revocation-supersede.md` | record | en | never moves |
| `01-audit-records/stage-cost.md` | record | en | never moves — identity is the path, no registry ID (§15.2) |

## Discovery and requirements — `02-discovery-requirements/` (19)

| Template | Class | Language | Ends |
|---|---|---|---|
| `02-discovery-requirements/business-rules.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/delivery-plan.md` | living | vi | retired → archive/YYYY-MM with Superseded |
| `02-discovery-requirements/discovery-item.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `discovery/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/elicitation-plan.md` | living | vi | retired → archive/YYYY-MM with Superseded |
| `02-discovery-requirements/elicitation-verification.md` | living | vi | retired → archive/YYYY-MM with Superseded |
| `02-discovery-requirements/epic.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/glossary.md` | living | vi | never archived — the one glossary at project-context/shared/glossary.md, read by the project context store |
| `02-discovery-requirements/knowledge-sources.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `02-discovery-requirements/metric-spec.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/prd.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/process-index.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/process/` (changed flows only, §13.2): moves with that dossier |
| `02-discovery-requirements/project-charter.md` | living | vi | retired → archive/YYYY-MM with Superseded |
| `02-discovery-requirements/requirement-brief.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `discovery/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/requirements.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/story-map.md` | living | vi | retired → archive/YYYY-MM with Superseded |
| `02-discovery-requirements/system-rules.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/technical-environment.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `02-discovery-requirements/use-case.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |
| `02-discovery-requirements/user-story.md` | living | vi | retired → archive/YYYY-MM with Superseded · in a Hotfix dossier `requirements/` (new and affected IDs, §13.2): moves with that dossier |

## Product and solution design — `04-design/` (13)

| Template | Class | Language | Ends |
|---|---|---|---|
| `04-design/adr.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/application-design.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/architecture-assurance-trigger.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/architecture-assurance.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/component-design.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/conceptual-design.md` | living | vi | retired → archive/YYYY-MM with Superseded |
| `04-design/contracts/contract.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/data-model.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/design-tokens.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/infrastructure-design.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/nfr.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/security-resilience.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `04-design/uiux-spec.md` | living | vi | retired → archive/YYYY-MM with Superseded |

## Delivery work item — `05-work-item/` (10)

| Template | Class | Language | Ends |
|---|---|---|---|
| `05-work-item/bug.md` | work record | vi | on close → archive/YYYY-MM |
| `05-work-item/code.md` | work record | en | on close → archive/YYYY-MM |
| `05-work-item/context.md` | derived | en | never archived — rebuilt |
| `05-work-item/design.md` | work record | en | on close → archive/YYYY-MM |
| `05-work-item/dossier-index.md` | work record | vi | on close → archive/YYYY-MM — except while the dossier holds the current version of a BA ID (§11.11) |
| `05-work-item/forward-port.md` | work record | en | on close → archive/YYYY-MM |
| `05-work-item/reassignment-plan.md` | work record | en | on close → archive/YYYY-MM |
| `05-work-item/test-case.md` | work record | en | on close → archive/YYYY-MM |
| `05-work-item/verification.md` | work record | en | on close → archive/YYYY-MM |
| `05-work-item/work-log.md` | work record | en | on close → archive/YYYY-MM |

## Coordination and data migration — `06-coordination-migration/` (6)

| Template | Class | Language | Ends |
|---|---|---|---|
| `06-coordination-migration/archive-plan.md` | work record | en | on close → archive/YYYY-MM |
| `06-coordination-migration/cutover.md` | work record | en | on close → archive/YYYY-MM |
| `06-coordination-migration/data-migration-runbook.md` | work record | en | on close → archive/YYYY-MM |
| `06-coordination-migration/data-migration.md` | work record | en | on close → archive/YYYY-MM |
| `06-coordination-migration/refresh-plan.md` | work record | en | on close → archive/YYYY-MM |
| `06-coordination-migration/rollback-plan.md` | work record | en | on close → archive/YYYY-MM |

## Release and UAT — `07-baseline-uat/` (3)

| Template | Class | Language | Ends |
|---|---|---|---|
| `07-baseline-uat/mainstream.md` | control | en | never archived |
| `07-baseline-uat/release-notes.md` | living | vi | retired → archive/YYYY-MM with Superseded |
| `07-baseline-uat/uat-report.md` | work record | vi | on close → archive/YYYY-MM |

## Publish and handoff — `08-publish-handoff/` (2)

| Template | Class | Language | Ends |
|---|---|---|---|
| `08-publish-handoff/operations-runbook.md` | living | en | retired → archive/YYYY-MM with Superseded |
| `08-publish-handoff/postmortem.md` | work record | en | on close → archive/YYYY-MM |

## Derived views — `09-derived/` (6)

| Template | Class | Language | Ends |
|---|---|---|---|
| `09-derived/artifact-index.md` | derived | en | never archived — rebuilt |
| `09-derived/cost-summary.md` | derived | en | never archived — rebuilt |
| `09-derived/decision-log.md` | derived | vi | never archived — rebuilt |
| `09-derived/member-usage.md` | derived | en | never archived — rebuilt |
| `09-derived/state.md` | derived | en | never archived — rebuilt |
| `09-derived/traceability.md` | derived | en | never archived — rebuilt |

## Templates without an approval field

A living or work-record template still carries `Status:` (spec §10.3), but omits `Approved:` where
the artifact itself is never the subject of a gate approval.

| Template | Reason |
|---|---|
| `05-work-item/bug.md` | A bug changes no approved document, so it has no gate and no approver (§11.4); it closes on `Result: PASS` in its own verification, and the Tech Lead is informed, not asked. |
| `05-work-item/code.md` | A log of branch/PR/SHA state, updated as the code moves. It is explicitly never an approval subject — approval binds the body of `index.md`/`design.md`/`verification.md` (§5.3), not this linkage. |
| `05-work-item/work-log.md` | It carries no `Status:` either: the dossier index holds the item's state. A log of the delivery broken into waves, updated as the work proceeds — the work axis `stage-cost` buckets by (§15.2). Like `code.md` it is never an approval subject; the gate approves `design.md`/`verification.md`, not the record of what waves ran. |
