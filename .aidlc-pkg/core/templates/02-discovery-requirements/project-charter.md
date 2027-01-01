# Project Charter — {{Product / Project name}}

<!-- Template guidance, never copied into the artifact: Core for the project's first S4, on every
     Entry and Scope — greenfield or brownfield. One per Hub, written at S4 and approved by PO/PM at
     the Requirements gate. A slice, hotfix, data migration or cutover cites this file and never
     creates another charter. A slice that adds or changes a capability edits `requirements/prd.md`
     in place; a hotfix writes only new and affected `PRD-NN` blocks in
     `delivery/<kind>/<ID>/requirements/prd.md`, with `Supersedes:` for affected IDs; neither makes
     a second Charter, and the hotfix copy is never merged back (spec §13.2). A project-level change
     updates this file in place and marks affected consumers `Impacted`.
     Lives at `discovery/project-charter.md`. Class: living. Language: vi — its readers are PO/PM,
     BA, QA and business users (spec §11.11). A project that records `Business document language:`
     in `project.md` writes the body in that language; labels, IDs and headings stay ASCII either way.

     This is the project's single business-planning document, nine sections: the outcome, objectives,
     success criteria, stakeholders, deliverables, scope, risks and assumptions, and open questions
     every downstream artifact inherits. Capabilities are one `PRD-NN` block each in `requirements/prd.md` (spec §10.2); requirements, business rules, stories/use cases, technical design and team
     authority keep their own documents and are cited here by ID or path. Role authority and RACI
     live in `team.md` (spec §9.2), never here.

     Everything from Epic down is out of scope for this document: Vision → Deliverable (§5) →
     Epic → User Story / Use Case. See `epic.md` and `user-story.md`.

     One copy of each fact: write the fact in the section whose authority owns it, cite it from
     other sections, and do not make a second living document for the same fact. Unknown is
     `Open — pending {role}`, never a blank or a guess.

     Identifiers. `PERSONA-NN` (§1), `SH-NN` (a stakeholder unit, §4), `OBJ-NN` (§2),
     `DELIVERABLE-NN` (§5) and `RISK-NN` (§8) are content IDs reserved in `registry.md` before they
     are cited (spec §13.4); a draft reserves every row it will write in one commit, one line per ID.
     The number is the handle and the name is only a label — a unit renamed by a reorganisation
     keeps its `SH-NN` — so other sections and other documents cite the ID, never the name. The
     reference runs from §5 to `PRD-NN` blocks; a `PRD-NN` block does not cite a `DELIVERABLE-NN`,
     so the mapping exists once.

     Department reference. Write each unit — the organisation's own or an outside party (client,
     partner, regulator) — as the project's own source spells it: the brief, `team.md`, a unit list
     the project keeps in `references/`, or the party's own words in an interaction record. Write it
     `Tên tiếng Việt (VIẾT TẮT)`, once, in the §4 inventory, and cite that source in the Role cell.
     Never invent a unit name or an abbreviation, never add one the source does not give, and never
     write a guess with a flag beside it; a unit no source names is
     `Open — pending PO/PM · {điều đã biết}`. A unit name grants nothing: authority comes from
     `team.md` and the gate catalogue (spec §5.1, §9.2).

     Adopting reserved IDs. The elicitation plan and the requirement brief may already carry `SH-NN`
     rows for stakeholders written before this charter exists, each marked as becoming this
     charter's §4 row. The charter adopts those `SH` IDs, writes the unit name once in the §4
     inventory, and reserves only the IDs that are new.

     Derived views. The §4 Power/Interest grid and the §6 Scope-in are views of tables in this
     document, not new facts. On any disagreement the table wins and the view is corrected in the
     same commit.

     No itemized "Guardrails / principles" checklist. The Charter is a C-level document: detailed
     non-negotiables (compliance clauses, security posture, NFR bars) belong in `NFR-NN`, `BR-NN` or
     an ADR, not here. A guardrail that is load-bearing for the vision itself folds into the Outcome
     sentence in one clause.

     Values come from a source. A Power, Interest, Priority, Likelihood, Impact, Mitigation or
     target value nobody has stated is `Open — pending PO/PM`, never a plausible guess; the
     example values below show a shape, not defaults. A stakeholder with an `Open` Power or
     Interest is listed under the grid as unplaced, not put in a quadrant.

     Risk rows are ordered live-first; a terminal `Closed`, `Superseded` or `Accepted` row leaves
     the live table in the same commit for `archive/{{yyyy-mm}}/discovery/project-charter.md`,
     preserving its ID and decision reference. A review-log line whose every named `RISK-NN` has
     left the live table leaves with the last of them. The charter itself remains the current
     project document. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{PROJECT-CHARTER}}
