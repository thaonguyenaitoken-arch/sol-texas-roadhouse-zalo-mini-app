import React, { FC } from "react";
import { useRecoilState } from "recoil";
import { contactState } from "state";
import { Box, Text } from "zmp-ui";

const inputClass = "w-full border border-divider rounded-lg px-3 py-2 text-sm bg-background focus:outline-none";

export const ContactForm: FC = () => {
	const [contact, setContact] = useRecoilState(contactState);
	const update = (key: keyof typeof contact) => (e: React.ChangeEvent<HTMLInputElement>) =>
		setContact({ ...contact, [key]: e.target.value });

	return (
		<Box className="space-y-2">
			<input
				className={inputClass}
				aria-label="Tên người đặt"
				placeholder="Tên người đặt"
				autoComplete="name"
				maxLength={80}
				value={contact.name}
				onChange={update("name")}
			/>
			<Box flex className="space-x-2">
				<input
					className={`${inputClass} flex-1 min-w-0`}
					aria-label="Số điện thoại"
					placeholder="Số điện thoại"
					type="tel"
					autoComplete="tel"
					maxLength={16}
					value={contact.phone}
					onChange={update("phone")}
				/>
				<input
					className={`${inputClass} text-center`}
					style={{ width: 64 }}
					aria-label="Số khách"
					placeholder="Số khách"
					type="number"
					inputMode="numeric"
					min={1}
					max={50}
					value={contact.guests}
					onChange={update("guests")}
				/>
				<Text size="small" className="text-gray my-auto flex-none">
					khách
				</Text>
			</Box>
			<Text size="xxSmall" className="text-gray">
				Nhà hàng dùng thông tin này để gọi xác nhận đặt bàn.
			</Text>
		</Box>
	);
};
