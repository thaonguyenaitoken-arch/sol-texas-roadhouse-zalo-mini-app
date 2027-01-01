import { ActionSheet } from "components/fullscreen-sheet";
import { ListItem } from "components/list-item";
import CoreLoading from "components/SpinnerLoading";
import useStores from "hooks/useSelectorStore";
import React, { FC, useEffect, useState } from "react";
import { createPortal } from "react-dom";
import { useDispatch } from "react-redux";
import { getPlaceholderInitiate } from "redux/store/Actions";
import { useRecoilState } from "recoil";
import { selectedStoreNameState } from "state";
import { StoreItem } from "types/store";
import { displayDistance } from "utils/location";

export const StorePicker: FC = () => {
	const { store: allStores, isLoading } = useStores();
	// Thực đơn hiện chỉ có món Texas Roadhouse nên chỉ nhận đặt bàn cho thương hiệu này
	const store = allStores.filter((s) => s.fields.name.startsWith("Texas Roadhouse"));

	const [isVisible, setVisible] = useState(false);
	const [selected, setSelected] = useState<StoreItem>();
	const [selectedStoreName, setSelectedStoreName] = useRecoilState(selectedStoreNameState);
	const dispatch = useDispatch();

	const handleSelectedStoreIndex = (index: number) => {
		const picked = store[index];
		setSelected(picked);
		if (picked?.fields?.name) {
			setSelectedStoreName(picked.fields.name);
		}
		setVisible(false);
	};

	useEffect(() => {
		if (isVisible) dispatch(getPlaceholderInitiate());
	}, [isVisible]);

	return (
		<React.Fragment>
			<ListItem
				onClick={() => setVisible(true)}
				title={selected ? selected?.fields.name : selectedStoreName}
				subtitle={
					selected
						? selected?.fields.address
						: "Gian B1-39, Tầng B1, Landmark 81, 772 Điện Biên Phủ, P. Thạnh Mỹ Tây, TP. HCM"
				}
			/>
			{isLoading ? (
				<CoreLoading />
			) : (
				<>
					{store.length > 0 &&
						createPortal(
							<ActionSheet
								title="Các cửa hàng ở gần bạn"
								visible={isVisible}
								onClose={() => setVisible(false)}
								actions={[
									store.map((store: StoreItem & { fields: { distance?: number } }, i) => ({
										text: store.fields.distance
											? `${store.fields.name} - ${displayDistance(store.fields.distance)}`
											: store.fields.name,
										onClick: () => {
											handleSelectedStoreIndex(i);
										}
									})),
									[{ text: "Đóng", close: true, danger: true }]
								]}
							></ActionSheet>,
							document.body
						)}
				</>
			)}
		</React.Fragment>
	);
};
