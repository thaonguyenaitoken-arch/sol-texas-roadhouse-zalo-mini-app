import _ from "lodash";

export const parseData = (inputString: unknown) => {
	try {
		if (Array.isArray(inputString) || (typeof inputString === "object" && inputString !== null)) {
			return inputString;
		}
		if (_.isString(inputString)) {
			return JSON.parse(inputString);
		}
	} catch (error) {
		console.error("Lỗi khi phân tích chuỗi JSON:", error);
	}
	return [];
};

export const truncateText = (str: string) => {
	if (str.length < 25) return str;

	return str.substring(0, 25) + "...";
};
