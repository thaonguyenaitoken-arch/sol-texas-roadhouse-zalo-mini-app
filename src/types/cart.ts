import { BrandId } from "data/brands";
import { TYPES } from "redux/cart/Types";

import { ProductItems } from "./product";

export type SelectedOptions = Record<string, string | string[]>;

export interface CartItem {
	product: ProductItems;
	options: SelectedOptions;
	quantity: number;
}

export type Cart = CartItem[];

export interface InitialDefaultCart {
	activeBrandId: BrandId;
	cartsByBrand: Record<BrandId, Cart>;
	cart: Cart;
	totalQuantity: number;
	totalPrice: number;
}

export type CartAction<T> = {
	type: typeof TYPES.GET_CART_SUCCESS | typeof TYPES.GET_TOTAL_QUANTITY | typeof TYPES.SET_ACTIVE_BRAND_CART;
	payload: T;
	brandId?: BrandId;
};
