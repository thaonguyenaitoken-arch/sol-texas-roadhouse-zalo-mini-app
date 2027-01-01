# AI-DLC Project Handbook

*Sổ tay này nằm trong gói đã cài tại `.aidlc-pkg/core/guide/project-handbook.md`. Khi có khác biệt
với spec tại `.aidlc-pkg/core/spec/AI-DLC-spec.md`, spec luôn thắng.*
*This handbook is in the installed package at `.aidlc-pkg/core/guide/project-handbook.md`. Where
it disagrees with the spec at `.aidlc-pkg/core/spec/AI-DLC-spec.md`, the spec wins.*

---

## 1. AI-DLC in six lines

**Tiếng Việt**

1. Agent tạo ra sản phẩm công việc; con người quyết định nó có được chấp nhận hay không.
2. Bạn gõ bốn lệnh của vòng lặp — và `doctor` khi có gì bất ổn; agent tự phân giải phần còn lại.
3. Mọi quyết định của dự án là Markdown trong Project Hub; code nằm ở repo riêng và trỏ ngược về Hub.
4. Mặc định không gì áp dụng cho bạn — profile (Entry × Scope × Work type) quyết định cái gì tồn tại.
5. Công việc đi theo từng đơn vị có ranh giới — Slice, Hotfix, cutover, data migration — mỗi đơn vị
   mang bằng chứng riêng và chỉ đi qua những gate mà nó thực sự động tới.
6. Không finding nào chặn công việc; nó nêu cái gì sai và chuẩn bị sẵn đường đi tiếp cho người có
   thẩm quyền quyết định (§5.4).

**English**

1. The agent produces the work product; a human decides whether it is acceptable.
2. You type the four loop commands — and `doctor` when something is off; the agent resolves
   everything else.
3. Everything the project decides is Markdown in the Project Hub; code lives in its own
   repositories and points back to it.
4. Nothing applies to you by default — a profile (Entry × Scope × Work type) decides what exists.
5. Work moves in bounded units — Slice, Hotfix, cutover, data migration — each carrying its own
   evidence through only the gates it actually touches.
6. No finding blocks work; it states what is wrong and hands the authorized human a prepared way
   through (§5.4).

---

## 2. The loop: four commands and what each role does with them

| Vai trò · Role | `/aidlc-onboarding` | `/aidlc-status` view | `/aidlc-next` |
|---|---|---|---|
| PO/PM | Xác nhận profile, Design System baseline, Hub · Confirms the profile, Design System baseline, Hub | `pm`, `po` | Duyệt Ready, Delivery Scope, UAT Acceptance, kích hoạt release · Approves Ready, Delivery Scope, UAT Acceptance, release activation |
| BA | Trả lời câu hỏi discovery · Answers discovery questions | `ba` | Soạn requirement, rule, acceptance criteria · Drafts requirements, rules, acceptance criteria |
| DA | Có tên trong `team.md` thì metric spec được kích hoạt · A DA in `team.md` triggers metric specs | `da` | Soạn metric spec (S4), SQL và SQL test (S14a/S14b) · Writes metric specs (S4), SQL and its tests (S14a/S14b) |
| Designer (UI/UX approver) | Khai báo Design System baseline khi có UI · Declares the Design System baseline when scope has UI | `designer` | Duyệt gate UI/UX Design · Approves the UI/UX Design gate |
| SA | Khai báo `components.md` (topology) · Declares `components.md` (topology) | — | Duyệt Current-State Baseline, Architecture, Integration; xác nhận feasibility khi Ready · Approves Current-State Baseline, Architecture, Integration; confirms feasibility at Ready |
| Tech Lead | Chủ component, materialize repo · Component owner, materializes repos | `tl` | Nhận pull, duyệt Technical Design (Unit nội bộ), Technical Done; cập nhật project context store sau mỗi release · Accepts the pull, approves Technical Design (local Unit), Technical Done; updates the project context store after each release (§14) |
| Dev | — | `dev` | Cộng tác, review kết quả agent · Collaborates, reviews agent output |
| QA (tùy chọn · optional) | Khai báo khi cần human QA · Declares when human QA is triggered | `qa` | Review test plan/evidence · Reviews test plans/evidence |
| DevOps/SRE | Cấp repo/quyền, xác nhận Hub · Provisions repos/access, confirms the Hub | — | Duyệt SRE Handoff Acceptance; thực thi production · Approves SRE Handoff Acceptance; executes production |

**Tiếng Việt**

`/aidlc-check` cho mỗi role thấy finding trong phần của mình. Bốn lệnh không đổi theo role hay
profile (§8.5). Dev và QA không giữ gate bắt buộc riêng (§4.2):
họ cộng tác và review, agent tạo bằng chứng, Tech Lead chịu trách nhiệm chất lượng kỹ thuật của
Unit. Không có role "auditor" riêng — `status` và `check` chỉ đọc, ai cũng dùng được (§8.2, §8.4).

