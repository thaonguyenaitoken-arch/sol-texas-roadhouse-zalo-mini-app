# Application Design — SOL × Texas Roadhouse Landmark 81 Mini Zalo App

> System and client architecture for the Sense Of Life (SOL) × Texas Roadhouse Landmark 81 Zalo Mini App (`SOL-TRH-L81`). Covers the React 18 + ZaUI (`zmp-ui@1.6.0-rc.6`) SPA, dual Redux + Recoil state boundaries, local-first seed fallback (`ADR-001`), Zalo Mini App SDK (`zmp-sdk`) and ZaloPay MAC signing boundaries (`ADR-002`), and mobile WebView constraints. Currently in `Draft` awaiting SA (Project) review at the S8 Architecture gate and Tech Lead backend provisioning (`OI-0003`).

- **ID:** APPLICATION-DESIGN
- **Type:** application-design
- **Readers:** SA (Project) · Tech Lead · Dev
- **Scope / Stage:** project · S8 Application Design
- **Status:** Draft
- **Freshness:** Current
- **Parents:** PRD-01 @ draft · US-001 @ draft · US-002 @ draft · US-003 @ draft · US-004 @ draft · US-005 @ draft · US-006 @ draft
- **Supersedes:** —
- **Decisions:** ADR-001, ADR-002
- **Verified against:** 051b7db
- **Approved:** —

## Data stores

| Store | Kind | Owner | Entities it holds | Read / write by |
|---|---|---|---|---|
| Local Seed Bundle (`src/data/texasRoadhouseData.ts` + `src/static/menu/*.jpg`) | Static TypeScript module & bundled assets | this project | Restaurant metadata (`RESTAURANT_INFO`), banners (`SEED_BANNERS`), 8 categories (`SEED_CATEGORIES`), 14 dishes & variants (`SEED_PRODUCTS`), 4 SOL venues (`SEED_STORES`), 3 notices (`SEED_NOTIFICATIONS`), 2 payment methods (`SEED_PAYMENT_METHODS`) | Redux thunks (`src/redux/*/Actions.ts`) read-only fallback (`ADR-001`) |
| Browser `localStorage` (`CartProduct`) | WebView key-value storage (`window.localStorage`) | this project | Active cart line items (`product`, `options`, `quantity`) serialized as JSON under `KEY_LOCAL_STORAGE.KEY_CART` | `CartReducer` (`src/redux/cart/Reducer.ts:8-29`) reads on init & writes on update; `CartPreview` (`src/pages/cart/preview.tsx:20`) clears on submit |
| Remote Catalog Store (Airtable REST / Backend Catalog API) | Hosted tabular REST API (`BASE_ID: apphCRzZ88qQxnHGM`) | this project (`Open — pending Tech Lead`, `OI-0003`) | Remote tables for categories, products, banners, stores, notifications, payment methods (`src/common/constants/index.ts:6-16`) | `HttpClient` (`src/services/HttpClient.ts`) reads via `GET /{BASE_ID}/{TABLE.*}` when `API_SERVER` and `API_TOKEN` are set |
| Order & Payment Backend Store | Transactional backend service & database | this project (`Open — pending Tech Lead`, `OI-0003`) | Confirmed customer orders, payment states, ZaloPay transaction references, HMAC-SHA256 MAC audit log | Target backend Order API writes (`ADR-002`); Mini App submits order intent and reads status |
| Zalo Platform & ZaloPay Gateway | Super App native host & payment clearing ledger | external: Zalo Mini App Platform / ZaloPay | Zalo user profile, encrypted location/phone tokens, ZaloPay payment orders & settlement callbacks | Mini App invokes via `zmp-sdk`; backend exchanges tokens & verifies MAC/callbacks (`OI-0003`, `OI-0004`) |

## Architecture overview

The application is a client-side Single-Page Application (SPA) built with React 18.2, TypeScript 5.2, Vite 2.6 (`vite.config.ts`), Tailwind CSS 3.2, and `zmp-ui@1.6.0-rc.6`, packaged via `zmp-cli@3.15.1` to run inside the Zalo mobile WebView on iOS and Android.

