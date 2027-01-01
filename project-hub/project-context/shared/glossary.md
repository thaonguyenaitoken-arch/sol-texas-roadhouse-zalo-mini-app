# Glossary

> Bảng thuật ngữ chuẩn song ngữ Anh–Việt cho dự án Mini Zalo App **Sense Of Life (SOL) × Texas Roadhouse Landmark 81**. Tài liệu đang ở bản nháp Discovery (S4/S5) và cần PO/PM rà soát, phê duyệt cùng các tài liệu yêu cầu trước khi đóng cổng Discovery.

- **ID:** GLOSSARY
- **Type:** glossary
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** project · S4 Requirements Analysis
- **Status:** Draft
- **Freshness:** Current
- **Parents:** DISC-01 @ draft · PRD-01 @ draft
- **Supersedes:** —
- **Decisions:** INT-0001
- **Verified against:** pending first hub commit
- **Approved:** —

## Terms

| Thuật ngữ (EN) | Thuật ngữ (VN) | Định nghĩa | Nguồn |
|---|---|---|---|
| Sense Of Life (SOL) | Công ty Cổ phần Sense Of Life | Đơn vị vận hành chính thức Texas Roadhouse Việt Nam và hệ sinh thái nhà hàng tại Landmark 81 (Kohaku Sashimi & Yakiniku, Machida Shoten Ramen, S79 Japanese Teppanyaki, Miwaku). | `src/data/texasRoadhouseData.ts` (`RESTAURANT_INFO`) |
| Texas Roadhouse Landmark 81 | Texas Roadhouse Landmark 81 (Flagship) | Nhà hàng Texas Roadhouse đầu tiên tại Việt Nam tại Gian B1-39, Tầng B1, Landmark 81, Vinhomes Tân Cảng, TP. HCM, khai trương ngày 22/12/2026. | `src/data/texasRoadhouseData.ts` (`RESTAURANT_INFO`) |
| Hand-Cut Steaks | Steak bò Mỹ cắt tay | Dòng món bít tết sử dụng 100% thịt bò Mỹ chuẩn USDA Choice, được cắt tay mỗi ngày và nướng lửa trực tiếp theo độ chín yêu cầu. | `src/data/texasRoadhouseData.ts` (`SEED_CATEGORIES`, `SEED_PRODUCTS`) |
| Steak Doneness | Độ chín steak | Tùy chọn chọn một (`single`) xác định mức chín của thịt bò gồm 5 mức: `Rare (Tái)`, `Medium Rare (Khuyên dùng)` (mặc định), `Medium (Vừa)`, `Medium Well (Chín vừa)`, `Well Done (Chín kỹ)`. | `src/data/texasRoadhouseData.ts` (`STEAK_VARIANTS`) |
| Made-From-Scratch Sides | Món ăn kèm làm tươi tại bếp | Tùy chọn chọn nhiều (`multiple`) gồm 2 món ăn kèm đi kèm các món Steak, Ribs hoặc Combo (ví dụ: Baked Potato, Mashed Potatoes, Caesar Salad, House Salad, Seasoned Corn, Steak Fries, Mac & Cheese phụ thu +25.000đ). | `src/data/texasRoadhouseData.ts` (`STEAK_VARIANTS`, `RIB_VARIANTS`) |
| Fall-Off-The-Bone Ribs | Sườn nướng mềm rục tách xương | Sườn heo nướng quy trình 3 ngày (ướp gia vị, nấu chậm, nướng lửa với sốt BBQ độc quyền Texas Roadhouse), có kích cỡ Half Slab và Full Slab. | `src/data/texasRoadhouseData.ts` (`SEED_PRODUCTS`) |
| Texas Size Combos | Combo cỡ Texas | Bộ món kết hợp giữa Steak bò Mỹ / Chicken Critters® và sườn nướng Fall-Off-The-Bone Ribs dành cho nhóm bạn và gia đình, giá khởi điểm từ 525.000đ. | `src/data/texasRoadhouseData.ts` (`SEED_BANNERS`, `SEED_PRODUCTS`) |
| Fresh Baked Bread & Honey Cinnamon Butter | Bánh mì nướng bơ quế mật ong | Bánh mì nướng tươi ra lò mỗi 5 phút, phục vụ miễn phí (`0đ`) và không giới hạn cùng bơ quế mật ong và đậu phộng rang tại bàn. | `src/data/texasRoadhouseData.ts` (`SEED_PRODUCTS`, `prd_bread_basket`) |
| Global Menu Reference Price | Giá tham khảo từ Global Menu | Mức giá VNĐ tạm tính dựa trên `texasroadhouse.com/global-menu` cho các món chưa có bảng giá Landmark 81 công bố chính thức; cần PO/PM cập nhật theo `OI-0002`. | `project-hub/project.md` (`OI-0002`), `src/data/texasRoadhouseData.ts` |
| Sister Venues | Chuỗi nhà hàng cùng hệ sinh thái SOL | Các nhà hàng thuộc hệ thống SOL đặt tại cùng tổ hợp Landmark 81 hiển thị trong bộ chọn chi nhánh: Kohaku Sashimi & Yakiniku (B1-29.30), Machida Shoten Ramen (B1), S79 Japanese Teppanyaki (Tầng 79). | `src/data/texasRoadhouseData.ts` (`SEED_STORES`) |
| Local-First Seed Fallback | Dữ liệu mẫu cục bộ dự phòng | Cơ chế đọc dữ liệu từ `src/data/texasRoadhouseData.ts` khi biến môi trường `API_SERVER` / `API_TOKEN` chưa cấu hình hoặc API từ xa không phản hồi. | `project-hub/project.md` (`OI-0003`), `ADR-001` |
| ZaloPay MAC Signature | Chữ ký xác thực MAC ZaloPay | Mã xác thực thông điệp (`mac`) bắt buộc phải do backend tạo bằng khóa bí mật khi gọi `createOrder` của `zmp-sdk`, không được sinh hoặc lưu khóa bí mật trên client Mini App. | `project-hub/project.md` (`OI-0003`), `ADR-002`, `src/utils/product.ts` |
| SOL Membership | Hội viên Sense Of Life (SOL) | Chương trình thành viên tích điểm và nhận ưu đãi liên chuỗi giữa các nhà hàng thuộc hệ sinh thái SOL tại Landmark 81. | `src/pages/profile.tsx`, `src/data/texasRoadhouseData.ts` (`SEED_NOTIFICATIONS`) |
| Grand Opening Promotion | Ưu đãi khai trương | Chương trình khuyến mãi nhân dịp khai trương 22/12/2026 (ví dụ: giảm 10% cho món `Sirloin* & Ribs (Texas Size Combo)`, `type_sale = "20"`, `amount_price_sale = [0.1]`). | `src/data/texasRoadhouseData.ts` (`prd_combo_group`, `noti_2`) |