Ngoài vòng lặp:

- `aidlc-doctor` — khi skill không hiện hay "không gì chạy".
- `aidlc-bootstrap` — cài đặt, nâng cấp, sửa chữa package.
- `aidlc-cr` — khi bất kỳ ai muốn đổi điều dự án đã duyệt hoặc đã ship. Nó ghi một intake `INT-NN`
  và chuyển cho chủ của tài liệu cao nhất bị chạm; không tự mở Slice. Khi được duyệt, Tech Lead và
  SA chia thay đổi thành các Slice (§3.5).
- `aidlc-bug` — khi hành vi sai so với tài liệu đã duyệt. Nó ghi `delivery/bug/BUG-NN.md`, không cần ai
  duyệt; Dev chạy `aidlc-next BUG-NN`: agent tìm nguyên nhân qua 5 Whys, trình plan fix, fix khi Dev
  duyệt (§8.3, §11.4).
- `aidlc-context` — Tech Lead dựng project context store, và cập nhật nó sau mỗi lần deploy PROD (§14).
- `aidlc-feedback` — ghi painpoint (§15.1).

`/aidlc-status` nhận ra bạn qua tài khoản git (email trong `team.md`, rồi tên); chưa nhận ra thì
hỏi, giữ nhiều view thì hỏi view nào, và nhớ câu trả lời trên máy bạn. Thêm tên view để xem view
khác (`/aidlc-status po`); view của vai trò bạn không giữ thì không mở. Nội dung từng view và khuôn
báo cáo nằm ở `status-by-role.md`; mọi báo cáo kết thúc bằng bảng Việc cần làm; trạng thái chỉ đọc từ Hub (§8.2).

**English**

`/aidlc-check` shows each role the findings in its area. The four commands do not change by role
or profile (§8.5). Dev and QA hold no separate mandatory
gate (§4.2): they collaborate and review, the agent produces the evidence, and Tech Lead stays
accountable for Unit technical quality. There is no separate "auditor" role — `status` and `check`
are read-only and open to anyone (§8.2, §8.4).

Outside the loop:

- `aidlc-doctor` — when skills do not appear or "nothing works".
- `aidlc-bootstrap` — install, upgrade, repair of the package.
- `aidlc-cr` — when anyone wants to change what the project has approved or shipped. It records an
  intake `INT-NN` and routes it to the owner of the highest document touched; it opens no Slice.
  Once approved, Tech Lead and SA decompose the change into Slices (§3.5).
- `aidlc-bug` — when behaviour is wrong against an approved document. It writes
  `delivery/bug/BUG-NN.md`, with no approver; a Dev runs `aidlc-next BUG-NN`: the agent finds the
  cause through the 5 Whys, shows the fix plan, and fixes once the Dev approves (§8.3, §11.4).
- `aidlc-context` — the Tech Lead builds the project context store, and updates it after each production deployment (§14).
- `aidlc-feedback` — record a painpoint (§15.1).

`/aidlc-status` knows you from your git account (the email in `team.md`, then the name); when it
cannot place you it asks, when you hold several views it asks which, and it remembers the answer on
your machine. Add a view name to see another (`/aidlc-status po`); a view of a role you do not hold
stays closed. Each view's content and the report shape are in `status-by-role.md`; every report ends
with the Việc cần làm table;
statuses are read from the Hub only (§8.2).

---

## 3. Your project on disk

**Cấp thư mục dự án · Project container level**

| Path | Ở đây có gì · What lives there |
|---|---|
| `.aidlc-pkg/` | Gói đã cài; chỉ installer/upgrader ghi · the installed package; only the installer/upgrader writes it |
| `CLAUDE.md` | Chỉ khối AI-DLC là của package, agent ghi khối đó · only the AI-DLC block is the package's, and the agent writes it |
| `.claude/` | Rule và skill AI-DLC, không sửa tay · AI-DLC rules and skills, never hand-edited |
| `.agents/` | Rule AI-DLC cho Antigravity; file của package không sửa tay, trừ `skills.json` bạn đã giữ lại: thêm dòng AI-DLC vào đó · AI-DLC rules for Antigravity; package files are never hand-edited, except a `skills.json` you kept, where you add the AI-DLC entry |
| `README.md` (root) | Mô tả dự án, không phải mục tiêu AI-DLC · describes your project, never an AI-DLC target |
| `project-hub/` | Hub — một Git repo, mọi quyết định chuẩn · the Hub — one Git repo, every canonical decision |
| `components/<tên>/`, `ops/<tên>/` | Repo code mỗi component (Tech Lead/Dev); repo ops/infra (DevOps/SRE) · one code repo per component (Tech Lead/Dev); ops/infra repos (DevOps/SRE) |

