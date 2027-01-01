import { FinalPrice } from "components/display/final-price";
import { DisplaySelectedOptions } from "components/display/selected-options";
import { ListRenderer } from "components/list-renderer";
import { ProductPicker } from "components/product/picker";
import ToolTip from "components/tooltip";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import useSelectorCart from "hooks/useSelectorCart";
import React, { FC, useEffect, useRef, useState } from "react";
import { useDispatch } from "react-redux";
import { getCartSuccessAction } from "redux/cart/Actions";
import { CartItem } from "types/cart";
import { Box, Button, Icon, Text } from "zmp-ui";

export const CartItems: FC = () => {
	const cart = useSelectorCart();
	const { brand, brandId } = useCurrentBrand();
	const productListInCart = cart.cart;
	const dispatch = useDispatch();
	const [editingItem, setEditingItem] = useState<CartItem | undefined>();
	const timeOutRef = useRef<NodeJS.Timeout | undefined>(undefined);

	const removeItem = (itemToRemove: CartItem) => {
		const updatedCartData = productListInCart.filter((item) => item !== itemToRemove);
		dispatch(getCartSuccessAction(updatedCartData, brandId));
	};
	const removeAllItems = () => {
		dispatch(getCartSuccessAction([], brandId));
	};

	const scrollToTop = () => {
		const element = document.getElementById("top-of-page");
		if (element) {
			element.scrollIntoView({
				behavior: "smooth",
				block: "start",
				inline: "nearest"
			});
		}
	};
	useEffect(() => {
		timeOutRef.current = setTimeout(() => {
			scrollToTop();
		}, 800);

		return () => {
			if (timeOutRef.current) {
				clearTimeout(timeOutRef.current);
			}
		};
	}, []);

	return (
		<Box className="py-3 px-4" id="top-of-page">
			{productListInCart.length > 0 ? (
				<React.Fragment>
					<ProductPicker product={editingItem?.product} selected={editingItem}>
						{({ open }) => (
							<ListRenderer
								items={productListInCart}
								limit={3}
								onClick={(item) => {
									setEditingItem(item);
									open();
								}}
								renderKey={({ product, options, quantity }) =>
									JSON.stringify({ product: product.id, options, quantity })
								}
								renderLeft={(item) => (
									<img className="w-10 h-10 rounded-lg object-cover" src={item.product.fields.image} alt="" />
								)}
								renderRight={(item) => (
									<Box flex className="space-x-1">
										<Box className="space-y-1 flex-1">
											<Text size="small">{item.product.fields.name}</Text>
											<Text className="text-gray" size="xSmall">
												<FinalPrice options={item.options}>{item.product.fields}</FinalPrice>
											</Text>
											<Text className="text-gray" size="xxxSmall">
												<DisplaySelectedOptions options={item.options}>
													{item.product.fields}
												</DisplaySelectedOptions>
											</Text>
										</Box>
										<Text className="text-primary font-medium" size="small">
											x{item.quantity}
										</Text>
										<ToolTip tooltip="Xoá">
											<Button
												onClick={(e) => {
													e.stopPropagation();
													removeItem(item);
												}}
												variant="tertiary"
												icon={<Icon icon="zi-close-circle" />}
											/>
										</ToolTip>
									</Box>
								)}
							/>
						)}
					</ProductPicker>
					<Box flex className="space-x-1 flex justify-center zaui-box p-4">
						<Text className="text-red-700 font-medium cursor-pointer" onClick={removeAllItems}>
							Xóa toàn bộ ({brand.shortName})
						</Text>
					</Box>
				</React.Fragment>
			) : (
				<Text className="bg-background rounded-xl py-6 px-4 text-center text-gray" size="xxSmall">
					Chưa chọn món cho {brand.name}. Bạn vẫn có thể điền thông tin bên dưới để đặt bàn.
				</Text>
			)}
		</Box>
	);
};
