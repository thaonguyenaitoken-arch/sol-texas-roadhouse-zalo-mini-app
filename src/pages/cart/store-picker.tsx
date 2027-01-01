import { ActionSheet } from "components/fullscreen-sheet";
import { ListItem } from "components/list-item";
import { BRANCH_MENU_UPDATING_NOTICE, isMenuAvailableForStore } from "data/brands";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import useSelectorCart from "hooks/useSelectorCart";
import React, { FC, useState } from "react";
import { createPortal } from "react-dom";
import { Box, Text } from "zmp-ui";

export const StorePicker: FC = () => {
	const { brand, activeStore, setStoreName } = useCurrentBrand();
	const cart = useSelectorCart();
	const [isVisible, setVisible] = useState(false);

	const stores = brand.stores;
	const hasBranchMismatch =
		cart.cart.length > 0 && activeStore && !isMenuAvailableForStore(brand, activeStore.fields.name);

	return (
		<React.Fragment>
			<Box className="space-y-1">
				<ListItem
					onClick={() => setVisible(true)}
					title={activeStore?.fields.name ?? "Chọn chi nhánh"}
					subtitle={activeStore?.fields.address ?? brand.tagline}
				/>
				{hasBranchMismatch && (
					<Text size="xxSmall" className="text-red-700 block">
						{BRANCH_MENU_UPDATING_NOTICE}. Các món đã chọn tại {brand.menuStoreName} sẽ không được gửi kèm — hãy xoá món trong giỏ hoặc đổi về {brand.menuStoreName}.
					</Text>
				)}
			</Box>
			{stores.length > 0 &&
				createPortal(
					<ActionSheet
						title={`Chi nhánh ${brand.name}`}
						visible={isVisible}
						onClose={() => setVisible(false)}
						actions={[
							stores.map((s) => ({
								text: s.fields.name,
								onClick: () => {
									setStoreName(s.fields.name);
									setVisible(false);
								}
							})),
							[{ text: "Đóng", close: true, danger: true }]
						]}
					/>,
					document.body
				)}
		</React.Fragment>
	);
};