**Bên trong Hub · Inside the Hub (`project-hub/`)**

| Path | Ở đây có gì · What lives there | Lớp · Class | Ai sửa/duyệt · Who edits/approves | Ngôn ngữ · Language |
|---|---|---|---|---|
| `README.md` | Dự án là gì, ai làm gì, đọc ở đâu · what the project is, who does what, where to read | control | PO/PM | vi |
| `project.md`, `team.md` | Profile, governance; ai giữ role nào · profile, governance; who holds which role | control | PO/PM | en |
| `components.md` | Bản đồ component/ops · component/ops map | control | SA | en |
| `overview/state.md`, `decisions.md`, `traceability.md`, `cost-summary.md`, `member-usage.md` | Việc đang làm, quyết định, truy vết, usage AI · active work, decisions, traceability, AI usage | derived | agent | en (`decisions.md`: vi) |
| `overview/open-items.md` | Việc còn mở, chờ ai · open items and who they wait on | control | role liên quan · relevant role | vi |
| `overview/change-log.md` | Nhật ký mọi thay đổi đã ship · log of every shipped change | living | agent | en |
| `.aidlc/registry.md`, `.aidlc/reservations/<yyyy-mm>.md` | Bộ đếm ID; nhật ký reserve · ID counters; reservation log | control | agent | en |
| `.aidlc/quality-policy.md`, `activation-policy.md` | Chính sách chất lượng/kích hoạt · quality/activation policy | control | PO/PM, SA | en |
| `.aidlc/artifact-index.md`, `.aidlc/derived/context/<ID>.md` | Chỉ mục áp dụng; ngữ cảnh work item · applicability index; work-item context | derived | agent | en |
| `.aidlc/audit/<loại · kind>/<yyyy-mm>/` | Interaction, approval, exception, event, impact, claim, revocation, stage-cost, painpoint | record | agent | en |
| `.aidlc/migrations/` | Archive plan và refresh plan · archive and refresh plans | work record | PO/PM | en |
| `.aidlc/operations/` | Bản ghi install/upgrade/repair · install/upgrade/repair records | work record | agent | en |
| `discovery/` (`items/`, `references/`, `project-charter.md`) | Discovery item, nguồn tri thức, Charter · discovery items, knowledge sources, the Charter | living | PO/PM, BA | vi |
| `project-context/` | Hiện trạng PROD: domain, rule, BPMN, Contract; dựng và cập nhật bằng skill `aidlc-context` · what runs on PROD today: domains, rules, BPMN, Contracts; built and updated with the `aidlc-context` skill, store folder `project-hub/project-context` (§11.9.1) | thuộc skill · the skill's | Tech Lead; SA duyệt Current-State Baseline · SA approves the Current-State Baseline | vi/en |
| `project-context/shared/glossary.md` | Glossary duy nhất của dự án và store · the one glossary of the project and the store | living | BA soạn diff, PO/PM duyệt bằng approval record · BA prepares the diff, PO/PM approves it with an approval record | vi |
| `requirements/` (`prd.md`, `items/`, `business-rules.md`, `system-rules.md`, `process/`, `epics/`, `user-stories/`, `use-case/`, `metric-spec/`, `delivery-plan.md`, `story-map.md`) | Năng lực, requirement, business rule, system rule, quy trình to-be (BPMN, vẽ bằng `aidlc-next`), epic, story, use case, metric · capabilities, requirements, business rules, system rules, the to-be process (BPMN, drawn with `aidlc-next`), epics, stories, use cases, metrics | living | BA/DA → PO/PM; SA xem các dòng SR là ràng buộc hệ thống · SA reviews SR rows that are system constraints | vi |
| `design/` (`adr/`, `mockups/`, `media/`) | Kiến trúc, thiết kế, ADR, mockup · architecture, design, ADRs, mockups | living | SA (UI/UX: Designer) | en (`uiux-spec.md`: vi) |
| `contracts/` | Hợp đồng giao tiếp, mỗi loại một phần · interface contracts, one section per kind | living | SA / Tech Lead | en |
| `delivery/slices/`, `hotfixes/`, `cutovers/`, `data-migrations/` → `<ID>/` | Dossier work item — xem §7 · work-item dossiers — see §7 | work record | Tech Lead | — |
| `delivery/bug/` | Một `BUG-NN.md` mỗi bug, không gate · one `BUG-NN.md` per bug, no gate | work record | Dev (Owner) | vi |
| `activation/` (`mainstream.md`) | Bản ghi kích hoạt/triển khai; con trỏ mainstream · activation/deployment records; the mainstream pointer | record / control (`mainstream.md`) | PO/PM, SRE | en |
| `operations/` | Runbook đã publish · published runbooks | living | Tech Lead / SRE | en |
| `archive/` | Work record đã đóng, living document đã retire · closed work records, retired living documents | — | — | — |

