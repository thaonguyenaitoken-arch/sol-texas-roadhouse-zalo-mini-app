import React, { FC, useEffect, useMemo, useState } from "react";
import { useSetRecoilState } from "recoil";
import { selectedDeliveryTimeState } from "state";
import { displayDate, displayHalfAnHourTimeRange } from "utils/date";
import { matchStatusBarColor } from "utils/device";
import { Picker } from "zmp-ui";

const DAY_COUNT = 5;
const SLOT_MINUTES = 30;
const DAY_MS = 24 * 60 * 60 * 1000;

const startOfDay = (value: number | Date) => new Date(value).setHours(0, 0, 0, 0);

const atMinutes = (day: number, minutes: number) => {
	const d = new Date(day);
	d.setHours(0, minutes, 0, 0);
	return d;
};

/** Các khung giờ còn đặt được trong ngày, tính bằng phút từ 0h để giá trị không đổi khi khách đổi ngày. */
const getSlots = (day: number) => {
	const time = new Date(day);
	time.setHours(10);
	const endTime = new Date(day);
	endTime.setHours(22);
	const now = Date.now();
	const slots: number[] = [];
	// Khung cuối bắt đầu trước giờ đóng cửa
	while (time < endTime) {
		if (+time >= now) slots.push(time.getHours() * 60 + time.getMinutes());
		time.setMinutes(time.getMinutes() + SLOT_MINUTES);
	}
	return slots;
};

export const TimePicker: FC = () => {
	const setDeliveryTime = useSetRecoilState(selectedDeliveryTimeState);
	const days = useMemo(() => {
		const today = startOfDay(new Date());
		const first = getSlots(today).length ? today : startOfDay(today + 1.5 * DAY_MS);
		return Array.from({ length: DAY_COUNT }, (_, i) => startOfDay(new Date(first).setDate(new Date(first).getDate() + i)));
	}, []);
	const [day, setDay] = useState(days[0]);
	const [minutes, setMinutes] = useState(() => getSlots(days[0])[0]);

	const slots = useMemo(() => getSlots(day), [day]);
	const selected = slots.includes(minutes) ? minutes : slots[0];

	useEffect(() => {
		setDeliveryTime(+atMinutes(day, selected));
	}, [day, selected]);

	const data = useMemo(
		() => [
			{
				name: "time",
				options: slots.map((m) => ({ displayName: displayHalfAnHourTimeRange(atMinutes(day, m)), value: m }))
			},
			{
				name: "date",
				options: days.map((d) => ({ displayName: displayDate(new Date(d), true), value: d }))
			}
		],
		[slots, days, day]
	);

	return (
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
					? `${displayHalfAnHourTimeRange(atMinutes(Number(date.value), Number(time.value)))}, ${displayDate(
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
	);
};
