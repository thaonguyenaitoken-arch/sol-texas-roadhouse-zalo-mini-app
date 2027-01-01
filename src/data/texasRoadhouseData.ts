import { NotifyItem } from "types/Notify";
import { PaymentMethodItem } from "types/payment-method";

import { TEXAS_BANNERS, TEXAS_BRAND, TEXAS_CATEGORIES, TEXAS_PRODUCTS, TEXAS_STORES } from "./brands/texas";

export const RESTAURANT_INFO = {
	operator: "Công ty Cổ phần Sense Of Life (SOL)",
	brand: TEXAS_BRAND.name,
	branch: "Landmark 81 (Flagship)",
	slogan: "Legendary Food, Legendary Service",
	openingDate: "22/12/2026",
	address: "Gian B1-39, Tầng B1, Landmark 81, Vinhomes Tân Cảng, 772 Điện Biên Phủ, P. Thạnh Mỹ Tây, TP. HCM",
	hotline: TEXAS_BRAND.hotline,
	website: "https://www.texasroadhouse.com/global-menu",
	vnWebsite: "https://texasroadhousevn.com",
	openingHours: TEXAS_BRAND.openingHoursLabel,
	lat: 10.795047,
	long: 106.721978
};

export const SEED_BANNERS = TEXAS_BANNERS;
export const SEED_CATEGORIES = TEXAS_CATEGORIES;
export const SEED_PRODUCTS = TEXAS_PRODUCTS;
export const SEED_STORES = TEXAS_STORES;

export const SEED_NOTIFICATIONS: NotifyItem[] = [
	{
		id: "noti_1",
		fields: {
			status: "1",
			title: "SOL Dining — Đặt bàn đa thương hiệu trên một Mini App",
			description:
				"Chọn thương hiệu ngay trên Trang chủ để đặt bàn Texas Roadhouse, S79 Japanese Teppanyaki và Kohaku Sashimi & Yakiniku (KSY)."
		}
	},
	{
		id: "noti_2",
		fields: {
			status: "2",
			title: "S79 Japanese Teppanyaki — Tầng 79 Landmark 81",
			description:
				"Set trưa 11:00–14:00 (khách cuối 13:30), set tối 17:30–22:00 (khách cuối 20:45). Ngày 01/01/2027 S79 có menu riêng, nhà hàng sẽ tư vấn. Hotline: 0911 259 449."
		}
	},
	{
		id: "noti_3",
		fields: {
			status: "3",
			title: "Kohaku Sashimi & Yakiniku (KSY) — 3 chi nhánh TP. HCM",
			description:
				"Thực đơn đang cập nhật, quý khách vẫn có thể đặt bàn không cần chọn món tại Landmark 81, Mega Mall Grand Park và Lotte Mart Quận 7."
		}
	}
];

export const SEED_PAYMENT_METHODS: PaymentMethodItem[] = [
	{
		id: "pm_counter",
		fields: {
			code: 1,
			title: "Thanh toán tại nhà hàng (Tiền mặt / Thẻ)" as unknown as number,
			image: "",
			value: "cash"
		}
	},
	{
		id: "pm_zalopay",
		fields: {
			code: 2,
			title: "ZaloPay / Chuyển khoản QR" as unknown as number,
			image: "",
			value: "zalopay"
		}
	}
];
