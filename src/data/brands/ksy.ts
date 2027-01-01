import { BannerItem } from "types/banner";
import { CategoriesItem } from "types/category";
import { ProductItems } from "types/product";
import { StoreItem } from "types/store";

import type { Brand } from "./index";

const svgDataUri = (svg: string) => `data:image/svg+xml;charset=UTF-8,${encodeURIComponent(svg).replace(/[()']/g, (c) => `%${c.charCodeAt(0).toString(16)}`)}`;

const makeKsyCard = (label: string, title: string, subtitle: string, bg1: string, bg2: string, w = 600, h = 600) =>
	svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">
		<defs>
			<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
				<stop offset="0%" stop-color="${bg1}"/>
				<stop offset="100%" stop-color="${bg2}"/>
			</linearGradient>
		</defs>
		<rect width="${w}" height="${h}" fill="url(#g)"/>
		<rect x="24" y="24" width="${w - 48}" height="${h - 48}" fill="none" stroke="#F59E0B" stroke-opacity="0.4" stroke-width="2" rx="16"/>
		<text x="${w / 2}" y="${Math.round(h * 0.34)}" font-family="Arial, sans-serif" font-size="${Math.round(Math.min(w, h) * 0.042)}" letter-spacing="2" fill="#FCD34D" text-anchor="middle">${label}</text>
		<text x="${w / 2}" y="${Math.round(h * 0.52)}" font-family="Georgia, serif" font-size="${Math.round(Math.min(w, h) * 0.075)}" font-weight="bold" fill="#FFFFFF" text-anchor="middle">${title}</text>
		<text x="${w / 2}" y="${Math.round(h * 0.67)}" font-family="Arial, sans-serif" font-size="${Math.round(Math.min(w, h) * 0.046)}" fill="#E5E7EB" text-anchor="middle">${subtitle}</text>
	</svg>`);

const escXml = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export const KSY_MENU_STORE_ID = "store_ksy_l81";
export const KSY_MENU_STORE_NAME = "KSY — Landmark 81";

export const KSY_STORES: StoreItem[] = [
	{
		id: "store_ksy_l81",
		fields: {
			name: "KSY — Landmark 81",
			address: "Tầng B1, 208 Nguyễn Hữu Cảnh, Quận Bình Thạnh, TP.HCM • 085 221 7699",
			hotline: "085 221 7699",
			lat: 10.7949,
			long: 106.7218,
			distance: 0.1
		}
	},
	{
		id: "store_ksy_grandpark",
		fields: {
			name: "KSY — Vincom Mega Mall Grand Park",
			address: "Tầng 4, 88 Nguyễn Xiển, Long Bình, TP. Thủ Đức • 085 221 7699",
			hotline: "085 221 7699",
			lat: 10.8415,
			long: 106.8432,
			distance: 14.5
		}
	},
	{
		id: "store_ksy_lottemq7",
		fields: {
			name: "KSY — LOTTE Mart Quận 7",
			address: "Tầng 1, 469 Nguyễn Hữu Thọ, Phường Tân Hưng, Quận 7, TP.HCM • 0911 764 389",
			hotline: "0911 764 389",
			lat: 10.741,
			long: 106.7024,
			distance: 6.4
		}
	},
	{
		id: "store_ksy_binhtan",
		fields: {
			name: "KSY — AEON MALL Bình Tân",
			address: "Tầng 3, 01 đường số 17A, Phường An Lạc, TP.HCM • 0888 104 799",
			hotline: "0888 104 799",
			lat: 10.7429,
			long: 106.6122,
			distance: 13.8
		}
	},
	{
		id: "store_ksy_danang",
		fields: {
			name: "KSY — AEON MALL Đà Nẵng",
			address: "Tầng 4, 46 Điện Biên Phủ, Quận Thanh Khê, Đà Nẵng • 0888 104 799",
			hotline: "0888 104 799",
			lat: 16.0653,
			long: 108.1981,
			distance: 600
		}
	},
	{
		id: "store_ksy_longxuyen",
		fields: {
			name: "KSY — Vincom Long Xuyên",
			address: "Tầng trệt, 1242 Trần Hưng Đạo, Long Xuyên, An Giang • 0888 104 799",
			hotline: "0888 104 799",
			lat: 10.3712,
			long: 105.4323,
			distance: 148
		}
	}
];

const KSY_BANNERS: BannerItem[] = [
	{
		id: "ksy_bnr_1",
		fields: {
			title: "Kohaku Sashimi & Yakiniku",
			description: "Menu Landmark 81 • Giá chưa gồm VAT và 3% phí phục vụ",
			image: makeKsyCard(
				"KOHAKU SASHIMI &amp; YAKINIKU",
				"KSY",
				"Menu áp dụng tại chi nhánh Landmark 81",
				"#3B1D1A",
				"#7C2D12",
				800,
				400
			)
		}
	},
	{
		id: "ksy_bnr_2",
		fields: {
			title: "6 chi nhánh toàn quốc",
			description: "Landmark 81 • Grand Park • Lotte Q7 • AEON Bình Tân • AEON Đà Nẵng • Vincom Long Xuyên",
			image: makeKsyCard(
				"HỆ THỐNG CHI NHÁNH",
				"6 chi nhánh KSY",
				"Giá chưa gồm VAT và 3% phí phục vụ",
				"#1C1917",
				"#57534E",
				800,
				400
			)
		}
	}
];

type KsyCatMeta = {
	id: string;
	code: number;
	name: string;
	shortLabel: string;
	bg1: string;
	bg2: string;
};

const KSY_CAT_META: KsyCatMeta[] = [
	{ id: "cat_ksy_sashimi", code: 1, name: "Sashimi", shortLabel: "Sashimi", bg1: "#1E3A5F", bg2: "#0F172A" },
	{ id: "cat_ksy_yakiniku", code: 2, name: "Bò nướng Yakiniku", shortLabel: "Yakiniku", bg1: "#7C2D12", bg2: "#3B1D1A" },
	{ id: "cat_ksy_wagyu", code: 3, name: "Wagyu và Kobe", shortLabel: "Wagyu", bg1: "#450A0A", bg2: "#78350F" },
	{ id: "cat_ksy_pork_lamb", code: 4, name: "Heo và cừu nướng", shortLabel: "Heo/Cừu", bg1: "#713F12", bg2: "#431407" },
	{ id: "cat_ksy_sushi", code: 5, name: "Sushi và Roll", shortLabel: "Sushi", bg1: "#312E81", bg2: "#1E1B4B" },
	{ id: "cat_ksy_tempura", code: 6, name: "Món nướng, Tempura và Salad", shortLabel: "Tempura", bg1: "#3F6212", bg2: "#1A2E05" },
	{ id: "cat_ksy_rice", code: 7, name: "Cơm và Mì", shortLabel: "Cơm/Mì", bg1: "#92400E", bg2: "#451A03" },
	{ id: "cat_ksy_hotpot", code: 8, name: "Lẩu và Súp", shortLabel: "Lẩu/Súp", bg1: "#7F1D1D", bg2: "#292524" }
];

const KSY_CATEGORIES: CategoriesItem[] = KSY_CAT_META.map((c) => ({
	id: c.id,
	createdTime: "2027-01-01T00:00:00.000Z",
	fields: {
		code: c.code,
		category_id: c.id,
		name: c.name,
		desciption: "",
		icon: makeKsyCard("KSY", c.shortLabel, "Landmark 81", c.bg1, c.bg2, 240, 240),
		product: []
	}
}));

const catById = Object.fromEntries(KSY_CAT_META.map((c) => [c.id, c])) as Record<string, KsyCatMeta>;

type RawDish = [string, number, string?];

const buildDishes = (catId: string, startCode: number, items: RawDish[]): ProductItems[] => {
	const cat = catById[catId];
	return items.map(([name, thousandVnd, desc], idx) => {
		const price = thousandVnd * 1000;
		const displayShort = name.length > 20 ? `${name.slice(0, 18)}…` : name;
		const card = makeKsyCard(
			escXml(`KSY • ${cat.shortLabel.toUpperCase()}`),
			escXml(displayShort),
			escXml(`${price.toLocaleString("vi-VN")}đ`),
			cat.bg1,
			cat.bg2
		);
		return {
			id: `ksy_${catId.replace("cat_ksy_", "")}_${idx + 1}`,
			fields: {
				code: startCode + idx,
				name,
				price,
				sold: 0,
				image: card,
				category_id: [catId],
				name_category: [cat.name],
				icon_category: [card],
				sale_id: [],
				status_sale: [],
				amount_price_sale: undefined as unknown as number[],
				type_sale: undefined as unknown as string[],
				description: desc ?? "",
				variants: []
			}
		};
	});
};

const KSY_PRODUCTS: ProductItems[] = [
	...buildDishes("cat_ksy_sashimi", 101, [
		["Sake Sashimi Special", 599, "set cá hồi tổng hợp"],
		["Toro Sake Ikura Sashimi", 169, "bụng cá hồi"],
		["Sake Sashimi", 129, "cá hồi"],
		["Sake Zukushi Sashimi", 139, "cá hồi sốt ponzu"],
		["Funa Moriawase A", 899, "thuyền sashimi"],
		["Kohaku Sashimi A", 529, "set tổng hợp"],
		["Asama Sashimi", 409, "set 3 loại cá"],
		["Hajimeru Sashimi", 639],
		["Kohaku Sashimi B", 509],
		["Funamori B", 709],
		["Goshokumori", 499, "set sashimi và sushi"],
		["Sashimi Special A", 1299],
		["Hotate Sashimi", 199, "sò điệp"],
		["Maguro Sashimi", 119],
		["Tako Sashimi", 159, "bạch tuộc"],
		["Hokkigai Sashimi", 179, "sò đỏ"],
		["Ama Ebi Sashimi", 299, "tôm ngọt"],
		["Miyagi Kaki Sashimi 2 con", 165],
		["Miyagi Kaki Sashimi 5 con", 365]
	]),
	...buildDishes("cat_ksy_yakiniku", 201, [
		["3 Brothers", 349],
		["Kohaku Gyu 4", 409],
		["Kohaku Gyu 5", 599],
		["Kohaku Mori 3", 269],
		["Kohaku Mori 6", 399],
		["US Harami", 239, "diềm thăn bò"],
		["US Nakaochi", 149, "dẻ sườn bò"],
		["US Gyu Bara", 89, "ba chỉ bò"],
		["US Chuck Eye", 119],
		["LA Honetsuki Karubi", 309, "sườn LA"],
		["Osama Honetsuki Karubi", 339, "sườn 5cm"],
		["Short Rib", 389, "sườn thăn nội"],
		["Osama Nakaochi", 299],
		["Osama Short Rib", 599],
		["Hana Gyutan", 249, "lưỡi bò hoa"],
		["Gyutan Shio", 169, "lưỡi bò ướp muối"],
		["Sendai Gyutan", 149, "lưỡi bò Sendai"]
	]),
	...buildDishes("cat_ksy_wagyu", 301, [
		["Wagyu Set 3", 459],
		["Wagyu Moriawase 2", 749],
		["Wagyu Moriawase 3", 859],
		["Wagyu Moriawase 4", 990],
		["King Bridge 2", 1890],
		["King Bridge I", 3799],
		["Premium Kobe Set 5", 3900],
		["Premium Set 7 Sukiyaki Style", 1499]
	]),
	...buildDishes("cat_ksy_pork_lamb", 401, [
		["Super Ribu", 169, "sườn heo bản dài"],
		["Tontoro", 129, "heo Iberico"],
		["Osama Buta Karubi", 169, "sườn heo ướp sốt"],
		["Buta Bara", 89, "ba chỉ heo"],
		["Ramuchop", 209, "sườn cừu"]
	]),
	...buildDishes("cat_ksy_sushi", 501, [
		["Pink Lover", 690, "set sushi tôm lươn cá hồi"],
		["Kohaku Sushi Moriawase A", 499],
		["Aburi Set A", 149],
		["Aburi Set B", 159],
		["Salmon Nigiri 2 miếng", 59],
		["Wagyu A5 Roll", 349],
		["Salmon Roll Tenpura", 159],
		["Unagi Avocado Roll", 249],
		["Unagi Roll", 149],
		["Soft Shell Crab Roll", 189],
		["Alaska Salmon Roll", 159],
		["California Roll", 129],
		["Grill Cheese Salmon Roll", 145],
		["Avocado Salmon Roll", 139],
		["Rainbow Maki", 169],
		["Kohaku Roll", 199],
		["Ebi Ten Roll", 115]
	]),
	...buildDishes("cat_ksy_tempura", 601, [
		["Unagi Kabayaki", 359, "lươn nướng"],
		["Ika Mentai Yaki", 239, "mực ống nướng sốt mentai"],
		["Tempura Funamori", 339, "thuyền tempura"],
		["Ebi Tempura", 179],
		["Tempura Moriawase", 115],
		["Kaisen Salad", 189, "hải sản"],
		["Gyu Salad", 199, "bò trứng chảy"],
		["Ebi Salad", 119, "tôm"]
	]),
	...buildDishes("cat_ksy_rice", 701, [
		["Unagi Kinshi Don", 169, "cơm lươn"],
		["Unagi no Kinshidon x2", 289],
		["Unagi no Kinshidon x3", 349],
		["Kaisen Chahan", 99, "cơm chiên hải sản"],
		["Sake Chahan", 109, "cơm chiên cá hồi"],
		["Beef Bibina", 99, "cơm trộn bò"],
		["Gyu Don", 109, "cơm bò sukiyaki"],
		["Pari Pari Champon Ankake", 129],
		["Kaisen Yaki Udon", 129],
		["Yaki Udon", 109, "bò"],
		["Gyu Udon", 109]
	]),
	...buildDishes("cat_ksy_hotpot", 801, [
		["Kaisen Nabe", 499, "lẩu hải sản"],
		["Kaki Kimchi Nabe", 429, "lẩu kim chi hàu"],
		["Sukiyaki Wagyu", 1149],
		["Sukiyaki US Beef", 489],
		["Shabu Shabu Wagyu", 999],
		["Shabu Shabu US Beef", 489],
		["Bone-in Short Rib Beef Soup", 129, "súp sườn bò"],
		["Soup Kimchi Seafood", 139],
		["Kimchi Pork Rib Soup", 99]
	])
];

export const KSY_BRAND: Brand = {
	id: "ksy",
	name: "Kohaku Sashimi & Yakiniku",
	shortName: "KSY",
	tagline: "6 chi nhánh toàn quốc • Menu Landmark 81",
	color: "#7C2D12",
	hotline: "085 221 7699",
	openingHoursLabel: "10:00 – 22:00 (Nhà hàng sẽ xác nhận giờ)",
	stores: KSY_STORES,
	categories: KSY_CATEGORIES,
	products: KSY_PRODUCTS,
	banners: KSY_BANNERS,
	serviceWindows: [
		{
			label: "Tạm tính",
			startMinutes: 10 * 60,
			lastEntryMinutes: 21 * 60 + 30,
			endMinutes: 22 * 60
		}
	],
	notice: "Giá chưa gồm VAT và 3% phí phục vụ",
	menuStatus: "ready",
	menuStoreId: KSY_MENU_STORE_ID,
	menuStoreName: KSY_MENU_STORE_NAME
};
