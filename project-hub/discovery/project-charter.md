# Project Charter — Sense Of Life (SOL) × Texas Roadhouse Landmark 81 Mini Zalo App

> Tài liệu hoạch định nghiệp vụ cấp dự án cho Mini Zalo App **Sense Of Life (SOL) × Texas Roadhouse Landmark 81**, xác lập tầm nhìn, mục tiêu, bên liên quan, phạm vi deliverable và sổ rủi ro cho toàn bộ Hub. Hiện ở trạng thái `Draft` tại giai đoạn S4 Requirements Analysis. Bước tiếp theo: `PO/PM` rà soát, chốt bảng giá chính thức (`OI-0002`) và phê duyệt tại cổng Requirements.

- **ID:** DISC-01
- **Type:** project-charter
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** Draft
- **Freshness:** Current
- **Parents:** —
- **Supersedes:** —
- **Decisions:** INT-0001 · ADR-001 · ADR-002
- **Verified against:** pending first hub commit
- **Approved:** —

## 1. Vision

**Problem statement · Vấn đề:** Nhà hàng flagship **Texas Roadhouse Landmark 81** (Gian B1-39, Tầng B1, Landmark 81, 772 Điện Biên Phủ, P. Thạnh Mỹ Tây, TP. HCM) khai trương ngày `22/12/2026` dưới sự vận hành của **Công ty Cổ phần Sense Of Life (SOL)**. Thực khách ghé Landmark 81 cần xem nhanh thực đơn 8 danh mục chuẩn `texasroadhouse.com/global-menu` bằng tiếng Việt kèm giá VNĐ, chọn đúng độ chín steak và 2 món ăn kèm mà không phải cài đặt ứng dụng riêng ngoài Zalo.

**Outcome — the "why" · Kết quả mong đợi:** Hình thành kênh đặt món và tra cứu hệ sinh thái nhà hàng SOL trực tiếp trên Zalo Mini App, hoạt động ổn định ngay cả khi chưa kết nối backend nhờ cơ chế seed data local-first (`ADR-001`) và đảm bảo an toàn giao dịch ZaloPay qua ranh giới ký `mac` trên backend (`ADR-002`).

**Target users · Người dùng mục tiêu:** Primary: PERSONA-01 · Secondary: PERSONA-02.

### PERSONA-01 · Thực khách Texas Roadhouse Landmark 81 trên Zalo

- **Bối cảnh:** Khách cá nhân, gia đình hoặc nhóm bạn đến tổ hợp Landmark 81 (TP. HCM), dùng Zalo trên iOS hoặc Android để xem thực đơn và đặt món tại nhà hàng hoặc nhận món tại điểm hẹn.
- **Mục tiêu:** Duyệt nhanh thực đơn 8 danh mục (Steak bò Mỹ USDA Choice cắt tay, sườn nướng Fall-Off-The-Bone Ribs, Texas Size Combos), tùy chỉnh độ chín steak, chọn 2 món ăn kèm, ghi chú khẩu vị và chọn phương thức thanh toán.
- **Nỗi đau:** Thực đơn steak kiểu Mỹ có nhiều mức độ chín (`Rare`..`Well Done`) và lựa chọn món ăn kèm có phụ thu dễ gây nhầm giá; việc tải thêm ứng dụng di động riêng làm giảm tỷ lệ đặt món.
- **Thành công:** Chọn xong món đúng khẩu vị, thấy ngay giá VNĐ sau khuyến mãi và phụ thu, lưu giỏ hàng ổn định và hoàn tất đặt hàng ngay trong Zalo.
- **Mức độ am hiểu công nghệ:** Open — pending BA

### PERSONA-02 · Khách hàng hệ sinh thái ẩm thực Sense Of Life (SOL)

