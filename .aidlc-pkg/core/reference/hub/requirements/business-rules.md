# Business Rules — Tích Sản

> Một file quy tắc của dự án Tích Sản: khi nào kỳ chạy, có mua một phần không, phí tính ra sao, huỷ
> có hiệu lực từ lúc nào. Đang chờ duyệt: BR-03 còn mở vì hai nguồn mâu thuẫn. Việc
> tiếp theo: PO chốt biểu phí nào là nguồn đúng cho chứng chỉ quỹ.

- **Type:** business-rules
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** In review
- **Freshness:** Current
- **Parents:** PRD-02 @ APPR-07
- **Supersedes:** —
- **Decisions:** ADR-003
- **Verified against:** 4c1e9b7
- **Approved:** —

## Rules

| ID | Topic | Rule | Change | Source |
|---|---|---|---|---|
| BR-01 | Lịch kỳ | Mỗi kỳ chạy vào ngày làm việc đầu tiên của sàn tính từ ngày khách chọn (1–28) trong tháng. | new | KB-02 *Điều khoản sản phẩm Tích Sản v1.2* mục 3.2 · lịch phiên do `aps-core-trading` công bố, dự án này chỉ đọc |
| BR-02 | Đặt lệnh | Một kỳ chỉ đặt lệnh cho đủ số tiền khách đã đăng ký, không bao giờ mua một phần. | new | KB-02 mục 4.1 · INT-021 (PO xác nhận 2026-03-04) |
| BR-05 | Đặt lệnh | Khối lượng của lệnh là số tiền của kỳ chia giá tham chiếu, làm tròn xuống theo bước khối lượng của rổ, và phần tiền dư ở lại tiểu khoản tiền, không cộng dồn sang kỳ sau. | new | KB-02 mục 3.5 · bảng bước khối lượng do `aps-core-trading` công bố, dự án này áp dụng |
| BR-03 | Phí | Phí giao dịch chứng chỉ quỹ mua qua Tích Sản chưa chốt: biểu phí công bố ghi 0,15 % giá trị khớp, phụ lục hợp đồng mở tài khoản ghi 0,12 %. | new | KB-05 *Biểu phí dịch vụ* bản 2026-01-02 (0,15 %) · KB-07 *Phụ lục hợp đồng mở tài khoản* bản 2025-11-20 (0,12 %) — hai nguồn không thống nhất; phí do `aps-core-trading` tính, dự án này chỉ hiển thị |
| BR-04 | Huỷ và tạm dừng | Huỷ hoặc tạm dừng kế hoạch có hiệu lực từ kỳ kế tiếp, và lệnh đã sinh của kỳ trong ngày vẫn chạy. | new | KB-02 mục 5.3 · INT-021 |

Cách hệ thống xử lý một kỳ khi đến ngày trích (kế hoạch tạm dừng thì không sinh lệnh; số dư không
đủ thì bỏ kỳ, ghi trạng thái, báo khách; còn lại thì sinh một lệnh) là các nhánh, nên không nằm
trong BR-02 hay BR-04: chúng là quy tắc hệ thống `SR-01` trong `requirements/system-rules.md`, có
`Implements: BR-02 · BR-04`, và REQ-04 dẫn `SR-01` theo ID.

## Open items

- Open — pending PO/PM: BR-03 — chốt biểu phí nào là nguồn đúng cho chứng chỉ quỹ mua qua Tích Sản,
  và hiệu lực từ ngày nào. Không tự chọn bản mới hơn: phụ lục hợp đồng là cam kết với từng khách,
  biểu phí là công bố chung, và không nguồn nào nói nguồn kia thay thế mình. Chặn phần hiển thị phí
  dự kiến trên màn hình xác nhận kế hoạch.
- Open — pending BA: BR-05 — bước khối lượng lấy từ bảng công bố của core-trading tại thời điểm
  nào trong ngày; bảng có thể đổi trong phiên.
