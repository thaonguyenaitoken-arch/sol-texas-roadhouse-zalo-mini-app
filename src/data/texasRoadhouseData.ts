import applePieImg from "static/menu/apple_pie.jpg";
import bbqRibsImg from "static/menu/bbq_ribs.jpg";
import cactusBlossomImg from "static/menu/cactus_blossom.jpg";
import cheeseburgerImg from "static/menu/cheeseburger.jpg";
import comboPlatterImg from "static/menu/combo_platter.jpg";
import freshBreadImg from "static/menu/fresh_bread.jpg";
import lemonadeImg from "static/menu/lemonade.jpg";
import ribeyeCowboyImg from "static/menu/ribeye_cowboy.jpg";
import salmonGrilledImg from "static/menu/salmon_grilled.jpg";
import sirloinSteakImg from "static/menu/sirloin_steak.jpg";
import { BannerItem } from "types/banner";
import { CategoriesItem } from "types/category";
import { NotifyItem } from "types/Notify";
import { PaymentMethodItem } from "types/payment-method";
import { ProductItems, ProductVariants } from "types/product";
import { StoreItem } from "types/store";

export const RESTAURANT_INFO = {
	operator: "Công ty Cổ phần Sense Of Life (SOL)",
	brand: "Texas Roadhouse Việt Nam",
	branch: "Landmark 81 (Flagship)",
	slogan: "Legendary Food, Legendary Service",
	openingDate: "22/12/2026",
	address: "Gian B1-39, Tầng B1, Landmark 81, Vinhomes Tân Cảng, 772 Điện Biên Phủ, P. Thạnh Mỹ Tây, TP. HCM",
	hotline: "0888 153 689",
	website: "https://www.texasroadhouse.com/global-menu",
	vnWebsite: "https://texasroadhousevn.com",
	openingHours: "10:00 – 22:00 (Thứ 2 – Chủ Nhật)",
	lat: 10.795047,
	long: 106.721978
};

const STEAK_VARIANTS: ProductVariants[] = [
	{
		key: "doneness",
		label: "Độ chín steak",
		type: "single",
		default: "medium_rare",
		options: [
			{ key: "rare", label: "Rare (Tái)" },
			{ key: "medium_rare", label: "Medium Rare (Khuyên dùng)" },
			{ key: "medium", label: "Medium (Vừa)" },
			{ key: "medium_well", label: "Medium Well (Chín vừa)" },
			{ key: "well_done", label: "Well Done (Chín kỹ)" }
		]
	},
	{
		key: "sides",
		label: "Chọn 2 món ăn kèm (Made-From-Scratch)",
		type: "multiple",
		default: ["baked_potato", "caesar_salad"],
		options: [
			{ key: "baked_potato", label: "Baked Potato (Khoai tây nướng bơ)" },
			{ key: "mashed_potato", label: "Mashed Potatoes (Khoai tây nghiền)" },
			{ key: "caesar_salad", label: "Caesar Salad" },
			{ key: "house_salad", label: "House Salad" },
			{ key: "seasoned_corn", label: "Seasoned Corn (Bắp bơ)" },
			{ key: "steak_fries", label: "Steak Fries (Khoai tây chiên)" },
			{ key: "mac_cheese", label: "Mac & Cheese", priceChange: { type: "fixed", amount: 25000 } }
		]
	}
];

const RIB_VARIANTS: ProductVariants[] = [
	{
		key: "sauce",
		label: "Sốt BBQ kèm theo",
		type: "single",
		default: "signature_bbq",
		options: [
			{ key: "signature_bbq", label: "Sốt BBQ Độc Quyền Texas" },
			{ key: "extra_bbq", label: "Thêm sốt BBQ đậm vị", priceChange: { type: "fixed", amount: 15000 } }
		]
	},
	{
		key: "sides",
		label: "Chọn 2 món ăn kèm",
		type: "multiple",
		default: ["steak_fries", "seasoned_corn"],
		options: [
			{ key: "steak_fries", label: "Steak Fries" },
			{ key: "seasoned_corn", label: "Seasoned Corn" },
			{ key: "green_beans", label: "Green Beans" },
			{ key: "mashed_potato", label: "Mashed Potatoes" }
		]
	}
];

