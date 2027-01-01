import { BrandId } from "data/brands";
import { Cart } from "types/cart";

import { TYPES } from "./Types";

export const getCartSuccessAction = (data: Cart, brandId?: BrandId) => {
	return {
		type: TYPES.GET_CART_SUCCESS,
		payload: data,
		brandId
	};
};

export const setActiveBrandCartAction = (brandId: BrandId) => {
	return {
		type: TYPES.SET_ACTIVE_BRAND_CART,
		payload: brandId
	};
};
