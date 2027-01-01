import { KEY_LOCAL_STORAGE } from "common/constants";
import { DisplayPrice } from "components/display/price";
import CoreLoading from "components/SpinnerLoading";
import useSelectorCart from "hooks/useSelectorCart";
import React, { FC, useCallback, useState } from "react";
import { useDispatch } from "react-redux";
import { useNavigate } from "react-router";
import { useRecoilValue, useResetRecoilState, useSetRecoilState } from "recoil";
import { getCartSuccessAction } from "redux/cart/Actions";
import {
	lastOrderState,
	orderNoteState,
	selectedPaymentMethodState,
	selectedStoreNameState
} from "state";
import { removeFromLocalStorage } from "utils/local-storage";
import { Box, Button, Text } from "zmp-ui";

export const CartPreview: FC = () => {
	const cart = useSelectorCart();
	const navigate = useNavigate();
	const [isLoading, setIsLoading] = useState<boolean>(false);
	const dispatch = useDispatch();
	const storeName = useRecoilValue(selectedStoreNameState);
	const paymentMethod = useRecoilValue(selectedPaymentMethodState);
	const note = useRecoilValue(orderNoteState);
	const setLastOrder = useSetRecoilState(lastOrderState);
	const resetNote = useResetRecoilState(orderNoteState);

	const handleSuccess = useCallback(() => {
		setIsLoading(true);
		const orderId = `SOL-${Date.now().toString().slice(-6)}`;
		setLastOrder({
			orderId,
			createdAt: new Date().toLocaleString("vi-VN"),
			storeName,
			paymentMethod: paymentMethod === "zalopay" ? "ZaloPay / QR (chờ ký MAC)" : "Thanh toán tại nhà hàng",
			note: note.trim(),
			totalQuantity: cart.totalQuantity,
			totalPrice: cart.totalPrice
		});
		removeFromLocalStorage(KEY_LOCAL_STORAGE.KEY_CART);
		dispatch(getCartSuccessAction([]));
		resetNote();

		setTimeout(() => {
			navigate("/success", { state: { orderId } });
			setIsLoading(false);
		}, 800);
	}, [cart.totalPrice, cart.totalQuantity, dispatch, navigate, note, paymentMethod, resetNote, setLastOrder, storeName]);

	if (isLoading) return <CoreLoading />;

	return (
		<Box flex className="sticky bottom-0 bg-background p-4 space-x-4">
			<Box flex flexDirection="column" justifyContent="space-between" className="min-w-[120px] flex-none">
				<Text className="text-gray" size="xSmall">
					{cart.totalQuantity} sản phẩm
				</Text>
				<Text.Title size="large">
					<DisplayPrice>{cart.totalPrice}</DisplayPrice>
				</Text.Title>
			</Box>

			<Button type="highlight" fullWidth onClick={handleSuccess} disabled={cart?.cart?.length > 0 ? false : true}>
				Đặt hàng
			</Button>
		</Box>
	);
};
