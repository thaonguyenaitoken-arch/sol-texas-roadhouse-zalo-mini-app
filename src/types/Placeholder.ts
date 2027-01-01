export type ResponseData = {
	data: PlaceHolderItem;
};

export interface PlaceHolderItem {
	userId: number;
	id: number;
	title: string;
	completed: boolean;
}

export interface InitialInterface {
	loading: boolean;
	todos: PlaceHolderItem[];
	error: Error | null;
}

export type TodoAction<T> = {
	type: "GET_PLACEHOLDER_PENDING" | "GET_PLACEHOLDER_SUCCESS" | "GET_PLACEHOLDER_ERROR";
	payload?: T;
};

export type PlaceHolderData = PlaceHolderItem;