- **Bối cảnh:** Thực khách thường xuyên dùng bữa tại chuỗi nhà hàng thuộc SOL trong tòa nhà Landmark 81 (Texas Roadhouse B1-39, Kohaku Sashimi & Yakiniku B1-29.30, Machida Shoten Ramen B1, S79 Japanese Teppanyaki Tầng 79 và Miwaku).
- **Mục tiêu:** Cập nhật ưu đãi khai trương, tra cứu nhanh vị trí gian hàng kèm hotline đặt bàn theo khoảng cách gần nhất tại Landmark 81, và theo dõi quyền lợi Hội viên SOL.
- **Nỗi đau:** Thông tin ưu đãi, khung giờ phục vụ và địa chỉ từng nhà hàng SOL trong tổ hợp Landmark 81 nằm rải rác ở nhiều kênh truyền thông.
- **Thành công:** Nắm bắt kịp thời ưu đãi khai trương (như giảm `10%` món `Sirloin* & Ribs Combo`), chọn đúng điểm phục vụ SOL tại Landmark 81 và sẵn sàng kết nối thẻ Hội viên SOL ở giai đoạn tích hợp backend.
- **Mức độ am hiểu công nghệ:** Open — pending BA

## 2. Strategic objectives

| ID | Objective · Mục tiêu | Why it matters · Vì sao quan trọng | Owner · Chủ sở hữu |
|---|---|---|---|
| OBJ-01 | Số hóa trải nghiệm duyệt thực đơn 8 danh mục chuẩn Global Menu và tùy chỉnh món (độ chín steak, 2 món ăn kèm, sốt BBQ, mức đá) bằng tiếng Việt trên Zalo Mini App cho Texas Roadhouse Landmark 81. | Giúp `PERSONA-01` hiểu rõ thành phần món, ưu đãi khai trương và phụ thu VNĐ trước khi gọi món, giảm tải tư vấn thủ công tại nhà hàng. | PO/PM |
| OBJ-02 | Chuẩn hóa luồng giỏ hàng, chọn điểm nhận tại cụm Landmark 81 và thanh toán theo kiến trúc local-first (`ADR-001`) kết hợp ranh giới ký `mac` ZaloPay ở backend (`ADR-002`). | Đảm bảo ứng dụng chạy ổn định dịp khai trương ngay khi chưa có `API_SERVER` (`OI-0003`) và loại bỏ rủi ro lộ khóa bí mật thanh toán trên client. | PO/PM |
| OBJ-03 | Kết nối truyền thông khai trương và hiện diện của chuỗi nhà hàng hệ sinh thái SOL tại Landmark 81 trên cùng một Mini Zalo App. | Gia tăng nhận diện chéo giữa Texas Roadhouse và các thương hiệu SOL lân cận cho `PERSONA-02`, tạo nền tảng cho chương trình Hội viên SOL liên chuỗi. | PO/PM |

**Non-goals · Ngoài mục tiêu** — điều dự án cố ý không theo đuổi:

- Không thay thế phần mềm POS, hệ thống điều phối bếp (KDS) hoặc hệ thống quản lý sơ đồ bàn nội bộ tại nhà hàng.
- Không vận hành mạng lưới tài xế giao đồ ăn độc lập ngoài cụm điểm phục vụ thuộc hệ sinh thái SOL tại Landmark 81.
- Không xử lý lưu trữ khóa bí mật merchant hoặc tự ký xác thực giao dịch ZaloPay trên client Mini App (`ADR-002`).

## 3. Success criteria

| Metric · Chỉ số | Baseline · Mức nền | Target · Mục tiêu | How measured · Cách đo | Owner · Chủ sở hữu |
|---|---|---|---|---|
| Tỷ lệ phủ bảng giá VNĐ chính thức của Texas Roadhouse Landmark 81 trên thực đơn ứng dụng | 5/14 món có giá Landmark 81 công bố, 1 món miễn phí `0đ`, 1 món đồ uống `65.000đ`, 7/14 món đang gắn nhãn `[Giá tham khảo từ global-menu]` (`src/data/texasRoadhouseData.ts`) | 100% món hiển thị bảng giá VNĐ chính thức sau khi đóng `OI-0002` | Đối chiếu dữ liệu thực đơn trên ứng dụng với bảng giá chính thức lưu tại `project-hub/knowledge-source/` (`OI-0002`) | PO/PM |
| Mức độ sẵn sàng chất lượng trên thiết bị di động Zalo (Acceptance & Human QA) | Bản mẫu MVP chạy trên môi trường phát triển local | Đạt toàn bộ `TC-001`..`TC-006` và vượt qua kiểm thử thiết bị thật trên Zalo iOS & Android (`project.md`) | Báo cáo thực thi `discovery/test-cases-plan.md` và biên bản Human QA | QA |
| Tỷ lệ chuyển đổi đặt món thành công và tần suất quay lại của thực khách trên Mini Zalo App | Open — pending PO/PM | Open — pending PO/PM | Open — pending PO/PM (hiện chưa phân công vai trò DA/BI theo `team.md`) | PO/PM |

