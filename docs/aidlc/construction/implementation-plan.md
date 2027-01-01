# Construction — Implementation Plan (Bolts)

- **Bolt 1 — Environment & VS Code Tooling**
  - Configure `.vscode/settings.json`, `extensions.json`, `tasks.json`, `launch.json`.
  - Initialize AI-DLC docs under `docs/aidlc/`.
- **Bolt 2 — Domain Data Layer (SOL × Texas Roadhouse Landmark 81)**
  - Add `src/data/texasRoadhouseData.ts` with authentic metadata (B1-39 Landmark 81, hotline `0888 153 689`, USDA Choice hand-cut steaks, Fall-Off-The-Bone Ribs, Group Combos, Fresh Baked Bread, Sides, Drinks, SOL sister venues at Landmark 81).
  - Add smart fallback logic in Redux actions and update `src/state.ts` + `src/common/constants/index.ts`.
- **Bolt 3 — Branding & UI Adaptation**
  - Update `app-config.json` (title, primary color `#B81D24`, header styling).
  - Update `index.html`, `src/pages/index/welcome.tsx`, `src/pages/index/inquiry.tsx`, `src/pages/profile.tsx`, `src/pages/notification.tsx`.
- **Bolt 4 — Verification**
  - Install dependencies, run `tsc --noEmit`, build/verify Vite & CSS bundle, ensure zero runtime errors with missing `.env`.
