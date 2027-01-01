//* IMPORT
import { BASE_ID, TABLE } from "common/constants";
import { HttpClient } from "services";
import { CategoriesItem, ResponseCategoriesData } from "types/category";

import { TYPES } from "./Types";

//* Started pending thunk
const getDataCategoriesPending = () => {
	return {
		type: TYPES.GET_CATEGORY_PENDING
	} as const;
};

//* Get data for thunk
const getDataCategoriesSuccess = (data: CategoriesItem) => {
	return {
		type: TYPES.GET_CATEGORY_SUCCESS,
		payload: data
	} as const;
};

//* Get error for thunk
const getDataCategoriesError = (error: Error) => {
	return {
		type: TYPES.GET_CATEGORY_ERROR,
		payload: error
	} as const;
};

//* Set Unmount for thunk
export const setDataCategoriesUnmount = () => {
	return {
		type: TYPES.SET_CATEGORY_UNMOUNT
	} as const;
};

import { SEED_CATEGORIES } from "data/texasRoadhouseData";

// Action thunk Get dagetDataCategoriesholder
export const getCategoriesInitiate = (): any => {
	return async (dispatch: (arg0: { type: TYPES; payload?: CategoriesItem | Error }) => void) => {
		try {
			dispatch(getDataCategoriesPending());
			if (!process.env.API_SERVER || !process.env.API_TOKEN) {
				dispatch(getDataCategoriesSuccess(SEED_CATEGORIES as unknown as CategoriesItem));
				return;
			}
			const response: ResponseCategoriesData = await HttpClient.getMethod(
				`${process.env.API_SERVER}/${BASE_ID}/${TABLE.CATEGORIES}`
			);
			dispatch(getDataCategoriesSuccess(response?.data?.records || (SEED_CATEGORIES as unknown as CategoriesItem)));
		} catch (error: unknown) {
			dispatch(getDataCategoriesSuccess(SEED_CATEGORIES as unknown as CategoriesItem));
		}
	};
};