**Milestones · Các mốc**

| Milestone · Mốc | Target date · Ngày mục tiêu | Exit criteria · Tiêu chí đạt |
|---|---|---|
| Khai trương nhà hàng flagship Texas Roadhouse Landmark 81 | 2026-12-22 | Nhà hàng mở cửa đón khách tại Gian B1-39, Tầng B1, Landmark 81 (`10:00 – 22:00`, theo `RESTAURANT_INFO.openingDate`). |
| Cổng phê duyệt Yêu cầu (Requirements Gate — S4/S5) | Open — pending PO/PM | `PO/PM` phê duyệt `DISC-01`, `PRD-01`, `BR-01`, `US-001`..`US-006` và chốt quy tắc mở (`BR-04`, `BR-09`, `OI-0002`). |
| Phát hành Release 1 (MVP Local-First trên Zalo Mini App) | Open — pending PO/PM | Đóng `OI-0002` và `OI-0004`, loại bỏ dữ liệu ngân hàng demo, đạt Human QA trên iOS & Android (`TC-001`..`TC-006`) và chạy `zmp deploy`. |
| Phát hành Release 2 (Backend API, ZaloPay `mac` thật & Hội viên SOL) | Open — pending PO/PM | Đóng `OI-0003` và `OI-0005`, vận hành endpoint ký `mac` ZaloPay trên backend (`ADR-002`) và xây dựng `project-hub/project-context/`. |

## 4. Stakeholders

**A. Stakeholder inventory · Kiểm kê**

| ID | Department / Org · Đơn vị | Role in this project · Vai trò | Power (L/M/H) | Interest (L/M/H) | Engagement strategy · Chiến lược | Channel · Kênh |
|---|---|---|---|---|---|---|
| SH-01 | Công ty Cổ phần Sense Of Life (SOL) | Đơn vị chủ quản vận hành Texas Roadhouse Việt Nam và hệ sinh thái nhà hàng SOL tại Landmark 81 (`src/data/texasRoadhouseData.ts`, `project.md`); cung cấp bảng giá chính thức (`OI-0002`) và chính sách Hội viên SOL | Open — pending PO/PM | Open — pending PO/PM | Open — pending PO/PM | Open — pending PO/PM |
| SH-02 | Đội dự án Mini Zalo App (`thaonguyenaitoken-arch`) | Toàn quyền quyết định và thực thi `solo` các vai trò `PO/PM · SA (Project) · Tech Lead · Designer · BA · Dev · QA · DevOps / SRE` theo `team.md` và `INT-0001` | H | H | Quản lý chặt — trực tiếp phê duyệt phạm vi, UI/UX, kiến trúc, UAT và phát hành (`INT-0001`) | Project Hub & Git review (`INT-0001`) |
| SH-03 | Open — pending PO/PM · Bộ phận vận hành nhà hàng Texas Roadhouse Landmark 81 (Gian B1-39) | Tiếp nhận thực khách, xác nhận món, khung giờ phục vụ `10:00 – 22:00` và thanh toán tại nhà hàng (`src/data/texasRoadhouseData.ts`) | Open — pending PO/PM | Open — pending PO/PM | Open — pending PO/PM | Open — pending PO/PM |
| SH-04 | Open — pending PO/PM · Nền tảng Zalo Mini App & Cổng thanh toán ZaloPay | Đối tác nền tảng cấp Mini App ID, kiểm duyệt phát hành `zmp deploy` (`OI-0004`) và cổng thanh toán `createOrder` (`OI-0003`) | Open — pending PO/PM | Open — pending PO/PM | Open — pending PO/PM | Cổng `mini.zalo.me` (`OI-0004`) |

**B. Power / Interest grid · Lưới Power / Interest**