**Tiếng Việt**

Cây có **hai tầng**: những gì một người mở ra để hiểu dự án nằm ở cấp trên; những gì tồn tại để
một luật được áp dụng nằm dưới `.aidlc/`. Cây là **đóng**: một thư mục không có trong spec §10.2 bị
`check` báo `UNDECLARED_FOLDER` kèm đề xuất di chuyển; không gì tự di chuyển khi chưa duyệt. Khi một
path bạn từng biết không còn — vì item đã đóng và di chuyển — thử `archive/<YYYY-MM>/<path cũ>`.
Liên kết không bao giờ được viết lại; ID là tham chiếu bền, path chỉ là nơi nó đang sống (§11.11).

**English**

The tree has **two planes**: what a person opens to understand the project sits at the top level;
what exists so a rule can be applied sits under `.aidlc/`. The tree is **closed**: a folder spec
§10.2 does not draw is reported by `check` as `UNDECLARED_FOLDER` with a proposed move; nothing moves
without approval. When a path you once knew is gone — because its item closed and moved — try
`archive/<YYYY-MM>/<original path>`. Links are never rewritten; the ID is the durable reference, the
path is only where it lives today (§11.11).

---

## 4. Five kinds of document

**Tiếng Việt**

Mọi file AI-DLC ghi vào Hub thuộc đúng một lớp (§10.1) — cột Lớp ở §3; `COVERAGE.md` ghi lớp của
từng template.

- **Record** — bản ghi §15. Viết một lần, không sửa sau khi hoàn tất, không di chuyển; sai thì viết
  record mới có `Supersedes`.
- **Control** — sửa tại chỗ, git giữ lịch sử, không bao giờ archive.
- **Living** — mô tả sản phẩm hiện tại. Hết mô tả gì thì retire: ghi `Freshness: Superseded` và di
  chuyển một lần vào `archive/`.
- **Work record** — sửa tại chỗ khi còn mở; khi đóng di chuyển đúng một lần vào `archive/`.
- **Derived** — agent dựng lại từ nguồn chuẩn; không sửa tay, không là đối tượng approval, không archive.

**English**

Every file AI-DLC writes into the Hub belongs to exactly one class (§10.1) — the Class column in §3;
`COVERAGE.md` records the class of every template.

- **Record** — a §15 record. Written once, never edited after completion, never moved; a correction
  is a new record with `Supersedes`.
- **Control** — edited in place, git holds the history, never archived.
- **Living** — describes the product as it is now. When it stops describing anything it is
  retired: `Freshness: Superseded` is written and it moves once into `archive/`.
- **Work record** — edited in place while open; on close it moves exactly once into `archive/`.
- **Derived** — rebuilt by the agent from canonical inputs; never hand-edited, never an approval
  subject, never archived.

---

## 5. Finding things

| Câu hỏi · Question | Mở cái này · Open this |
|---|---|
| Requirement hiện tại cho X? · Current requirement for X? | `requirements/items/REQ-NN.md`, tra qua `artifact-index.md` · via `artifact-index.md` |
| Story/test nào phủ nó, xong chưa? · Which stories/tests cover it, is it done? | `overview/traceability.md` — requirement → story → AC → test case → evidence → approval |
| Approval cho Y ở đâu? · Where is the approval for Y? | Dòng `Approved:` trong header của Y, trỏ vào `.aidlc/audit/approvals/<yyyy-mm>/` · the `Approved:` line in Y's header, pointing into `.aidlc/audit/approvals/<yyyy-mm>/` |
| Đã quyết gì về Z? · What was decided about Z? | `overview/decisions.md`; `design/adr/` cho kiến trúc · for architecture; `overview/open-items.md` cho việc còn mở · for open items |
| API trả gì cho một màn hình? · What does the API return for a screen? | View model trong `design/uiux-spec.md` bind tới `CTR-NN §<operation>.<field>`; mở phần đó trong `contracts/` · the view model in `design/uiux-spec.md` binds to `CTR-NN §<operation>.<field>`; open that in `contracts/` (§11.3) |
| Mockup, ảnh chụp màn hình? · Mockups, screenshots? | `design/mockups/`, `design/media/`, `operations/media/`, Hotfix `media/`; màn đổi thì · a changed screen gives `SCREENSHOT_STALE` (§11.11) |
| Gate request ở đâu? · Where is a gate request? | `.aidlc/audit/interactions/<yyyy-mm>/` — một loại interaction record · a kind of interaction record (§15) |
| Hệ thống hiện có? · The existing system? | `project-context/index.md` (hoặc `index.html`), rồi trang domain · then the domain page; thấy thiếu ghi một dòng vào · a gap goes as one row in `project-context/issues.md` |
| Runbook vận hành? · The operations runbook? | `operations/` (template `08-publish-handoff/operations-runbook.md`), SRE duyệt · approved by SRE |
| Biên bản nghiệm thu UAT? · UAT acceptance minutes? | `activation/uat/<release>.md` (template `07-baseline-uat/uat-report.md`), PO/PM duyệt · approved by PO/PM (§11.5) |

