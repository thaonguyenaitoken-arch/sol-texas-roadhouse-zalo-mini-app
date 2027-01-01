import { BRANCH_MENU_UPDATING_NOTICE } from "data/brands";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC } from "react";
import { useNavigate } from "react-router";
import { useSetRecoilState } from "recoil";
import { selectedCategoryIdState } from "state";
import { Box, Text } from "zmp-ui";

export const CategoriesDev: FC = () => {
	const { categories, menuAvailable, brand } = useCurrentBrand();
	const navigate = useNavigate();
	const setSelectedCategoryId = useSetRecoilState(selectedCategoryIdState);

	const gotoCategory = (categoryId: string) => {
		setSelectedCategoryId(categoryId);
		navigate("/category", {
			state: {
				categoryId
			}
		});
	};

	if (!menuAvailable || categories.length === 0) {
		return (
			<Box className="px-4 py-3 text-center">
				<Text size="xSmall" className="text-gray">
					{brand.menuStoreId ? BRANCH_MENU_UPDATING_NOTICE : "Thực đơn đang cập nhật"}
				</Text>
			</Box>
		);
	}

	return (
		<div className="grid grid-cols-4 items-start gap-y-2 py-2">
			{categories.map((category) => (
				// eslint-disable-next-line jsx-a11y/click-events-have-key-events, jsx-a11y/no-static-element-interactions
				<div key={category.id} onClick={() => gotoCategory(category.id)} className="w-full">
					<div className="flex flex-col items-center rounded-full">
						<img className="w-12 h-12 rounded-full object-cover" src={category.fields.icon} alt={category.fields.name} />
						<Text size="xxSmall" className="text-gray text-center px-1 mt-1 mb-1">
							{category.fields.name}
						</Text>
					</div>
				</div>
			))}
		</div>
	);
};
