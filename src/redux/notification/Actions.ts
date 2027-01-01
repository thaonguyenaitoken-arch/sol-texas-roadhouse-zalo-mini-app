//* IMPORT
import { BASE_ID, TABLE } from "common/constants";
import { HttpClient } from "services";
import { NotifyItem, ResponseNotifyData } from "types/Notify";

import { TYPES } from "./Types";

//* Started pending thunk
const getDataNotifyPending = () => {
	return {
		type: TYPES.GET_NOTIFICATION_PENDING
	} as const;
};

//* Get data for thunk
const getDataNotifySuccess = (data: NotifyItem) => {
	return {
		type: TYPES.GET_NOTIFICATION_SUCCESS,
		payload: data
	} as const;
};

//* Get error for thunk
const getDataNotifyError = (error: Error) => {
	return {
		type: TYPES.GET_NOTIFICATION_ERROR,
		payload: error
	} as const;
};

//* Set Unmount for thunk
export const setDataNotifyUnmount = () => {
	return {
		type: TYPES.SET_NOTIFICATION_UNMOUNT,
	} as const;
};

import { SEED_NOTIFICATIONS } from "data/texasRoadhouseData";

// Action thunk Get data for Store
export const getNotifyInitiate = (): any => {
	return async (dispatch: (arg0: { type: TYPES; payload?: NotifyItem | Error }) => void) => {
		try {
			dispatch(getDataNotifyPending());
			if (!process.env.API_SERVER || !process.env.API_TOKEN) {
				dispatch(getDataNotifySuccess(SEED_NOTIFICATIONS as unknown as NotifyItem));
				return;
			}
			const response: ResponseNotifyData = await HttpClient.getMethod(
				`${process.env.API_SERVER}/${BASE_ID}/${TABLE.NOTIFY}`
			);
			dispatch(getDataNotifySuccess(response?.data?.records || (SEED_NOTIFICATIONS as unknown as NotifyItem)));
		} catch (error: unknown) {
			dispatch(getDataNotifySuccess(SEED_NOTIFICATIONS as unknown as NotifyItem));
		}
	};
};