**Tiếng Việt**

Khi một view thấy nguồn mâu thuẫn, nó nêu finding thay
vì tự chọn một bên (§12.1) — đọc header của các nguồn để biết bên nào hiện hành.

**English**

When a view finds its inputs disagreeing, it reports
a finding instead of picking a side (§12.1) — read the cited sources' headers to see which is current.

---

## 6. Reading a document

**Tiếng Việt**

Mỗi tài liệu chuẩn có **header** và **body** (§10.3). Header là tiêu đề, tóm tắt tối đa năm dòng và các
control field (`ID:`, `Readers:`, `Status:`, `Freshness:`, `Approved:`), dừng trước `## ` đầu tiên;
nội dung chuẩn chỉ sống trong body. **Approval gắn với body** (§5.3): nó đứng vững cho mọi bản sau có body giống hệt
từng byte. Vì vậy agent cập nhật `Status:`, `Approved:`, `Freshness:`, `Verified against:` mà không
làm mất approval. Header nói điều body không nói là một finding — body luôn thắng.

Không tài liệu hay record nào có ngân sách từ. Con số một template nêu là **ngưỡng tách** — tới cỡ đó
thì tách theo ID, miền, nhóm thực thể — và tách giữ nguyên nội dung. Record chỉ mang bộ field của
nó, và trích dẫn chứ không chép nguyên văn.

**English**

Every canonical document has a **header** and a **body** (§10.3). The header is the title, a summary of
at most five lines, and the control fields (`ID:`, `Readers:`, `Status:`, `Freshness:`, `Approved:`),
stopping before the first `## `; normative content lives in the body only.
**Approval binds the body** (§5.3): it stands for every later revision whose body is byte-identical.
That is why the agent updates `Status:`, `Approved:`, `Freshness:`, `Verified against:` without
voiding the approval. A header stating something the body does not is a finding, and the body wins.

No document or record carries a word budget. A figure a template names is a **split trigger** — at
that size, split by ID, domain, or entity group — and splitting keeps the content. A record holds
its field set and nothing else, and cites rather than quotes.

---

## 7. A work item from start to archive

**Tiếng Việt**

Mỗi Slice, Hotfix, cutover hay data migration có một **dossier** ổn định. Slice có tối đa sáu file
và không có `requirements/`, `discovery/`, `drafts/` hay `media/` (§11.4). `test-case.md` dùng một
khung chung cho mọi loại test, không chứa kết quả; kết quả ở `verification.md`.

| File | Gate | Viết cho ai · Written for |
|---|---|---|
| `index.md` | Delivery Scope/Ready | PO/PM, BA — tiếng Việt · in Vietnamese |
| `design.md` | Technical Design | Tech Lead / SA (liên Unit · cross-Unit) |
| `verification.md` | Technical Done | Tech Lead / QA |
| `test-case.md` | Technical Done | QA / Dev / Tech Lead |
| `code.md` | không gate · not gated | agent |
| `work-log.md` | không gate · not gated | agent, theo wave · agent, per wave (§15.2) |

Slice sửa tài liệu BA và artifact chuẩn **tại path Hub**, đặt `Status: In review`, `Approved: —`
tới gate sở hữu; chỉ artifact không phải BA cần claim. Trước khi sửa, đọc hàng đã ship mới nhất
trong `overview/change-log.md` để lấy bản hiện hành của ID BA. Giữ ID không liên quan, không
đụng dossier nguồn và blob đã duyệt. Ảnh chứng minh nằm ở `design/media/`, tên chứa ID work item.
Hotfix giữ ID BA mới/bị ảnh hưởng trong `requirements/`/`discovery/` của dossier, có `Supersedes:`,
không claim, không promote. Hotfix, cutover, data migration giữ `drafts/` (bản copy-on-write không
phải BA, dưới claim) và `media/` riêng (§13.2). Ngữ cảnh work item được dựng lại ở đầu
mỗi giai đoạn và xoá khi dossier vào archive.

Bug ở `delivery/bug/BUG-NN.md`, không phải dossier: không gate, bản fix đi theo work item đang mở,
một Slice khắc phục, hoặc Hotfix (§11.4).

