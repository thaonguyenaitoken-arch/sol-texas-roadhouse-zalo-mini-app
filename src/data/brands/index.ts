import { BannerItem } from "types/banner";
import { Cart } from "types/cart";
import { CategoriesItem } from "types/category";
import { ProductItems } from "types/product";
import { StoreItem } from "types/store";

import { KSY_BRAND } from "./ksy";
import { S79_BRAND } from "./s79";
import { TEXAS_BRAND } from "./texas";

export type BrandId = "texas" | "s79" | "ksy";

export type MealSession = "lunch" | "dinner";

export interface ServiceWindow {
	label: string;
	session?: MealSession;
	/** Minutes from 00:00 (inclusive) */
	startMinutes: number;
	/** Last arrival minute allowed (inclusive) */
	lastEntryMinutes: number;
	/** Closing minute from 00:00 */
	endMinutes: number;
}

export interface Brand {
	id: BrandId;
	name: string;
	shortName: string;
	tagline: string;
	color: string;
	hotline: string;
	openingHoursLabel: string;
	stores: StoreItem[];
	categories: CategoriesItem[];
	products: ProductItems[];
	banners: BannerItem[];
	serviceWindows: ServiceWindow[];
	notice: string;
	/** "updating" hides menu items and shows "Thực đơn đang cập nhật" */
	menuStatus?: "ready" | "updating";
	/** When set, menu is available ONLY at this store ID/name (other stores show updating notice) */
	menuStoreId?: string;
	menuStoreName?: string;
	/** Map of YYYY-MM-DD -> special notice; when active, normal sets/prices are hidden and blocked */
	specialDates?: Record<string, string>;
}

export const BRANDS: Record<BrandId, Brand> = {
	texas: TEXAS_BRAND,
	s79: S79_BRAND,
	ksy: KSY_BRAND
};

export const BRAND_LIST: Brand[] = [TEXAS_BRAND, S79_BRAND, KSY_BRAND];

export const DEFAULT_BRAND_ID: BrandId = "texas";

export const RESERVE_ONLY_ITEM = {
	name: "Chỉ đặt bàn, chưa chọn món",
	quantity: 1,
	options: ""
};

export const BRANCH_MENU_UPDATING_NOTICE = "Thực đơn chi nhánh này đang cập nhật";

export const isBrandId = (value: unknown): value is BrandId => value === "texas" || value === "s79" || value === "ksy";

export const getBrand = (id?: BrandId | string | null): Brand =>
	isBrandId(id) ? BRANDS[id] : BRANDS[DEFAULT_BRAND_ID];

/** Checks whether the selected store of a brand currently has a menu available. */
export const isMenuAvailableForStore = (brand: Brand, storeName?: string): boolean => {
	if (brand.menuStatus === "updating") return false;
	if (!brand.menuStoreId && !brand.menuStoreName) return true;
	const target = storeName || brand.stores[0]?.fields.name || "";
	if (!target) return false;
	if (brand.menuStoreName && target === brand.menuStoreName) return true;
	const matched = brand.stores.find((s) => s.fields.name === target);
	return Boolean(matched && matched.id === brand.menuStoreId);
};

export const getStoreHotline = (brand: Brand, storeName?: string): string =>
	brand.stores.find((s) => s.fields.name === storeName)?.fields.hotline ?? brand.hotline;

export const getBrandProductsForStore = (brand: Brand, storeName?: string): ProductItems[] =>
	isMenuAvailableForStore(brand, storeName) ? brand.products : [];

export const getBrandCategoriesForStore = (brand: Brand, storeName?: string): CategoriesItem[] =>
	isMenuAvailableForStore(brand, storeName) ? brand.categories : [];

/** Formats a Date/timestamp as local YYYY-MM-DD. */
export const getDateKey = (value: number | Date): string => {
	const d = new Date(value);
	const pad = (n: number) => String(n).padStart(2, "0");
	return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
};

export const getSpecialDateNotice = (brand: Brand, dayMs: number | Date): string | null => {
	if (!brand.specialDates) return null;
	const key = getDateKey(dayMs);
	return brand.specialDates[key] ?? null;
};

/**
 * Generates bookable arrival slots (minutes from 00:00) within the brand's serviceWindows.
 * Always includes window.lastEntryMinutes if stepping by slotMinutes stops strictly before it
 * (e.g. S79 dinner 17:30..20:30 plus final slot 20:45).
 */
