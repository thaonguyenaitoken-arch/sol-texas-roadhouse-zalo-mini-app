import { PaymentMethodSkeleton } from "components/skeletons";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import usePaymentMethod from "hooks/useSelectorPaymentMethod";
import React, { useEffect } from "react";
import { useDispatch } from "react-redux";
import { useRecoilState } from "recoil";
import { getPaymentMethodInitiate } from "redux/payment-method/Actions";
import { selectedPaymentMethodState } from "state";
import { Box, Radio, Text } from "zmp-ui";

export const Transfer = () => {
	const [selectedOption, setSelectedOption] = useRecoilState(selectedPaymentMethodState);
	const { brand } = useCurrentBrand();
	const dispatch = useDispatch();

	const { paymentMethod, isLoading } = usePaymentMethod();

	const handleRadioChange = (selectedValue: string) => {
		setSelectedOption(selectedValue);
	};

	useEffect(() => {
		dispatch(getPaymentMethodInitiate());
	}, []);

	return (
		<Box className="space-y-3 px-4">
			<Text.Header>Phương thức thanh toán</Text.Header>
			<Box className="bg-background rounded-xl space-y-8">
				<Box className="space-y-8 p-4">
					{isLoading ? (
						<PaymentMethodSkeleton numberMethod={2} />
					) : (
						<>
							{paymentMethod?.map((item, index) => (
								<Box key={index} className="space-y-2">
									<Box className="flex flex-row items-center justify-between">
										<Box className="flex flex-row items-center space-x-2">
											{item.fields.image && (
												<img src={item.fields.image} className="w-8 h-8 p-1 rounded" alt="payment" />
											)}
											<Text>{item.fields.title}</Text>
										</Box>
										<Radio
											name="paymentOption"
											size="medium"
											value={item.fields.value}
											checked={selectedOption === item.fields.value}
											onChange={() => handleRadioChange(item.fields.value)}
										/>
									</Box>

									{selectedOption === "zalopay" && item.fields.value === "zalopay" && (
										<Box className="p-3 rounded-lg bg-white space-y-1">
											<Text className="text-xs font-medium">
												ZaloPay / Chuyển khoản QR — {brand.name}
											</Text>
											<Text className="text-xs text-gray">
												Thanh toán trực tuyến sẽ kích hoạt sau khi cấu hình backend ký MAC (`OI-0003`) & Zalo Mini App ID (`OI-0004`). Vui lòng chọn thanh toán tại nhà hàng khi thử nghiệm.
											</Text>
										</Box>
									)}
									<Box className="flex-1 min-w-0 relative">
										{index !== paymentMethod.length - 1 && (
											<hr className="absolute left-0 -right-4 -bottom-4 border-divider border-t-[0.5px]"></hr>
										)}
									</Box>
								</Box>
							))}
						</>
					)}
				</Box>
			</Box>
		</Box>
	);
};