```text
            HIGH INTEREST
                  ↑
   Keep           |   Manage
   informed       |   closely
   (—)            |   (SH-02)
                  |
LOW POWER ────────┼──────── HIGH POWER
                  |
   Monitor        |   Keep
   (minimum       |   satisfied
    effort) (—)   |   (—)
                  |
                  ↓
           LOW INTEREST
```

Chưa xếp: `SH-01`, `SH-03`, `SH-04` (chờ `PO/PM` xác nhận mức Power / Interest từ thực tế tổ chức).

**C. Engagement plan · Kế hoạch gắn kết**

| Round · Vòng | Stakeholders to engage · Bên liên quan | Format · Hình thức | Goal · Điều cần chốt | Estimated time · Thời lượng |
|---|---|---|---|---|
| 1 | SH-02, SH-01 | Rà soát bảng giá & chính sách nghiệp vụ (`OI-0002`) | Chốt bảng giá VNĐ chính thức Landmark 81, ảnh món gốc, giới hạn 2 món ăn kèm (`BR-04`) và khung giờ nhận món (`BR-09`) | Open — pending PO/PM |
| 2 | SH-02, SH-04 | Cấu hình kỹ thuật & cổng nền tảng (`OI-0003`, `OI-0004`) | Đăng ký Zalo Mini App ID trên `mini.zalo.me`, kết nối backend `API_SERVER` và endpoint ký `mac` ZaloPay | Open — pending PO/PM |
| 3 | SH-02, SH-03 | Kiểm thử thiết bị thật & nghiệm thu UAT (`TC-001`..`TC-006`) | Xác nhận hiển thị iOS/Android, quy trình thanh toán tại nhà hàng và phê duyệt kích hoạt PROD | Open — pending PO/PM |

## 5. Deliverables

### DELIVERABLE-01 · Trải nghiệm Thực đơn số & Tùy chỉnh món Texas Roadhouse Landmark 81

- **Scope · Phạm vi:** Cung cấp trang chủ banner khai trương, danh mục 8 nhóm thực đơn chuẩn Global Menu, bộ tùy chỉnh độ chín steak, sốt BBQ, mức đá và 2 món ăn kèm kèm tính toán giá VNĐ tức thì với cơ chế seed data local-first.
- **Delivers on · Phục vụ:** `OBJ-01`, `OBJ-02` (§2) và chỉ số độ phủ bảng giá chính thức cùng chất lượng kiểm thử `TC-001`, `TC-002`, `TC-005` (§3).
- **Capabilities · Năng lực:** [PRD-01](../requirements/prd.md)
- **Priority · Ưu tiên:** Must

### DELIVERABLE-02 · Giỏ hàng, Điểm phục vụ SOL Landmark 81 & Đặt hàng đa phương thức

- **Scope · Phạm vi:** Hỗ trợ tìm kiếm món theo từ khóa, quản lý giỏ hàng lưu cục bộ, ghi chú đơn hàng, chọn điểm nhận trong 4 nhà hàng thuộc hệ sinh thái SOL tại Landmark 81 theo khoảng cách địa lý và chọn phương thức thanh toán an toàn.
- **Delivers on · Phục vụ:** `OBJ-01`, `OBJ-02`, `OBJ-03` (§2) và chỉ số sẵn sàng chất lượng `TC-003`, `TC-004`, `TC-006` (§3).
- **Capabilities · Năng lực:** [PRD-02](../requirements/prd.md) · [PRD-03](../requirements/prd.md)
- **Priority · Ưu tiên:** Must

### DELIVERABLE-03 · Truyền thông Khai trương, Hiện diện Hội viên SOL & Kết nối Backend

- **Scope · Phạm vi:** Hiển thị thông báo khai trương, ưu đãi Combo, thông tin thẻ Hội viên SOL và địa chỉ/hotline nhà hàng ở MVP, đồng thời mở đường tích hợp đồng bộ dữ liệu thực đơn, đơn hàng và ký `mac` ZaloPay từ backend ở giai đoạn kế tiếp.
- **Delivers on · Phục vụ:** `OBJ-02`, `OBJ-03` (§2) và lộ trình đóng `OI-0003`, `OI-0004`, `OI-0005` (§3).
- **Capabilities · Năng lực:** [PRD-04](../requirements/prd.md) · [PRD-05](../requirements/prd.md)
- **Priority · Ưu tiên:** Should

