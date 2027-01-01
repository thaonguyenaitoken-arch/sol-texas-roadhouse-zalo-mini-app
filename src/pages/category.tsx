import { ProductItem } from "components/product/item";
import { BRANCH_MENU_UPDATING_NOTICE } from "data/brands";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC, useEffect, useState } from "react";
import { useNavigate } from "react-router";
import { useLocation } from "react-router-dom";
import { Box, Button, Header, Page, Tabs, Text } from "zmp-ui";

export const CategoryPicker: FC = () => {
	const location = useLocation();
	const navigate = useNavigate();
	const { brand, categories, products, menuAvailable, specialDateNotice } = useCurrentBrand();
	const initialId = location.state?.categoryId || categories[0]?.id;
	const [activeKey, setActiveKey] = useState(initialId);

	useEffect(() => {
		if (!categories.find((c) => c.id === activeKey)) {
			setActiveKey(categories[0]?.id);
		}
	}, [categories, activeKey]);

	if (specialDateNotice) {
		return (
			<Box className="p-6 text-center space-y-3">
				<Text size="small" className="font-semibold text-amber-800">
					{specialDateNotice}
				</Text>
				<Button size="small" onClick={() => navigate("/cart")}>
					Đặt bàn không chọn món
				</Button>
			</Box>
		);
	}

	if (!menuAvailable || categories.length === 0) {
		return (
			<Box className="p-6 text-center space-y-3">
				<Text size="small" className="text-gray">
					{brand.menuStoreId ? BRANCH_MENU_UPDATING_NOTICE : "Thực đơn đang cập nhật"}
				</Text>
				<Button size="small" onClick={() => navigate("/cart")}>
					Đặt bàn không cần chọn món
				</Button>
			</Box>
		);
	}

	return (
		<Tabs
			scrollable
			activeKey={activeKey}
			defaultActiveKey={activeKey}
			className="category-tabs"
			onChange={(active: string) => setActiveKey(active)}
		>
			{categories.map((item) => {
				const filteredProducts = products.filter((p) => p.fields.category_id.includes(item.id));
				return (
					<Tabs.Tab key={item.id} label={item.fields.name}>
						{filteredProducts.length === 0 ? (
							<Box className="flex-1 bg-background p-4 flex justify-center items-center">
								<Text size="xSmall" className="text-gray">
									Không có sản phẩm trong danh mục
								</Text>
							</Box>
						) : (
							<Box className="bg-background grid grid-cols-2 gap-4 p-4">
								{filteredProducts.map((product) => (
									<ProductItem key={product.id} product={product} />
								))}
							</Box>
						)}
					</Tabs.Tab>
				);
			})}
		</Tabs>
	);
};

const CategoryPage: FC = () => {
	const { brand } = useCurrentBrand();
	return (
		<Page className="flex flex-col">
			<Header title={`Danh mục • ${brand.shortName}`} />
			<CategoryPicker />
		</Page>
	);
};

export default CategoryPage;
