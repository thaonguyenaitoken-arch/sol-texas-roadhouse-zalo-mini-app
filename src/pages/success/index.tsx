import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC } from "react";
import { useNavigate } from "react-router";
import { useRecoilValue } from "recoil";
import { lastOrderState } from "state";
import success from "static/success.gif";
import thanksAnimation from "static/thanks.gif";
import { Box, Button, Header, Page, Text } from "zmp-ui";

const SuccessPage: FC = () => {
	const navigate = useNavigate();
	const lastOrder = useRecoilValue(lastOrderState);
	const { brand } = useCurrentBrand();

	const displayBrandName = lastOrder?.brandName || brand.name;
	const displayHotline = lastOrder?.hotline || brand.hotline;
	const displayHours = lastOrder?.openingHoursLabel || brand.openingHoursLabel;

	return (
		<Page className="flex flex-col justify-center h-[100vh]">
			<Header title="Yêu cầu đặt bàn" />
			<Box
				flexDirection="column"
				flex
				alignItems="center"
				justifyContent="center"
				className="bg-background h-full space-y-4 px-4"
			>
				{lastOrder?.sent && (
					<div className="pyro">
						<div className="before"></div>
						<div className="after"></div>
					</div>
				)}
				{lastOrder?.sent && (
					<>
						<img src={thanksAnimation} alt="" className="w-64 mx-auto" />
						<img src={success} className="w-28 h-28 object-cover" alt="" />
					</>
				)}
				<Text className="font-bold text-2xl text-slate-700">
					{lastOrder?.sent ? "Cảm ơn quý khách!" : "Yêu cầu chưa được gửi"}
				</Text>
				<Text className="text-sm text-slate-500 text-center">
					{lastOrder?.sent ? (
						<>
							Yêu cầu tới <strong>{displayBrandName}</strong> đã được ghi nhận. Bàn chỉ được giữ sau khi
							nhà hàng gọi xác nhận.
						</>
					) : (
						<>
							Đây là <strong>bản dùng thử</strong>, yêu cầu chưa được gửi tới nhà hàng. Để đặt bàn, vui
							lòng gọi <strong>{displayHotline}</strong>.
						</>
					)}
				</Text>
				{lastOrder?.specialDateNotice && (
					<Text size="xSmall" className="text-amber-700 font-medium text-center">
						{lastOrder.specialDateNotice}
					</Text>
				)}
				{lastOrder && (
					<Box className="w-full max-w-sm bg-white rounded-xl p-4 space-y-1.5 border border-slate-200 text-left">
						<Text size="xSmall" className="font-bold" style={{ color: "#B81D24" }}>
							Mã đơn: {lastOrder.orderId}
						</Text>
						<Text size="xSmall" className="text-slate-600">
							Thương hiệu: {displayBrandName}
						</Text>
						<Text size="xSmall" className="text-slate-600">
							Chi nhánh: {lastOrder.storeName}
						</Text>
						<Text size="xSmall" className="text-slate-600">
							Giờ đến: {lastOrder.scheduledAt}
						</Text>
						<Text size="xSmall" className="text-slate-600">
							{lastOrder.totalQuantity === 0 ? (
								"Hình thức: Chỉ đặt bàn, chưa chọn món"
							) : (
								<>
									Số lượng: {lastOrder.totalQuantity} món • Tổng:{" "}
									<strong>{lastOrder.totalPrice.toLocaleString("vi-VN")}đ</strong>
								</>
							)}
						</Text>
						<Text size="xSmall" className="text-slate-600">
							Thanh toán: {lastOrder.paymentMethod}
						</Text>
						{lastOrder.note && (
							<Text size="xSmall" className="text-slate-600">
								Ghi chú: {lastOrder.note}
							</Text>
						)}
						<Text size="xxSmall" className="text-slate-400 pt-1">
							Hotline hỗ trợ: {displayHotline} • {displayHours}
						</Text>
					</Box>
				)}
				<Button size="medium" className="mt-2" onClick={() => navigate("/")}>
					Trở về trang chủ
				</Button>
			</Box>
		</Page>
	);
};

export default SuccessPage;
