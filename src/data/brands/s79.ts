import { BannerItem } from "types/banner";
import { CategoriesItem } from "types/category";
import { ProductItems } from "types/product";
import { StoreItem } from "types/store";

import type { Brand } from "./index";

const svgDataUri = (svg: string) => `data:image/svg+xml;charset=UTF-8,${encodeURIComponent(svg).replace(/[()']/g, (c) => `%${c.charCodeAt(0).toString(16)}`)}`;

const makeS79Card = (label: string, title: string, subtitle: string, bg1: string, bg2: string, w = 600, h = 600) =>
	svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">
		<defs>
			<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
				<stop offset="0%" stop-color="${bg1}"/>
				<stop offset="100%" stop-color="${bg2}"/>
			</linearGradient>
		</defs>
		<rect width="${w}" height="${h}" fill="url(#g)"/>
		<rect x="28" y="28" width="${w - 56}" height="${h - 56}" fill="none" stroke="#D4AF37" stroke-opacity="0.45" stroke-width="2" rx="16"/>
		<text x="${w / 2}" y="${Math.round(h * 0.36)}" font-family="Georgia, serif" font-size="${Math.round(Math.min(w, h) * 0.045)}" letter-spacing="3" fill="#E6C975" text-anchor="middle">${label}</text>
		<text x="${w / 2}" y="${Math.round(h * 0.52)}" font-family="Georgia, serif" font-size="${Math.round(Math.min(w, h) * 0.095)}" font-weight="bold" fill="#FFFFFF" text-anchor="middle">${title}</text>
		<text x="${w / 2}" y="${Math.round(h * 0.65)}" font-family="Arial, sans-serif" font-size="${Math.round(Math.min(w, h) * 0.048)}" fill="#E5E7EB" text-anchor="middle">${subtitle}</text>
	</svg>`);

const S79_STORES: StoreItem[] = [
	{
		id: "store_s79_l81",
		fields: {
			name: "S79 Japanese Teppanyaki — Tầng 79, Landmark 81",
			address: "Tầng 79, Landmark 81, 772 Điện Biên Phủ, P. Thạnh Mỹ Tây, TP. HCM • Hotline: 0911 259 449",
			lat: 10.795047,
			long: 106.721978,
			distance: 0.1
		}
	}
];

const S79_BANNERS: BannerItem[] = [
	{
		id: "s79_bnr_1",
		fields: {
			title: "S79 Japanese Teppanyaki",
			description: "Tầng 79, Landmark 81 • Hotline 0911 259 449",
			image: makeS79Card("S79 • LANDMARK 81", "Japanese Teppanyaki", "Tầng 79 • Chỉ có set menu", "#0F172A", "#1E293B", 800, 400)
		}
	},
	{
		id: "s79_bnr_2",
		fields: {
			title: "Khung giờ nhận khách",
			description: "Trưa 11:00–14:00 (cuối 13:30) • Tối 17:30–22:00 (cuối 20:45)",
			image: makeS79Card("SET MENU MỖI KHÁCH", "Trưa & Tối", "Chưa gồm phí dịch vụ 5% và VAT", "#1F2937", "#3F3118", 800, 400)
		}
	}
];

const S79_CATEGORIES: CategoriesItem[] = [
	{
		id: "cat_s79_lunch",
		createdTime: "2027-01-01T00:00:00.000Z",
		fields: {
			code: 1,
			category_id: "cat_s79_lunch",
			name: "Set Trưa",
			desciption: "11:00–14:00 (khách cuối 13:30)",
			icon: makeS79Card("S79", "Trưa", "11:00–13:30", "#1E293B", "#475569", 240, 240),
			product: []
		}
	},
	{
		id: "cat_s79_dinner",
		createdTime: "2027-01-01T00:00:00.000Z",
		fields: {
			code: 2,
			category_id: "cat_s79_dinner",
			name: "Set Tối",
			desciption: "17:30–22:00 (khách cuối 20:45)",
			icon: makeS79Card("S79", "Tối", "17:30–20:45", "#0F172A", "#3F3118", 240, 240),
			product: []
		}
	}
];

const makeSet = (
	id: string,
	code: number,
	session: "lunch" | "dinner",
	shortTitle: string,
	price: number,
	description: string
): ProductItems => {
	const isLunch = session === "lunch";
	const catId = isLunch ? "cat_s79_lunch" : "cat_s79_dinner";
	const catName = isLunch ? "Set Trưa" : "Set Tối";
	const suffix = isLunch ? "(Trưa)" : "(Tối)";
	const bg1 = isLunch ? "#1E293B" : "#0F172A";
	const bg2 = isLunch ? "#334155" : "#3F3118";
	const card = makeS79Card(`S79 • ${catName.toUpperCase()}`, shortTitle, `${price.toLocaleString("vi-VN")}đ / khách`, bg1, bg2);

	return {
		id,
		fields: {
			code,
			name: `${shortTitle} ${suffix}`,
			price,
			sold: 0,
			image: card,
			category_id: [catId],
			name_category: [catName],
			icon_category: [card],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description: `${description} (Giá mỗi khách, chưa gồm phí dịch vụ 5% và VAT.)`,
			variants: []
		}
	};
};

const S79_PRODUCTS: ProductItems[] = [
	// === SET TRƯA (11:00–14:00, khách cuối 13:30) ===
	makeSet(
		"s79_lunch_business",
		101,
		"lunch",
		"Business Class",
		790000,
		"Súp Dobin Mushi, trứng hấp trứng cá hồi, thăn nội bò US Black Angus, cơm chiên tỏi kiểu Nhật, tráng miệng, cà phê hoặc trà."
	),
	makeSet(
		"s79_lunch_first",
		102,
		"lunch",
		"First Class",
		1090000,
		"Súp Dobin Mushi, trứng hấp trứng cá hồi, thăn ngoại bò Wagyu, cơm chiên tỏi kiểu Nhật, tráng miệng, cà phê hoặc trà."
	),
	makeSet(
		"s79_lunch_tae",
		103,
		"lunch",
		"Tae Course",
		1590000,
		"Hàu Miyagi, trứng hấp trứng cá hồi truffle, cá hồi nướng sốt Yuan, thăn nội bò US Black Angus, cơm chiên tỏi, tráng miệng, cà phê hoặc trà."
	),
	makeSet(
		"s79_lunch_kaori",
		104,
		"lunch",
		"Kaori Course",
		2190000,
		"Salmon Carpaccio, trứng hấp cua hoàng đế truffle, bào ngư nướng sốt bơ rong biển, thăn ngoại bò Wagyu, cơm chiên tỏi, tráng miệng, cà phê hoặc trà."
	),
	makeSet(
		"s79_lunch_gin",
		105,
		"lunch",
		"Gin Course",
		2690000,
		"Shimaaji Tataki, trứng hấp cua hoàng đế truffle, tôm hùm nướng teppanyaki, thăn ngoại bò Wagyu, cơm chiên tỏi, tráng miệng, cà phê hoặc trà."
	),
	// === SET TỐI (17:30–22:00, khách cuối 20:45) ===
	makeSet(
		"s79_dinner_tae",
		201,
		"dinner",
		"Tae Course",
		1990000,
		"Zensai, hàu Miyagi, súp Dobin Mushi, trứng hấp trứng cá hồi truffle, cá hồi nướng sốt Yuan, thăn nội bò US Black Angus, cơm chiên tỏi, tráng miệng."
	),
	makeSet(
		"s79_dinner_kaori",
		202,
		"dinner",
		"Kaori Course",
		2590000,
		"Zensai, Salmon Carpaccio, súp Dobin Mushi, trứng hấp cua hoàng đế truffle, bào ngư nướng sốt bơ rong biển, bò nướng teppanyaki, cơm chiên tỏi, tráng miệng."
	),
	makeSet(
		"s79_dinner_gin",
		203,
		"dinner",
		"Gin Course",
		3290000,
		"Zensai, Shimaaji Tataki, súp Dobin Mushi, trứng hấp cua hoàng đế truffle, tôm hùm nướng teppanyaki, thăn ngoại bò Wagyu, cơm chiên tỏi, tráng miệng."
	),
	makeSet(
		"s79_dinner_kiwami",
		204,
		"dinner",
		"Kiwami Course",
		4290000,
		"Zensai, Shimaaji Tataki, 3 loại sushi Wagyu và gan ngỗng, súp Dobin Mushi, trứng hấp cua hoàng đế truffle, tôm hùm nướng teppanyaki, thăn ngoại bò Kobe A5, cơm chiên tỏi, tráng miệng."
	)
];

export const S79_BRAND: Brand = {
	id: "s79",
	name: "S79 Japanese Teppanyaki",
	shortName: "S79",
	tagline: "Tầng 79, Landmark 81 • Set menu mỗi khách",
	color: "#1E293B",
	hotline: "0911 259 449",
	openingHoursLabel: "Trưa 11:00–14:00 (cuối 13:30) • Tối 17:30–22:00 (cuối 20:45)",
	stores: S79_STORES,
	categories: S79_CATEGORIES,
	products: S79_PRODUCTS,
	banners: S79_BANNERS,
	serviceWindows: [
		{
			label: "Trưa",
			session: "lunch",
			startMinutes: 11 * 60,
			lastEntryMinutes: 13 * 60 + 30,
			endMinutes: 14 * 60
		},
		{
			label: "Tối",
			session: "dinner",
			startMinutes: 17 * 60 + 30,
			lastEntryMinutes: 20 * 60 + 45,
			endMinutes: 22 * 60
		}
	],
	notice: "Giá chưa gồm phí dịch vụ 5% và VAT",
	menuStatus: "ready",
	specialDates: {
		"2027-01-01": "S79 có menu riêng ngày này, nhà hàng sẽ tư vấn"
	}
};