## 6. Scope-in

| In scope (Deliverable) · Trong phạm vi |
|---|
| DELIVERABLE-01 · Trải nghiệm Thực đơn số & Tùy chỉnh món Texas Roadhouse Landmark 81 |
| DELIVERABLE-02 · Giỏ hàng, Điểm phục vụ SOL Landmark 81 & Đặt hàng đa phương thức |
| DELIVERABLE-03 · Truyền thông Khai trương, Hiện diện Hội viên SOL & Kết nối Backend |

## 7. Scope-out

- Hệ thống quản trị thực đơn trực tiếp (CMS back-office) dành cho nhân viên vận hành chỉnh sửa món ngay trong giao diện Mini Zalo App.
- Tích hợp phần cứng máy in bếp, màn hình bếp (KDS), sơ đồ đặt chỗ ngồi theo bàn thời gian thực và đối soát ca thu ngân POS tại quầy.
- Dịch vụ điều phối tài xế giao hàng tận nơi ngoài phạm vi cụm nhà hàng SOL tại Landmark 81.

**Deferred · Hoãn lại** — đã cân nhắc, chưa làm ở Release 1 (MVP):

| Deliverable / area · Khu vực | Reason deferred · Lý do hoãn | Revisit at · Xem lại khi |
|---|---|---|
| Đăng ký thẻ, tích điểm, phân hạng và đổi ưu đãi Hội viên SOL thời gian thực | Chưa có đặc tả tỷ lệ tích điểm từ `SH-01` và chưa cấu hình backend lưu hồ sơ hội viên (`OI-0003`, `OI-0005`); hiện giữ ở mức hiển thị giới thiệu và phản hồi `useToBeImplemented` | Release 2 · sau khi đóng `OI-0003` và `OI-0005` |
| Quản lý lịch sử đơn hàng, đánh giá sau bữa ăn và đồng bộ giỏ hàng đa thiết bị theo tài khoản Zalo | Phụ thuộc backend lưu trữ đơn hàng và xác thực token người dùng Zalo (`OI-0003`) | Release 2 · sau khi đóng `OI-0003` |
| Thông báo đẩy qua Zalo Official Account (Zalo OA) và xuất hóa đơn GTGT (VAT) điện tử | Cần Zalo Mini App ID thật liên kết Zalo OA (`OI-0004`) và quy trình kế toán từ `SH-01` | Open — pending PO/PM |

## 8. Risks & assumptions