const DRINK_VARIANTS: ProductVariants[] = [
	{
		key: "ice",
		label: "Mức đá",
		type: "single",
		default: "normal",
		options: [
			{ key: "normal", label: "Đá bình thường" },
			{ key: "less", label: "Ít đá" },
			{ key: "no_ice", label: "Không đá" }
		]
	}
];

export const SEED_BANNERS: BannerItem[] = [
	{
		id: "bnr_opening_l81",
		fields: {
			title: "GRAND OPENING 22/12 • Landmark 81",
			description: "Texas Roadhouse đầu tiên tại Việt Nam do Sense Of Life (SOL) vận hành",
			image: ribeyeCowboyImg
		}
	},
	{
		id: "bnr_combo_texas",
		fields: {
			title: "Texas Size Combos • Từ 525.000đ",
			description: "Steak bò Mỹ USDA Choice cắt tay kết hợp sườn nướng Fall-Off-The-Bone Ribs",
			image: comboPlatterImg
		}
	},
	{
		id: "bnr_bread_peanuts",
		fields: {
			title: "Bánh mì nướng bơ quế miễn phí",
			description: "Ra lò mỗi 5 phút, phục vụ không giới hạn cùng đậu phộng rang tại bàn",
			image: freshBreadImg
		}
	}
];

export const SEED_CATEGORIES: CategoriesItem[] = [
	{
		id: "cat_starters",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 1,
			category_id: "cat_starters",
			name: "Khai vị",
			desciption: "Just For Starters — Cactus Blossom®, Fries, Ribs Basket",
			icon: cactusBlossomImg,
			product: []
		}
	},
	{
		id: "cat_steak",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 2,
			category_id: "cat_steak",
			name: "Steak Mỹ",
			desciption: "Hand-Cut Steaks — 100% bò Mỹ USDA Choice",
			icon: sirloinSteakImg,
			product: []
		}
	},
	{
		id: "cat_ribs",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 3,
			category_id: "cat_ribs",
			name: "Sườn Nướng",
			desciption: "Fall-Off-The-Bone Ribs quy trình 3 ngày",
			icon: bbqRibsImg,
			product: []
		}
	},
	{
		id: "cat_combo",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 4,
			category_id: "cat_combo",
			name: "Combos",
			desciption: "Texas Size Combos cho gia đình & nhóm bạn",
			icon: comboPlatterImg,
			product: []
		}
	},
	{
		id: "cat_burger",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 5,
			category_id: "cat_burger",
			name: "Burgers",
			desciption: "Burgers & Sandwiches + Dockside Favorites",
			icon: cheeseburgerImg,
			product: []
		}
	},
	{
		id: "cat_seafood",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 6,
			category_id: "cat_seafood",
			name: "Cá Hồi",
			desciption: "Dockside Favorites & Salads",
			icon: salmonGrilledImg,
			product: []
		}
	},
	{
		id: "cat_sides",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 7,
			category_id: "cat_sides",
			name: "Bánh Mì & Side",
			desciption: "Fresh Baked Bread & Made-From-Scratch Sides",
			icon: freshBreadImg,
			product: []
		}
	},
	{
		id: "cat_drinks",
		createdTime: "2026-12-22T03:00:00.000Z",
		fields: {
			code: 8,
			category_id: "cat_drinks",
			name: "Tráng miệng & Đồ uống",
			desciption: "Desserts, Lemonade, Margaritas & Cocktails",
			icon: lemonadeImg,
			product: []
		}
	}
];

