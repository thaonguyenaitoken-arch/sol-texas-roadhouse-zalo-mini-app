//* LIB
// eslint-disable-next-line import/order
import { debounce } from "lodash";
import { useEffect, useMemo, useState } from "react";
// eslint-disable-next-line import/order
import { useSelector, useDispatch } from "react-redux";

//* IMPORT
import { useCurrentBrand } from "hooks/useCurrentBrand";
import { RootState } from "redux/rootReducer";
import { getProductSearchKey } from "redux/search/Actions";
import { ProductItem } from "types/product";

const useSearchProducts = () => {
	const dispatch = useDispatch();
	const { products, specialDateNotice } = useCurrentBrand();

	const [keySearch, setKeySearch] = useState("");
	const [isMounted, setIsMounted] = useState(false);

	const filteredProducts = useMemo(() => {
		if (specialDateNotice) return [] as ProductItem[];
		if (isMounted && keySearch) {
			const needle = keySearch.toLocaleLowerCase();
			return products.filter((product) => {
				const haystack =
					(product.fields.name ?? "").toLocaleLowerCase() +
					" " +
					(product.fields.description ?? "").toLocaleLowerCase();
				return haystack.includes(needle);
			}) as ProductItem[];
		}
		return [] as ProductItem[];
	}, [keySearch, products, isMounted, specialDateNotice]);

	const debouncedSearch = useMemo(
		() =>
			debounce((searchKey: string) => {
				setKeySearch(searchKey);
			}, 300),
		[]
	);

	useEffect(() => {
		if (!isMounted) {
			setIsMounted(true);
			return;
		}
		dispatch(getProductSearchKey(filteredProducts as any));
	}, [keySearch, products, specialDateNotice]);

	return {
		keySearch,
		debouncedSearch
	};
};

export default useSearchProducts;

export const useSelectSearch = () => {
	const state = useSelector((state: RootState) => state.searchProducts);
	return state;
};
