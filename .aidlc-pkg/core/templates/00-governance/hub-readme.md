# {{Project}} — Project Hub

<!-- Template guidance, never copied into the artifact: Core, always required. The Hub
     `README.md` — what the project is, who holds which role, and where each reader starts (spec
     §11.1). Lives at `project-hub/README.md`. Class: control — edited in place, never archived.
     Language: vi (business document, spec §11.11; the project may switch via `Business document
     language:` in `project.md`). Drafted at onboarding (S1 Workspace
     Detection) from `team.md`, `project.md`, and `components.md`, and kept current as those
     change — it is never left to go stale while the control documents it summarizes move on. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{HUB-README}}
- **Type:** hub-readme
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · S1 Workspace Detection
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## What this project is

<!-- 2–3 lines, plain language: the product/system and why it exists. Ground it in the Project
     Charter; do not restate the full outcome — point there. -->
{{2–3 dòng mô tả dự án này mang lại điều gì và cho ai, ví dụ: cảnh báo margin call
cho tài khoản chứng khoán bán lẻ. Xem `discovery/project-charter.md` để biết đầy đủ mục tiêu.}}

## Who holds which role

<!-- Drawn from team.md — do not restate scoped authority or delegations here; point to team.md
     for those. -->

| Vai trò | Người phụ trách | Phạm vi |
|---|---|---|
| PO/PM | {{tên}} | {{theo team.md}} |
| SA (Project) | {{tên}} | {{theo team.md}} |
| Tech Lead | {{tên}} | {{theo team.md}} |
| Designer | {{tên / không có}} | {{theo team.md}} |
| DA | {{tên / không có}} | {{theo team.md}} |
| DevOps / SRE | {{tên}} | {{theo team.md}} |

Xem `team.md` để biết đầy đủ trách nhiệm, thẩm quyền theo phạm vi và các uỷ quyền.

## Start here, by role

<!-- The living documents each reader opens first. Not an index of every artifact — the ones that
     orient a reader who has never seen this Hub. -->

| Người đọc | Bắt đầu từ |
|---|---|
| PO/PM | `discovery/project-charter.md` · `overview/state.md` · `overview/open-items.md` |
| BA | `project-context/shared/glossary.md` · `requirements/business-rules.md` · `requirements/` · `overview/decisions.md` |
| DA | `requirements/items/` · `requirements/metric-spec/` · `discovery/knowledge-sources.md` · `knowledge-source/` |
| Dev / Tech Lead | `project-context/index.md` (hiện trạng PROD) · `design/application-design.md` · hồ sơ đang mở dưới `delivery/` · `overview/state.md` |
| QA | `.aidlc/quality-policy.md` · `overview/traceability.md` |
| SA | `discovery/technical-environment.md` · `project-context/index.md` · `design/` |
| SRE | `operations/` · `activation/mainstream.md` |
| Auditor | `overview/traceability.md` · `overview/decisions.md` · `.aidlc/audit/` (bản ghi theo loại và tháng) |

## Where things are

<!-- A short map, not the full tree in spec §10.2 — enough for a reader to guess correctly. -->
- `overview/` — tình hình hiện tại: `state.md` (việc đang làm, đang chờ duyệt, bị chặn),
  `open-items.md` (việc còn mở, chờ ai), `decisions.md` (đã quyết gì), `traceability.md`.
  Các trang này được agent dựng lại từ bản ghi; không sửa tay.
- `discovery/`, `requirements/`, `design/`, `contracts/` — tài liệu sống mô tả sản phẩm ở trạng
  thái đã duyệt.
- `project-context/` — hiện trạng hệ thống đang chạy trên PROD (domain, quy tắc, luồng BPMN,
  Contract), do Tech Lead cập nhật sau mỗi lần triển khai PROD bằng skill
  `/aidlc-context`; mở
  `index.html` để xem. Thuật ngữ chung ở `project-context/shared/glossary.md`. Thấy thiếu hay sai
  thì thêm một dòng vào `issues.md`, không sửa trang.
- `knowledge-source/` — tài liệu nguồn mà dự án làm việc từ đó (html, xls, pdf, …), giữ nguyên như
  nhận được và đăng ký trong `discovery/knowledge-sources.md`. Thứ không phải tài liệu — skill, MCP,
  schema, template, prompt — không nằm trong Hub mà ở `references/`, cạnh `project-hub/`.
- `delivery/` — hồ sơ công việc đang mở (Slice/Hotfix), mỗi hạng mục một thư mục.
- `activation/` — đánh giá chính sách kích hoạt và con trỏ `mainstream.md`.
- `.aidlc/` — quản trị (`registry.md`, chính sách) và bản ghi kiểm toán tại
  `.aidlc/audit/<loại>/<yyyy-mm>/`. Người đọc thường không cần vào đây. `project.md`, `team.md`,
  `components.md` đứng ở gốc Hub, cạnh `README.md`.
- `archive/` — hồ sơ công việc đã đóng và tài liệu sống đã ngừng dùng. Một liên kết trỏ tới đường
  dẫn không còn tồn tại sẽ được tìm thấy tại `archive/*/<same path>` (spec §11.11). Liên kết không
  bao giờ được viết lại — kiểm tra ở đó trước khi cho rằng đường dẫn bị sai.

## Current work

<!-- Point to the derived pages under `overview/`; never hand-list work items or decisions here. -->
Xem `overview/state.md` để biết việc gì đang mở, đang review, hay đang bị chặn ngay lúc này;
`overview/open-items.md` cho việc còn mở và chờ ai; `overview/decisions.md` cho những gì đã quyết.