export const SEED_PRODUCTS: ProductItems[] = [
	// === HAND-CUT STEAKS ===
	{
		id: "prd_sirloin_6oz",
		fields: {
			code: 101,
			name: "Hand-Cut Sirloin 6oz (170g)",
			price: 395000,
			sold: 428,
			image: sirloinSteakImg,
			category_id: ["cat_steak"],
			name_category: ["Steak Mỹ"],
			icon_category: [sirloinSteakImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá Landmark 81 công bố] Thăn ngoại bò Mỹ chuẩn USDA Choice cắt tay mỗi ngày, nướng lửa trực tiếp. Kèm 2 món ăn kèm tự chọn, bánh mì bơ quế mật ong & đậu phộng rang miễn phí không giới hạn.",
			variants: STEAK_VARIANTS
		}
	},
	{
		id: "prd_cowboy_cut",
		fields: {
			code: 102,
			name: "Cowboy Cut Bone-In Ribeye (450g)",
			price: 715000,
			sold: 265,
			image: ribeyeCowboyImg,
			category_id: ["cat_steak"],
			name_category: ["Steak Mỹ"],
			icon_category: [sirloinSteakImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá Landmark 81 công bố] Ribeye có xương size Texas 450g, vân mỡ cẩm thạch đậm đà, mọng nước chuẩn phong vị Texas Roadhouse Mỹ. Kèm 2 món ăn kèm & bánh mì bơ quế miễn phí.",
			variants: STEAK_VARIANTS
		}
	},
	{
		id: "prd_dallas_filet",
		fields: {
			code: 103,
			name: "Dallas Filet* (6oz)",
			price: 685000,
			sold: 174,
			image: sirloinSteakImg,
			category_id: ["cat_steak"],
			name_category: ["Steak Mỹ"],
			icon_category: [sirloinSteakImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá tham khảo từ global-menu] Phần thăn nội mềm nhất của Texas Roadhouse, ít mỡ, tan trong miệng. Kèm 2 món ăn kèm tự chọn.",
			variants: STEAK_VARIANTS
		}
	},
	{
		id: "prd_porterhouse",
		fields: {
			code: 104,
			name: "Porterhouse T-Bone* (23oz)",
			price: 1190000,
			sold: 112,
			image: ribeyeCowboyImg,
			category_id: ["cat_steak"],
			name_category: ["Steak Mỹ"],
			icon_category: [sirloinSteakImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá tham khảo từ global-menu] Hai phần cắt trứ danh — Filet & Strip — trong một tảng steak Texas-sized 23oz khổng lồ. Kèm 2 món ăn kèm.",
			variants: STEAK_VARIANTS
		}
	},
	// === FALL-OFF-THE-BONE RIBS ===
	{
		id: "prd_ribs_half",
		fields: {
			code: 201,
			name: "Fall-Off-The-Bone Ribs (Half Slab)",
			price: 595000,
			sold: 312,
			image: bbqRibsImg,
			category_id: ["cat_ribs"],
			name_category: ["Sườn Nướng"],
			icon_category: [bbqRibsImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá Landmark 81 công bố] Sườn nướng mềm rục tách xương (quy trình 3 ngày: ướp gia vị, nấu chậm nhiều giờ, nướng lửa với sốt BBQ độc quyền Texas Roadhouse). Kèm 2 món ăn kèm.",
			variants: RIB_VARIANTS
		}
	},
	{
		id: "prd_ribs_full",
		fields: {
			code: 202,
			name: "Fall-Off-The-Bone Ribs (Full Slab)",
			price: 950000,
			sold: 198,
			image: bbqRibsImg,
			category_id: ["cat_ribs"],
			name_category: ["Sườn Nướng"],
			icon_category: [bbqRibsImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá Landmark 81 công bố] Nguyên tảng sườn nướng Full Slab chuẩn Mỹ cho 2–3 người, phủ sốt BBQ đậm đà, kèm 2 món ăn kèm tự chọn.",
			variants: RIB_VARIANTS
		}
	},
	// === TEXAS SIZE COMBOS ===
	{
		id: "prd_combo_group",
		fields: {
			code: 301,
			name: "Sirloin* & Ribs (Texas Size Combo)",
			price: 525000,
			sold: 340,
			image: comboPlatterImg,
			category_id: ["cat_combo"],
			name_category: ["Combos"],
			icon_category: [comboPlatterImg],
			sale_id: ["sale_opening"],
			status_sale: ["1"],
			amount_price_sale: [0.1],
			type_sale: ["20"],
			description:
				"[Giá Landmark 81 khởi điểm từ 525.000đ] Kết hợp steak bò Mỹ Hand-Cut Sirloin cùng sườn nướng Fall-Off-The-Bone Ribs & sốt BBQ độc quyền. Ưu đãi giảm 10% dịp khai trương.",
			variants: STEAK_VARIANTS
		}
	},
	{
		id: "prd_combo_critters_ribs",
		fields: {
			code: 302,
			name: "Chicken Critters® & Ribs Combo",
			price: 565000,
			sold: 185,
			image: comboPlatterImg,
			category_id: ["cat_combo"],
			name_category: ["Combos"],
			icon_category: [comboPlatterImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá tham khảo từ global-menu] Ức gà tẩm bột chiên giòn Chicken Critters® kết hợp sườn nướng BBQ và khoai tây chiên giòn.",
			variants: RIB_VARIANTS
		}
	},
	// === STARTERS ===
	{
		id: "prd_cactus_blossom",
		fields: {
			code: 401,
			name: "Cactus Blossom® (Starter)",
			price: 185000,
			sold: 390,
			image: cactusBlossomImg,
			category_id: ["cat_starters"],
			name_category: ["Khai vị"],
			icon_category: [cactusBlossomImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá tham khảo từ global-menu] Hành tây chiên giòn nguyên củ khổng lồ kiểu Texas, dùng kèm sốt Cajun cay nhẹ — món khai vị biểu tượng để chia sẻ cùng nhóm bạn.",
			variants: []
		}
	},
	// === BURGERS & SEAFOOD ===
	{
		id: "prd_bacon_cheeseburger",
		fields: {
			code: 501,
			name: "Bacon Cheeseburger*",
			price: 295000,
			sold: 224,
			image: cheeseburgerImg,
			category_id: ["cat_burger"],
			name_category: ["Burgers"],
			icon_category: [cheeseburgerImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá tham khảo từ global-menu] Thịt bò nướng lửa kèm thịt xông khói giòn, phô mai Mỹ tan chảy, rau xà lách, cà chua, hành tây trên bánh bun cỡ Texas, kèm Steak Fries.",
			variants: []
		}
	},
	{
		id: "prd_grilled_salmon",
		fields: {
			code: 601,
			name: "Grilled Salmon* (Dockside Favorites)",
			price: 445000,
			sold: 168,
			image: salmonGrilledImg,
			category_id: ["cat_seafood"],
			name_category: ["Cá Hồi"],
			icon_category: [salmonGrilledImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá tham khảo từ global-menu] Phi lê cá hồi Na Uy nướng mềm mọng, rưới sốt bơ chanh tiêu (lemon pepper sauce), kèm 2 món ăn kèm.",
			variants: []
		}
	},
	// === BREAD & SIDES ===
	{
		id: "prd_bread_basket",
		fields: {
			code: 701,
			name: "Fresh Baked Bread & Bơ quế mật ong (Free)",
			price: 0,
			sold: 999,
			image: freshBreadImg,
			category_id: ["cat_sides"],
			name_category: ["Bánh Mì & Side"],
			icon_category: [freshBreadImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"Bánh mì nướng tươi ra lò mỗi 5 phút, phục vụ miễn phí và không giới hạn cùng bơ quế mật ong & đậu phộng rang tại bàn ở Texas Roadhouse Landmark 81.",
			variants: []
		}
	},
	// === DESSERTS & DRINKS ===
	{
		id: "prd_apple_classic",
		fields: {
			code: 801,
			name: "Granny's Apple Classic",
			price: 165000,
			sold: 142,
			image: applePieImg,
			category_id: ["cat_drinks"],
			name_category: ["Tráng miệng & Đồ uống"],
			icon_category: [lemonadeImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description:
				"[Giá tham khảo từ global-menu] Bánh táo nướng truyền thống ăn kèm kem vani và sốt caramel quế mật ong.",
			variants: []
		}
	},
	{
		id: "prd_lemonade",
		fields: {
			code: 802,
			name: "Texas Classic Lemonade (20oz)",
			price: 65000,
			sold: 280,
			image: lemonadeImg,
			category_id: ["cat_drinks"],
			name_category: ["Tráng miệng & Đồ uống"],
			icon_category: [lemonadeImg],
			sale_id: [],
			status_sale: [],
			amount_price_sale: undefined as unknown as number[],
			type_sale: undefined as unknown as string[],
			description: "Nước chanh tươi kiểu Mỹ thanh mát, giải nhiệt tuyệt hảo khi dùng kèm steak & sườn nướng.",
			variants: DRINK_VARIANTS
		}
	}
];

export const SEED_STORES: StoreItem[] = [
	{
		id: "store_trh_l81",
		fields: {
			name: "Texas Roadhouse — Landmark 81 (B1-39)",
			address: "Gian B1-39, Tầng B1, Landmark 81, 772 Điện Biên Phủ, P. Thạnh Mỹ Tây, TP. HCM • Hotline: 0888 153 689",
			lat: 10.795047,
			long: 106.721978,
			distance: 0.1
		}
	},
	{
		id: "store_kohaku_l81",
		fields: {
			name: "SOL • Kohaku Sashimi & Yakiniku (B1-29.30)",
			address: "Gian B1-29.30, Tầng B1, Landmark 81, 772 Điện Biên Phủ, TP. HCM • Hotline: (028) 3825 5533",
			lat: 10.7949,
			long: 106.7218,
			distance: 0.2
		}
	},
	{
		id: "store_machida_l81",
		fields: {
			name: "SOL • Machida Shoten Ramen (B1 Landmark 81)",
			address: "Tầng B1, Landmark 81, Vinhomes Tân Cảng, TP. HCM",
			lat: 10.7951,
			long: 106.722,
			distance: 0.2
		}
	},
	{
		id: "store_s79_l81",
		fields: {
			name: "SOL • S79 Japanese Teppanyaki (Tầng 79)",
			address: "Tầng 79, Landmark 81, 772 Điện Biên Phủ, TP. HCM • Hotline: 0911 259 449",
			lat: 10.795,
			long: 106.7221,
			distance: 0.3
		}
	}
];

export const SEED_NOTIFICATIONS: NotifyItem[] = [
	{
		id: "noti_1",
		fields: {
			status: "1",
			title: "Chào mừng khai trương Texas Roadhouse Landmark 81!",
			description:
				"Nhà hàng đầu tiên tại Việt Nam do Sense Of Life (SOL) vận hành chính thức mở cửa tại Gian B1-39, Landmark 81 từ 22/12/2026. Hotline đặt bàn: 0888 153 689."
		}
	},
	{
		id: "noti_2",
		fields: {
			status: "2",
			title: "Ưu đãi Sirloin & Ribs Combo giảm 10% dịp khai trương",
			description:
				"Thưởng thức Steak bò Mỹ USDA Choice cắt tay & Fall-Off-The-Bone Ribs cùng bánh mì bơ quế mật ong nướng nóng mỗi 5 phút miễn phí không giới hạn!"
		}
	},
	{
		id: "noti_3",
		fields: {
			status: "3",
			title: "Hệ sinh thái ẩm thực Sense Of Life (SOL)",
			description:
				"Đặt bàn & tích điểm dễ dàng trên chuỗi nhà hàng SOL tại Landmark 81: Texas Roadhouse, Kohaku Sashimi & Yakiniku, Machida Shoten, S79 Teppanyaki & Miwaku."
		}
	}
];

export const SEED_PAYMENT_METHODS: PaymentMethodItem[] = [
	{
		id: "pm_counter",
		fields: {
			code: 1,
			title: "Thanh toán tại nhà hàng (Tiền mặt / Thẻ)" as unknown as number,
			image: sirloinSteakImg,
			value: "cash"
		}
	},
	{
		id: "pm_zalopay",
		fields: {
			code: 2,
			title: "ZaloPay / Chuyển khoản QR" as unknown as number,
			image: freshBreadImg,
			value: "zalopay"
		}
	}
];
