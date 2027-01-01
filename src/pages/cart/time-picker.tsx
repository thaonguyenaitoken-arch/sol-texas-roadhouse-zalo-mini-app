import { getServiceSlots, getSpecialDateNotice } from "data/brands";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC, useEffect, useMemo, useState } from "react";
import { useRecoilState } from "recoil";
import { selectedDeliveryTimeState } from "state";
import { displayDate, displayTime } from "utils/date";
import { matchStatusBarColor } from "utils/device";
import { Box, Picker, Text } from "zmp-ui";

const DAY_COUNT = 7;
const DAY_MS = 24 * 60 * 60 * 1000;

const startOfDay = (value: number | Date) => new Date(value).setHours(0, 0, 0, 0);

const atMinutes = (day: number, minutes: number) => {
	const d = new Date(day);
	d.setHours(0, minutes, 0, 0);
	return d;
};

export const TimePicker: FC = () => {
	const { brand } = useCurrentBrand();
	const [deliveryTime, setDeliveryTime] = useRecoilState(selectedDeliveryTimeState);

	const days = useMemo(() => {
		const today = startOfDay(new Date());
		const first = getServiceSlots(brand, today).length ? today : startOfDay(today + 1.5 * DAY_MS);
		return Array.from({ length: DAY_COUNT }, (_, i) => {
			const d = new Date(first);
			d.setDate(d.getDate() + i);
			return startOfDay(d);
		});
	}, [brand]);

	const [day, setDay] = useState(() => {
		// Giữ ngày giờ khách đã chọn khi rời giỏ hàng rồi quay lại
		const chosen = startOfDay(deliveryTime);
		return days.includes(chosen) ? chosen : days[0];
	});
	const slots = useMemo(() => getServiceSlots(brand, day), [brand, day]);
	const [minutes, setMinutes] = useState(() => {
		const d = new Date(deliveryTime);
		return d.getHours() * 60 + d.getMinutes();
	});

	useEffect(() => {
		if (!days.includes(day)) setDay(days[0]);
	}, [days, day]);

	const selected = slots.includes(minutes) ? minutes : (slots[0] ?? 0);
	const specialNotice = useMemo(() => getSpecialDateNotice(brand, day), [brand, day]);

	useEffect(() => {
		if (slots.length > 0) {
			setDeliveryTime(+atMinutes(day, selected));
		}
	}, [day, selected, slots.length, setDeliveryTime]);

	const data = useMemo(
		() => [
			{
				name: "time",
				options: slots.map((m) => ({
					displayName: displayTime(atMinutes(day, m)),
					value: m
				}))
			},
			{
				name: "date",
				options: days.map((d) => ({
					displayName: displayDate(new Date(d), true),
					value: d
				}))
			}
		],
		[slots, days, day]
	);

	return (
		<Box className="space-y-1">
			<Picker
				mask
				maskClosable
				onVisibilityChange={(visible) => matchStatusBarColor(visible)}
				inputClass="border-none bg-transparent text-sm text-primary font-medium text-md m-0 p-0 h-auto"
				placeholder="Chọn giờ đến"
				title="Giờ đến nhà hàng"
				value={{ time: selected, date: day }}
				formatPickedValueDisplay={({ date, time }) =>
					date && time
						? `${displayTime(atMinutes(Number(date.value), Number(time.value)))}, ${displayDate(
								new Date(Number(date.value))
							)}`
						: "Chọn thời gian"
				}
				onChange={({ date, time }) => {
					if (date) setDay(Number(date.value));
					if (time) setMinutes(Number(time.value));
				}}
				data={data}
			/>
			{brand.id === "ksy" && (
				<Text size="xxSmall" className="text-amber-700 block">
					Nhà hàng sẽ xác nhận giờ
				</Text>
			)}
			{specialNotice && (
				<Text size="xxSmall" className="text-amber-700 font-medium block">
					{specialNotice}
				</Text>
			)}
		</Box>
	);
};
