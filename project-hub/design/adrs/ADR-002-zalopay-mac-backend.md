# ADR-002 · Backend MAC Signing Boundary for ZaloPay createOrder

> Prohibits client-side MAC generation and requires replacing the temporary `mac: ""` placeholder in `src/utils/product.ts` with a backend Order & MAC Signing endpoint (`OI-0003`). The backend recomputes authoritative VND order totals, persists the order, signs the Zalo Checkout SDK payload with the merchant private key using HMAC-SHA256, and verifies asynchronous payment callbacks. Owned by SA (Project) for review at the S8 Architecture gate and pending Tech Lead implementation (`OI-0003`) and Zalo Mini App ID provisioning (`OI-0004`).

- **ID:** ADR-002
- **Type:** adr
- **Readers:** SA (Project) · Tech Lead · Dev
- **Scope / Stage:** project · S8 Application Design
- **Status:** Proposed
- **Freshness:** Current
- **Parents:** APPLICATION-DESIGN @ draft
- **Supersedes:** —
- **Verified against:** 051b7db
- **Approved:** —

## Context

To process in-app digital payments via ZaloPay / QR inside a Zalo Mini App, the client invokes `createOrder` from `zmp-sdk` (Zalo Checkout SDK). Zalo Checkout requires every `createOrder` call to carry a cryptographic Message Authentication Code (`mac`) computed via `HMAC-SHA256` over the lexicographically sorted order fields (`amount`, `desc`, `item`, `extradata`, `method`) using the Mini App's private **Zalo Checkout Secret Key** issued in the Zalo Mini App Developer Console (`mini.zalo.me`).

Inspection of the current codebase reveals three concrete gaps on the checkout and payment path:

1. **Placeholder Empty MAC (`src/utils/product.ts:99-112`):** The `pay(amount, description)` helper calls `createOrder({ desc, item: [], amount, mac: "" })`. With `mac: ""`, the Zalo Checkout SDK rejects live payment transactions on registered Mini Apps, and `item: []` omits line-item breakdown.
2. **Client Bundle Secret Exposure (`vite.config.ts:6-16`):** Vite compiles the Mini App into static JavaScript assets uploaded to Zalo's CDN via `zmp deploy` and currently inlines `process.env` into the bundle. Any private HMAC secret placed in frontend code or `.env` can be extracted from the WebView bundle, allowing an attacker to forge valid `mac` signatures for arbitrary `amount` values (for example, `1` VND for a full steak order).
3. **Disconnected Checkout UI (`src/pages/cart/preview.tsx:18-27` & `src/pages/cart/transfer.tsx:9-54`):** Clicking "Đặt hàng" in `CartPreview` currently clears `localStorage["CartProduct"]`, dispatches an empty cart, waits `1500` ms, and navigates directly to `/success` without reading the selected payment method, persisting an order to a server, or calling `pay()`. In addition, `Transfer` types `selectedOption` as `number | undefined` and checks `selectedOption === 2` (`src/pages/cart/transfer.tsx:47`), whereas `SEED_PAYMENT_METHODS` (`src/data/texasRoadhouseData.ts:591-610`) defines string values `"cash"` and `"zalopay"`.

## Decision

1. **Enforce a Strict Backend Signing Boundary (`OI-0003`):** Treat `mac: ""` in `src/utils/product.ts:104` strictly as a non-functional Discovery stub. Never store the Zalo Checkout Secret Key or compute `HMAC-SHA256` `mac` values inside the Mini App client or `.env`.
2. **Server-Authoritative Pricing & Order Creation Flow:**
   - When the user taps "Đặt hàng" in `CartPreview`, the client submits an order intent (`storeId`, cart `items` with `{ productId, options, quantity }`, `deliveryTime`, `note`, `paymentMethod`, and optional Zalo `phoneToken`) to a backend endpoint (`POST /api/v1/orders`).
   - For `"cash"` (pay at restaurant counter), the backend validates menu prices against the official catalog (`OI-0002`), persists the order with status `PENDING_COUNTER`, and returns `{ orderId, status }`; only then does the client clear `localStorage["CartProduct"]` and navigate to `/success`.
   - For `"zalopay"`, the backend recomputes `amount` server-side from authoritative catalog and variant rules, persists the order as `AWAITING_PAYMENT`, builds the canonical Zalo Checkout payload (`desc`, `item`, `amount`, `extradata`, `method`), computes `mac = HMAC_SHA256(ZALO_CHECKOUT_SECRET_KEY, canonicalDataString)` over keys sorted lexicographically (`key1=value1&key2=value2...`), and returns `{ orderId, checkoutPayload, mac }`.