At runtime (`src/components/app.tsx:14-35`), the root component mounts Redux (`<Provider store={store}>`), Recoil (`<RecoilRoot>`), theme CSS variables (`--zmp-primary-color: #B81D24` from `app-config.json`), ZaUI providers (`<App>`, `<SnackbarProvider>`, `<ZMPRouter>`), and the persistent `<Layout />` shell (`src/components/layout.tsx:15-25`).

```mermaid
flowchart LR
  subgraph ZaloHost["Zalo Super App Host (iOS / Android WebView)"]
    UI["Pages & ZaUI Components (src/pages, src/components)"]
    Redux["Redux Store: 8 Domain Slices (src/redux)"]
    Recoil["Recoil Root: UI & SDK Selectors (src/state.ts)"]
    LS[("localStorage: CartProduct")]
    Seed[("Bundled Seed Catalog (texasRoadhouseData.ts)")]
    ZMP["zmp-sdk Bridge (getUserInfo, getLocation, getPhoneNumber, createOrder)"]
  end

  subgraph ExternalBackend["External & Target Backend Services (OI-0003)"]
    CatalogAPI["Remote Catalog API / Airtable"]
    OrderBFF["Target SOL Order & MAC Signing API (ADR-002)"]
    ZaloOpenAPI["Zalo Open API & ZaloPay Gateway"]
  end

  UI -->|dispatch thunks / cart actions| Redux
  Redux -->|useSelector hooks| UI
  UI <-->|atoms & loadable selectors| Recoil
  Redux <-->|hydrate & persist JSON| LS
  Redux -->|fallback when env unset or HTTP fails| Seed
  Redux -->|HttpClient GET| CatalogAPI
  Recoil -->|native JS bridge| ZMP
  UI -->|target checkout POST| OrderBFF
  OrderBFF -->|HMAC-SHA256 MAC & IPN callback| ZaloOpenAPI
  OrderBFF -->|exchange location & phone tokens| ZaloOpenAPI
  UI -->|createOrder with server MAC| ZMP
  ZMP -->|native payment sheet| ZaloOpenAPI
```

### Dual-store state architecture (Redux + Recoil)

The codebase inherits two state containers that divide responsibilities along domain-data versus platform-bridge lines:

1. **Redux (`redux@4.2.1` + `redux-thunk@2.4.2`, `src/redux/rootReducer.ts:14-23`) — Authoritative Domain & Cart State:**
   - **Catalog & Content Slices (`banners`, `categories`, `product`, `stores`, `notify`, `payment_method`):** Each slice follows a three-action async thunk lifecycle (`GET_*_PENDING`, `GET_*_SUCCESS`, `GET_*_ERROR`) with an immediate local-seed short-circuit (`ADR-001`) when `process.env.API_SERVER` or `process.env.API_TOKEN` is absent or when `HttpClient.getMethod` fails.
   - **Search Slice (`searchProducts`):** Driven by `useSearchProducts` (`src/hooks/useSearchProducts.ts:12-59`), filtering loaded Redux products client-side by dish name keyword without network round-trips.
   - **Cart Slice (`cart`):** Synchronous reducer (`src/redux/cart/Reducer.ts:8-41`) hydrated on startup from `localStorage["CartProduct"]`. Every `GET_CART_SUCCESS` dispatch recomputes `totalQuantity` and `totalPrice` via `calcFinalPrice` (`src/utils/product.ts:9-52`) and writes the updated array back to `localStorage`.

2. **Recoil (`recoil@0.7.7`, `src/state.ts`) — Ephemeral UI Coordination & Async `zmp-sdk` Selectors:**
   - **Active UI Atoms:** `selectedCategoryIdState` (`src/state.ts:208-211`, default `"cat_steak"`) synchronizes category selection between the Home grid (`src/pages/index/categories.tsx`) and Category tabs (`src/pages/category.tsx`); `selectedDeliveryTimeState` (`src/state.ts:321-324`) holds the selected dine-in/pickup timestamp (`src/pages/cart/time-picker.tsx`).
   - **Zalo SDK Selectors:** `userState` (`src/state.ts:10-13`), `locationState` (`src/state.ts:336-362`, gated by `requestLocationTriesState`), and `phoneState` (`src/state.ts:364-383`, gated by `requestPhoneTriesState`) wrap `zmp-sdk` promises so React Suspense and `useRecoilValueLoadable` can render skeletons while awaiting user permission prompts.
   - **Legacy Drift Warning:** `src/state.ts` still contains unused `zaui-coffee` template selectors (`productsState` at lines `18-206`, `productsByCategoryState` at lines `213-221`, `keywordState`/`resultState` at lines `244-260`) and a duplicate `storesState`/`nearbyStoresState` (`262-319`). New features must read catalog, search, store, and cart state exclusively from Redux (`src/hooks/useSelector*.ts`) and schedule dead Recoil selectors for removal.