| ID | Risk / obligation · Rủi ro / nghĩa vụ | Type · Loại (Risk/Compliance) | Likelihood · Khả năng (L/M/H) | Impact · Tác động (L/M/H) | Mitigation · Biện pháp giảm thiểu | Owner · Người phụ trách | Status · Trạng thái |
|---|---|---|---|---|---|---|---|
| RISK-01 | 7/14 món trong `src/data/texasRoadhouseData.ts` đang hiển thị `[Giá tham khảo từ global-menu]` thay vì bảng giá VNĐ chính thức tại Landmark 81 (`OI-0002`), gây rủi ro sai lệch giá niêm yết với hóa đơn thực tế tại nhà hàng. | Compliance | Open — pending PO/PM | Open — pending PO/PM | Thu thập bảng giá VNĐ và ảnh món chính thức từ đơn vị vận hành để cập nhật toàn bộ trước khi phát hành PROD theo `OI-0002`. | PO/PM | Open |
| RISK-02 | Hàm `pay()` trong `src/utils/product.ts` đang truyền `mac: ""` và `src/pages/cart/transfer.tsx` còn chứa số tài khoản ngân hàng giả (`"1234567891011121314"`, `"Demo mini App"`, `"ABCXYZ"`), gây lỗi giao dịch ZaloPay và nguy cơ khách chuyển khoản nhầm. | Compliance | Open — pending PO/PM | Open — pending PO/PM | Chuyển logic tạo chữ ký `mac` sang backend theo `ADR-002` và `OI-0003`; xóa thông tin ngân hàng demo và chặn gọi `createOrder` khi chưa có `mac` hợp lệ. | Tech Lead | Open |
| RISK-03 | Chưa cấp Zalo Mini App ID thật và pipeline `zmp deploy` (`OI-0004`), đồng thời luồng `getLocation` / `getPhoneNumber` trong `src/state.ts` đang trả tọa độ VNG Campus và số điện thoại giả lập khi chưa có backend giải mã token. | Risk | Open — pending PO/PM | Open — pending PO/PM | Đăng ký Mini App ID trên `mini.zalo.me` (`OI-0004`) và bổ sung endpoint giải mã token vị trí / số điện thoại trên backend (`OI-0003`). | DevOps / SRE | Open |
| RISK-04 | Lệch quy tắc nghiệp vụ trên giao diện đặt món: `MultipleOptionPicker` chưa giới hạn chọn tối đa 2 món ăn kèm (`BR-04`), và `TimePicker` mở khung giờ `07:00 – 24:00` vượt ngoài giờ mở cửa `10:00 – 22:00` của nhà hàng (`BR-09`). | Risk | Open — pending PO/PM | Open — pending PO/PM | Open — pending PO/PM (chốt quy tắc ràng buộc số lượng món ăn kèm và khung giờ nhận món hợp lệ trước giai đoạn Construction). | PO/PM | Open |
| RISK-05 | Mã nguồn tồn tại song song hai nguồn dữ liệu sản phẩm (Redux `SEED_PRODUCTS` của Texas Roadhouse và Recoil `productsState` chứa dữ liệu mẫu quán cà phê cũ trong `src/state.ts`) kèm lỗi điều kiện mảng rỗng tại `src/pages/category.tsx`. | Risk | Open — pending PO/PM | Open — pending PO/PM | Open — pending Tech Lead (hợp nhất nguồn đọc sản phẩm/tìm kiếm về dữ liệu chuẩn Texas Roadhouse theo `ADR-001` và sửa kiểm tra danh mục rỗng). | Tech Lead | Open |
| RISK-06 | Giao diện `zmp-ui@1.6.0-rc.6` chạy trong WebView Zalo trên iOS và Android có thể bị che khuất bởi vùng safe-area, tai thỏ hoặc bàn phím ảo ở màn hình giỏ hàng và danh mục. | Risk | Open — pending PO/PM | Open — pending PO/PM | Bắt buộc thực hiện cổng Human QA trên thiết bị iOS và Android thật theo `project.md` và kịch bản `TC-006` trước khi kích hoạt. | QA | Open |

**Stakeholder conflicts & alignment risks · Xung đột và lệch pha giữa các bên**

| Risk · Rủi ro | Stakeholders involved · Bên liên quan | Likely conflict area · Điểm có thể xung đột | Mitigation · Giảm thiểu |
|---|---|---|---|
| Tốc độ ra mắt dịp khai trương so với độ chính xác bảng giá và thông tin thanh toán | SH-01 vs SH-02 | Nhu cầu đưa ứng dụng lên sớm phục vụ truyền thông khai trương trong khi bảng giá VNĐ chính thức (`OI-0002`) và tài khoản thanh toán thật (`OI-0003`) chưa đồng bộ đủ | Chốt ở Vòng 1 của §4.C; theo dõi qua `RISK-01` và `RISK-02` trước cổng UAT |
| Quy tắc khung giờ nhận đơn trên ứng dụng so với ca phục vụ thực tế tại nhà hàng | SH-02 vs SH-03 | Ứng dụng đang mở chọn giờ `07:00 – 24:00` trong khi nhà hàng mở cửa `10:00 – 22:00`, dễ phát sinh đơn ngoài ca bếp hoạt động | Chốt ở Vòng 1 và Vòng 3 của §4.C; theo dõi qua `RISK-04` (`BR-09`) |
| Yêu cầu bảo mật chữ ký giao dịch và quyền truy cập dữ liệu người dùng Zalo | SH-02 vs SH-04 | Nền tảng yêu cầu xác thực `mac` và giải mã token vị trí / số điện thoại qua máy chủ, không thể xử lý thuần túy ở bản local-first | Chốt ở Vòng 2 của §4.C; thực thi `ADR-002`, theo dõi qua `RISK-02` và `RISK-03` |