- **Type:** project-charter
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQUIREMENT-BRIEF @ APPR-00 · or —}}
- **Supersedes:** —
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## 1. Vision

<!-- One paragraph in plain language: the problem, for whom, why now, what success looks like —
     then the outcome this creates. Not a feature list. Do not invent evidence. -->

**Problem statement · Vấn đề:** {{Một đoạn — vấn đề đang giải quyết, cho ai, vì sao làm bây giờ, và
thành công trông như thế nào.}}

**Outcome — the "why" · Kết quả mong đợi:** {{Thay đổi mà sản phẩm tạo ra cho tổ chức và khách hàng.}}

**Target users · Người dùng mục tiêu:** Primary: {{PERSONA-01}} · Secondary: {{PERSONA-02}}.

<!-- One block per actual persona, written here — personas are not a separate file.
     PERSONA-NN is a registry content ID cited by requirements and stories. -->

### PERSONA-01 · {{Tên / vai trò}}

- **Bối cảnh:** {{họ là ai, môi trường làm việc}}
- **Mục tiêu:** {{họ muốn đạt được điều gì}}
- **Nỗi đau:** {{khó khăn hiện tại}}
- **Thành công:** {{kết quả tốt trông như thế nào}}
- **Mức độ am hiểu công nghệ:** {{thấp / trung bình / cao / Open — pending BA}}

### PERSONA-02 · {{Tên / vai trò}}

- **Bối cảnh:** {{...}}
- **Mục tiêu:** {{...}}
- **Nỗi đau:** {{...}}
- **Thành công:** {{...}}
- **Mức độ am hiểu công nghệ:** {{...}}

## 2. Strategic objectives

<!-- The goals this project exists to move — not the same as Deliverables (§5), which are what
     gets built. An objective can be reached by more than one deliverable, or by none yet. -->

| ID | Objective · Mục tiêu | Why it matters · Vì sao quan trọng | Owner · Chủ sở hữu |
|---|---|---|---|
| OBJ-01 | {{ví dụ: rút thời gian gửi thông báo gọi ký quỹ xuống dưới 5 phút}} | {{động lực nghiệp vụ}} | {{PO/PM}} |
| OBJ-02 | {{...}} | {{...}} | {{...}} |

**Non-goals · Ngoài mục tiêu** — điều dự án cố ý không theo đuổi (khác Scope-out ở §7, vốn nói về
deliverable cụ thể, không phải ý định chiến lược):

- {{non-goal}}
- {{non-goal}}

## 3. Success criteria

| Metric · Chỉ số | Baseline · Mức nền | Target · Mục tiêu | How measured · Cách đo | Owner · Chủ sở hữu |
|---|---|---|---|---|
| {{ví dụ: độ trễ thông báo gọi ký quỹ}} | {{Open — pending PO/PM}} | {{mục tiêu}} | {{nguồn}} | {{role}} |
| {{chỉ số}} | {{mức nền}} | {{mục tiêu}} | {{nguồn}} | {{role}} |

**Milestones · Các mốc**

| Milestone · Mốc | Target date · Ngày mục tiêu | Exit criteria · Tiêu chí đạt |
|---|---|---|
| {{ví dụ: nhóm thí điểm chạy thật}} | {{YYYY-MM-DD hoặc Open — pending PO/PM}} | {{tiêu chí}} |
| {{...}} | {{...}} | {{...}} |

## 4. Stakeholders

<!-- The stakeholder register lives here and only here. A row is a DEPARTMENT or UNIT, not a named
     person: the charter says which units are stakeholders and why; individual members of the
     project's own team are in `team.md` (Role assignments), and an outside unit's people stay
     with that unit. The unit's name is written once, in the inventory (Department reference
     above); every other section cites `SH-NN`. Power = decision weight over the project's
     success; Interest = how much the project affects the unit's own work or outcomes. -->

**A. Stakeholder inventory · Kiểm kê**

