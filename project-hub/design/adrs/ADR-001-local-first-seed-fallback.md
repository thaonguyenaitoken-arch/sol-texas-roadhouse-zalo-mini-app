# ADR-001 · Local-First Seed Data with Remote API Fallback

> Adopts a local-first catalog pattern where all six read-only domain Redux thunks (`banners`, `categories`, `product`, `stores`, `notify`, `payment_method`) serve bundled Texas Roadhouse Landmark 81 seed records (`src/data/texasRoadhouseData.ts`) whenever `API_SERVER` or `API_TOKEN` is unconfigured or the remote REST request fails. Owned by SA (Project) for review at the S8 Architecture gate, with remote API hardening tracked under `OI-0003` and official VND pricing tracked under `OI-0002`.

- **ID:** ADR-001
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

The SOL × Texas Roadhouse Landmark 81 Mini Zalo App (`SOL-TRH-L81`) must demonstrate and serve the full 8-category menu, 14 flagship dishes (with steak doneness, made-from-scratch sides, BBQ sauce, and drink ice variants), 4 SOL Landmark 81 venues, Grand Opening notifications, and payment options before the production backend (`OI-0003`) and official Landmark 81 VND price sheet (`OI-0002`) are finalized.

At the same time, diners inside Vincom Center Landmark 81 (specifically Basement B1-39) frequently experience attenuated cellular reception inside the Zalo mobile WebView. Examination of the codebase shows:

1. All six catalog Redux thunks (`src/redux/product/Action.ts:41-58`, `src/redux/category/Actions.ts:41-57`, `src/redux/banner/Actions.ts:41-57`, `src/redux/store/Actions.ts:34-50`, `src/redux/notification/Actions.ts:41-57`, `src/redux/payment-method/Actions.ts:41-59`) check `if (!process.env.API_SERVER || !process.env.API_TOKEN)` first and immediately dispatch `GET_*_SUCCESS` with `SEED_*` constants from `src/data/texasRoadhouseData.ts`, along with 10 bundled dish images in `src/static/menu/*.jpg`.
2. When `API_SERVER` and `API_TOKEN` are present, `HttpClient` (`src/services/HttpClient.ts:29-53`) queries `${process.env.API_SERVER}/${BASE_ID}/${TABLE.*}` with `Authorization: Bearer ${API_TOKEN}`. Note that `HttpClient.getMethod` catches `AxiosError` and returns `e.response` rather than rethrowing (`src/services/HttpClient.ts:49-52`), so network timeouts yield `undefined` and `response?.data?.records || SEED_*` falls back to local seed data, while any synchronous exception in `try` also dispatches `SEED_*` in `catch`.
3. `vite.config.ts:6-16` calls `loadEnv(mode, process.cwd(), "")` and injects the entire environment map into `"process.env"` in the client bundle. Placing a direct Airtable Personal Access Token (`API_TOKEN`) into `.env` would expose that bearer credential inside the shipped Mini App JavaScript bundle.

## Decision

1. **Retain Local-First Seed Fallback for Read-Only Catalog Slices:** Keep `src/data/texasRoadhouseData.ts` and bundled `src/static/menu/*.jpg` assets as the deterministic offline and zero-configuration baseline for `banners`, `categories`, `product`, `stores`, `notify`, and `payment_method`.
2. **Route Remote Catalog Reads Through a Backend Proxy (`OI-0003`):** When live menu management is enabled, `API_SERVER` must point to a SOL backend/BFF read endpoint (rather than directly to Airtable with a privileged bearer token), and `vite.config.ts` must restrict client-exposed variables to non-secret public configuration (`VITE_*` allowlist).
3. **Preserve Schema Parity & Replace Reference Prices Before Launch (`OI-0002`):** Maintain strict structural compatibility between remote API payloads (`{ id, fields }`) and `SEED_*` TypeScript interfaces (eliminating `as unknown as ProductItems` casts in `src/redux/*/Actions.ts`), and update all items marked `[Giá tham khảo từ global-menu]` in `SEED_PRODUCTS` once PO/PM closes `OI-0002` so fallback mode never displays unauthorized prices in production.
4. **Never Apply Seed Fallback to Write / Transactional Paths:** Order creation, phone/location token decryption, and ZaloPay MAC signing must fail explicitly when the backend is unreachable (`ADR-002`), never silently succeeding against local mock data.

## Alternatives considered

| Option | Pros | Cons | Why not |
|---|---|---|---|
| A — Local-first bundled seed catalog with remote BFF/API override and fallback | Instant render in Landmark 81 B1 weak-signal conditions; works out-of-the-box in dev/UAT without credentials; zero external image CDN failure modes | Increases Mini App bundle size with static `.jpg` assets; risks serving stale prices if `SEED_PRODUCTS` drifts from remote catalog (`OI-0002`) | Chosen — balances Zalo Mini App offline resilience and greenfield velocity while `OI-0002` and `OI-0003` are open |
| B — Remote-only API fetch (block UI with error screen on missing env or HTTP failure) | Single source of truth for prices and menu availability; smaller client bundle | Unusable until `OI-0003` is provisioned; blank or failed menu under indoor B1 packet loss | Rejected — blocks Discovery/UAT device testing and degrades diner UX on unstable mobile connections |
| C — Direct client-to-Airtable REST calls using bundled `API_TOKEN` | No backend catalog proxy required; instant CMS edits via Airtable UI | Exposes `API_TOKEN` in client JS bundle via `vite.config.ts:14`; subject to Airtable 5 req/sec per-base rate limit under Grand Opening traffic | Rejected — critical credential exposure and rate-limit bottleneck |

## Consequences

- **Positive:** The Mini App boots deterministically in local development, QA acceptance testing (`TC-001`, `TC-005`), and offline/degraded cellular environments with all 8 categories, 14 Texas Roadhouse dishes, and 4 SOL Landmark 81 stores available immediately.
- **Positive:** Bundling `src/static/menu/*.jpg` avoids broken image placeholders and third-party hotlink blocking inside the Zalo WebView.
- **Negative / Risk (Stale Fallback Pricing):** Because `catch` and empty-record branches dispatch `GET_*_SUCCESS` with `SEED_*` silently (`src/redux/product/Action.ts:53-55`), an upstream API outage or misconfiguration in production will serve bundled prices without warning. `SEED_PRODUCTS` cannot ship to production until `OI-0002` replaces all `[Giá tham khảo từ global-menu]` entries, and telemetry/staleness indicators should distinguish remote vs fallback loads.
- **Negative / Risk (Bundle Env Leakage):** `vite.config.ts:7-15` currently serializes all host env vars into `process.env`. Tech Lead must scope `loadEnv` to `VITE_` public keys when implementing `OI-0003`.
- **Negative / Risk (Type-Safety Debt):** Thunk actions currently cast `SEED_PRODUCTS as unknown as ProductItems` (`src/redux/product/Action.ts:46,53,55`) because action creators declare singular `ProductItems` instead of `ProductItems[]`. Action payload signatures must be normalized to array types during implementation.
