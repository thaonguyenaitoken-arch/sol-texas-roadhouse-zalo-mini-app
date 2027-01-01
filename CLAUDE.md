<!-- BEGIN AI-DLC MANAGED BLOCK -->
## AI-DLC

This block is for Claude Code only; another host follows its own AI-DLC entry file.
Follow `.aidlc-pkg/core/kernel.md` for every governed task.
A Hub field's allowed values (`Status:`, `Freshness:`, register cells) are read from the line that
declares them in `.aidlc-pkg/core/templates/` or the spec, never inferred from how other Hub
documents are written; the `aidlc-check` skill does this check.
A new Hub document is written from the template of the installed package, never from an older
document of the same type beside it; where the package has no template for the type, say so, ask
how to proceed, and write nothing until the answer.
Verify identity at `project-hub/project.md`.
The as-is picture of the live product is `project-hub/project-context/` (read its `llms.txt` first);
never write there except the glossary (`shared/glossary.md`) and `issues.md` rows, or while running
the `aidlc-context` skill, which owns the store.
Load host details from `.aidlc-pkg/adapters/claude-code/manifest.json`; `.claude/aidlc.json` is
only the host marker.
No install, repair, upgrade, rollback, move, or delete write occurs before the human approves the
plan they were shown.
A root README.md, where the project has one, remains project-owned and is never an install target.
Every commit you make in `project-hub/` carries `AI-DLC-Agent: <adapter_id>`, the `adapter_id` of
that manifest, in its trailer block: the message's last paragraph, beside any other trailer, no
blank line between (spec §13.1).
<!-- END AI-DLC MANAGED BLOCK -->

## Project Context — Sense Of Life (SOL) × Texas Roadhouse Landmark 81

- **Product**: Mini Zalo App (`zmp-sdk`, `zmp-ui`, React 18, TypeScript, TailwindCSS, Redux + Recoil, Vite)
- **Operator**: Công ty Cổ phần Sense Of Life (SOL) — CEO Hoàng Viễn Đông
- **Flagship Venue**: Texas Roadhouse Việt Nam — Gian B1-39, Tầng B1, Landmark 81, Vinhomes Tân Cảng, 772 Điện Biên Phủ, P. Thạnh Mỹ Tây, TP. HCM (Opening: 22/12/2026 • Hotline: `0888 153 689` • Hours: `10:00 – 22:00`)
- **Menu & Pricing Data**: `src/data/texasRoadhouseData.ts` (seed data grounded on Landmark 81 launch prices + `https://www.texasroadhouse.com/global-menu`, with 10 bundled photos in `src/static/menu/`)
- **Data Flow**: Redux thunks check `process.env.API_SERVER` and `process.env.API_TOKEN`; if unset or failing, they fall back seamlessly to `src/data/texasRoadhouseData.ts`.
- **Previous Notes**: Draft Inception/Construction/Operations notes are in `docs/aidlc/`. Start formal governance by running `/aidlc-onboarding` (which creates `project-hub/`).
- **Commands**:
  - `npm install --legacy-peer-deps`
  - `npm run build:css`
  - `npx tsc --noEmit` (must remain 0 errors)
  - `npm start` / `npm run dev`
  - `/aidlc-doctor`, `/aidlc-onboarding`, `/aidlc-status`, `/aidlc-next`, `/aidlc-check`, `/aidlc-context`