**Assumptions · Giả định**

- Thực khách mục tiêu tại TP. HCM đã cài sẵn ứng dụng Zalo trên điện thoại thông minh để quét mã QR hoặc mở trực tiếp Mini Zalo App tại Landmark 81.
- Cấu trúc 8 danh mục và quy cách tùy chọn món (`STEAK_VARIANTS`, `RIB_VARIANTS`, `DRINK_VARIANTS`) trong `src/data/texasRoadhouseData.ts` phản ánh đúng cấu trúc phục vụ thực tế tại Texas Roadhouse Landmark 81; nếu thay đổi khi nhận menu chính thức (`OI-0002`), cập nhật lại `RISK-01` và `BR-01`..`BR-06`.
- Trong giai đoạn chưa kết nối POS/backend (`OI-0003`), nhân viên tại nhà hàng (`SH-03`) xác nhận đơn và thu tiền trực tiếp với phương thức thanh toán tại nhà hàng (`pm_counter`).

**Constraints · Ràng buộc**

- Pháp lý · Regulatory: Giá món ăn và phụ thu hiển thị cho khách hàng phải niêm yết bằng VNĐ đúng mức thu thực tế (`OI-0002`); việc thu thập vị trí và số điện thoại trên Zalo phải thông qua cơ chế xin quyền tường minh của `zmp-sdk`.
- Kỹ thuật · Technical: Ứng dụng chạy trên nền tảng Zalo Mini App (`React 18`, `TypeScript`, `zmp-sdk@^2.27.2`, `zmp-ui@1.6.0-rc.6`, `Redux`, `Recoil`, `Vite` trong single-repo); chữ ký `mac` ZaloPay bắt buộc sinh từ backend (`ADR-002`).
- Thời gian / ngân sách · Timeline / budget: Open — pending PO/PM.

**Review log · Nhật ký rà soát**

- 2027-01-01 · Khởi tạo bản nháp Discovery (S4) · biên soạn từ `INT-0001` và kiểm kê mã nguồn · `INT-0001` · khởi tạo `RISK-01`..`RISK-06` ở trạng thái `Open`.

## 9. Open questions

- Open — pending PO/PM: Cung cấp bảng giá VNĐ và bộ ảnh gốc chính thức của Texas Roadhouse Landmark 81 để thay thế 7 món đang dùng `[Giá tham khảo từ global-menu]` (`OI-0002`, `RISK-01`).
- Open — pending PO/PM: Xác nhận quy tắc bắt buộc chọn đúng 2 món ăn kèm hay cho phép chọn 0–2 món ăn kèm, và chính sách gọi thêm món ăn kèm thứ 3 có tính phí hay không (`BR-04`, `RISK-04`).
- Open — pending PO/PM: Xác nhận khung giờ nhận đơn hợp lệ trên Mini App phải khóa theo giờ mở cửa `10:00 – 22:00` (hoặc giờ chốt order cuối của bếp) thay cho khung `07:00 – 24:00` hiện tại (`BR-09`, `RISK-04`).
- Open — pending PO/PM: Xác nhận thông tin tài khoản thụ hưởng QR chính thức của SOL (nếu giữ phương thức chuyển khoản QR thủ công), thời hạn kết thúc ưu đãi khai trương giảm `10%` Combo, chỉ số KPI mục tiêu (§3) và phân nhóm Power/Interest cho `SH-01`, `SH-03`, `SH-04`.
- Open — pending Tech Lead: Cấu hình `API_SERVER`, `API_TOKEN`, hợp nhất selector dữ liệu sản phẩm Redux/Recoil (`RISK-05`) và xây dựng endpoint ký `mac` ZaloPay cùng giải mã token vị trí/SĐT (`OI-0003`, `RISK-02`, `RISK-03`).
- Open — pending DevOps / SRE: Đăng ký Zalo Mini App ID chính thức trên `mini.zalo.me` và thiết lập quy trình `zmp deploy` phục vụ kiểm thử thiết bị thật và phát hành (`OI-0004`, `RISK-03`).
- Open — pending Tech Lead: Chạy `/aidlc-context` để khởi tạo `project-hub/project-context/` ngay sau lần triển khai PROD đầu tiên (`OI-0005`).
