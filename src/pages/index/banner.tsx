//* LIB
import { useCurrentBrand } from "hooks/useCurrentBrand";
import React from "react";
import { Autoplay, Pagination } from "swiper";
import { Swiper, SwiperSlide } from "swiper/react";
import { Box } from "zmp-ui";

export const Banner: React.FC = () => {
	const { brand } = useCurrentBrand();
	const banners = brand.banners;

	return (
		<Box className="bg-white" pb={4}>
			<Swiper
				key={brand.id}
				modules={[Autoplay, Pagination]}
				pagination={{
					clickable: true
				}}
				centeredSlides={true}
				autoplay={{
					delay: 3000,
					disableOnInteraction: false
				}}
				loop={banners.length > 1}
				cssMode
			>
				{banners.map((banner) => (
					<SwiperSlide key={banner.id} className="px-4">
						<Box
							className="w-full rounded-lg aspect-[2/1] bg-cover bg-center bg-skeleton"
							style={{ backgroundImage: `url(${banner.fields.image})` }}
						/>
					</SwiperSlide>
				))}
			</Swiper>
		</Box>
	);
};
