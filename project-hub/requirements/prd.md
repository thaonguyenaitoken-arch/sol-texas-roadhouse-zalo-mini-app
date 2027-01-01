# PRD — Sense Of Life (SOL) × Texas Roadhouse Landmark 81 Mini Zalo App

> Tài liệu đặc tả năng lực sản phẩm (PRD) cho Mini Zalo App **Sense Of Life (SOL) × Texas Roadhouse Landmark 81**, định nghĩa 5 khối năng lực (`PRD-01`..`PRD-05`) bám sát mục tiêu trong Project Charter (`DISC-01`). Hiện ở trạng thái `Draft` tại giai đoạn S4 Requirements Analysis. Bước tiếp theo: `PO/PM` chốt các điểm mở về bảng giá (`OI-0002`), quy tắc tùy chọn món (`BR-04`, `BR-09`) và phê duyệt tại cổng Requirements.

- **ID:** PRD-01
- **Type:** prd
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** Draft
- **Freshness:** Current
- **Parents:** DISC-01 @ draft
- **Supersedes:** —
- **Decisions:** INT-0001 · ADR-001 · ADR-002
- **Verified against:** pending first hub commit
- **Approved:** —

## Narrative

Mini Zalo App **SOL × Texas Roadhouse Landmark 81** giải quyết bài toán tiếp cận thực đơn chuẩn Mỹ và đặt món nhanh không cần cài ứng dụng riêng nêu tại `DISC-01` §1 cho thực khách dùng Zalo (`PERSONA-01`) và khách hàng thân thiết của hệ sinh thái ẩm thực Sense Of Life tại Landmark 81 (`PERSONA-02`). Sản phẩm chuyển tải trực quan thực đơn 8 danh mục, cấu hình độ chín steak cùng món ăn kèm có tính giá VNĐ tức thì (`OBJ-01`), đồng thời kết nối nhận diện với các nhà hàng cùng hệ thống SOL trong tòa nhà Landmark 81 (`OBJ-03`).

Về lộ trình phân phối, sản phẩm ưu tiên kiến trúc local-first (`ADR-001`) ở Phase 1 (Release 1 — MVP Khai trương) để đảm bảo người dùng luôn xem được thực đơn, lưu giỏ hàng và đặt món thanh toán tại nhà hàng ngay cả khi backend từ xa chưa sẵn sàng. Các năng lực phụ thuộc hạ tầng máy chủ gồm đồng bộ dữ liệu qua API, ký xác thực `mac` cho giao dịch ZaloPay thật (`ADR-002`, `OI-0003`, `OI-0004`) và tích điểm Hội viên SOL liên chuỗi (`OI-0005`) được hoạch định rõ theo ranh giới an toàn giữa Phase 1 và Phase 2 (`OBJ-02`).

## Capabilities

### PRD-01 · Khám phá thực đơn 8 danh mục & Tùy chỉnh món chuẩn Texas Roadhouse

- **Là gì:** Năng lực hiển thị banner tiêu điểm khai trương, duyệt danh sách 14 món ăn qua 8 danh mục chuẩn Global Menu (`Khai vị`, `Steak Mỹ`, `Sườn Nướng`, `Combos`, `Burgers`, `Cá Hồi`, `Bánh Mì & Side`, `Tráng miệng & Đồ uống`) với bộ ảnh đóng gói sẵn và tùy chỉnh chi tiết biến thể món (5 mức độ chín steak, lựa chọn món ăn kèm Made-From-Scratch, sốt BBQ, mức đá) kèm tính toán giá đơn vị tức thì và cơ chế fallback dữ liệu cục bộ (`US-001`, `US-002`).
- **Dành cho ai:** `PERSONA-01` · `PERSONA-02` (trong `DISC-01` §1)
- **Giai đoạn:** Phase 1 (Release 1 — MVP Khai trương Landmark 81; cập nhật bảng giá chính thức theo `OI-0002`)
- **Giá trị:** Giúp thực khách hiểu rõ khẩu phần, ưu đãi khai trương và phụ thu của từng cấu hình món trước khi gọi, rút ngắn thời gian chọn món và đảm bảo ứng dụng không bao giờ trắng trang khi mất kết nối API (`OBJ-01`, `OBJ-02`).
- **Quy tắc nghiệp vụ:** `BR-01` · `BR-02` · `BR-03` · `BR-04` · `BR-05` · `BR-06`
- **Thành công đo được:** Chỉ số độ phủ `100%` bảng giá VNĐ chính thức sau khi đóng `OI-0002` và đạt kiểm thử chấp nhận `TC-001`, `TC-002`, `TC-005` tại `DISC-01` §3.
- **Độ ưu tiên:** Must

### PRD-02 · Tìm kiếm món, Quản lý giỏ hàng & Chọn điểm phục vụ SOL Landmark 81

- **Là gì:** Năng lực tra cứu nhanh món ăn theo từ khóa, thêm/sửa/xóa và gộp dòng món trùng tùy chọn trong giỏ hàng lưu bền vững trên thiết bị, nhập ghi chú yêu cầu phục vụ, chọn khung giờ nhận và chọn điểm phục vụ trong 4 nhà hàng thuộc hệ sinh thái SOL tại Landmark 81 có sắp xếp theo khoảng cách địa lý (`US-003`, `US-004`).
- **Dành cho ai:** `PERSONA-01` · `PERSONA-02` (trong `DISC-01` §1)
- **Giai đoạn:** Phase 1 (Release 1 — MVP Khai trương Landmark 81)
- **Giá trị:** Giữ nguyên giỏ hàng của thực khách qua các phiên mở lại Zalo, truyền đạt chính xác ghi chú khẩu vị và dẫn hướng thuận tiện tới Texas Roadhouse (Gian B1-39) cũng như các nhà hàng SOL cùng tòa nhà (`OBJ-01`, `OBJ-02`, `OBJ-03`).
- **Quy tắc nghiệp vụ:** `BR-07` · `BR-08` · `BR-09` · `BR-10`
- **Thành công đo được:** Đạt kiểm thử chấp nhận `TC-003` và `TC-004` tại `DISC-01` §3; tỷ lệ chuyển đổi giỏ hàng `Open — pending PO/PM`.
- **Độ ưu tiên:** Must