**Sau Technical Done**, agent thêm một hàng vào `overview/change-log.md`: ngày · work item · mô
tả · ID mới · ID bị thay thế và nguồn · tài liệu khác bị ảnh hưởng. Bản hiện hành của một ID BA theo
hàng mới nhất: bản trong dossier Hotfix còn hiện hành tới khi bị thay; hàng của Slice, hoặc không
có hàng, trỏ về file Hub (§13.2). `status` giữ `cost-summary.md` hiện hành, kèm phạm vi, phần loại
trừ và số record; `member-usage.md` nhóm usage theo người/role (§15.2).

Dossier ở nguyên path khi còn mở; `Done`/`Cancelled` chỉ là giá trị của `Status:`. Khi đóng, dossier
di chuyển **đúng một lần** vào `archive/<YYYY-MM>/<path cũ>` theo archive plan PO/PM duyệt — trừ khi
nó còn giữ bản hiện hành của một ID BA thì ở lại `delivery/` (§11.11).


**English**

Each Slice, Hotfix, cutover, or data migration lives in a stable **dossier**. A Slice holds at most
six files (the table above) and has no `requirements/`, `discovery/`, `drafts/`, or `media/`
(§11.4). `test-case.md` uses one common frame for every test type and holds no results; results go
in `verification.md`.

A Slice edits BA and other canonical documents **at their Hub path**, setting `Status: In review`,
`Approved: —` until the owning gate; only non-BA artifacts take a claim. Before editing, resolve the
current version of a BA ID from the newest shipped row of `overview/change-log.md`. Keep
unrelated IDs, and leave source dossiers and approved blobs untouched. Evidence screenshots go to
`design/media/` with the work-item ID in the filename. A Hotfix keeps new and affected BA IDs in its
dossier `requirements/`/`discovery/`, with `Supersedes:`, no claim, no promotion. A Hotfix, cutover,
or data migration keeps `drafts/` (non-BA copy-on-write under claim) and its own `media/` (§13.2).
The context view is rebuilt at each stage entry and deleted when the dossier is archived.

A bug lives at `delivery/bug/BUG-NN.md`, not as a dossier: no gate, its fix riding the open work
item, a remediation Slice, or a Hotfix (§11.4).

**After Technical Done**, the agent adds one row to `overview/change-log.md`: date · work item ·
description · new IDs · replaced IDs with their source · other documents affected. The current
version of a BA ID follows the newest row: a Hotfix dossier copy stays current until replaced; a
Slice row, or no row, resolves to the Hub file (§13.2). `status` keeps `cost-summary.md` current with
coverage, exclusions, and record counts; `member-usage.md` groups usage by person/role (§15.2).

The dossier stays at its path while open; `Done`/`Cancelled` are values of `Status:`. On close it
moves **exactly once** into `archive/<YYYY-MM>/<original path>` under an archive plan PO/PM approves —
unless it still holds the current version of a BA ID, in which case it stays in `delivery/` (§11.11).


---

## 8. IDs

| Prefix | Ý nghĩa · Meaning | Nơi sống · Where it lives |
|---|---|---|
| `REQ-NN` | Requirement | `requirements/items/REQ-NN.md` |
| `BR-NN` | Business rule | dòng trong · a row in `requirements/business-rules.md` |
| `SR-NN` | System rule | khối trong · a block in `requirements/system-rules.md` |
| `EPIC-NN` · `US-NN` · `UC-NN` | Epic · user story · use case | `requirements/epics/`, `user-stories/`, `use-case/` |
| `MET-NN` | Metric spec | `requirements/metric-spec/MET-NN.md` |
| `PRD-NN` | Năng lực sản phẩm · product capability | khối trong · a block in `requirements/prd.md` |
| `OBJ-NN` · `SH-NN` · `DELIVERABLE-NN` | Mục tiêu · bên liên quan · sản phẩm bàn giao · objective · stakeholder unit · deliverable | Charter §2 · §4 · §5 |
| `DISC-NN` | Discovery item | `discovery/items/DISC-NN.md` |
| `ADR-NN` · `NFR-NN` · `CTR-NN` | Architecture decision · NFR · contract | `design/adr/`, `design/nfr.md`, `contracts/` |
| `TC-NN` | Test case | `test-case.md` của work item; kết quả trong · of the work item; its result in `verification.md` |
| `SLICE-NN` · `HOTFIX-NN` | Slice · Hotfix | `delivery/slices/`, `delivery/hotfixes/` |
| `CUTOVER-NN` · `DATA-MIG-NN` | Coordinated cutover · data migration | `delivery/cutovers/`, `delivery/data-migrations/` |
| `BUG-NN` | Bug record | `delivery/bug/BUG-NN.md` |
| `INT-NN` · `APPR-NN` · `EXC-NN` | Interaction (gồm intake change request · incl. change-request intake) · approval · exception | `.aidlc/audit/interactions/`, `approvals/`, `exceptions/` `<yyyy-mm>/` |
| `IMP-NN` · `CLAIM-NN` · `EVT-NN` | Impact · claim · event | `.aidlc/audit/events/<yyyy-mm>/` |
| `PP-NN` | Painpoint | `.aidlc/audit/feedback/<yyyy-mm>/` |
| `OI-NN` | Dòng sổ việc mở · open-items row | `overview/open-items.md` |