## Abbreviations

| Viết tắt | Giải nghĩa (EN) | Giải nghĩa (VN) |
|---|---|---|
| SOL | Sense Of Life Joint Stock Company | Công ty Cổ phần Sense Of Life |
| TRH | Texas Roadhouse | Chuỗi nhà hàng bít tết Texas Roadhouse |
| L81 | Landmark 81 | Tòa nhà Landmark 81, Vinhomes Tân Cảng, TP. HCM |
| USDA | United States Department of Agriculture | Bộ Nông nghiệp Hoa Kỳ (chuẩn bò Mỹ USDA Choice) |
| ZMP | Zalo Mini Program | Nền tảng Zalo Mini App (`zmp-sdk`, `zmp-ui`) |
| MAC | Message Authentication Code | Mã xác thực thông điệp cho giao dịch thanh toán ZaloPay |
| VND / VNĐ | Vietnamese Dong | Đồng Việt Nam |
| POS | Point of Sale | Hệ thống quầy thu ngân tại nhà hàng |

## Open items

- Open — pending PO/PM: Xác nhận danh mục bảng giá VNĐ chính thức tại Landmark 81 để thay thế các mục đang gắn nhãn "Giá tham khảo từ global-menu" (`OI-0002`).
- Open — pending PO/PM: Xác nhận quy tắc tính điểm và hạng thẻ của chương trình Hội viên Sense Of Life (SOL) cho giai đoạn sau MVP (`OI-0003`, `OI-0005`).
- Open — pending Tech Lead: Xác nhận cấu trúc mã trạng thái đơn hàng và mã lỗi thanh toán ZaloPay từ backend (`OI-0003`).
