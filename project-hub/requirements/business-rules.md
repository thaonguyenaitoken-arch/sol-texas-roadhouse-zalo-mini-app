# Business Rules — Sense Of Life (SOL) × Texas Roadhouse Landmark 81 Mini Zalo App

> Tập hợp quy tắc nghiệp vụ cấp dự án cho Mini Zalo App **Sense Of Life (SOL) × Texas Roadhouse Landmark 81**, bao phủ niêm yết thực đơn, tùy chọn độ chín steak và món ăn kèm, tính giá khuyến mãi và phụ thu, giỏ hàng, khung giờ phục vụ, thanh toán và phạm vi Hội viên SOL. Hiện ở trạng thái `Draft` (S4): `BR-04` và `BR-09` đang ghi nhận mâu thuẫn nguồn cần chốt, còn bảng giá chính thức chờ đóng `OI-0002`. Bước tiếp theo: `PO/PM` xác nhận các mục mở trước cổng Requirements.

- **ID:** BR-01
- **Type:** business-rules
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** Draft
- **Freshness:** Current
- **Parents:** PRD-01 @ draft
- **Supersedes:** —
- **Decisions:** INT-0001 · ADR-001 · ADR-002
- **Verified against:** pending first hub commit
- **Approved:** —

## Rules

| ID | Topic | Rule | Change | Source |
|---|---|---|---|---|
| BR-01 | Thực đơn và niêm yết giá | Thực đơn Texas Roadhouse Landmark 81 phân nhóm món ăn theo 8 danh mục chuẩn Global Menu và niêm yết toàn bộ đơn giá bằng đồng Việt Nam (VNĐ), phân biệt rõ món đã có giá Landmark 81 công bố với món đang dùng giá tham khảo từ Global Menu. | new | `src/data/texasRoadhouseData.ts` (8 danh mục, 14 món) · `project-hub/overview/open-items.md` (`OI-0002`, owner: PO/PM) |
| BR-02 | Thực đơn và niêm yết giá | Món bánh mì nướng tươi dùng kèm bơ quế mật ong và đậu phộng rang tại bàn có đơn giá 0 đồng và phục vụ miễn phí không giới hạn cho thực khách tại nhà hàng. | new | `src/data/texasRoadhouseData.ts` (mục bánh mì nướng bơ quế mật ong, banner và thông báo khai trương · owner: Công ty Cổ phần Sense Of Life) |
| BR-03 | Tùy chỉnh món ăn | Mỗi suất Steak bò Mỹ cắt tay hoặc Combo có Steak phải gắn với một trong 5 mức độ chín gồm Rare, Medium Rare (mức khuyên dùng mặc định), Medium, Medium Well hoặc Well Done mà không làm thay đổi giá món. | new | `src/data/texasRoadhouseData.ts` (nhóm tùy chọn độ chín steak) · `docs/aidlc/inception/requirements.md` mục 2.1 |
| BR-04 | Tùy chỉnh món ăn | Quy tắc giới hạn số lượng món ăn kèm trên mỗi suất Steak, Sườn nướng hoặc Combo chưa chốt: mô tả thực đơn quy định chọn 2 món ăn kèm tiêu chuẩn cho mỗi suất, trong khi giao diện chọn món hiện cho phép chọn từ 0 đến toàn bộ danh sách món ăn kèm. | new | `src/data/texasRoadhouseData.ts` (nhãn chọn 2 món ăn kèm) · `docs/aidlc/inception/requirements.md` mục 2.1 · `src/components/product/multiple-option-picker.tsx` — hai nguồn chưa thống nhất ràng buộc số lượng |
| BR-05 | Phụ thu và khuyến mãi | Thực khách chọn món ăn kèm Mac & Cheese chịu khoản phụ thu cố định 25.000 đồng trên mỗi suất, và chọn thêm sốt BBQ đậm vị cho món sườn chịu khoản phụ thu cố định 15.000 đồng trên mỗi suất. | new | `src/data/texasRoadhouseData.ts` (phụ thu tùy chọn món ăn kèm và sốt BBQ) · chờ PO/PM xác nhận chính thức cùng bảng giá tại `OI-0002` |
| BR-06 | Phụ thu và khuyến mãi | Mức giảm giá theo tỷ lệ phần trăm của chương trình khuyến mãi (như ưu đãi khai trương giảm 10 % cho món Sirloin* & Ribs Texas Size Combo từ 525.000 đồng còn 472.500 đồng) chỉ trừ trên giá gốc của món chính trước khi cộng các khoản phụ thu cố định của tùy chọn đi kèm. | new | `src/data/texasRoadhouseData.ts` (ưu đãi khai trương giảm 10 % Combo) · quy tắc tính giá đơn vị hiện hành trong `src/utils/product.ts` |
| BR-07 | Giỏ hàng và đơn hàng | Các lần chọn thêm cùng một món ăn có tập tùy chọn độ chín, sốt, mức đá và danh sách món ăn kèm trùng khớp hoàn toàn (không phân biệt thứ tự chọn món ăn kèm) phải gộp thành một dòng mặt hàng duy nhất với số lượng cộng dồn trong giỏ hàng. | new | Quy tắc đối chiếu cấu hình món hiện hành trong `src/utils/product.ts` · `docs/aidlc/inception/requirements.md` mục 2.3 |
| BR-08 | Giỏ hàng và đơn hàng | Thực khách chỉ được gửi yêu cầu đặt hàng khi giỏ hàng có tối thiểu 1 mặt hàng với số lượng lớn hơn 0. | new | Ràng buộc đặt hàng hiện hành trong `src/pages/cart/preview.tsx` |
| BR-09 | Chi nhánh và thời gian phục vụ | Khung giờ nhận món hợp lệ trong ngày chưa chốt: hồ sơ vận hành nhà hàng công bố giờ mở cửa từ 10:00 đến 22:00 hằng ngày (Thứ 2 đến Chủ Nhật), trong khi bộ chọn thời gian nhận hàng hiện mở các mốc 30 phút từ 07:00 đến 24:00 trong 5 ngày liên tiếp. | new | `src/data/texasRoadhouseData.ts` (`10:00 – 22:00`) · `docs/aidlc/inception/requirements.md` mục 1 (`10:00 – 22:00`) · `src/pages/cart/time-picker.tsx` (`07:00 – 24:00`) — hai nguồn không thống nhất |
| BR-10 | Chi nhánh và thời gian phục vụ | Danh sách điểm phục vụ trên ứng dụng chỉ bao gồm nhà hàng flagship Texas Roadhouse Landmark 81 (Gian B1-39) và các nhà hàng cùng hệ sinh thái Sense Of Life trong tổ hợp Landmark 81, sắp xếp ưu tiên theo khoảng cách địa lý tăng dần tính từ vị trí thực khách. | new | `src/data/texasRoadhouseData.ts` (4 điểm phục vụ SOL tại Landmark 81) · `docs/aidlc/inception/requirements.md` mục 2.2 |
| BR-11 | Thanh toán và đối soát | Đơn hàng chỉ chấp nhận một trong hai hình thức thanh toán là thanh toán trực tiếp tại nhà hàng (bằng tiền mặt hoặc thẻ) hoặc thanh toán điện tử qua ZaloPay / chuyển khoản QR. | new | `src/data/texasRoadhouseData.ts` (danh mục phương thức thanh toán) · `docs/aidlc/inception/requirements.md` mục 2.3 |
| BR-12 | Thanh toán và đối soát | Mọi giao dịch thanh toán trực tuyến qua cổng ZaloPay bắt buộc phải mang chữ ký xác thực hợp lệ do hệ thống máy chủ của đơn vị vận hành cấp phát cho đúng số tiền đơn hàng, tuyệt đối không sử dụng chữ ký rỗng hoặc hiển thị tài khoản ngân hàng mẫu trên giao diện thanh toán. | new | `project-hub/overview/open-items.md` (`OI-0003`) · `ADR-002` · `src/pages/cart/transfer.tsx` |
| BR-13 | Hội viên Sense Of Life | Chương trình Hội viên Sense Of Life liên kết phạm vi nhận diện và tích điểm chung trên chuỗi 5 thương hiệu nhà hàng do SOL vận hành tại Landmark 81 gồm Texas Roadhouse, Kohaku Sashimi & Yakiniku, Machida Shoten, S79 Teppanyaki và Miwaku. | new | `src/data/texasRoadhouseData.ts` (thông báo hệ sinh thái SOL) · `src/pages/profile.tsx` |