**Tiếng Việt**

Một ID được **reserve trước khi được cite**: reserve là một commit riêng vào `registry.md`, đẩy
trước khi file nào nhắc tới ID; thua cuộc đua ghi thì lấy số kế tiếp. **ID đã cite không bao giờ bị
đánh số lại** — hai người trùng số thì người sau lấy số mới (§13.4).

**English**

An ID is **reserved before it is cited**: the reservation is its own commit to `registry.md`,
pushed before any file names the ID; on a lost race, the writer takes the next free number. **A
cited ID is never renumbered** — when two writers publish the same number, the later one takes a
new number (§13.4).

---

## 9. The names Vietnamese readers know

| Tài liệu AI-DLC · AI-DLC document | Tên quen thuộc · Familiar name | Ai ký · Who signs | Ngôn ngữ · Language |
|---|---|---|---|
| `discovery/project-charter.md` | BRD + Project Charter | PO/PM | vi |
| `requirements/use-case/UC-NN.md` | Use Case — ca sử dụng | PO/PM | vi |
| `requirements/items/REQ-NN.md` (tập hợp · as a set) | SRS/FRS — đặc tả yêu cầu | PO/PM, BA | vi |
| `requirements/metric-spec/MET-NN.md` | Đặc tả chỉ số | PO/PM, DA | vi |
| `design/application-design.md`, `design/component-design.md` | Thiết kế cơ sở | SA | en |
| Dossier `design.md` | Thiết kế chi tiết | Tech Lead (SA khi liên Unit · cross-Unit) | en |
| `design/uiux-spec.md` | Đặc tả giao diện | Designer / PO/PM | vi |
| `activation/uat/<release>.md` | Biên bản nghiệm thu | PO/PM | vi |
| `operations/<component>-runbook.md` | Tài liệu vận hành | SRE | en |
| Dossier `test-case.md` · `verification.md` | Test case · kết quả test | Tech Lead / QA | en |

**Tiếng Việt**

"Biên bản nghiệm thu" là chữ của chính spec (§11.5). Các tên còn lại là cách đội CNTT Việt Nam quen
gọi; spec không dùng chúng, nên đừng tìm file tên `SRS.md`. `COVERAGE.md` là nguồn chuẩn cho tên file.

**English**

"Biên bản nghiệm thu" is the spec's own wording (§11.5). The other names are what Vietnamese IT
teams already call that kind of document; the spec does not use them, so do not look for a file
named `SRS.md`. `COVERAGE.md` is the source of truth for filenames.

---

## 10. Situations

**Tiếng Việt**

**Một tài liệu bị sai.** Chưa duyệt thì sửa tại chỗ; đã duyệt thì sửa như §7 rồi qua gate sở hữu.
Sai trong một record đã hoàn tất (§15) thì viết record mới có `Supersedes`. Sửa đúng câu sai ở thì
hiện tại, không kể lại quá trình (§11.11).

**Agent đề xuất archive plan.** Mỗi dòng có ID, path cũ/mới, lý do, người duyệt (PO/PM cho dossier;
thẩm quyền sở hữu cho living document bị retire). Không gì di chuyển tới khi bạn duyệt một lượt; một
commit áp dụng toàn bộ, chỉ di chuyển nguyên vẹn. Dòng đã đóng của `open-items.md` rời đi ngay trong
commit đóng, không qua archive plan (§11.11).

**Một claim đang giữ file bạn cần.** Bạn thấy `held by {work item}`. Mọi việc khác vẫn chạy; chỉ file
đó chờ được giải phóng qua promote hoặc huỷ work item giữ nó. Claim là lease có hạn: hết hạn mà chưa
gia hạn thì agent kế tiếp chứng minh việc hết hạn, kiểm tra việc chưa promote, ghi sự kiện khôi phục,
rồi gia hạn cho cùng chủ, bàn giao đã duyệt, hoặc giải phóng theo chính sách dự án (§13.2, §13.5).