### Data flow & build-time environment injection

1. **Boot & Catalog Load:** Page components dispatch Redux thunks (`getBannerInitiate`, `getCategoriesInitiate`, `getProductInitiate`, `getNotifyInitiate`, `getPlaceholderInitiate`, `getPaymentMethodInitiate`) inside `useEffect`. When `API_SERVER` or `API_TOKEN` is unset (current `.env` is empty), thunks synchronously dispatch `SEED_*` constants from `src/data/texasRoadhouseData.ts`.
2. **Variant & Price Calculation:** Opening `ProductPicker` (`src/components/product/picker.tsx:40-188`) initializes `options` from each variant's `default` (`medium_rare` doneness and `["baked_potato", "caesar_salad"]` for `STEAK_VARIANTS`). `calcFinalPrice` (`src/utils/product.ts:9-52`) applies product-level discounts first (`type_sale[0] === "10"` fixed deduction; `"20"` fractional discount such as `0.1` for `-10%` on `prd_combo_group`), then folds selected option `priceChange` deltas (`+25,000` VND for `mac_cheese`, `+15,000` VND for `extra_bbq`). Line items with identical product ID and order-insensitive option sets (`isIdentical`, `src/utils/product.ts:58-81`) merge quantities in Redux and `localStorage`.
3. **Vite Environment Serialization Hazard:** `vite.config.ts:6-16` calls `loadEnv(mode, process.cwd(), "")` with an empty prefix filter and injects `"process.env": env` via Vite `define`. Every variable present in the build host environment or `.env` is inlined verbatim into the client JavaScript bundle. No secret key (ZaloPay MAC key, Zalo App Secret, or write-capable `API_TOKEN`) may ever be placed in `.env` (`ADR-001`, `ADR-002`).

### Zalo Mini App SDK (`zmp-sdk`) boundaries

| SDK API | Call site | Current behavior | Architectural boundary & target rule |
|---|---|---|---|
| `getSystemInfo()` | `src/components/layout.tsx:8-13` | Checks `platform === "android"` at module load and reads `window.ZaloJavaScriptInterface.getStatusBarHeight()` | Guard optional bridge calls against `undefined`/`NaN` outside Android WebView so desktop dev preview (`zmp start`) never writes invalid CSS lengths |
| `configAppView()` | `src/utils/device.ts:3-15` | Switches transparent status bar text between `white` and `black` | Client-only UI chrome control; safe in Mini App WebView |
| `getUserInfo({})` | `src/state.ts:10-13` | Fetches Zalo display name and avatar via `useRecoilValueLoadable(userState)` | Read-only display context (`welcome.tsx`, `person-picker.tsx`); handle permission denial gracefully without blocking menu browse |
| `getLocation()` | `src/state.ts:341-358` | Requests coordinates; when Zalo returns an encrypted `token` without raw lat/long, logs a warning and returns mock VNG Campus coords (`10.7287, 106.7317`) | Zalo privacy policy returns `token` only; production distance sorting requires backend exchange of `token` with Zalo Open API (`OI-0003`) or explicit fallback to Landmark 81 reference coordinates (`10.795047, 106.721978`) |
| `getPhoneNumber()` | `src/state.ts:369-380` | Requests phone; when Zalo returns `token` only, falls back to hardcoded mock phone `"0337076898"` | Must move `token` resolution to backend Zalo Open API (`OI-0003`) before enabling real table reservation or delivery contact persistence |
| `createOrder()` | `src/utils/product.ts:99-112` | Helper `pay(amount, description)` passes `item: []` and `mac: ""` and is not called by `CartPreview` | `mac` must be generated server-side by a backend signing endpoint (`ADR-002`, `OI-0003`) and wired into checkout once Zalo Mini App ID (`OI-0004`) is provisioned |