export const getServiceSlots = (
	brand: Brand,
	dayMs: number | Date,
	nowMs: number = Date.now(),
	slotMinutes = 30
): number[] => {
	const slots: number[] = [];
	const dayStart = new Date(dayMs);
	dayStart.setHours(0, 0, 0, 0);

	for (const w of brand.serviceWindows) {
		for (let m = w.startMinutes; m <= w.lastEntryMinutes; m += slotMinutes) {
			const slotTime = new Date(dayStart);
			slotTime.setMinutes(m);
			if (+slotTime >= nowMs) slots.push(m);
		}
		const lastStepped =
			w.startMinutes + Math.floor((w.lastEntryMinutes - w.startMinutes) / slotMinutes) * slotMinutes;
		if (lastStepped < w.lastEntryMinutes) {
			const lastSlotTime = new Date(dayStart);
			lastSlotTime.setMinutes(w.lastEntryMinutes);
			if (+lastSlotTime >= nowMs) slots.push(w.lastEntryMinutes);
		}
	}
	return slots;
};

export const getSessionForMinutes = (brand: Brand, minutes: number): MealSession | null => {
	for (const w of brand.serviceWindows) {
		if (w.session && minutes >= w.startMinutes && minutes <= w.lastEntryMinutes) {
			return w.session;
		}
	}
	return null;
};

export const getProductSession = (product: ProductItems): MealSession | null => {
	const cats = product.fields?.category_id ?? [];
	if (cats.includes("cat_s79_lunch")) return "lunch";
	if (cats.includes("cat_s79_dinner")) return "dinner";
	const name = product.fields?.name ?? "";
	if (name.includes("(Trưa)")) return "lunch";
	if (name.includes("(Tối)")) return "dinner";
	return null;
};

/**
 * Validates whether the selected cart items match the brand's branch, service date & session.
 * Returns a Vietnamese error message when invalid, or "" when valid.
 */
export const validateBrandBooking = (
	brand: Brand,
	cart: Cart,
	scheduledMs: number | Date,
	storeName?: string
): string => {
	if (!cart || cart.length === 0) return "";

	if (!isMenuAvailableForStore(brand, storeName)) {
		return `Thực đơn trong giỏ chỉ áp dụng tại ${brand.menuStoreName ?? "chi nhánh chính"}. ${BRANCH_MENU_UPDATING_NOTICE} — vui lòng xoá món đã chọn hoặc đổi về ${brand.menuStoreName ?? "chi nhánh có thực đơn"}.`;
	}

	const specialNotice = getSpecialDateNotice(brand, scheduledMs);
	if (specialNotice) {
		return `${specialNotice}. Vui lòng xoá set thường khỏi giỏ hoặc chọn ngày khác.`;
	}

	const d = new Date(scheduledMs);
	const minutes = d.getHours() * 60 + d.getMinutes();
	const hasSessionWindows = brand.serviceWindows.some((w) => Boolean(w.session));
	if (!hasSessionWindows) return "";

	const session = getSessionForMinutes(brand, minutes);
	if (!session) {
		return "Giờ đến chưa nằm trong khung phục vụ. Vui lòng chọn lại giờ.";
	}

	const itemSessions = new Set<MealSession>();
	for (const item of cart) {
		const pSession = getProductSession(item.product);
		if (pSession) itemSessions.add(pSession);
	}

	if (itemSessions.size > 1) {
		return "Không thể đặt lẫn set trưa và set tối trong cùng một đơn. Vui lòng giữ lại set đúng buổi.";
	}
	if (itemSessions.has("lunch") && session === "dinner") {
		return "Bạn đang chọn giờ tối nhưng trong giỏ có set trưa. Vui lòng đổi giờ đến buổi trưa hoặc đổi sang set tối.";
	}
	if (itemSessions.has("dinner") && session === "lunch") {
		return "Bạn đang chọn giờ trưa nhưng trong giỏ có set tối. Vui lòng đổi giờ đến buổi tối hoặc đổi sang set trưa.";
	}
	return "";
};

export const formatMinutes = (minutes: number): string => {
	const h = Math.floor(minutes / 60);
	const m = minutes % 60;
	return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}`;
};

export { KSY_BRAND, S79_BRAND, TEXAS_BRAND };
