//* LIB
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React from "react";
import { useRecoilValueLoadable } from "recoil";
import { userState } from "state";
//* IMPORT
import logo from "static/logo.png";
import { getConfig } from "utils/config";
import { Box, Header, Text } from "zmp-ui";

export const Welcome: React.FC = () => {
	const user = useRecoilValueLoadable(userState);
	const { brand } = useCurrentBrand();

	return (
		<React.Fragment>
			<Header
				className="app-header no-border pl-4 flex-none pb-[6px]"
				showBackIcon={false}
				title={
					(
						<Box flex alignItems="center" className="space-x-2">
							<img
								className="w-8 h-8 rounded-lg border-inset"
								src={getConfig((c) => c.template.headerLogo) || logo}
								alt="Sense Of Life"
							/>
							<Box>
								<Text.Title size="small">SOL Dining • {brand.shortName}</Text.Title>
								{user.state === "hasValue" && user.contents?.name ? (
									<Text size="xxSmall" className="text-gray">
										Chào {user.contents.name}! • {brand.hotline}
									</Text>
								) : (
									<Text size="xxSmall" className="text-gray">
										Sense Of Life • {brand.hotline}
									</Text>
								)}
							</Box>
						</Box>
					) as unknown as string
				}
			/>
		</React.Fragment>
	);
};
