import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const read = (p) => fs.readFileSync(path.join(root, p), "utf8");

// TC-001: Menu assets and data structure
const menuDir = path.join(root, "src/static/menu");
const menuImages = fs.readdirSync(menuDir).filter((f) => f.endsWith(".jpg"));
assert.equal(menuImages.length, 10, `Expected 10 bundled menu photos, found ${menuImages.length}`);

const dataFile = read("src/data/texasRoadhouseData.ts");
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
	assert.ok(dataFile.includes(`"${catId}"`), `Missing category ${catId}`);
}
assert.ok(dataFile.includes("0888 153 689"), "Missing official Texas Roadhouse L81 hotline");
assert.ok(dataFile.includes("B1-39"), "Missing Landmark 81 unit B1-39");

// TC-002: Steak doneness & max 2 sides enforcement
assert.ok(dataFile.includes("rare") && dataFile.includes("well_done"), "Missing steak doneness options");
const pickerFile = read("src/components/product/multiple-option-picker.tsx");
assert.ok(pickerFile.includes('variant.key === "sides" ? 2'), "MultipleOptionPicker must cap sides at 2");
assert.ok(dataFile.includes("amount_price_sale: [0.1]"), "Missing -10% combo promo");

// TC-003: Cart & checkout state wiring
const stateFile = read("src/state.ts");
for (const atomName of ["selectedStoreNameState", "selectedPaymentMethodState", "orderNoteState", "lastOrderState"]) {
	assert.ok(stateFile.includes(atomName), `Missing Recoil atom ${atomName}`);
}
const previewFile = read("src/pages/cart/preview.tsx");
assert.ok(previewFile.includes("setLastOrder"), "CartPreview must save order snapshot");
const successFile = read("src/pages/success/index.tsx");
assert.ok(successFile.includes("lastOrder.orderId"), "SuccessPage must display order ID");

// TC-004: Landmark 81 hours & coords
const timePickerFile = read("src/pages/cart/time-picker.tsx");
assert.ok(timePickerFile.includes("time.setHours(10)"), "Opening hour must be 10:00");
assert.ok(timePickerFile.includes("endTime.setHours(22)"), "Closing hour must be 22:00");
assert.ok(stateFile.includes("10.795047") && stateFile.includes("106.721978"), "Missing Landmark 81 fallback coords");

// TC-005 & Security: Vite env hardening & clean legacy strings
const viteFile = read("vite.config.ts");
assert.ok(viteFile.includes('loadEnv(mode, process.cwd(), "VITE_")'), "Vite loadEnv must use VITE_ prefix");
for (const file of ["src/pages/cart/transfer.tsx", "src/state.ts", "zmp-cli.json", "app-config.json"]) {
	const txt = read(file);
	assert.ok(!txt.includes("1234567891011121314"), `Fake bank account still present in ${file}`);
	assert.ok(!txt.includes("0337076898"), `Hardcoded phone still present in ${file}`);
	assert.ok(!txt.includes("VNG Campus"), `Legacy VNG Campus string still present in ${file}`);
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
