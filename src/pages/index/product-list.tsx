import { ProductItem } from "components/product/item";
import { Section } from "components/section";
import { BRANCH_MENU_UPDATING_NOTICE } from "data/brands";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC } from "react";
import { useNavigate } from "react-router";
import { Box, Button, Text } from "zmp-ui";

export const ProductList: FC = () => {
	const { brand, products, menuAvailable, specialDateNotice } = useCurrentBrand();
	const navigate = useNavigate();

	if (specialDateNotice) {
		return (
			<Section title={`Thực đơn ${brand.name}`}>
				<Box className="p-4 rounded-xl bg-amber-50 border border-amber-200 space-y-2 text-center">
					<Text size="small" className="font-semibold text-amber-800">
						{specialDateNotice}
					</Text>
					<Button size="small" variant="primary" onClick={() => navigate("/cart")}>
						Đặt bàn không chọn món
					</Button>
				</Box>
			</Section>
		);
	}

	if (!menuAvailable || products.length === 0) {
		return (
			<Section title={`Thực đơn ${brand.name}`}>
				<Box className="p-4 rounded-xl bg-background space-y-2 text-center">
					<Text size="small" className="text-gray">
						{brand.menuStoreId ? BRANCH_MENU_UPDATING_NOTICE : "Thực đơn đang cập nhật"}
					</Text>
					<Button size="small" variant="primary" onClick={() => navigate("/cart")}>
						Đặt bàn không cần chọn món
					</Button>
				</Box>
			</Section>
		);
	}

	return (
		<Section title={`Thực đơn ${brand.name}`}>
			<Text size="xxSmall" className="text-gray mb-3 block">
				{brand.notice}
			</Text>
			<Box className="grid grid-cols-2 gap-4">
				{products.map((product) => (
					<ProductItem key={product.id} product={product} />
				))}
			</Box>
		</Section>
	);
};