| ID | Department / Org · Đơn vị | Role in this project · Vai trò | Power (L/M/H) | Interest (L/M/H) | Engagement strategy · Chiến lược | Channel · Kênh |
|---|---|---|---|---|---|---|
| SH-01 | {{Tên tiếng Việt (VIẾT TẮT) — đúng như nguồn}} | {{Sponsor / chủ ngân sách}} | {{H}} | {{H}} | {{Quản lý chặt — cùng quyết định}} | {{Trao đổi trực tiếp}} |
| SH-02 | {{Tên tiếng Việt (VIẾT TẮT)}} | {{Đơn vị chủ quản sản phẩm}} | {{H}} | {{H}} | {{Quản lý chặt}} | {{Workshop}} |
| SH-03 | {{Open — pending PO/PM · điều đã biết}} | {{Tuân thủ / pháp lý}} | {{H}} | {{L}} | {{Giữ hài lòng — nêu ràng buộc sớm}} | {{Review không đồng bộ}} |
| SH-04 | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

**B. Power / Interest grid · Lưới Power / Interest**

<!-- Derived from the Power and Interest columns above: M and H count as high on that axis, L as
     low. Each SH-NN with both values appears in exactly one quadrant; one with an `Open` value is
     listed below the grid as `Chưa xếp: SH-NN`. The table wins on disagreement. -->

```text
            HIGH INTEREST
                  ↑
   Keep           |   Manage
   informed       |   closely
   ({{SH-NN}})    |   ({{SH-01, SH-02}})
                  |
LOW POWER ────────┼──────── HIGH POWER
                  |
   Monitor        |   Keep
   (minimum       |   satisfied
    effort)       |   ({{SH-03}})
                  |
                  ↓
           LOW INTEREST
```

**C. Engagement plan · Kế hoạch gắn kết**

<!-- A row is one meeting, review or sign-off the plan depends on. It cites `SH-NN` and does not
     restate the register above. -->

| Round · Vòng | Stakeholders to engage · Bên liên quan | Format · Hình thức | Goal · Điều cần chốt | Estimated time · Thời lượng |
|---|---|---|---|---|
| 1 | {{SH-01, SH-02}} | {{Workshop 60 phút}} | {{Xác nhận ý định, phạm vi, chỉ số thành công}} | {{1 ngày}} |
| 2 | {{SH-03}} | {{Review không đồng bộ + họp 30 phút}} | {{Ràng buộc, tính khả thi}} | {{3 ngày}} |
| {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

## 5. Deliverables

<!-- DELIVERABLE-NN is a grouping of `PRD-NN` capabilities: what gets built, in the charter's own
     terms. This document is written first, at S4, before any Epic exists (Epics are S5), so a
     deliverable does not list epics; it lists the capability blocks that deliver it. Each `epic.md`
     authored later cites its requirements, and the mapping runs deliverable → capability only —
     a `PRD-NN` block does not cite a deliverable. Describe scope in outcome terms: what it
     covers, not which downstream artifacts will implement it. The capability's own fields live in
     its `PRD-NN` block in `requirements/prd.md`, never copied here. Resolve current versions through
     `overview/change-log.md`, including dossier versions. -->

### DELIVERABLE-01 · {{Tên deliverable}}

- **Scope · Phạm vi:** {{một hai dòng — deliverable này bao phủ gì, theo kết quả / năng lực}}
- **Delivers on · Phục vụ:** {{một dòng — OBJ-NN (§2) và chỉ số (§3) mà deliverable này thúc đẩy}}
- **Capabilities · Năng lực:** [PRD-01](../requirements/prd.md) · [PRD-02](../requirements/prd.md)
- **Priority · Ưu tiên:** {{Must / Should / Could, hoặc Open — pending PO/PM}}

### DELIVERABLE-02 · {{Tên deliverable}}

- **Scope · Phạm vi:** {{...}}
- **Delivers on · Phục vụ:** {{...}}
- **Capabilities · Năng lực:** [PRD-03](../requirements/prd.md)
- **Priority · Ưu tiên:** {{Must / Should / Could, hoặc Open — pending PO/PM}}

## 6. Scope-in

<!-- Deliverable level only, straight from §5 — never an epic or PRD-level bullet; that
     detail lives in `epic.md` and `requirements/prd.md`. A view: every DELIVERABLE-NN in §5 that §7 does not
     defer. The name is copied from the §5 heading; §5 wins on disagreement. -->

| In scope (Deliverable) · Trong phạm vi |
|---|
| DELIVERABLE-01 · {{tên}} |
| DELIVERABLE-02 · {{tên}} |

## 7. Scope-out

<!-- Deliverable level only, same rule as §6 — a capability area excluded, not a PRD-level bullet.
     A deferred item carries a revisit point; one with none is dropped, not deferred. -->

- {{khu vực ở mức deliverable bị loại trừ rõ ràng}}
- {{...}}

**Deferred · Hoãn lại** — đã cân nhắc, chưa làm bây giờ:

| Deliverable / area · Khu vực | Reason deferred · Lý do hoãn | Revisit at · Xem lại khi |
|---|---|---|
| {{...}} | {{...}} | {{ví dụ: Phase 2 · Q2 2027, hoặc Open — pending PO/PM}} |

## 8. Risks & assumptions

<!-- One risk register with one `Trạng thái` (Status) column read from the row (spec §11.1):
     Open, Blocked, Waiting, Mitigating, Closed, Superseded or Accepted. Type is Risk or
     Compliance: Compliance is a legal, regulatory or policy obligation the project must meet;
     Risk is everything else. An Accepted row names its accepting INT/APPR record in the
     mitigation cell and the accepting role in the owner cell. Granularity is Deliverable level —
     Likelihood, Impact and Mitigation are written only when a source states them; otherwise
     `Open — pending PO/PM` (a mitigation is a design decision, not a default). PRD-level risks live downstream. One risk can span several Deliverables and one
     Deliverable can carry several risks, so there is no Deliverable column. -->

| ID | Risk / obligation · Rủi ro / nghĩa vụ | Type · Loại (Risk/Compliance) | Likelihood · Khả năng (L/M/H) | Impact · Tác động (L/M/H) | Mitigation · Biện pháp giảm thiểu | Owner · Người phụ trách | Status · Trạng thái |
|---|---|---|---|---|---|---|---|
| RISK-01 | {{ví dụ: trễ hạn thanh toán bù trừ VSD khi tải cao}} | Risk | {{M}} | {{H}} | {{biện pháp}} | {{SA}} | Open |
| RISK-02 | {{ví dụ: tính sai lệnh gọi ký quỹ so với TT 96/2020}} | Compliance | {{L}} | {{H}} | {{biện pháp}} | {{BA}} | Open |
| RISK-03 | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} | {{Open — pending PO/PM}} | Open |

