import { STATUS_NOTIFY } from "common/constants";
import logo from "static/logo.png";
import comboPlatterImg from "static/menu/combo_platter.jpg";
import freshBreadImg from "static/menu/fresh_bread.jpg";
import sirloinSteakImg from "static/menu/sirloin_steak.jpg";

export const convertIconStatus = (status: string) => {
	switch (status) {
		case STATUS_NOTIFY._INFO_COMPANY:
			return logo;
		case STATUS_NOTIFY._BEST_SALE:
			return comboPlatterImg;
		case STATUS_NOTIFY._ORDER_SUCCESS:
			return freshBreadImg;
		default:
			return sirloinSteakImg;
	}
};
