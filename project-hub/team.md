# Team

> Vai trò hiện tại được khởi tạo từ git config (`thaonguyenaitoken-arch`). Toàn bộ phê duyệt đang ở trạng thái `Unverified` cho tới khi người dùng xác nhận phân quyền chính thức qua `INT-0001`.

- **ID:** TEAM
- **Type:** team
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · S1 Workspace Detection
- **Freshness:** Current
- **Verified against:** pending first hub commit

## Role assignments (accountabilities, not headcount — §4.2)

| Role | Person | Git email | Scope | Notes |
|---|---|---|---|---|
| PO/PM | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | Discovery, scope, Ready, UAT acceptance, activation, migration approval | Confirmed `solo` (`INT-0001`) |
| SA (Project) | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | Architecture, shared contracts, key NFRs, infra/topology, cross-Unit integration | Confirmed `solo` (`INT-0001`) |
| Tech Lead | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | Unit delivery, local technical design, component/Unit Done | Confirmed `solo` (`INT-0001`) |
| Designer | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | UI/UX final approval | Confirmed `solo` (`INT-0001`) |
| BA | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | business analysis and review of agent-drafted requirements | Confirmed `solo` (`INT-0001`) |
| Dev | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | collaborates with and reviews agent output | Confirmed `solo` (`INT-0001`) |
| QA | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | reviews QA-owned test cases and builds their test code | Confirmed `solo` (`INT-0001`) |
| DA | none | — | metric specs and SQL | Chưa có báo cáo/BI trong phạm vi hiện tại |
| DevOps / SRE | thaonguyenaitoken-arch | 355449059+thaonguyenaitoken-arch@users.noreply.github.com | platform/access constraints; owns production release | Confirmed `solo` (`INT-0001`) |

## RACI per decision area

| Decision area | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Functional scope | Open — pending PO/PM | PO/PM | Open — pending PO/PM | Open — pending PO/PM |
| Regulatory boundaries | Open — pending PO/PM | PO/PM | Open — pending PO/PM | Open — pending PO/PM |
| Technical approach | Open — pending PO/PM | SA (Project) | Open — pending PO/PM | Open — pending PO/PM |
| Acceptance criteria | Open — pending PO/PM | PO/PM | Open — pending PO/PM | Open — pending PO/PM |

## Scoped authority by artifact / component (spec §4.5)

| Artifact / scope | Executing authority | Accepting authority |
|---|---|---|
| Shared contracts, cross-component integration | SA (Project) | SA (Project) |
| `src/` Mini Zalo App local design | Tech Lead | Tech Lead |

## Active delegations

none

## Approval identity (spec §4.6)

| Gate / risk class | Accepted assurance method | Authenticated principal source |
|---|---|---|
| Requirements | Git-platform review / interaction record | `gh api user` (`thaonguyenaitoken-arch`) — chờ xác nhận vai trò |

- **Agent approval authority:** none — the agent produces the work product; a human decides.

## Roles held per person

| Person | Roles held | Usual acting role |
|---|---|---|
| thaonguyenaitoken-arch | PO/PM · SA (Project) · Tech Lead · Dev · DevOps / SRE (tạm đề xuất từ git) | PO/PM |

## Change control

Changing a component's delivery ownership requires a `reassignment-plan` (`05-work-item/reassignment-plan.md`), PO/PM approval, technical handoff, access update, and context reconciliation (§4.5).
