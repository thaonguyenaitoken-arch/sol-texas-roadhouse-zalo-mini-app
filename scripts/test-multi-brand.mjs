import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const read = (p) => fs.readFileSync(path.join(root, p), "utf8");

// Dynamically transpile TS modules with esbuild (bundled inside Vite) for real runtime assertions
const esbuild = await import("esbuild");
const outDir = path.join(root, ".tmp-test-build");
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });

const stubImagePlugin = {
	name: "stub-images",
	setup(build) {
		build.onLoad({ filter: /\.(jpg|jpeg|png|gif|svg)$/ }, (args) => ({
			contents: `export default ${JSON.stringify("stub://" + path.basename(args.path))};`,
			loader: "js"
		}));
	}
};

await esbuild.build({
	entryPoints: [
		"src/data/brands/index.ts",
		"src/utils/brand-storage.ts",
		"src/redux/cart/Reducer.ts",
		"src/redux/cart/Actions.ts"
	],
	bundle: true,
	format: "esm",
	platform: "node",
	outdir: outDir,
	tsconfig: "tsconfig.json",
	plugins: [stubImagePlugin],
	logLevel: "silent"
});

// Mock localStorage in Node
const mem = new Map();
globalThis.localStorage = {
	getItem: (k) => (mem.has(k) ? mem.get(k) : null),
	setItem: (k, v) => mem.set(k, String(v)),
	removeItem: (k) => mem.delete(k)
};

