import { BrandSwitcher } from "components/brand-switcher";
import { Divider } from "components/divider";
import React, { FC, Suspense } from "react";
import { Box, Page } from "zmp-ui";

import { Banner } from "./banner";
import { CategoriesDev } from "./categories";
import { Inquiry } from "./inquiry";
import { ProductList } from "./product-list";
import { Recommend } from "./recommend";
import { Welcome } from "./welcome";

const HomePage: FC = () => {
	return (
		<Page className="relative flex-1 flex flex-col bg-white">
			<Welcome />
			<BrandSwitcher />
			<Box className="flex-1 overflow-auto">
				<Inquiry />
				<Banner />
				<Suspense>
					<CategoriesDev />
				</Suspense>
				<Divider />
				<Recommend />
				<Divider />
				<ProductList />
				<Divider />
			</Box>
		</Page>
	);
};

export default HomePage;