Cơ chế tự động chuyển sang đọc bộ dữ liệu mẫu cục bộ khi thiếu cấu hình máy chủ hoặc khi kết nối mạng lỗi (`ADR-001`, `OI-0003`), cơ chế lưu giỏ hàng vào bộ nhớ trình duyệt và luồng truyền chữ ký giao dịch giữa client với backend (`ADR-002`) là các cơ chế kỹ thuật hệ thống nên thuộc phạm vi thiết kế kiến trúc / quy tắc hệ thống (`SR-NN`), không ghi thành dòng `BR-NN` tại bảng trên.

## Open items

- Open — pending PO/PM: `BR-01`, `BR-05` — cung cấp bảng giá VNĐ chính thức của Texas Roadhouse Landmark 81 để thay thế 7 món đang gắn nhãn `[Giá tham khảo từ global-menu]` (`Dallas Filet* 6oz`, `Porterhouse T-Bone* 23oz`, `Chicken Critters® & Ribs Combo`, `Cactus Blossom®`, `Bacon Cheeseburger*`, `Grilled Salmon*`, `Granny's Apple Classic`) và xác nhận chính thức mức phụ thu `Mac & Cheese` (`25.000đ`), `Thêm sốt BBQ đậm vị` (`15.000đ`) theo `OI-0002`.
- Open — pending PO/PM: `BR-04` — chốt quy tắc chọn món ăn kèm cho Steak, Sườn nướng và Combo: bắt buộc khách chọn đúng 2 món ăn kèm hay cho phép chọn 0–2 món, và có mở tùy chọn gọi thêm món ăn kèm thứ 3 tính phí riêng hay không.
- Open — pending PO/PM: `BR-06` — xác nhận thời hạn áp dụng chương trình ưu đãi khai trương giảm `10%` trên món `Sirloin* & Ribs (Texas Size Combo)` và điều kiện áp dụng đồng thời với ưu đãi Hội viên SOL.
- Open — pending PO/PM: `BR-09` — chốt khung giờ nhận món hợp lệ trên bộ chọn thời gian phải giới hạn trong giờ mở cửa `10:00 – 22:00` (kèm giờ nhận đơn cuối trước khi đóng bếp, ví dụ `21:30`) thay vì khung `07:00 – 24:00` hiện tại, cũng như số ngày cho phép đặt trước tối đa.
- Open — pending PO/PM & Tech Lead: `BR-11`, `BR-12` — xác nhận có duy trì hình thức chuyển khoản QR ngân hàng thủ công song song với cổng ZaloPay hay không; nếu có, cung cấp thông tin tài khoản thụ hưởng chính thức của Công ty Cổ phần Sense Of Life để thay thế dữ liệu mẫu trong giao diện giỏ hàng, đồng thời hoàn tất endpoint ký `mac` trên backend (`OI-0003`, `OI-0004`).
- Open — pending PO/PM: `BR-13` — cung cấp thể lệ tích điểm (tỷ lệ quy đổi doanh thu sang điểm, hạng thẻ, thời hạn điểm và quy tắc tiêu điểm liên chuỗi SOL) trước khi triển khai Phase 2 (`OI-0003`, `OI-0005`).