try {
	const brands = await import(`file://${outDir}/data/brands/index.js`);
	const storage = await import(`file://${outDir}/utils/brand-storage.js`);
	const cartActions = await import(`file://${outDir}/redux/cart/Actions.js`);
	const { default: CartReducer } = await import(`file://${outDir}/redux/cart/Reducer.js`);

	const {
		BRANDS,
		RESERVE_ONLY_ITEM,
		getBrandProductsForStore,
		getBrandCategoriesForStore,
		getServiceSlots,
		getSpecialDateNotice,
		isMenuAvailableForStore,
		validateBrandBooking,
		formatMinutes
	} = brands;

	// 1. Exact brand names sent in orders (for Google Sheet aggregation)
	assert.equal(BRANDS.texas.name, "Texas Roadhouse");
	assert.equal(BRANDS.s79.name, "S79 Japanese Teppanyaki");
	assert.equal(BRANDS.ksy.name, "Kohaku Sashimi & Yakiniku");

	// 2. Price notices
	assert.equal(BRANDS.ksy.notice, "Giá chưa gồm VAT và 3% phí phục vụ");
	assert.equal(BRANDS.s79.notice, "Giá chưa gồm phí dịch vụ 5% và VAT");

	// 3. S79 service windows: 11:00–13:30 and 17:30–20:45 (final slots EXACT)
	const normalDay = new Date("2027-01-02T00:00:00");
	const s79Slots = getServiceSlots(BRANDS.s79, normalDay, new Date("2027-01-01T00:00:00").getTime());
	assert.ok(s79Slots.includes(11 * 60), "S79 must include 11:00");
	assert.ok(s79Slots.includes(13 * 60 + 30), "S79 lunch must end at 13:30");
	assert.ok(!s79Slots.includes(14 * 60), "S79 must not include 14:00");
	assert.ok(s79Slots.includes(17 * 60 + 30), "S79 dinner must start at 17:30");
	assert.ok(s79Slots.includes(20 * 60 + 45), "S79 dinner must include final slot 20:45");
	assert.ok(!s79Slots.includes(21 * 60), "S79 must not include 21:00");
	const lunchSlots = s79Slots.filter((m) => m < 15 * 60).map(formatMinutes);
	const dinnerSlots = s79Slots.filter((m) => m >= 15 * 60).map(formatMinutes);
	assert.equal(lunchSlots[lunchSlots.length - 1], "13:30");
	assert.equal(dinnerSlots[dinnerSlots.length - 1], "20:45");

	// 4. S79 sets count, prices & lunch/dinner mismatch guard
	const s79LunchSet = BRANDS.s79.products.find((p) => p.fields.name === "Tae Course (Trưa)");
	const s79DinnerSet = BRANDS.s79.products.find((p) => p.fields.name === "Tae Course (Tối)");
	assert.equal(s79LunchSet.fields.price, 1590000);
	assert.equal(s79DinnerSet.fields.price, 1990000);
	assert.equal(BRANDS.s79.products.length, 9);

	const lunchTime = new Date("2027-01-02T12:00:00").getTime();
	const dinnerTime = new Date("2027-01-02T19:00:00").getTime();
	assert.equal(validateBrandBooking(BRANDS.s79, [{ product: s79LunchSet, options: {}, quantity: 1 }], lunchTime), "");
	assert.equal(validateBrandBooking(BRANDS.s79, [{ product: s79DinnerSet, options: {}, quantity: 1 }], dinnerTime), "");
	assert.ok(
		validateBrandBooking(BRANDS.s79, [{ product: s79LunchSet, options: {}, quantity: 1 }], dinnerTime).includes("set trưa"),
		"Lunch set with dinner slot must be blocked"
	);
	assert.ok(
		validateBrandBooking(BRANDS.s79, [{ product: s79DinnerSet, options: {}, quantity: 1 }], lunchTime).includes("set tối"),
		"Dinner set with lunch slot must be blocked"
	);
	assert.ok(
		validateBrandBooking(
			BRANDS.s79,
			[
				{ product: s79LunchSet, options: {}, quantity: 1 },
				{ product: s79DinnerSet, options: {}, quantity: 1 }
			],
			lunchTime
		).includes("lẫn set trưa và set tối"),
		"Mixing lunch and dinner sets must be blocked"
	);

	// 5. S79 special date 01/01/2027
	const specialDay = new Date("2027-01-01T19:00:00").getTime();
	const notice = getSpecialDateNotice(BRANDS.s79, specialDay);
	assert.equal(notice, "S79 có menu riêng ngày này, nhà hàng sẽ tư vấn");
	assert.ok(
		validateBrandBooking(BRANDS.s79, [{ product: s79DinnerSet, options: {}, quantity: 1 }], specialDay).includes(notice),
		"Normal S79 set on 01/01/2027 must be blocked"
	);
	// Reserve-only on 01/01/2027 IS allowed
	assert.equal(validateBrandBooking(BRANDS.s79, [], specialDay), "");

	// 6. KSY: 6 branches, 94 exact dishes in VND (*1000), ONLY at Landmark 81
	assert.equal(BRANDS.ksy.stores.length, 6, "KSY must have 6 branches");
	assert.equal(BRANDS.ksy.products.length, 94, "KSY Landmark 81 must have exactly 94 dishes");
	assert.equal(BRANDS.ksy.categories.length, 8, "KSY Landmark 81 must have 8 categories");

	const sampleKsy = (name) => BRANDS.ksy.products.find((p) => p.fields.name === name);
	assert.equal(sampleKsy("Sake Sashimi Special").fields.price, 599000);
	assert.equal(sampleKsy("Premium Kobe Set 5").fields.price, 3900000);
	assert.equal(sampleKsy("US Gyu Bara").fields.price, 89000);
	assert.equal(sampleKsy("Kimchi Pork Rib Soup").fields.price, 99000);
	assert.equal(sampleKsy("Salmon Nigiri 2 miếng").fields.price, 59000);
	assert.ok(
		BRANDS.ksy.products.every((p) => p.fields.price >= 59000 && p.fields.price % 1000 === 0),
		"All KSY prices must be stored in VND (*1000)"
	);

	// KSY menu ONLY at Landmark 81
	const ksyL81 = BRANDS.ksy.stores[0].fields.name;
	assert.equal(ksyL81, "KSY — Landmark 81");
	assert.equal(isMenuAvailableForStore(BRANDS.ksy, ksyL81), true);
	assert.equal(getBrandProductsForStore(BRANDS.ksy, ksyL81).length, 94);
	for (const other of BRANDS.ksy.stores.slice(1)) {
		assert.equal(isMenuAvailableForStore(BRANDS.ksy, other.fields.name), false);
		assert.equal(getBrandProductsForStore(BRANDS.ksy, other.fields.name).length, 0);
		assert.equal(getBrandCategoriesForStore(BRANDS.ksy, other.fields.name).length, 0);
		// Switching branch while carrying Landmark 81 dishes must block submission
		const err = validateBrandBooking(
			BRANDS.ksy,
			[{ product: sampleKsy("Sake Sashimi Special"), options: {}, quantity: 1 }],
			lunchTime,
			other.fields.name
		);
		assert.ok(err.includes("Thực đơn chi nhánh này đang cập nhật"), `Must block L81 dish on ${other.fields.name}`);
		// Reserve-only IS allowed on non-L81 branch
		assert.equal(validateBrandBooking(BRANDS.ksy, [], lunchTime, other.fields.name), "");
	}

	// 7. Reserve-only item contract (compatible with backend/google-sheet/Code.gs)
	assert.deepEqual(RESERVE_ONLY_ITEM, {
		name: "Chỉ đặt bàn, chưa chọn món",
		quantity: 1,
		options: ""
	});

	// 8. Legacy single-brand cart migration into Texas + separate brand carts
	mem.clear();
	const txItem = { product: BRANDS.texas.products[0], options: {}, quantity: 2 };
	const s79Item = { product: s79LunchSet, options: {}, quantity: 1 };
	localStorage.setItem("CartProduct", JSON.stringify([txItem]));
	const migrated = storage.loadCartsByBrand();
	assert.equal(migrated.texas.length, 1);
	assert.equal(migrated.texas[0].quantity, 2);
	assert.equal(migrated.s79.length, 0);
	assert.equal(migrated.ksy.length, 0);
	assert.equal(localStorage.getItem("CartProduct"), null);

	let state = {
		activeBrandId: "texas",
		cartsByBrand: migrated,
		cart: migrated.texas,
		totalQuantity: 2,
		totalPrice: txItem.product.fields.price * 2
	};
	state = CartReducer(state, cartActions.setActiveBrandCartAction("s79"));
	assert.equal(state.cart.length, 0, "Switching to S79 must not show Texas cart");
	state = CartReducer(state, cartActions.getCartSuccessAction([s79Item], "s79"));
	assert.equal(state.totalQuantity, 1);
	assert.equal(state.totalPrice, 1590000);
	state = CartReducer(state, cartActions.setActiveBrandCartAction("texas"));
	assert.equal(state.cart.length, 1, "Switching back to Texas must preserve Texas cart");
	assert.equal(state.totalQuantity, 2);

	// 9. Verify Texas dish count & updated 0abfa0d prices untouched
	assert.equal(BRANDS.texas.products.length, 14);
	assert.equal(BRANDS.texas.products.find((p) => p.id === "prd_porterhouse").fields.price, 1955000);
	assert.equal(BRANDS.texas.products.find((p) => p.id === "prd_cactus_blossom").fields.price, 145000);
	assert.equal(BRANDS.texas.products.find((p) => p.id === "prd_bacon_cheeseburger").fields.price, 290000);

	// Check no external URLs or Code.gs contract breakages
	const codeGs = read("backend/google-sheet/Code.gs");
	assert.ok(codeGs.includes("orderId") && codeGs.includes("brand") && codeGs.includes("store"));

	console.log("MULTI_BRAND_TESTS_PASSED: all brand, cart, S79, KSY, 01/01/2027, and reserve-only tests green!");
} finally {
	fs.rmSync(outDir, { recursive: true, force: true });
}
