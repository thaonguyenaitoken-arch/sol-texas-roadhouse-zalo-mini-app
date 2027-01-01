import { KEY_LOCAL_STORAGE } from "common/constants";
import { DisplayPrice } from "components/display/price";
import useSelectorCart from "hooks/useSelectorCart";
import React, { FC, useRef, useState } from "react";
import { useDispatch } from "react-redux";
import { useNavigate } from "react-router";
import { useRecoilValue, useResetRecoilState, useSetRecoilState } from "recoil";
import { getCartSuccessAction } from "redux/cart/Actions";
import { createOrderId, isOrderEndpointReady, normalizePhone, submitOrder, toOrderItems } from "services/order";
import {
	contactState,
	lastOrderState,
	orderNoteState,
	selectedDeliveryTimeState,
	selectedStoreNameState
} from "state";
import { displayDate, displayTime } from "utils/date";
import { removeFromLocalStorage } from "utils/local-storage";
import { getUserID } from "zmp-sdk";
import { Box, Button, Text } from "zmp-ui";

const PAYMENT_AT_RESTAURANT = "Thanh toán tại nhà hàng";

export const CartPreview: FC = () => {
	const cart = useSelectorCart();
	const navigate = useNavigate();
	const dispatch = useDispatch();
	const [isSending, setIsSending] = useState(false);
	const [error, setError] = useState("");
	// Giữ nguyên mã đơn khi gửi lại để Google Sheet không ghi trùng
	const orderIdRef = useRef("");
	const storeName = useRecoilValue(selectedStoreNameState);
	const contact = useRecoilValue(contactState);
	const scheduledTime = useRecoilValue(selectedDeliveryTimeState);
	const note = useRecoilValue(orderNoteState);
	const setLastOrder = useSetRecoilState(lastOrderState);
	const resetNote = useResetRecoilState(orderNoteState);

	const handleSubmit = async () => {
		if (isSending) return;
		const customerName = contact.name.trim();
		const phone = normalizePhone(contact.phone);
		const guests = Number(contact.guests);
		if (!customerName) return setError("Vui lòng nhập tên người đặt.");
		if (!phone) return setError("Số điện thoại chưa đúng, cần 10 số bắt đầu bằng 0.");
		if (!Number.isInteger(guests) || guests < 1 || guests > 50) return setError("Số khách từ 1 đến 50.");

		setError("");
		setIsSending(true);
		orderIdRef.current = orderIdRef.current || createOrderId();
		const orderId = orderIdRef.current;
		const time = new Date(scheduledTime);
		const scheduledAt = `${displayTime(time)} ${displayDate(time)}`;
		const sent = isOrderEndpointReady();

		if (sent) {
			// ID dùng chung cho mọi Mini App thuộc cùng một Zalo App
			const userId = await getUserID({}).catch((err) => {
				console.warn("getUserID failed, order is sent without Zalo ID", err);
				return "";
			});
			try {
				await submitOrder({
					orderId,
					brand: "Texas Roadhouse",
					store: storeName,
					customerName,
					phone,
					guests,
					scheduledAt,
					items: toOrderItems(cart.cart),
					totalQuantity: cart.totalQuantity,
					totalPrice: cart.totalPrice,
					paymentMethod: PAYMENT_AT_RESTAURANT,
					note: note.trim(),
					userId,
					appVersion: "6"
				});
			} catch (err) {
				console.warn("submitOrder failed", err);
				setIsSending(false);
				return setError("Chưa xác nhận được đơn. Bạn thử lại hoặc gọi 0888 153 689.");
			}
		}

		setLastOrder({
			orderId,
			createdAt: new Date().toLocaleString("vi-VN"),
			storeName,
			paymentMethod: PAYMENT_AT_RESTAURANT,
			note: note.trim(),
			totalQuantity: cart.totalQuantity,
			totalPrice: cart.totalPrice,
			scheduledAt,
			sent
		});
		orderIdRef.current = "";
		removeFromLocalStorage(KEY_LOCAL_STORAGE.KEY_CART);
		dispatch(getCartSuccessAction([]));
		resetNote();
		setIsSending(false);
		return navigate("/success", { state: { orderId } });
	};

	return (
		<Box className="sticky bottom-0 bg-background p-4 space-y-2">
			{error && (
				<Text size="xSmall" className="text-red-700" role="alert">
					{error}
				</Text>
			)}
			<Text className="text-gray" size="xxSmall">
				Giá chưa gồm 5% phí phục vụ và VAT.
			</Text>
			<Box flex className="space-x-4">
				<Box flex flexDirection="column" justifyContent="space-between" className="min-w-[120px] flex-none">
					<Text className="text-gray" size="xSmall">
						{cart.totalQuantity} món
					</Text>
					<Text.Title size="large">
						<DisplayPrice>{cart.totalPrice}</DisplayPrice>
					</Text.Title>
				</Box>
				<Button
					type="highlight"
					fullWidth
					loading={isSending}
					onClick={handleSubmit}
					disabled={isSending || !cart?.cart?.length}
				>
					Gửi yêu cầu
				</Button>
			</Box>
		</Box>
	);
};
