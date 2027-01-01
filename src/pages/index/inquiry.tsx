import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC } from "react";
import { Box, Input, useNavigate } from "zmp-ui";

export const Inquiry: FC = () => {
	const navigate = useNavigate();
	const { brand, menuAvailable } = useCurrentBrand();
	const placeholder = !menuAvailable
		? `Tìm kiếm (${brand.shortName})...`
		: brand.id === "s79"
			? "Tìm set trưa, set tối teppanyaki..."
			: brand.id === "ksy"
				? "Tìm sashimi, yakiniku, wagyu, sushi..."
				: "Tìm steak bò Mỹ, sườn nướng, combo...";

	return (
		<Box p={4} className="bg-white">
			<Input.Search onFocus={() => navigate("/search")} placeholder={placeholder} />
		</Box>
	);
};