**Stakeholder conflicts & alignment risks · Xung đột và lệch pha giữa các bên**

<!-- An analysis of the §4 grid, not a second register: a conflict that needs action becomes a
     RISK-NN row above, and this table cites it. It cites `SH-NN`, never a unit name. -->

| Risk · Rủi ro | Stakeholders involved · Bên liên quan | Likely conflict area · Điểm có thể xung đột | Mitigation · Giảm thiểu |
|---|---|---|---|
| {{...}} | {{SH-NN vs SH-NN}} | {{ví dụ: tốc độ so với tuân thủ}} | {{nêu sớm ở vòng 1 của §4.C · RISK-NN nếu cần theo dõi}} |

**Assumptions · Giả định**

- {{giả định mà kế hoạch dựa vào}}
- {{nếu giả định trở thành rủi ro, tạo hoặc cập nhật RISK-NN ở bảng trên}}

**Constraints · Ràng buộc**

- Pháp lý · Regulatory: {{...}}
- Kỹ thuật · Technical: {{... hoặc Open — pending SA đối với giới hạn kỹ thuật chưa xác minh}}
- Thời gian / ngân sách · Timeline / budget: {{...}}

**Review log · Nhật ký rà soát**

<!-- One line per gate review that changed the risk register. An index, not a narrative: the
     decision itself lives in the cited record. -->

- {{YYYY-MM-DD}} · {{Requirements gate}} · rà soát bởi {{PO/PM}} · {{APPR-NN hoặc INT-NN}} · {{RISK-NN thêm / đóng / chấp nhận, hoặc không có thay đổi}}

## 9. Open questions

<!-- Every unresolved business point of the charter stays visible here (evidence-or-ask, spec
     §2.1); a blocking Open — pending blocks the gate. -->

- Open — pending PO/PM: {{câu hỏi nghiệp vụ}}
- Open — pending BA: {{câu hỏi yêu cầu}}
- Open — pending SA: {{câu hỏi khả thi kỹ thuật}}
