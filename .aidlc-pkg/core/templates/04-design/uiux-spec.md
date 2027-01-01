# UI/UX Spec — {{product / surface}}

<!-- Applicability: Triggered by UI scope (spec §11.3, §11.6). The single source of truth for a
     product's UI/UX: sitemap, flows, screens, view models, interaction & accessibility, and a
     lite form for a small change — replacing the former uiux-spec + user-flows + view-model +
     design-lite templates (spec §11.11 merge rule: one authority approves all of them and a
     reader reads them together). Pairs with `mockups/*.html`. Approved at the UI/UX Design gate
     (Designer or PO/PM per project, §4.3). Class: Living. Language: vi. Lives
     at `design/uiux-spec.md`.

     This spec says what is approved. A screen as it runs on PROD today is a store wireframe
     (`WF-nn`, project context store): cite it for current behaviour, never restate it (spec
     §11.9.1, §13.4). -->

> {{Summary, at most five lines: what this spec covers, whether this revision is a full dossier
> or a Lite form entry for one change, where it stands, what happens next and who acts.}}

- **ID:** {{UIUX-SPEC}}
- **Type:** uiux-spec
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{frontend}} · S7 Product / UI/UX Design
- **Status:** {{Draft | In review | Approved | Done}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{US-07 @ APPR-00 · design-tokens @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-00x}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-00 · YYYY-MM-DD · or —}}

## Design System position

<!-- The first thing the UI/UX authority reads (spec §6.2). One line when tokens are consumed or
     extended from the baseline. When they are forked, or project-owned against a declared
     baseline, this section names the divergence and its reason — approving a divergence is fine;
     discovering it later in a token table is what this section exists to prevent. -->

- **Baseline:** {{`acme-ds@2.1.0` · none}}
- **Token relationship:** {{consumed · extended · forked · project-owned}} — see `design-tokens.md` § Token source
- **Divergence to approve:** {{— · or: forked `color.brand.*` because the product ships under a partner brand}}

## Sitemap

```text
Home
  ├─ Orders
  │   └─ New order
  └─ Account
```

## Flows

<!-- One flow per journey a person can name — "xem hoa hồng", "đặt lệnh". The business process
     behind it — who does which step, in which order, across which systems and parties — is the L1
     BPMN file in `requirements/process/`, approved at Requirements (spec §11.2). Name that file in
     the `Quy trình` row and never redraw or restate the process here, as Mermaid or SVG. What a
     flow adds is the screens: the route between them (the Mermaid diagram, screens only), what the
     person does and sees on each, and the navigation. Each row of the main flow names, in
     `Bước BPMN`, the element of the L1 file it realises, in double quotes, exactly as labelled
     there. A flow with no business process behind it (settings, pure navigation) writes `—`. -->

### Flow: {{Xem hoa hồng}}

```mermaid
flowchart LR
  Home --> Commission[Màn hình hoa hồng]
  Commission -->|chọn kỳ| Commission
  Commission -->|chạm một dòng| Detail[Chi tiết hoa hồng]
  Commission -->|chưa có dữ liệu| Empty[Trạng thái rỗng]
```

| | |
|---|---|
| **Use case** | {{UC-NN for the selected use-case path, or named user-story flow (§13.4)}} |
| **Quy trình** | {{`requirements/process/xem-hoa-hong.bpmn` · hoặc —}} |
| **Tác nhân** | {{Sales partner đã đăng nhập}} |
| **Tiền điều kiện** | {{đã ký hợp đồng Partner · có ít nhất một kỳ hoa hồng được chốt}} |
| **Hậu điều kiện** | {{người dùng thấy số hoa hồng của kỳ đã chọn, kèm nhãn tạm tính khi kỳ chưa chốt}} |
| **Stories** | {{US-55 c1, c11 · REQ-057}} |

**Luồng chính**

| STT | Bước BPMN | Thực hiện bởi | Hành động | Hệ thống hiển thị | Màn hình |
|---|---|---|---|---|---|
| 1 | {{"Xem hoa hồng theo kỳ"}} | {{Người dùng}} | {{chạm mục Hoa hồng trên Home}} | {{danh sách kỳ, mặc định kỳ gần nhất}} | {{Màn hình hoa hồng}} |
| 2 | {{"Xem hoa hồng theo kỳ"}} | {{Người dùng}} | {{chọn kỳ khác}} | {{số liệu của kỳ đã chọn}} | {{Màn hình hoa hồng}} |
| 3 | {{"Xem chi tiết hoa hồng"}} | {{Người dùng}} | {{chạm một dòng}} | {{chi tiết theo từng khách hàng}} | {{Chi tiết hoa hồng}} |

