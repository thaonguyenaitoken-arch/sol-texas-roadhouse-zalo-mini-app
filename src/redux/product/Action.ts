//* IMPORT
import { BASE_ID, TABLE } from "common/constants";
import { HttpClient } from "services";
import { ProductItems, ResponseProductData } from "types/product";

import { TYPES } from "./Types";

//* Started pending
const getDataProductPending = () => {
	return {
		type: TYPES.GET_PRODUCT_PENDING
	} as const;
};

//* Get data for thunk
const getDataProductSuccess = (data: ProductItems) => {
	return {
		type: TYPES.GET_PRODUCT_SUCCESS,
		payload: data
	} as const;
};

//* Get error for thunk
const getDataProductError = (error: Error) => {
	return {
		type: TYPES.GET_PRODUCT_ERROR,
		payload: error
	} as const;
};

//* set unmount for thunk
export const setDataProductUnmount = () => {
	return {
		type: TYPES.SET_PRODUCT_UNMOUNT,
	} as const;
};

import { SEED_PRODUCTS } from "data/texasRoadhouseData";

//* Action thunk get data for product
export const getProductInitiate = (): any => {
	return async (dispatch: (arg0: { type: TYPES; payload?: ProductItems[] | ProductItems | Error }) => void) => {
		try {
			dispatch(getDataProductPending());
			if (!process.env.API_SERVER || !process.env.API_TOKEN) {
				dispatch(getDataProductSuccess(SEED_PRODUCTS as unknown as ProductItems));
				return;
			}
			const response: ResponseProductData = await HttpClient.getMethod(
				`${process.env.API_SERVER}/${BASE_ID}/${TABLE.PRODUCT}`
			); //API_SERVER
			const records = response?.data?.records;
			dispatch(getDataProductSuccess(records || (SEED_PRODUCTS as unknown as ProductItems)));
		} catch (error: unknown) {
			dispatch(getDataProductSuccess(SEED_PRODUCTS as unknown as ProductItems));
		}
	};
};
