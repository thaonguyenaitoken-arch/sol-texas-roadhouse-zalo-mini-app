import {
	Brand,
	BrandId,
	getBrand,
	getBrandCategoriesForStore,
	getBrandProductsForStore,
	getSpecialDateNotice,
	getStoreHotline,
	isMenuAvailableForStore
} from "data/brands";
import { useCallback, useMemo } from "react";
import { useDispatch } from "react-redux";
import { useRecoilState, useRecoilValue } from "recoil";
import { setActiveBrandCartAction } from "redux/cart/Actions";
import { selectedBrandState, selectedDeliveryTimeState, selectedStoreNameState } from "state";

export const useCurrentBrand = () => {
	const dispatch = useDispatch();
	const [brandId, setBrandId] = useRecoilState(selectedBrandState);
	const [storeName, setStoreName] = useRecoilState(selectedStoreNameState);
	const scheduledTime = useRecoilValue(selectedDeliveryTimeState);

	const brand: Brand = useMemo(() => getBrand(brandId), [brandId]);

	// Always guarantee the active store belongs to the current brand.
	const activeStore = useMemo(
		() => brand.stores.find((s) => s.fields.name === storeName) ?? brand.stores[0],
		[brand, storeName]
	);

	const activeStoreName = activeStore?.fields.name ?? "";
	const menuAvailable = useMemo(
		() => isMenuAvailableForStore(brand, activeStoreName),
		[brand, activeStoreName]
	);
	const specialDateNotice = useMemo(
		() => getSpecialDateNotice(brand, scheduledTime),
		[brand, scheduledTime]
	);
	const products = useMemo(
		() => getBrandProductsForStore(brand, activeStoreName),
		[brand, activeStoreName]
	);
	const categories = useMemo(
		() => getBrandCategoriesForStore(brand, activeStoreName),
		[brand, activeStoreName]
	);

	const selectBrand = useCallback(
		(nextId: BrandId) => {
			const nextBrand = getBrand(nextId);
			setBrandId(nextId);
			setStoreName(nextBrand.stores[0]?.fields.name ?? "");
			dispatch(setActiveBrandCartAction(nextId));
		},
		[dispatch, setBrandId, setStoreName]
	);

	return {
		brandId,
		brand,
		activeStore,
		activeStoreName,
		hotline: getStoreHotline(brand, activeStoreName),
		setStoreName,
		selectBrand,
		menuAvailable,
		specialDateNotice,
		products,
		categories
	};
};
