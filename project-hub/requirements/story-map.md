# Story Map: Hành trình đặt món & trải nghiệm SOL × Texas Roadhouse Landmark 81

> Bản đồ câu chuyện người dùng (Story Map) bao phủ toàn bộ hành trình khách hàng trên Mini Zalo App từ khám phá thực đơn, tùy chỉnh món ăn, quản lý giỏ hàng, chọn chi nhánh SOL Landmark 81, thanh toán đến nhận thông báo hội viên và ưu đãi khai trương. Đang ở trạng thái Draft (S5) chờ PO/PM phê duyệt.

- **ID:** STORY-MAP
- **Type:** story-map
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S5 Stories / Conceptual Design
- **Status:** Draft
- **Freshness:** Current
- **Parents:** DISC-01 @ draft · PRD-01 @ draft
- **Supersedes:** —
- **Decisions:** INT-0001
- **Verified against:** pending first hub commit
- **Approved:** —

## Backbone and slices

| Hoạt động → | Khám phá thực đơn | Tùy chỉnh món ăn | Tìm kiếm & Giỏ hàng | Chọn chi nhánh SOL | Thanh toán & Đặt hàng | Hội viên & Ưu đãi |
|---|---|---|---|---|---|---|
| **Release 1 (MVP — Local-First / Khai trương L81)** | `US-001` (Duyệt thực đơn & lọc 8 danh mục) | `US-002` (Chọn độ chín steak & 2 món ăn kèm) | `US-003` (Tìm kiếm món & quản lý giỏ hàng / ghi chú) | `US-004` (Chọn Texas Roadhouse L81 & chi nhánh SOL lân cận) | `US-005` (Đặt hàng & chọn thanh toán tại quầy / ZaloPay UI) | `US-006` (Xem thông báo khai trương & thẻ giới thiệu Hội viên SOL) |
| **Release 2 (Tích hợp Backend & ZaloPay thật)** | Đồng bộ thực đơn & bảng giá VNĐ chính thức qua API (`OI-0002`, `OI-0003`) | Ràng buộc tồn kho món ăn kèm theo ca phục vụ (`OI-0003`) | Đồng bộ giỏ hàng & lịch sử đơn hàng theo Zalo User ID (`OI-0003`) | Tự động sắp xếp khoảng cách GPS & khung giờ nhận bàn theo chi nhánh (`OI-0003`) | Ký `mac` trên backend & đối soát giao dịch ZaloPay thật (`OI-0003`, `OI-0004`) | Tích điểm & đổi ưu đãi Hội viên SOL liên chuỗi (`OI-0003`, `OI-0005`) |

## Notes

- **Phụ thuộc dữ liệu & bảng giá (`OI-0002`):** `US-001`, `US-002` và `US-005` hiện hiển thị giá VNĐ công bố Landmark 81 cho 5 nhóm món chính (`Hand-Cut Sirloin 6oz`, `Cowboy Cut Bone-In Ribeye`, `Fall-Off-The-Bone Ribs Half/Full Slab`, `Sirloin* & Ribs Combo`) và giá tham khảo từ Global Menu cho các món còn lại. Cần PO/PM chốt bảng giá chính thức trước khi phát hành chính thức.
- **Phụ thuộc Backend & ZaloPay (`OI-0003`):** `US-005` ở MVP hỗ trợ chọn phương thức thanh toán và xác nhận đơn cục bộ; thanh toán ZaloPay thật yêu cầu backend cấp chữ ký `mac` (`ADR-002`) và cấu hình `API_SERVER`, `API_TOKEN`.
- **Phụ thuộc phát hành Mini App (`OI-0004`):** Quy trình kiểm thử thiết bị thật trên Zalo iOS/Android và triển khai `zmp deploy` phụ thuộc vào việc cấp Zalo Mini App ID thật.
- **Phụ thuộc Context Store (`OI-0005`):** Sau lần triển khai PROD đầu tiên, các luồng đã duyệt trong `US-001`..`US-006` sẽ được đồng bộ vào project context store.
- **Liên kết kiểm thử:** `US-001` → `TC-001`, `US-002` → `TC-002`, `US-003` → `TC-003`, `US-004` → `TC-004`, `US-005` → `TC-005` & `TC-006`, `US-006` → `TC-005` & `TC-006`.