### Mobile viewport & WebView constraints

- **Target Runtime Compatibility:** `package.json:8-16` targets `Android >= 5` and `iOS >= 9.3` WebViews inside the Zalo host app, using PostCSS + Autoprefixer + `postcss-aspect-ratio-polyfill` for legacy WebKit/Blink layout parity.
- **Safe-Area Insets & Status Bar Chrome:** `app-config.json:2-13` sets `statusBar: "transparent"`, `actionBarHidden: true`, `headerColor: "#B81D24"`, and `hideIOSSafeAreaBottom: false`. On Android, `src/components/layout.tsx:8-13` computes `--zaui-safe-area-inset-top` in CSS pixels (`statusBarHeight / devicePixelRatio`); on iOS, `env(safe-area-inset-top)` and `env(safe-area-inset-bottom)` protect the header and bottom navigation bar (`Navigation`) from the notch and home indicator.
- **Virtual Keyboard Avoidance:** `useVirtualKeyboardVisible` (`src/hooks.ts:16-32`) compares `window.innerHeight + 160 < originalScreenHeight` on `resize` events. `CartPage` (`src/pages/cart/index.tsx:13-25`) unmounts the sticky bottom `CartPreview` bar while the soft keyboard is open so order notes and form inputs are not obscured. Note that `originalScreenHeight` is captured once at module evaluation; orientation changes or delayed WebView chrome settling can skew the threshold.
- **Bundle Size & Offline Asset Packaging:** Zalo Mini App packages uploaded via `zmp deploy` run under strict archive size limits and variable 4G indoor reception inside Landmark 81 (Basement B1). Ten dish photos (`src/static/menu/*.jpg`) and `texasRoadhouseData.ts` are bundled locally so initial menu render requires zero external image CDN requests.

## Components & responsibilities

| Component | Responsibility | Provides | Consumes |
|---|---|---|---|
| App Shell & Routing (`src/components/app.tsx`, `layout.tsx`, `RoutesWithTransition.tsx`, `navigation.tsx`) | Bootstraps Redux, Recoil, ZaUI theme (`#B81D24`), Android safe-area CSS variable, scroll restoration, bottom tab bar, and 7 client routes (`/`, `/category`, `/notification`, `/cart`, `/search`, `/profile`, `/success`) | Routed mobile viewport & tab navigation | `zmp-ui`, `zmp-sdk` (`getSystemInfo`), `app-config.json` |
| Domain Catalog & Search (`src/redux/{banner,category,product,store,notification,payment-method,search}`, `src/hooks/useSelector*.ts`) | Loads catalog slices with local-first seed fallback (`ADR-001`), filters products by category (`useGetProductCategory`) and keyword (`useSearchProducts`) | Typed selector hooks for UI pages | `HttpClient`, `src/data/texasRoadhouseData.ts` |
| Product Customization & Pricing Engine (`src/components/product/picker.tsx`, `src/utils/product.ts`) | Renders bottom-sheet single/multiple variant pickers (steak doneness, sides, BBQ sauce, drink ice), computes promotional & add-on VND prices (`calcFinalPrice`), deduplicates identical option sets (`isIdentical`) | Interactive dish customization & unit price calculation | Redux `cart` slice, `zmp-ui` `Sheet` portal |
| Cart, Venue & Checkout Flow (`src/pages/cart/*`, `src/redux/cart/*`, `src/utils/local-storage.ts`) | Persists cart in `localStorage`, binds SOL Landmark 81 venue picker (`store-picker.tsx`), pickup/dine-in time (`time-picker.tsx`), customer profile (`person-picker.tsx`), payment selector (`transfer.tsx`), and checkout bar (`preview.tsx`) | End-to-end order review & submission UI | Redux `cart`/`stores`/`payment_method`, Recoil `userState`/`phoneState`/`selectedDeliveryTimeState`, target Order API (`ADR-002`) |
| HTTP & Remote Adapter (`src/services/HttpClient.ts`) | Singleton Axios client attaching `Authorization: Bearer ${API_TOKEN}` interceptor for remote table reads | `getMethod`, `postMethod` | `axios`, `process.env.API_SERVER`, `process.env.API_TOKEN` |
| Target Order & MAC Signing Backend (`Open — pending Tech Lead`, `OI-0003`) | Validates authoritative VND prices (`OI-0002`), persists orders, exchanges Zalo phone/location tokens, signs ZaloPay `createOrder` payloads with HMAC-SHA256 `mac`, and processes ZaloPay IPN callbacks | `POST /api/v1/orders`, `POST /api/v1/payments/zalopay/callback`, `POST /api/v1/zalo/decrypt-token` | Zalo Open API, ZaloPay Checkout Merchant Key (`ADR-002`) |