3. **Client SDK Invocation & Asynchronous Webhook Reconciliation:**
   - `src/utils/product.ts` (`pay`) accepts the server-signed `{ checkoutPayload, mac }` object and passes it unchanged to `createOrder` from `zmp-sdk`.
   - Client `success` / `fail` callbacks in `createOrder` drive UI navigation only; authoritative payment settlement is confirmed exclusively by the Zalo Checkout / ZaloPay server-to-server callback (`POST /api/v1/payments/zalopay/callback`) verifying the callback `mac` on the backend before transitioning the order to `PAID`.
4. **Interim Gate Before `OI-0003` & `OI-0004` Complete:** Until Tech Lead deploys the signing backend (`OI-0003`) and DevOps/SRE registers the production Zalo Mini App ID (`OI-0004`), fix the `Transfer` string/number value mismatch (`"cash"` vs `"zalopay"`), lift selected payment method and store selection into shared checkout state, and keep `"zalopay"` explicitly gated behind a clear non-live notice or disabled state in production builds so diners cannot trigger a false `/success` screen without actual payment.

## Alternatives considered

| Option | Pros | Cons | Why not |
|---|---|---|---|
| A — Backend Order & MAC Signing Service + ZaloPay server callback (`OI-0003`) | Protects Zalo Checkout Secret Key; prevents client price tampering; records durable restaurant orders for Landmark 81 POS/staff; supports webhook settlement verification | Requires deploying and operating a backend service (`OI-0003`) and registering Zalo Mini App payment channels (`OI-0004`) | Chosen — mandatory under Zalo Checkout SDK security architecture and financial integrity rules |
| B — Compute `HMAC-SHA256` `mac` in client `src/utils/product.ts` using a secret from `.env` | Zero backend code needed to invoke `createOrder` | Leaks merchant secret key in Vite bundle (`vite.config.ts:14`); enables trivial `amount` tampering and fraudulent order signatures; violates ZaloPay merchant security terms | Rejected — severe security vulnerability |
| C — Keep `mac: ""` and client-only simulated `/success` redirect (`preview.tsx:18-27`) | Zero infrastructure cost | `createOrder` fails signature validation in real ZaloPay flows; diners see "order succeeded" when neither Texas Roadhouse staff nor ZaloPay received an order | Rejected — unacceptable for live restaurant operations beyond UI prototyping |

## Consequences

- **Positive:** Eliminates secret-key leakage from the Mini App bundle and guarantees that discounts (`-10%` combo promo) and add-on deltas (`Mac & Cheese +25,000` VND) are re-verified server-side before charging the customer.
- **Positive:** Establishes the same backend boundary needed to exchange encrypted Zalo `getPhoneNumber()` and `getLocation()` tokens (`src/state.ts:341-380`) via Zalo Open API without exposing the Zalo App Secret.
- **Negative / Dependency:** Full end-to-end `US-005` ZaloPay checkout and `TC-006` live payment verification remain blocked on `OI-0003` (Tech Lead backend endpoint) and `OI-0004` (DevOps/SRE Zalo Mini App ID & Checkout channel activation on `mini.zalo.me`).
- **Negative / Refactor Scope:** `src/utils/product.ts:99-112`, `src/pages/cart/preview.tsx`, `src/pages/cart/transfer.tsx`, and `src/pages/cart/store-picker.tsx` require coordinated refactoring in the checkout implementation slice so cart clearing only occurs after confirmed order creation.
