# Inception — Requirements & User Stories

## 1. Business Context
- **Operator**: **Công ty CP Sense Of Life (SOL)** — đơn vị vận hành độc quyền Texas Roadhouse tại Việt Nam (CEO Hoàng Viễn Đông).
- **Flagship Restaurant**: **Texas Roadhouse Việt Nam — Landmark 81**
  - **Địa chỉ**: Gian B1-39, Tầng B1, Landmark 81, Vinhomes Tân Cảng, 772 Điện Biên Phủ, Phường Thạnh Mỹ Tây, TP. HCM
  - **Khai trương**: 22/12/2026
  - **Hotline đặt bàn / hỗ trợ**: `0888 153 689`
  - **Website**: `texasroadhousevn.com`
  - **Phương châm**: *"Legendary Food, Legendary Service"*
  - **Giờ mở cửa**: 10:00 – 22:00 (Thứ 2 – Chủ Nhật)

## 2. Core User Stories
1. **Khách hàng xem thực đơn & đặt món (Browse & Order)**
   - Xem banner nổi bật (Khai trương Landmark 81, Steak USDA Choice cắt tay, Sườn nướng Fall-Off-The-Bone Ribs).
   - Duyệt thực đơn theo danh mục: *Hand-Cut Steaks*, *Ribs & Combos*, *Sides & Bread*, *Starters & Salads*, *Drinks*.
   - Chọn tùy chọn món ăn: Độ chín steak (*Rare / Medium Rare / Medium / Medium Well / Well Done*), món ăn kèm (*2 Made-From-Scratch Sides*), sốt chấm.
   - Tìm kiếm món nhanh theo tên.
2. **Đặt bàn / Nhận tại cửa hàng (Dine-in / Takeaway / Delivery)**
   - Chọn chi nhánh **Texas Roadhouse Landmark 81 (B1-39)** cùng các chi nhánh hệ sinh thái **SOL** tại Landmark 81 (*Kohaku Sashimi & Yakiniku*, *Machida Shoten*, *S79 Teppanyaki*, *Miwaku Premium*) để dễ liên hệ và điều hướng.
   - Chọn khung giờ và ghi chú yêu cầu (số khách, ghế trẻ em, sinh nhật...).
3. **Giỏ hàng & Thanh toán**
   - Thêm/sửa/xóa món trong giỏ hàng (`localStorage` persistence).
   - Xem tổng tiền tạm tính và chọn phương thức thanh toán (Tiền mặt tại quầy, Chuyển khoản QR, ZaloPay/MoMo).
4. **Thông báo & Ưu đãi SOL**
   - Nhận thông báo khai trương Texas Roadhouse Landmark 81, ưu đãi bánh mì bơ quế mật ong & đậu phộng rang miễn phí, voucher hội viên SOL.
5. **Hoạt động ngoại tuyến / Không cần token Airtable**
   - Mặc định load dữ liệu seed `texasRoadhouseData.ts` ngay lập tức.
   - Khi cấu hình `API_SERVER` + `API_TOKEN`, tự động gọi API Airtable/Backend thật và fallback về dữ liệu seed nếu lỗi mạng.

## 3. Non-Functional Requirements
- **Stack**: Giữ nguyên nền tảng `fdhhhdjd/Mini-Zalo-App` (`React 18`, `TypeScript`, `zmp-sdk`, `zmp-ui`, `TailwindCSS`, `Redux`, `Recoil`, `Vite`).
- **Mobile-first**: Tối ưu cho màn hình Zalo Mini App trên iOS & Android.
- **Brand Palette**: Texas Roadhouse Red `#B81D24`, Warm Gold `#D4A017`, Charcoal `#1F1A17`.
