# Inception — Architecture

## 1. Tech Stack
- **Shell / Runtime**: Zalo Mini App (`zmp-sdk`, `zmp-ui`, `zmp-cli`)
- **UI**: React 18, TypeScript 5, TailwindCSS 3, Swiper
- **State Management**:
  - **Redux + Thunk**: `banner`, `categories`, `product`, `store`, `cart`, `notification`, `payment-method`, `search`
  - **Recoil**: `userState`, `locationState`, `phoneState`, `selectedDeliveryTimeState`, `keywordState`
- **Data Strategy (Local-first + Remote Override)**:
  - Seed data: `src/data/texasRoadhouseData.ts` (tuân thủ chính xác interface `ProductItems`, `CategoriesItem`, `BannerItem`, `StoreItem`, `NotifyItem`, `PaymentMethodItem`).
  - Mỗi Redux thunk (`product`, `category`, `banner`, `store`, `notification`, `payment-method`) kiểm tra `process.env.API_SERVER` & `process.env.API_TOKEN`:
    - Nếu có cấu hình đầy đủ → gọi `HttpClient.getMethod(...)`.
    - Nếu thiếu env hoặc gọi lỗi → dispatch ngay dữ liệu seed Texas Roadhouse Landmark 81.

## 2. Folder Structure
```
Mini-Zalo-App/
├── .vscode/                        # Workspace settings, extensions, tasks, launch
├── docs/aidlc/                     # AI-DLC lifecycle artifacts
│   ├── aidlc-state.md
│   ├── inception/                  # Requirements & Architecture
│   ├── construction/               # Bolt plan
│   └── operations/                 # VS Code & ZMP deploy guide
├── src/
│   ├── data/
│   │   └── texasRoadhouseData.ts   # SOL & Texas Roadhouse Landmark 81 seed data
│   ├── common/constants/           # App constants & landmark coordinates
│   ├── pages/                      # Home, Category, Search, Cart, Notification, Profile, Success
│   ├── redux/                      # Thunks with seamless seed fallback
│   └── state.ts                    # Recoil atoms/selectors updated for SOL/TRH
└── app-config.json                 # ZMP branding (SOL × Texas Roadhouse Landmark 81)
```