**Luồng thay thế và ngoại lệ**

| STT | Điều kiện | Hành động | Hệ thống hiển thị | Màn hình |
|---|---|---|---|---|
| 2a | {{kỳ chưa chốt}} | {{chọn kỳ đang chạy}} | {{banner "tạm tính" trên cả màn danh sách và màn chi tiết}} | {{cả hai}} |
| 2b | {{chưa có dữ liệu}} | {{—}} | {{trạng thái rỗng, kèm câu giải thích, không phải màn trắng}} | {{Màn hình hoa hồng}} |
| 2c | {{gọi API lỗi}} | {{—}} | {{thông báo lỗi và nút thử lại; phần còn lại của màn vẫn hiển thị}} | {{Màn hình hoa hồng}} |

**Điều hướng**

| Từ màn hình | Hành động | Đến màn hình | Điều kiện |
|---|---|---|---|
| {{Home}} | {{chạm Hoa hồng}} | {{Màn hình hoa hồng}} | {{—}} |
| {{Màn hình hoa hồng}} | {{chạm một dòng}} | {{Chi tiết hoa hồng}} | {{dòng có dữ liệu}} |
| {{Chi tiết hoa hồng}} | {{back}} | {{Màn hình hoa hồng}} | {{—}} |

### Flow: {{tên luồng tiếp theo}}

{{lặp lại — một sơ đồ màn hình, một bảng use case, một bảng điều hướng cho mỗi luồng}}

## Screens

<!-- One block per screen named in a flow above. The two-column table is what a BA fills; the field
     table is what a developer and a tester read. A screen is addressed by its heading here — no
     separate screen-ID registry, because the flow already names it and a second identifier is a
     second thing to keep in step. Every rule this screen obeys is written as text; the mockup and
     the screenshot illustrate it and never replace it (spec §11.11). -->

### Screen: {{Màn hình hoa hồng}}

| Hạng mục | Nội dung |
|---|---|
| **Mục đích** | {{xem hoa hồng theo kỳ}} |
| **Vào từ** | {{Home · deep link từ thông báo}} |
| **Ra** | {{Chi tiết hoa hồng · back về Home}} |
| **Mockup** | `design/mockups/{{commission.html}}` |
| **Ảnh chụp** | `design/media/{{commission-2026-09-20.png}}` · {{chụp từ UAT · SHA · 2026-09-20}} |
| **Mô tả ảnh** | {{màn hoa hồng với bộ chọn kỳ, tổng hoa hồng và danh sách theo khách hàng}} |
| **Trạng thái** | {{`loading` · `empty` — chưa có kỳ nào · `error` — API lỗi · `success`}} |
| **Ràng buộc nội dung** | {{số tiền làm tròn đến đồng · kỳ chưa chốt luôn kèm nhãn tạm tính}} |
| **Không hiển thị** | {{dữ liệu của partner khác · số liệu nội bộ chưa duyệt}} |
| **Stories** | {{US-55 c1, c11}} |
| **Bind dữ liệu** | {{xem § View models — mỗi trường trỏ tới một field của `CTR-NN`}} |

| STT | Trường / nút | Mô tả | Bắt buộc | Ràng buộc hợp lệ | Ví dụ |
|---|---|---|---|---|---|
| 1 | {{Bộ chọn kỳ}} | {{kỳ hoa hồng đang xem}} | {{có}} | {{chỉ kỳ đã phát sinh dữ liệu}} | {{Tháng 08/2026}} |
| 2 | {{Tổng hoa hồng}} | {{tổng của kỳ đã chọn}} | {{có}} | {{chỉ đọc · kèm nhãn tạm tính khi kỳ chưa chốt}} | {{12.450.000 đ (tạm tính)}} |
| 3 | {{Danh sách theo khách hàng}} | {{một dòng mỗi khách hàng}} | {{không}} | {{rỗng thì hiện trạng thái rỗng}} | {{Nguyễn Văn A — 1.200.000 đ}} |

