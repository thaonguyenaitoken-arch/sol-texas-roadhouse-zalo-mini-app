import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const read = (p) => fs.readFileSync(path.join(root, p), "utf8");

// TC-001: Texas menu assets and multi-brand files
const menuDir = path.join(root, "src/static/menu");
const menuImages = fs.readdirSync(menuDir).filter((f) => f.endsWith(".jpg"));
assert.equal(menuImages.length, 10, `Expected 10 bundled menu photos, found ${menuImages.length}`);

for (const f of ["src/data/brands/index.ts", "src/data/brands/texas.ts", "src/data/brands/s79.ts", "src/data/brands/ksy.ts"]) {
	assert.ok(fs.existsSync(path.join(root, f)), `Missing ${f}`);
}

const texasFile = read("src/data/brands/texas.ts");
for (const catId of [
	"cat_starters",
	"cat_steak",
	"cat_ribs",
	"cat_combo",
	"cat_burger",
	"cat_seafood",
	"cat_sides",
	"cat_drinks"
]) {
	assert.ok(texasFile.includes(`"${catId}"`), `Missing Texas category ${catId}`);
}
assert.ok(texasFile.includes("0888 153 689"), "Missing official Texas Roadhouse L81 hotline");
assert.ok(texasFile.includes("B1-39"), "Missing Landmark 81 unit B1-39");

// TC-002: Steak doneness & max 2 sides enforcement
assert.ok(texasFile.includes("rare") && texasFile.includes("well_done"), "Missing steak doneness options");
const pickerFile = read("src/components/product/multiple-option-picker.tsx");
assert.ok(pickerFile.includes('variant.key === "sides" ? 2'), "MultipleOptionPicker must cap sides at 2");
assert.ok(texasFile.includes("amount_price_sale: [0.1]"), "Missing -10% combo promo");

// TC-003: Multi-brand cart & checkout state wiring
const stateFile = read("src/state.ts");
for (const atomName of [
	"selectedBrandState",
	"selectedStoreNameState",
	"selectedPaymentMethodState",
	"orderNoteState",
	"lastOrderState"
]) {
	assert.ok(stateFile.includes(atomName), `Missing Recoil atom ${atomName}`);
}
const previewFile = read("src/pages/cart/preview.tsx");
assert.ok(previewFile.includes("setLastOrder"), "CartPreview must save order snapshot");
assert.ok(previewFile.includes('appVersion: "7"'), 'CartPreview must send appVersion: "7"');
assert.ok(previewFile.includes("brand: brand.name"), "CartPreview must send dynamic brand.name");
assert.ok(previewFile.includes("RESERVE_ONLY_ITEM"), "CartPreview must support reserve-without-items");

const successFile = read("src/pages/success/index.tsx");
assert.ok(successFile.includes("lastOrder.orderId"), "SuccessPage must display order ID");
assert.ok(!successFile.includes("Texas Roadhouse"), "SuccessPage must not hardcode Texas Roadhouse");
assert.ok(!successFile.includes("0888 153 689"), "SuccessPage must not hardcode Texas hotline");

// TC-004: Service windows & brand isolation
const timePickerFile = read("src/pages/cart/time-picker.tsx");
assert.ok(timePickerFile.includes("getServiceSlots(brand, day)"), "TimePicker must use brand serviceWindows");
assert.ok(timePickerFile.includes("Nhà hàng sẽ xác nhận giờ"), "TimePicker must show KSY tentative hours notice");
assert.ok(stateFile.includes("10.795047") && stateFile.includes("106.721978"), "Missing Landmark 81 fallback coords");

// TC-005 & Security: Vite env hardening & clean legacy strings
const viteFile = read("vite.config.ts");
assert.ok(viteFile.includes('loadEnv(mode, process.cwd(), "VITE_")'), "Vite loadEnv must use VITE_ prefix");
for (const file of [
	"src/pages/cart/transfer.tsx",
	"src/pages/cart/store-picker.tsx",
	"src/pages/cart/preview.tsx",
	"src/pages/profile.tsx",
	"src/pages/index/product-list.tsx",
	"src/state.ts"
]) {
	const txt = read(file);
	assert.ok(!txt.includes("1234567891011121314"), `Fake bank account still present in ${file}`);
	assert.ok(!txt.includes("0337076898"), `Hardcoded phone still present in ${file}`);
	assert.ok(!txt.includes("VNG Campus"), `Legacy VNG Campus string still present in ${file}`);
	assert.ok(!txt.includes("Texas Roadhouse"), `Hardcoded Texas Roadhouse found in ${file}`);
}

// Check no external URLs / Texas photos in S79 and KSY
const s79File = read("src/data/brands/s79.ts");
const ksyFile = read("src/data/brands/ksy.ts");
for (const [name, txt] of [
	["s79.ts", s79File],
	["ksy.ts", ksyFile]
]) {
	assert.ok(!txt.includes("static/menu/"), `${name} must not reuse Texas food photos`);
	assert.ok(!/https?:\/\//.test(txt.replace(/http:\/\/www\.w3\.org\/2000\/svg/g, "")), `${name} must not load remote images`);
}

// TC-006: Safe Android status bar guard & AI-DLC governance files
const layoutFile = read("src/components/layout.tsx");
assert.ok(layoutFile.includes("Number.isFinite(rawHeight)"), "Missing NaN guard on Android status bar height");
for (const hubFile of [
	"project-hub/project.md",
	"project-hub/team.md",
	"project-hub/overview/open-items.md",
	"project-hub/discovery/project-charter.md",
	"project-hub/requirements/prd.md",
	"project-hub/design/application-design.md",
	"project-hub/discovery/test-cases-plan.md",
	"CLAUDE.md"
]) {
	assert.ok(fs.existsSync(path.join(root, hubFile)), `Missing AI-DLC file ${hubFile}`);
}

console.log("VERIFY_APP_PASSED: all TC-001..TC-006 invariants verified.");
