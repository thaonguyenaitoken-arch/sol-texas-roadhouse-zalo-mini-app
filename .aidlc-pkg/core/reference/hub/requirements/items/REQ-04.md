# REQ-04 · Sinh lệnh mua định kỳ theo kế hoạch Tích Sản

> Yêu cầu này nói hệ thống phải tự sinh lệnh mua cho từng kỳ của kế hoạch Tích Sản mà khách hàng
> đã kích hoạt. Đã được PO duyệt ngày 2026-03-11. Việc tiếp theo: SA hoàn tất `design/data-model.md`
> và đội Tích Sản mở work item SLICE-07 để hiện thực.

- **ID:** REQ-04
- **Type:** requirement
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** Approved
- **Freshness:** Current
- **Parents:** PRD-02 @ APPR-07
- **Business rule:** BR-01 · BR-02 · BR-04 · BR-05 · SR-01
- **Used by:** US-09 · US-10
- **Supersedes:** —
- **Decisions:** ADR-003, INT-021
- **Verified against:** 4c1e9b7
- **Approved:** APPR-14 · 2026-03-11

## Glossary

Không có: mọi thuật ngữ của yêu cầu này đã có trong glossary dự án.

## Description (Statement)

Hệ thống phải tự động sinh một lệnh mua cho mỗi kỳ của kế hoạch Tích Sản đang ở trạng thái Active,
vào ngày trích tiền của kỳ đó, cho đúng rổ quỹ và đúng số tiền khách hàng đã đăng ký, mà không cần
khách hàng thao tác lại.

## Rationale

Giá trị bán hàng của Tích Sản là khách đăng ký một lần rồi thôi: nếu mỗi kỳ vẫn phải bấm xác nhận
thì sản phẩm không khác một lệnh mua thường.

## Priority

Must

## Input data

- Kế hoạch Tích Sản (trạng thái, ngày trích, số tiền, rổ quỹ) — kế hoạch khách đã đăng ký — bắt buộc.
- Lịch ngày làm việc — lịch giao dịch của công ty — bắt buộc.
- Số dư tiểu khoản tiền tại ngày trích — hệ thống tiểu khoản — bắt buộc.

## Exception / Override

- Không có ghi đè thủ công: không ai sinh hoặc sửa lệnh của một kỳ ngoài kế hoạch đã đăng ký.

## UI/UX requirements

không có: việc sinh lệnh chạy ở nền, không có màn hình.

## Acceptance criteria (embedded, measurable)

| ID | Given | When | Then | Type | Rules applied |
|---|---|---|---|---|---|
| AC-01 | Kế hoạch Active, ngày trích là ngày 15, số tiền 2.000.000 VND, tiểu khoản tiền đủ số dư | Đến ngày trích và đó là ngày làm việc | Hệ thống sinh đúng 1 lệnh mua cho kỳ đó trong vòng 10 phút kể từ 09:15, và không sinh lệnh thứ hai cho cùng kỳ dù tác vụ chạy lại | Happy path | BR-02 · SR-01 |
| AC-02 | Ngày trích của kỳ rơi vào ngày nghỉ | Đến ngày đó | Kỳ chạy vào ngày làm việc kế tiếp và bản ghi kỳ mang lý do dời | Edge case | BR-01 |
| AC-03 | Tiểu khoản tiền không đủ cho toàn bộ số tiền của kỳ | Đến ngày trích | Hệ thống bỏ qua kỳ, ghi kỳ là bỏ qua vì không đủ tiền, gửi thông báo cho khách trong ngày, và không mua một phần | Negative | BR-02 · SR-01 |
| AC-04 | Lệnh của kỳ hôm nay đã sinh lúc 09:16 | Khách huỷ kế hoạch lúc 10:00 | Lệnh đã sinh vẫn chạy và việc huỷ có hiệu lực từ kỳ kế tiếp | Edge case | BR-04 |
| AC-05 | Kế hoạch đang tạm dừng | Đến ngày trích | Không lệnh nào được sinh và kỳ được ghi là bỏ qua vì kế hoạch đang tạm dừng | Data variation | BR-04 · SR-01 |

## Source

- `knowledge-sources.md` KB-02 — *Điều khoản sản phẩm Tích Sản v1.2*, mục 3.1 và 3.4.
- `project-context/shared/glossary.md` — thuật ngữ `kế hoạch tích sản`, `kỳ trích`.

## Open items

- Open — pending PO/PM: khách có được đổi ngày trích của kế hoạch đang chạy không, và nếu được thì
  đổi có hiệu lực từ kỳ nào. Điều khoản sản phẩm v1.2 không nói.