**Auditor hỏi bằng chứng nghiệm thu.** Chỉ biên bản UAT `activation/uat/<release>.md` và dòng `Approved:` của
nó, dẫn tới `.aidlc/audit/approvals/<yyyy-mm>/`; với một release cụ thể, thêm `activation/mainstream.md`
và activation event nó trỏ tới. Auditor không cần quyền ghi (§8.2, §8.4).

**AI-DLC làm bạn mất thời gian.** Nói "ghi painpoint". Agent soạn record `PP-NN` tại
`.aidlc/audit/feedback/<yyyy-mm>/` từ đúng việc vừa xảy ra — đoạn quy tắc liên quan, chuyện gì xảy
ra, chi phí đo được (lượt thừa, artifact sai, người phải can thiệp) — cho bạn xem rồi mới ghi. Không
gì bị chặn, không gì tự gửi đi; chỉ khi bạn yêu cầu và duyệt đúng nội dung, record mới được gửi lên
kho AI-DLC dưới dạng issue (§15.1).

**English**

**A document is wrong.** Not yet approved: correct it in place; approved: edit it as §7 describes,
then the owning gate. A wrong statement in a completed record (§15) gets a new record with
`Supersedes`. Correct the sentence in the present tense; do not narrate over it (§11.11).

**The agent proposes an archive plan.** Each row carries an ID, from/to paths, a reason, and an
approver (PO/PM for dossiers; the owning authority for a retired living document). Nothing moves
until you approve it in one pass; one commit applies it, and everything moves intact. Closed rows of
`open-items.md` leave in the commit that closes them, not through the plan (§11.11).

**A claim holds a file you need.** You see `held by {work item}`. Everything else continues; only
that file waits until the holding work item promotes or cancels. A claim is a time-bound lease: if
it expires unrenewed, the next agent proves the expiry, checks for unpromoted work, records a
recovery event, then renews it for the same owner, performs an approved handoff, or releases it per
project policy (§13.2, §13.5).

**An auditor asks for acceptance evidence.** Point them at the UAT report `activation/uat/<release>.md` and its
`Approved:` line, which leads into `.aidlc/audit/approvals/<yyyy-mm>/`; for a specific release, add
`activation/mainstream.md` and the activation event it points to. An auditor needs no write access
(§8.2, §8.4).

**AI-DLC cost you time.** Say "record this as a painpoint". The agent drafts a `PP-NN` record under
`.aidlc/audit/feedback/<yyyy-mm>/` from what just happened — the rule involved, what happened, and
the measured cost (extra turns, a wrong artifact, a person who had to step in) — shows it, then
writes it. Nothing blocks and nothing is sent by itself; only when you ask, and approve the exact
text, does it go to the AI-DLC repository as an issue (§15.1).

---

## 11. Upgrading the package

**Tiếng Việt**

Nâng cấp package chạy qua `aidlc-bootstrap`: lập plan → bạn duyệt → áp dụng, và gỡ các file package
đã bị thay thế. Nâng cấp **không bao giờ** viết lại, gộp, hay tách một tài liệu Hub — approval gắn
với body (§5.3) và claim giữ nguyên một file (§13.2). Không bao giờ: sửa record đã hoàn tất, đánh số
lại ID, viết lại liên kết, hay đổi ngôn ngữ của một body đang có.

**English**

A package upgrade runs through `aidlc-bootstrap`: plan → you approve → apply, removing superseded
package files. An upgrade **never** rewrites, merges, or splits a Hub document — an approval binds a
body (§5.3) and a claim holds one whole file (§13.2). Never: edit a completed record, renumber an ID,
rewrite a link, or change the language of an existing body.

---

## 12. Where to go next

Mọi đường dẫn nằm trong gói đã cài, gốc `.aidlc-pkg/` · Every path is inside the installed package,
rooted at `.aidlc-pkg/`:

| Path | Có gì · What it is |
|---|---|
| `core/spec/AI-DLC-spec.md` | Luật đầy đủ; spec thắng sổ tay · the full rule set; the spec wins over this handbook |
| `core/guide/status-by-role.md` | Khuôn báo cáo của `status` · the shape of every `status` report |
| `core/guide/writing-style.md` | Cách viết tài liệu Hub · how Hub documents are written |
| `core/bootstrap/bootstrap.md` | Cài đặt, nâng cấp, sửa chữa · install, upgrade, repair |
| `core/templates/` | Mọi template; `_meta/COVERAGE.md` là danh mục · every template; `_meta/COVERAGE.md` is the catalogue |
| `core/reference/` | Tài liệu mẫu đã điền trên dự án hư cấu; không bao giờ là nguồn trích dẫn · filled examples on an invented project; never a source to cite |
| `core/registry/intents.json` | ID và alias của các intent; skill trả lời từng intent nằm ở `intent_mappings` của adapter manifest · intent IDs and aliases; the skill for each is in the adapter manifest's `intent_mappings` |
