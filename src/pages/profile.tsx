import { ListRenderer } from "components/list-renderer";
import { BRAND_LIST } from "data/brands";
import { useToBeImplemented } from "hooks";
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React, { FC } from "react";
import subscriptionDecor from "static/subscription-decor.svg";
import { Box, Header, Icon, Page, Text } from "zmp-ui";

const Subscription: FC = () => {
	const onClick = useToBeImplemented();
	return (
		<Box className="m-4" onClick={onClick}>
			<Box
				className="text-white rounded-xl p-4 space-y-2"
				style={{
					backgroundColor: "#B81D24",
					backgroundImage: `url(${subscriptionDecor})`,
					backgroundPosition: "right 8px center",
					backgroundRepeat: "no-repeat"
				}}
			>
				<Text.Title className="font-bold">Hội viên Sense Of Life (SOL)</Text.Title>
				<Text size="xxSmall">{BRAND_LIST.map((b) => b.shortName).join(" • ")}</Text>
			</Box>
		</Box>
	);
};

const Personal: FC = () => {
	const onClick = useToBeImplemented();

	return (
		<Box className="m-4">
			<ListRenderer
				title="Cá nhân"
				onClick={onClick}
				items={[
					{
						left: <Icon icon="zi-user" />,
						right: (
							<Box flex>
								<Text.Header className="flex-1 items-center font-normal">
									Thông tin tài khoản
								</Text.Header>
								<Icon icon="zi-chevron-right" />
							</Box>
						)
					},
					{
						left: <Icon icon="zi-clock-2" />,
						right: (
							<Box flex>
								<Text.Header className="flex-1 items-center font-normal">Lịch sử đơn hàng</Text.Header>
								<Icon icon="zi-chevron-right" />
							</Box>
						)
					}
				]}
				renderLeft={(item) => item.left}
				renderRight={(item) => item.right}
			/>
		</Box>
	);
};

const Other: FC = () => {
	const onClick = useToBeImplemented();

	return (
		<Box className="m-4">
			<ListRenderer
				title="Khác"
				onClick={onClick}
				items={[
					{
						left: <Icon icon="zi-star" />,
						right: (
							<Box flex>
								<Text.Header className="flex-1 items-center font-normal">Đánh giá đơn hàng</Text.Header>
								<Icon icon="zi-chevron-right" />
							</Box>
						)
					},
					{
						left: <Icon icon="zi-call" />,
						right: (
							<Box flex>
								<Text.Header className="flex-1 items-center font-normal">Liên hệ và góp ý</Text.Header>
								<Icon icon="zi-chevron-right" />
							</Box>
						)
					}
				]}
				renderLeft={(item) => item.left}
				renderRight={(item) => item.right}
			/>
		</Box>
	);
};

const ProfilePage: FC = () => {
	const { brand, hotline, activeStore } = useCurrentBrand();
	return (
		<Page>
			<Header showBackIcon={false} title={`SOL Dining • ${brand.shortName}`} />
			<Subscription />
			<Box className="mx-4 p-4 bg-white rounded-xl space-y-1">
				<Text.Title size="small" style={{ color: brand.color }}>
					{brand.name}
				</Text.Title>
				<Text size="xSmall" className="text-gray">
					Vận hành bởi: Công ty CP Sense Of Life (SOL)
				</Text>
				{activeStore && (
					<Text size="xSmall" className="text-gray">
						{activeStore.fields.name}: {activeStore.fields.address}
					</Text>
				)}
				<Text size="xSmall" className="text-gray">
					Hotline: {hotline} • {brand.openingHoursLabel}
				</Text>
			</Box>
			<Personal />
			<Other />
		</Page>
	);
};

export default ProfilePage;