## Scenario walk (system level)

| Story / flow | Path through components | OK? |
|---|---|---|
| US-001 · Browse menu & filter 8 global-menu categories | `HomePage` / `CategoryPage` → `getBannerInitiate` + `getCategoriesInitiate` + `getProductInitiate` → `SEED_*` fallback (`texasRoadhouseData.ts`) → Recoil `selectedCategoryIdState` → `useGetProductCategory` → bundled `src/static/menu/*.jpg` | yes (reference prices flagged `OI-0002`) |
| US-002 · Customize steak doneness & 2 made-from-scratch sides | `ProductItem` → `ProductPicker` (`Sheet` portal) → `SingleOptionPicker` (`doneness`) + `MultipleOptionPicker` (`sides`) → `calcFinalPrice` (`-10%` promo on `prd_combo_group`, `+25,000` VND on `mac_cheese`) → `getCartSuccessAction` | partial — pricing works; `MultipleOptionPicker` lacks max-2 side cap enforcement |
| US-003 · Search dishes & manage cart / order notes | `SearchPage` (`inquiry.tsx` → `useSearchProducts` filtering Redux `product` → `result.tsx`) + `CartItems` / `ProductPicker` quantity edit/delete → `CartReducer` → `localStorage["CartProduct"]` | partial — search & cart persistence work; per-order kitchen note field is not yet persisted in cart payload |
| US-004 · Select Landmark 81 branch & SOL sister venues | `CartPage` → `Delivery` → `StorePicker` → `getPlaceholderInitiate` → `SEED_STORES` (Texas Roadhouse B1-39, Kohaku B1-29.30, Machida Shoten B1, S79 Floor 79) → `ActionSheet` selection | partial — static distances render, but selected store is held only in local `StorePicker` component state (`store-picker.tsx:16`) and live GPS token exchange requires backend (`OI-0003`) |
| US-005 · Checkout & ZaloPay / Counter payment selection | `Transfer` (`getPaymentMethodInitiate` → `SEED_PAYMENT_METHODS`) + `CartPreview` (`handleSuccess`) → clears `localStorage["CartProduct"]` → navigates `/success` | no — `Transfer` checks `selectedOption === 2` against string values `"cash"`/`"zalopay"` (`transfer.tsx:47`), `CartPreview` bypasses `pay()`, and `pay()` sends `mac: ""` (`ADR-002`, `OI-0003`) |
| US-006 · SOL membership notifications & Grand Opening promos | `NotificationPage` (`NotificationList.tsx`) → `getNotifyInitiate` → `SEED_NOTIFICATIONS` (`noti_1`..`noti_3`) + `ProfilePage` (`profile.tsx` via `useToBeImplemented` snackbar) | partial — Grand Opening & SOL ecosystem notices render; loyalty point balance & history are placeholder hooks (`profile.tsx`) |

## Key trade-offs → ADRs

- Bundled Texas Roadhouse Landmark 81 seed catalog with silent fallback when `API_SERVER` / `API_TOKEN` are unset or unreachable, trading live CMS mutability and error visibility for guaranteed offline/demo availability in Basement B1 and zero-backend onboarding → `ADR-001` (`project-hub/design/adrs/ADR-001-local-first-seed-fallback.md`)
- Prohibiting client-side ZaloPay MAC computation (`mac: ""` in `src/utils/product.ts:104`) and introducing a backend Order & MAC Signing boundary so merchant secret keys and authoritative VND prices never enter the Vite client bundle → `ADR-002` (`project-hub/design/adrs/ADR-002-zalopay-mac-backend.md`, `OI-0003`)
