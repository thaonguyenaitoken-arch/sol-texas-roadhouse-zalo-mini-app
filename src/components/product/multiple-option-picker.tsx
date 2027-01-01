import { DisplayPriceChange } from "components/display/price-change";
import React, { FC } from "react";
import { ProductField, ProductVariants } from "types/product";
import { Box, Checkbox, Text } from "zmp-ui";

export const MultipleOptionPicker: FC<{
	product: ProductField;
	variant: ProductVariants;
	value: string[];
	onChange: (value: string[]) => void;
}> = ({ product, variant, value, onChange }) => {
	const maxSelections = variant.key === "sides" ? 2 : Infinity;
	return (
		<Box my={8} className="space-y-2">
			<Box flex justifyContent="space-between" alignItems="center">
				<Text.Title size="small">{variant.label}</Text.Title>
				{maxSelections === 2 && (
					<Text size="xxSmall" className="text-gray">
						Chọn tối đa 2 món ({value.length}/2)
					</Text>
				)}
			</Box>
			<Checkbox.Group
				className="flex flex-col space-y-2"
				name={variant.key}
				options={variant.options?.map((option) => ({
					className: "last-of-type:mr-2",
					value: option.key,
					label: (
						<div className="w-full">
							<span className="flex-1">{option.label}</span>
							<span className="absolute right-0">
								<DisplayPriceChange option={option}>{product}</DisplayPriceChange>
							</span>
						</div>
					) as any
				}))}
				value={value}
				defaultValue={value}
				onChange={(selectedOptions: string[]) => {
					if (selectedOptions.length <= maxSelections) {
						onChange(selectedOptions);
					} else {
						onChange(selectedOptions.slice(selectedOptions.length - maxSelections));
					}
				}}
			/>
		</Box>
	);
};
