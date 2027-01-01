# PRD — {{Product / Project name}}

<!-- Template guidance, never copied into the artifact: Core, always required. One collection
     file per project or affected work-item scope (spec §10.2), lives at `requirements/prd.md`;
     a Slice edits it in place and says what changed in the commit message; a Hotfix keeps `delivery/<kind>/<ID>/requirements/prd.md` in its dossier instead, holding only the new and affected `PRD-NN` blocks — each affected block copied
     from its current version and named in that file's `Supersedes:` field as
     `PRD-NN @ <source path>@<blob>` — never merged back (spec §13.2). Class: living.
     Language: vi. PO/PM approves at the Requirements gate. Keep every project PRD-NN block in this
     one file; a dossier copy holds only new and affected blocks, not the whole Hub file.

     The file is NAMED, not numbered: §13.4 numbers the capabilities (`PRD-NN`) and nothing else in
     this file, so it carries no `ID:` line and nothing reserves one for it. Each `PRD-NN` is
     reserved in `registry.md` before it is cited. Requirements (`REQ-NN`) cite a
     `PRD-NN` as their parent; no orphan requirement.

     This template owns the seven capability fields of each block. Project strategy, personas,
     metrics, scope and risks stay in `discovery/project-charter.md` and are referenced, not
     copied; the charter §5 indexes the blocks here without repeating their fields. Unknown facts
     remain `Open — pending {role}`.

     `Giai đoạn` is a DECISION, not a gap. A capability the project has deliberately put in a later
     phase says which phase, and its unanswered detail is then one `Open` line rather than five.
     `Quy tắc nghiệp vụ` cites `BR-NN` from `requirements/business-rules.md` by ID, never restating
     the rule (§12 no-copy). `không có` is a legal answer; leaving the line off is not. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **Type:** prd
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PROJECT-CHARTER @ APPR-00 · or @ draft}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —      <!-- a dossier copy: PRD-NN @ <source path>@<blob> · PRD-NN @ … -->
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Narrative

<!-- The product story: what we build, for whom, and the value. One to three paragraphs; it cites
     the Project Charter's problem and objectives and does not restate them. -->
{{Tường thuật bám theo mục tiêu trong Project Charter và các persona.}}

## Capabilities

### PRD-01 · {{Tên năng lực}}

- **Là gì:** {{năng lực}}
- **Dành cho ai:** {{PERSONA-NN · trong Project Charter §1}}
- **Giai đoạn:** {{Phase 1 | Phase 2 | chưa xếp — Open — pending PO/PM}}
- **Giá trị:** {{giá trị kinh doanh mang lại}}
- **Quy tắc nghiệp vụ:** {{BR-NN · hoặc `không có`}}
- **Thành công đo được:** {{chỉ số ở Charter §3 · hoặc `Open — pending PO/PM`}}
- **Độ ưu tiên:** {{Must / Should / Could}}

### PRD-02 · {{Tên năng lực}}

- **Là gì:** {{...}}
- **Dành cho ai:** {{PERSONA-NN}}
- **Giai đoạn:** {{Phase 2 — đã chốt; chi tiết thiết kế để sau, không phải open item}}
- **Giá trị:** {{...}}
- **Quy tắc nghiệp vụ:** {{không có}}
- **Thành công đo được:** {{...}}
- **Độ ưu tiên:** {{Must / Should / Could}}

## Out of scope

<!-- Explicit non-goals for this product line. -->
- {{mục tiêu không làm}}
- {{mục tiêu không làm}}
