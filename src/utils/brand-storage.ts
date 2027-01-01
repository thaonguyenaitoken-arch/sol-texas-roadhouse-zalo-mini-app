import { KEY_LOCAL_STORAGE } from "common/constants";
import { BrandId, DEFAULT_BRAND_ID, isBrandId } from "data/brands";
import { Cart } from "types/cart";

export type CartsByBrand = Record<BrandId, Cart>;

export const emptyCartsByBrand = (): CartsByBrand => ({
	texas: [],
	s79: [],
	ksy: []
});

export const loadSelectedBrand = (): BrandId => {
	try {
		const raw = localStorage.getItem(KEY_LOCAL_STORAGE.KEY_BRAND);
		if (raw && isBrandId(raw)) return raw;
	} catch (error) {
		console.warn("Unable to read selectedBrand from localStorage", error);
	}
	return DEFAULT_BRAND_ID;
};

export const saveSelectedBrand = (brandId: BrandId): void => {
	try {
		localStorage.setItem(KEY_LOCAL_STORAGE.KEY_BRAND, brandId);
	} catch (error) {
		console.warn("Unable to save selectedBrand to localStorage", error);
	}
};

/**
 * Loads per-brand carts. If only the legacy single-brand CartProduct key exists,
 * migrates those items into the `texas` cart so no user items are lost.
 */
export const loadCartsByBrand = (): CartsByBrand => {
	const empty = emptyCartsByBrand();
	try {
		const rawMap = localStorage.getItem(KEY_LOCAL_STORAGE.KEY_CART_BY_BRAND);
		if (rawMap) {
			const parsed = JSON.parse(rawMap) as Partial<CartsByBrand>;
			return {
				texas: Array.isArray(parsed?.texas) ? parsed.texas : [],
				s79: Array.isArray(parsed?.s79) ? parsed.s79 : [],
				ksy: Array.isArray(parsed?.ksy) ? parsed.ksy : []
			};
		}

		// Migrate legacy single-brand cart into Texas
		const legacyRaw = localStorage.getItem(KEY_LOCAL_STORAGE.KEY_CART);
		if (legacyRaw) {
			const legacyParsed = JSON.parse(legacyRaw);
			if (Array.isArray(legacyParsed) && legacyParsed.length > 0) {
				const migrated: CartsByBrand = { ...empty, texas: legacyParsed };
				saveCartsByBrand(migrated);
				localStorage.removeItem(KEY_LOCAL_STORAGE.KEY_CART);
				return migrated;
			}
		}
	} catch (error) {
		console.warn("Unable to load cartsByBrand from localStorage", error);
	}
	return empty;
};

export const saveCartsByBrand = (cartsByBrand: CartsByBrand): void => {
	try {
		localStorage.setItem(KEY_LOCAL_STORAGE.KEY_CART_BY_BRAND, JSON.stringify(cartsByBrand));
	} catch (error) {
		console.warn("Unable to save cartsByBrand to localStorage", error);
	}
};