### Screen: {{màn hình tiếp theo}}

{{lặp lại — một bảng hạng mục và một bảng trường cho mỗi màn hình}}

## View models

<!-- Per-screen data binding at the component level (MVVM) — each element bound to `CTR-NN
     §{{operation}}.{{field}}`, or `local` for state the screen owns. Never bind an entity: a
     screen receives a payload from a contract operation, not a table from the data model — the
     contract's own field table carries the entity mapping (§11.11 rule 7). Keep consistent with the Screens
     above. -->

### View model: Commission screen

**Bindings**

<!-- <operation> is what the contract calls it: an RPC method, a section number, or a method and path — greppable in the contract as written (§11.3). -->
| UI element | Bound to | Format | Editable |
|---|---|---|---|
| Period selector | local | enum of closed periods | yes |
| Total commission | CTR-01 §GetCommissionSummary.total_amount | currency, VND | no |
| Provisional badge | CTR-01 §GetCommissionSummary.period_status | shown when value is `OPEN` | no |
| Customer row — name | CTR-01 §GetCommissionSummary.customers[].name | text | no |
| Customer row — amount | CTR-01 §GetCommissionSummary.customers[].amount | currency, VND | no |
| Customer row — name (REST, numbered sections) | CTR-02 §4.3.items[].customerName | text | no |
| Customer row — name (REST, endpoint headings) | CTR-02 §GET /customers.items[].customerName | text | no |

**Layout sketch:** {{reference design/mockups/commission.html; keep consistent with the Screens section}}

## Mockups and screenshots

<!-- What a BA, a user, or an approver opens to see the screen (spec §11.11). A mockup is what the
     screen will look like: one HTML file per screen under `design/mockups/`, built from the design
     tokens so it moves when they do. A screenshot is what the built product did look like at one
     revision, under `design/media/`, and it never carries a rule that is not also written above:
     no real customer data, a text alternative on every image, and a replacement rather than an
     annotation when the screen changes. -->

- **Prototype:** {{design/mockups/index.html · since {{2026-07-30}} · or: none}} — mockups with
  navigation; approved with this specification; a code prototype is linked from the dossier's
  code.md instead (§11.11)

| Screen | Mockup | Screenshot of the build | Captured from | Text alternative |
|---|---|---|---|---|
| {{New order}} | `design/mockups/new-order.html` | `design/media/new-order-{{2026-09-20}}.png` | {{UAT · SHA · 2026-09-20}} | {{order ticket with account picker, side toggle, quantity, and the review button}} |

<!-- Raster rule (spec §11.11): a screenshot is at most 300 KB, PNG or WebP, at most 1440 px wide,
     one per screen per release, replaced on change; whether the project keeps them under Git LFS
     is stated in `project.md`. -->

## Interaction & accessibility

<!-- EMBEDDED per §11.8. Keyboard, focus, ARIA, WCAG AA, error announcement. -->

- **Keyboard:** {{full tab order; Enter submits review; Esc cancels}}
- **Focus:** {{focus moves to the first invalid field on error}}
- **ARIA / roles:** {{form fields labelled; side toggle is a radiogroup}}
- **WCAG AA:** {{contrast ≥ 4.5:1 (see design-tokens); target size ≥ 44 px}}
- **Error announcement:** {{margin rejection announced via aria-live=assertive}}

## Lite form

<!-- The screen × story matrix is rebuilt into `traceability.md` from the Flow/Screen `Stories:`
     lines above and is never authored (§12.1). For a small change, do not redraft this whole
     document. Claim it and, for a Slice, edit
     in place at its canonical Hub path with Status: In review and Approved: —; other work types
     use dossier drafts (spec §13.2). Fill only the changed sections, retaining unrelated content. -->

- **Applies when:** {{a small, self-contained UI change — e.g. add a button, change a label,
  adjust a state — that does not add a screen or flow, does not touch accessibility semantics, and
  is not consumed by another Unit.}}
- **Fill only:** {{the changed Screen / Flow / View model entry, plus Interaction & accessibility
  if behavior changed.}}
- **Escalate to a full update instead when:** {{the change adds a screen or flow — fill Sitemap,
  Flows, and Screens in full; or the change is shared by multiple Units or published externally —
  treat as a standalone full update, not a Lite entry.}}
- **This revision:** {{Lite — {{screen / change}} · or: Full}}
