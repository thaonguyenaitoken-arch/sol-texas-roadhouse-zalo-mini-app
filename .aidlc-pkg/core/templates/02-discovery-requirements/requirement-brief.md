# Requirement Brief: {{Feature / Project name}}

<!-- Template guidance, never copied into the artifact: Core, human-reviewed. This is the
     synthesis produced after the S2 elicitation path has completed enough rounds to hand off to
     S4 Requirements Analysis. It is a draft input for the selected requirements path (User Story
     or Use Case), not the final requirement, PRD, BRD, or REQ. Lives at
     `discovery/requirement-brief.md` for project-level work and for a Slice (edited in place), or
     at `delivery/<kind>/<ID>/discovery/requirement-brief.md` in the dossier of the Hotfix it
     serves — never merged back into the Hub (spec §13.2). Class: living. Language: vi.

     Use fixed Markdown control fields, not YAML front matter. Keep UR-NN and BR-draft-NN only as
     traceability seeds until the owning documents allocate their canonical IDs. Do not copy stakeholder, risk, vision, PRD, glossary or rule bodies into
     this brief; cite their owner and preserve only the information surfaced by elicitation. A
     thin section with `Open — pending {role}` is more truthful than an invented completion.

     BA prepares this document from the elicitation plan and round verifications. PO/PM approves it
     at the Requirements gate. After approval, the next authoring path consumes it; the brief does
     not create both User Story and Use Case paths. -->

> {{Tóm tắt, tối đa 5 dòng: brief này chốt được gì, còn mở gì, và sau gate ai dùng nó để làm gì.}}

