import { DisplayPrice } from "components/display/price";
import { RESERVE_ONLY_ITEM, validateBrandBooking } from "data/brands";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import useSelectorCart from "hooks/useSelectorCart";
import React, { FC, useRef, useState } from "react";
import { useDispatch } from "react-redux";
import { useNavigate } from "react-router";
import { useRecoilValue, useResetRecoilState, useSetRecoilState } from "recoil";
import { getCartSuccessAction } from "redux/cart/Actions";
import { createOrderId, isOrderEndpointReady, normalizePhone, submitOrder, toOrderItems } from "services/order";
import { contactState, lastOrderState, orderNoteState, selectedDeliveryTimeState } from "state";
import { displayDate, displayTime } from "utils/date";
import { getUserID } from "zmp-sdk";
import { Box, Button, Text } from "zmp-ui";

const PAYMENT_AT_RESTAURANT = "Thanh toán tại nhà hàng";

export const CartPreview: FC = () => {
	const cart = useSelectorCart();
	const { brand, brandId, activeStoreName, specialDateNotice } = useCurrentBrand();
	const navigate = useNavigate();
	const dispatch = useDispatch();
	const [isSending, setIsSending] = useState(false);
	const [error, setError] = useState("");
	// Giữ nguyên mã đơn khi gửi lại để Google Sheet không ghi trùng
	const orderIdRef = useRef("");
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

		const bookingValidationError = validateBrandBooking(brand, cart.cart, scheduledTime, activeStoreName);
		if (bookingValidationError) return setError(bookingValidationError);

		setError("");
		setIsSending(true);
		orderIdRef.current = orderIdRef.current || createOrderId();
		const orderId = orderIdRef.current;
		const time = new Date(scheduledTime);
		const scheduledAt = `${displayTime(time)} ${displayDate(time)}`;
		const isReserveOnly = cart.cart.length === 0;
		const items = isReserveOnly ? [RESERVE_ONLY_ITEM] : toOrderItems(cart.cart);
		const totalQuantity = isReserveOnly ? 0 : cart.totalQuantity;
		const totalPrice = isReserveOnly ? 0 : cart.totalPrice;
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
					brand: brand.name,
					store: activeStoreName,
					customerName,
					phone,
					guests,
					scheduledAt,
					items,
					totalQuantity,
					totalPrice,
					paymentMethod: PAYMENT_AT_RESTAURANT,
					note: specialDateNotice
						? [specialDateNotice, note.trim()].filter(Boolean).join(" • ")
						: note.trim(),
					userId,
					appVersion: "7"
				});
			} catch (err) {
				console.warn("submitOrder failed", err);
				setIsSending(false);
				return setError(`Chưa xác nhận được đơn. Bạn thử lại hoặc gọi ${brand.hotline}.`);
			}
		}

		setLastOrder({
			orderId,
			createdAt: new Date().toLocaleString("vi-VN"),
			brandId,
			brandName: brand.name,
			hotline: brand.hotline,
			openingHoursLabel: brand.openingHoursLabel,
			storeName: activeStoreName,
			paymentMethod: PAYMENT_AT_RESTAURANT,
			note: note.trim(),
			totalQuantity,
			totalPrice,
			scheduledAt,
			sent,
			isSpecialDate: Boolean(specialDateNotice),
			specialDateNotice: specialDateNotice ?? undefined
		});
		orderIdRef.current = "";
		dispatch(getCartSuccessAction([], brandId));
		resetNote();
		setIsSending(false);
		return navigate("/success", { state: { orderId } });
	};

	const isReserveOnly = !cart?.cart?.length;

	return (
		<Box className="sticky bottom-0 bg-background p-4 space-y-2">
			{error && (
				<Text size="xSmall" className="text-red-700" role="alert">
					{error}
				</Text>
			)}
			<Text className="text-gray" size="xxSmall">
				{brand.notice}
			</Text>
			<Box flex className="space-x-4">
				<Box flex flexDirection="column" justifyContent="space-between" className="min-w-[120px] flex-none">
					<Text className="text-gray" size="xSmall">
						{isReserveOnly ? "Chỉ đặt bàn" : `${cart.totalQuantity} món`}
					</Text>
					<Text.Title size="large">
						{isReserveOnly ? "0đ" : <DisplayPrice>{cart.totalPrice}</DisplayPrice>}
					</Text.Title>
				</Box>
				<Button type="highlight" fullWidth loading={isSending} onClick={handleSubmit} disabled={isSending}>
					{isReserveOnly ? "Đặt bàn" : "Gửi yêu cầu"}
				</Button>
			</Box>
		</Box>
	);
};
