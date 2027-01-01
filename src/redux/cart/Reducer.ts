import { BrandId, isBrandId } from "data/brands";
import { Cart, CartAction, CartItem, InitialDefaultCart } from "types/cart";
import { loadCartsByBrand, loadSelectedBrand, saveCartsByBrand } from "utils/brand-storage";
import { calcFinalPrice } from "utils/product";

import { TYPES } from "./Types";

const calcTotals = (cart: Cart) => ({
	totalQuantity: cart.reduce((total: number, item: CartItem) => total + item.quantity, 0),
	totalPrice: cart.reduce(
		(total: number, item: CartItem) => total + item.quantity * (calcFinalPrice(item.product.fields, item.options) ?? 0),
		0
	)
});

const initialBrandId: BrandId = loadSelectedBrand();
const initialCarts = loadCartsByBrand();
const initialActiveCart = initialCarts[initialBrandId] || [];

const initCartState: InitialDefaultCart = {
	activeBrandId: initialBrandId,
	cartsByBrand: initialCarts,
	cart: initialActiveCart,
	...calcTotals(initialActiveCart)
};

const CartReducer = (state: InitialDefaultCart = initCartState, action: CartAction<Cart | BrandId>) => {
	switch (action.type) {
		case TYPES.SET_ACTIVE_BRAND_CART: {
			const nextBrand: BrandId = isBrandId(action.payload) ? action.payload : state.activeBrandId;
			const activeCart = state.cartsByBrand[nextBrand] || [];
			return {
				...state,
				activeBrandId: nextBrand,
				cart: activeCart,
				...calcTotals(activeCart)
			};
		}
		case TYPES.GET_CART_SUCCESS: {
			const targetBrand: BrandId =
				action.brandId && isBrandId(action.brandId) ? action.brandId : state.activeBrandId;
			const nextCart = Array.isArray(action.payload) ? action.payload : [];
			const nextCartsByBrand = {
				...state.cartsByBrand,
				[targetBrand]: nextCart
			};
			saveCartsByBrand(nextCartsByBrand);
			const activeCart = targetBrand === state.activeBrandId ? nextCart : state.cart;
			return {
				...state,
				cartsByBrand: nextCartsByBrand,
				cart: activeCart,
				...calcTotals(activeCart)
			};
		}
		default:
			return state;
	}
};

export default CartReducer;
