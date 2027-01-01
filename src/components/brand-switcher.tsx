import { BRAND_LIST } from "data/brands";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC } from "react";
import { useSelector } from "react-redux";
import { useNavigate } from "react-router";
import { RootState } from "redux/rootReducer";
import { Box, Button, Text } from "zmp-ui";

export const BrandSwitcher: FC = () => {
	const { brandId, brand, selectBrand, activeStoreName, hotline } = useCurrentBrand();
	const cartsByBrand = useSelector((state: RootState) => state.cart.cartsByBrand);
	const navigate = useNavigate();

	return (
		<Box className="bg-white px-4 pt-2 pb-3 space-y-2 border-b border-divider">
			<div className="grid grid-cols-3 gap-2">
				{BRAND_LIST.map((b) => {
					const active = b.id === brandId;
					const count = (cartsByBrand?.[b.id] ?? []).reduce((sum, item) => sum + item.quantity, 0);
					return (
						<button
							key={b.id}
							type="button"
							onClick={() => selectBrand(b.id)}
							className={`px-2 py-2 rounded-lg text-xs font-semibold border transition flex items-center justify-center gap-1 ${
								active ? "text-white border-transparent shadow-sm" : "bg-background text-gray border-divider"
							}`}
							style={active ? { backgroundColor: b.color } : undefined}
						>
							<span className="truncate">{b.shortName}</span>
							{count > 0 && (
								<span
									className={`px-1.5 rounded-full text-[10px] font-bold ${
										active ? "bg-white text-black" : "bg-black/10 text-black"
									}`}
								>
									{count}
								</span>
							)}
						</button>
					);
				})}
			</div>
			<Box flex justifyContent="space-between" alignItems="center" className="gap-2">
				<Box className="min-w-0 flex-1">
					<Text size="xxSmall" className="font-semibold truncate" style={{ color: brand.color }}>
						{brand.name} • {hotline}
					</Text>
					<Text size="xxSmall" className="text-gray truncate">
						{activeStoreName} • {brand.openingHoursLabel}
					</Text>
				</Box>
				<Button
					size="small"
					variant="secondary"
					onClick={() => navigate("/cart")}
					className="flex-none"
				>
					Đặt bàn
				</Button>
			</Box>
		</Box>
	);
};