- **ID:** {{REQUIREMENT-BRIEF}}
- **Type:** requirement-brief
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{ELICITATION-PLAN @ APPR-00 · ELICITATION-VERIFICATION-ROUND-N @ APPR-00}}
- **Supersedes:** —
- **Decisions:** {{INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## 1. Intent

<!-- Preserve the sponsor's words and source. Do not improve an unclear intent silently. -->

> {{Nguyên văn ý định từ interaction/source record.}}

- **Captured:** {{YYYY-MM-DD}}
- **From:** {{name, role — or `Open — pending PO/PM`}}
- **Via:** {{meeting / email / ticket / interaction ID}}

## 2. Stakeholders involved

<!-- List only parties actually engaged in the rounds. The stakeholder register remains the
     canonical owner of stakeholder identity and standing concerns. Cite each party as `SH-NN`; write
     the unit name beside the ID only while the Project Charter does not exist yet, and mark it as
     becoming that charter's §4 row (the Charter adopts these `SH` IDs and writes the name once). -->

| ID / unit | Vai trò | Đã tham gia round | Đóng góp chính |
|---|---|---:|---|
| {{SH-01 / unit đúng theo source}} | {{Sponsor / PO / Primary user / SME / Compliance / Tech Lead}} | {{1}} | {{problem, scope, rule or signal}} |
| {{...}} | {{...}} | {{...}} | {{...}} |

## 3. Problem statement

{{Một đoạn ngắn: vấn đề hiện tại là gì, ảnh hưởng ai, vì sao cần xử lý, và dấu hiệu thành công
được xác định trong các round nào.}}

## 4. Scope

### 4.1 In scope

| Aspect | Detail | Source |
|---|---|---|
| Organization | {{BU / phòng ban / toàn tổ chức}} | {{source / Q-ID}} |
| User | {{user group hoặc persona}} | {{source / Q-ID}} |
| Functional | {{nhóm capability / flow cần làm rõ}} | {{source / Q-ID}} |
| Integration | {{system, direction, sync/async}} | {{source / Q-ID}} |
| Data | {{entity, source of truth, ownership}} | {{source / Q-ID}} |

### 4.2 Out of scope

- {{Điều đã xác nhận không làm, kèm source.}}
- {{...}}

### 4.3 Deferred

| Item | Lý do hoãn | Xem lại khi |
|---|---|---|
| {{...}} | {{...}} | {{...}} |

## 5. User requirements seeds

<!-- These are not final REQ-NN records. Preserve their source and acceptance signal so the
     selected S4 authoring path can allocate canonical IDs without losing the elicitation trail. -->

| Seed ID | Requirement | Source / stakeholder | Priority | Description | Acceptance signal |
|---|---|---|---|---|---|
| UR-01 | {{một hành vi có thể kiểm chứng}} | {{SH-XX · round N · Q-ID}} | {{Must / Should / Could}} | {{mô tả ngắn}} | {{Khi hoàn tất, user làm được X trong điều kiện/ngưỡng Y}} |
| UR-02 | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

## 6. Business rules surfaced

<!-- Seeds only. The full rule belongs in `requirements/business-rules.md` (or, after the BR test
     of that template, `requirements/system-rules.md`) and receives its canonical ID there. Find
     the rules through the six lenses of the `business-rules.md` template, never by copying a
     source's own list of "rules"; ask, once per round, who decides to change them. Each seed is one
     sentence with the mechanism taken out; `Lens` names one of the six lenses; `Decided by` names
     who decides to change it (an owner, a unit, a law, a contract) or `Open — pending {role}`. A
     field format or a null check is not a rule: it goes to the data model. -->

| Draft ID | Rule seed | Lens | Decided by | Source | Status | Priority |
|---|---|---|---|---|---|---|
| BR-draft-01 | {{một câu, đã bỏ cơ chế}} | {{Controls}} | {{Compliance (quy định Y)}} | {{SH-XX · round N · Q-ID}} | {{Confirmed / Open / Disputed}} | {{Must / Should / Could}} |
| BR-draft-02 | {{...}} | {{...}} | {{Open — pending PO/PM}} | {{...}} | {{...}} | {{...}} |

## 7. Constraints

### Regulatory

| Constraint / regulation | Jurisdiction | Impact | Source |
|---|---|---|---|
| {{...}} | {{...}} | {{...}} | {{...}} |

### Technical

| Constraint | Lý do | Source |
|---|---|---|
| {{...}} | {{...}} | {{...}} |

### Timeline / budget

- {{...}}

## 8. Non-functional expectations

<!-- Keep these at BA level. Engineering thresholds are refined by the NFR stage. -->

| Category | Expectation | Source |
|---|---|---|
| Availability | {{...}} | {{...}} |
| Performance | {{...}} | {{...}} |
| Volume | {{...}} | {{...}} |
| Security | {{...}} | {{...}} |
| Audit | {{...}} | {{...}} |

## 9. Assumptions

| ID / owner record | Assumption | Status | Linked source |
|---|---|---|---|
| {{A-NN / OI-NNNN}} | {{...}} | {{Confirmed / Open — pending {role} / Carried as risk}} | {{Q-ID / interaction / risk}} |
| {{...}} | {{...}} | {{...}} | {{...}} |

## 10. Decisions made

| ID | Decision | Rationale | Decided by |
|---|---|---|---|
| {{INT-NNNN}} | {{...}} | {{...}} | {{name · role}} |
| {{...}} | {{...}} | {{...}} | {{...}} |

## 11. Open items

<!-- An open item can remain open only when it does not invalidate the next authoring step. A
     blocking unknown remains visible and stops the Requirements gate. -->

- {{Open — pending {role}: câu hỏi, owner và interaction ID}}
- {{...}}

## 12. Glossary references

| Term | Định nghĩa ngắn | Owner / source |
|---|---|---|
| {{...}} | {{...}} | {{glossary / Q-ID}} |

## 13. Traceability preparation

- `UR-NN` sẽ được dùng làm traceability seed khi tạo `REQ-NN`, User Story hoặc Use Case; không
  tự đổi source ID trong brief.
- `BR-draft-NN` sẽ được formalize thành `BR-NN` trong `requirements/business-rules.md`.
- Assumptions và decisions giữ link tới record/owner; brief không trở thành source thay thế.
- {{Nguồn/approval của round cuối: `ELICITATION-VERIFICATION-ROUND-N` @ `APPR-NN`.}}

## 14. Requirements gate readiness

<!-- PO/PM approval is not written here. The decision is the approval record (`APPR-NN`): it
     holds the verbatim affirmative, identity, acting role and time, and the header `Approved:`
     names it. Never write it in the body: the approval binds the body, so writing it there voids
     it (spec §5.3, §10.3). -->

| Field | Value |
|---|---|
| BA author | {{name · BA}} |
| Confidence | {{High / Medium / Low}} |
| Notes | {{assumption còn mở nhưng không block, hoặc `Open — pending {role}`}} |

## 15. Handoff

Sau khi PO/PM duyệt brief, chọn đúng một requirements path đã ghi trong `project.md`:

- `user-story`: viết các `requirements/user-stories/US-NN.md` và giữ trace tới các seed ở §5.
- `use-case`: cập nhật inventory/flow trong `requirements/use-case/UC-NN.md` và giữ trace tới các seed ở §5.

Với Hotfix, các đường dẫn trên nằm trong dossier của work item — `delivery/<kind>/<ID>/requirements/user-stories/US-NN.md`,
`delivery/<kind>/<ID>/requirements/use-case/UC-NN.md` (chỉ use case mới hoặc bị ảnh hưởng) — không phải
thư mục `requirements/` của Hub. ID bị ảnh hưởng được copy từ bản hiện hành, kèm `Supersedes:`
(spec §13.2). Slice không có thư mục này trong dossier: nó sửa trực tiếp `requirements/user-stories/US-NN.md` và `requirements/use-case/UC-NN.md` ở Hub.

Không tạo cả hai path chỉ vì brief có thể tham chiếu cả hai. Các seed trong brief là đầu vào cho
authoring; requirement, business rule và acceptance cuối cùng phải nằm ở artifact sở hữu chúng.
