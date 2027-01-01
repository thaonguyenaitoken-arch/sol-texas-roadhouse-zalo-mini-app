# Dossier Index

<!-- Applicability: Core per work item. Every Slice/Hotfix opens exactly one `index.md` — the
     work item's governance identity (spec §11.4, §13). Class: Work record. Language: vi (§11.11 —
     primary readers are PO/PM and BA). Lives at `delivery/{{slices|hotfixes}}/{{ID}}/index.md` for
     the item's whole life; Done and cancelled are lifecycle-state values, never a folder move
     (§10.2). ID is `SLICE-NN` or `HOTFIX-NN`.

     A gate creates no file of its own — its request is an interaction record (`INT-NN`) and its
     decision an approval record (`APPR-NN`); neither is logged here. The next gate and who acts are
     in the summary line and the lifecycle state in `Status:`, both header, which an approval does
     not bind — a gate log in the body would void the scope approval at the next gate (spec §5.3,
     §10.3). A closed dossier (Done or cancelled) moves once into `archive/<YYYY-MM>/<original path>`
     through an approved archive plan (`06-coordination-migration/archive-plan.md`) and is never
     edited afterward — except that a closed dossier still holding the current version of a BA ID
     stays in `delivery/` until a later `overview/change-log.md` row replaces every BA ID it
     holds (§11.11).

     A Slice has no `requirements/`, `discovery/`, `drafts/` or `media/`: the BA documents it
     changes (`PRD-NN` blocks, REQ, US, business rules, use cases) are edited in place at their Hub
     path (§13.2). Only a Hotfix keeps the mirrored `requirements/` (and `discovery/`) here, never
     merged back into the Hub (§13.2); this `index.md` cites them by ID, and an ID a Hotfix dossier
     holds resolves to its path here. -->

> {{What this item delivers, in one line · its current lifecycle state · the next human gate and
> who acts.}}