### PRD-03 · Đặt hàng & Thanh toán đa phương thức an toàn (Tại nhà hàng / ZaloPay)

- **Là gì:** Năng lực tổng kết số lượng cùng tổng tiền đơn hàng, cho phép thực khách chọn thanh toán tại nhà hàng (tiền mặt / thẻ) hoặc thanh toán điện tử qua ZaloPay / QR và xác nhận đặt hàng tuân thủ ranh giới bảo mật không giữ khóa ký `mac` ở client (`US-005`).
- **Dành cho ai:** `PERSONA-01` (trong `DISC-01` §1)
- **Giai đoạn:** Phase 1 cho luồng xác nhận đơn và thanh toán tại nhà hàng; kích hoạt giao dịch ZaloPay thật ngay khi hoàn tất backend ký `mac` (`OI-0003`) và cấp Zalo Mini App ID (`OI-0004`)
- **Giá trị:** Hoàn tất hành trình đặt món minh bạch, bảo vệ thực khách và đơn vị vận hành khỏi lỗi giao dịch chưa xác thực hoặc thông tin tài khoản mẫu (`OBJ-02`).
- **Quy tắc nghiệp vụ:** `BR-08` · `BR-11` · `BR-12`
- **Thành công đo được:** Đạt kiểm thử ranh giới thanh toán và giao diện thiết bị thật `TC-005`, `TC-006` tại `DISC-01` §3; tỷ lệ hoàn tất đơn hàng `Open — pending PO/PM`.
- **Độ ưu tiên:** Must

### PRD-04 · Truyền thông Khai trương & Hiện diện Hội viên Sense Of Life (SOL)

- **Là gì:** Năng lực hiển thị trung tâm thông báo khai trương (`22/12/2026`), chương trình ưu đãi Combo cùng bánh mì bơ quế miễn phí, thẻ giới thiệu chương trình Hội viên Sense Of Life liên chuỗi 5 thương hiệu và thông tin vận hành chuẩn của nhà hàng (địa chỉ Gian B1-39 Landmark 81, hotline `0888 153 689`, giờ mở cửa `10:00 – 22:00`) (`US-006`).
- **Dành cho ai:** `PERSONA-02` · `PERSONA-01` (trong `DISC-01` §1)
- **Giai đoạn:** Phase 1 (Release 1 — MVP Khai trương Landmark 81)
- **Giá trị:** Tăng độ nhận diện sự kiện khai trương Texas Roadhouse đầu tiên tại Việt Nam và kết nối thực khách vào hệ sinh thái ẩm thực SOL ngay trong ứng dụng (`OBJ-03`).
- **Quy tắc nghiệp vụ:** `BR-02` · `BR-06` · `BR-13`
- **Thành công đo được:** Đạt kiểm thử fallback thông báo và hiển thị hồ sơ trên thiết bị thật `TC-005`, `TC-006` tại `DISC-01` §3.
- **Độ ưu tiên:** Should

### PRD-05 · Đồng bộ Backend API, Giải mã Token Zalo & Tích điểm Hội viên SOL liên chuỗi

- **Là gì:** Năng lực đồng bộ thực đơn, bảng giá, lịch sử đơn hàng và thông báo từ backend từ xa (`API_SERVER` / `API_TOKEN`), giải mã token vị trí và số điện thoại người dùng Zalo trên máy chủ, vận hành cổng thanh toán ZaloPay có đối soát và kích hoạt tích điểm / tra cứu hạng thẻ Hội viên SOL thực tế.
- **Dành cho ai:** `PERSONA-02` · `PERSONA-01` (trong `DISC-01` §1)
- **Giai đoạn:** Phase 2 — đã chốt lộ trình sau MVP; chi tiết hợp đồng API và công thức tích điểm chờ đóng `OI-0003`, `OI-0004`, `OI-0005`
- **Giá trị:** Chuyển đổi Mini App từ kênh đặt món local-first dịp khai trương sang nền tảng chăm sóc hội viên và vận hành đơn hàng đa chi nhánh khép kín cho SOL (`OBJ-02`, `OBJ-03`).
- **Quy tắc nghiệp vụ:** `BR-12` · `BR-13`
- **Thành công đo được:** Open — pending PO/PM (xác định sau khi đóng `OI-0003` và `OI-0005`).
- **Độ ưu tiên:** Could

## Out of scope

- Cổng quản trị nội dung (CMS) cho phép nhân viên thêm, sửa, xóa món ăn hoặc chỉnh giá trực tiếp ngay trên giao diện Mini Zalo App.
- Kết nối trực tiếp vào máy in nhiệt tại bếp, màn hình điều phối bếp (KDS) hoặc sơ đồ giữ bàn theo thời gian thực tại nhà hàng.
- Điều phối đội ngũ giao hàng chặng cuối ngoài phạm vi phục vụ của cụm nhà hàng SOL tại Landmark 81.
- Nghiệp vụ hoàn tiền tự động, chia tách hóa đơn nhiều người trả và phát hành hóa đơn GTGT (VAT) điện tử trực tiếp trên Mini Zalo App.
