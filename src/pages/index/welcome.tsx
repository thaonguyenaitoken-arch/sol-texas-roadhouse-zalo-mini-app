// eslint-disable-next-line eslint-comments/disable-enable-pair
/* eslint-disable jsx-a11y/alt-text */
//* LIB
import React from "react";
import { useRecoilValueLoadable } from "recoil";
import { userState } from "state";
//* IMPORT
import logo from "static/logo.png";
import { getConfig } from "utils/config";
import { Box, Header, Text } from "zmp-ui";

import appConfig from "../../../app-config.json";

export const Welcome: React.FC = () => {
	const user = useRecoilValueLoadable(userState);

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
								<Text.Title size="small">{appConfig.app.title}</Text.Title>
								{user.state === "hasValue" && user.contents?.name ? (
									<Text size="xxSmall" className="text-gray">
										Chào {user.contents.name}! • B1-39 Landmark 81
									</Text>
								) : (
									<Text size="xxSmall" className="text-gray">
										Sense Of Life • B1-39 Landmark 81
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