- **ID:** {{SLICE-012}}
- **Type:** dossier-index
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** delivery · {{S-capability if fixed, else "—"}}
- **Product:** {{product name — only in a hub that delivers more than one}}
- **Status:** {{discovery | ready | in-progress | verify | done | blocked | cancelled}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{US-07 @ APPR-00 · REQ-001 @ APPR-00 · BR-003 @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved. A slice also lists each MET-NN it delivers, every MET of its REQ delivered by exactly one slice (spec §7); a DA-only project's slice may cite only its REQ and METs, with no US -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x · INT-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## What this delivers and why

{{Một đoạn văn: kết quả nghiệp vụ, viết bằng ngôn ngữ dễ hiểu, và vì sao làm việc này vào lúc này.
Trích dẫn story/yêu cầu liên quan theo ID; không nhắc lại nội dung của chúng.}}

- **Loại hạng mục công việc:** {{Slice | Hotfix}}

## Scope and acceptance criteria

- **Story / yêu cầu được bao phủ:** {{US-07 · REQ-001 · BR-003 — trích dẫn theo ID, ở Hub hoặc ở `requirements/` của chính dossier này; không nhắc lại nội dung}}
- **Nguồn tiêu chí chấp nhận:** {{US-07 — tiêu chí chấp nhận nằm trong story, trích dẫn theo ID, không tách file riêng}}
- **Component bị ảnh hưởng:** {{components/order-svc · components/web}}
- **Phụ thuộc:** {{phải theo sau SLICE-010 · chặn SLICE-014 — hoặc "không có"}}

## Impact

<!-- A Slice opened from a change intake (spec §3.5): the documents the change touches, in impact
     order (business rules → requirements → metric specs → stories/use cases → UI/UX design →
     architecture/contracts/data model → NFR, infrastructure, runbooks), each with the role that
     edits it (§4.2) and the gate that approves it (§5.1, change entry table). Cite the intake
     `INT-NN`; never restate the documents, and never write the change request into them (§3.5). A
     Slice opened for new scope, not from an intake, omits this section. A document's approval
     state is its own `Approved:`, never a column here (spec §5.3). -->

- **Yêu cầu thay đổi:** {{INT-00x — hoặc "—"}}

| Tài liệu bị ảnh hưởng | Người sửa | Gate duyệt |
|---|---|---|
| {{BR-003}} | {{PO}} | {{Requirements → PO/PM}} |
| {{REQ-001}} | {{BA}} | {{Requirements → PO/PM}} |
| {{design/uiux-spec.md}} | {{Designer}} | {{UI/UX Design → Designer}} |

## Assignment

<!-- Filled before Delivery Scope/Ready is requested: it is part of what the gate approves (spec §5.3). This table is body, not header (spec §10.3). A `QA` member reviews the QA-owned test cases and builds their test code after Dev completed (spec §4.4); QA may be named here before the gate like any member. A QA assignment made after the gate is recorded in `work-log.md` `## Assignment`, never here. -->

| Member | Scope | Components |
|---|---|---|
| {{một người trong `team.md`}} | {{BE, FE, FS (fullstack), DA hoặc QA}} | {{các component trong "Component bị ảnh hưởng" mà người này làm}} |

## Files in this dossier

Slice có tối đa sáu tệp, không có `requirements/`, `discovery/`, `drafts/` hay `media/`.
Hotfix giữ các thư mục theo §13.2 (spec §11.4, §11.11):

| Tệp | Mục đích | Khi nào có |
|---|---|---|
| `index.md` | Tệp này — Delivery Scope/Ready | Luôn có |
| `design.md` | Thiết kế chức năng, luồng code, kế hoạch test; đánh giá tác động thay đổi khi được kích hoạt — Technical Design | Khi logic/thiết kế component nằm trong phạm vi |
| `verification.md` | Lệnh đã chạy và kết quả từng `TC-NN`, bằng chứng, Definition of Done, tác động tài liệu — Technical Done | Tại Technical Done |
| `code.md` | Liên kết tới code-plane: branch, PR, SHA cố định theo từng repo | Chỉ khi code bị ảnh hưởng |
| `work-log.md` | Nhật ký không có gate: các đợt giao hàng đã chạy và chi phí từng đợt; không phải kế hoạch (`design.md`) và không phải kiểm chứng (`verification.md`) | Với hạng mục giao hàng |
| `test-case.md` | Các test case `TC-NN`, mỗi case một phần đầu chung và phần thân theo loại test (cùng một khung cho mọi loại, kể cả e2e), trích tiêu chí chấp nhận của `REQ-NN`; không chứa kết quả chạy — duyệt cùng `verification.md` tại Technical Done | Với mọi hạng mục giao hàng |
| `requirements/` | Chỉ Hotfix: tài liệu BA của hạng mục, cùng cấu trúc `requirements/` của Hub, chỉ ID mới và ID bị ảnh hưởng (ghi `Supersedes:`), và `requirements/process/` chỉ với các luồng `.bpmn` mà Hotfix thay đổi, kèm `README.md` (chỉ mục quy trình) ghi mỗi luồng đã sao trong `Supersedes:`; được duyệt tại chỗ, không bao giờ gộp về Hub (§13.2). Slice sửa tài liệu BA trực tiếp ở Hub, không có thư mục này | Khi Hotfix chạm tới tài liệu BA |
| `drafts/` | Chỉ Hotfix, cutover và data migration: bản sao copy-on-write của tài liệu canonical không phải BA đang bị claim (§13.2), tới khi được promote. Slice không có thư mục này | Trong khi còn claim đang mở |
| `discovery/` | Chỉ Hotfix: cùng quy tắc với `requirements/` cho `items/`, `requirement-brief.md` và `diagrams/` (§13.2) | Khi Hotfix chạm tới tài liệu discovery |
| `media/` | Hotfix, cutover và data migration: ảnh chụp mà bằng chứng của hạng mục dẫn tới (§10.2) | Khi bằng chứng có ảnh |

<!-- The context view lives at `.aidlc/derived/context/<ID>.md`, outside this dossier: rebuilt at
     stage entry, never hand-edited, and deleted (not archived) when the dossier closes. Triggered
     records (reassignment plan, forward-port) are added under their own filenames only when that
     event occurs; they do not count against the file limit. -->

