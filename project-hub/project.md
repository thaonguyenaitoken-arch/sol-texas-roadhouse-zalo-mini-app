# Project — SOL × Texas Roadhouse Landmark 81 Mini Zalo App

> Mini Zalo App phục vụ đặt món, xem thực đơn và kết nối hệ sinh thái Sense Of Life (SOL) cho nhà hàng Texas Roadhouse Landmark 81 (TP. HCM). Cấu hình hiện tại chạy mô hình `single-repo`, `greenfield`, áp dụng khung **AI-DLC v2.3.0** (`Quoc-Org/aidlc`); đang chờ PO/PM xác nhận vai trò, bảng giá chính thức và API backend.

- **ID:** SOL-TRH-L81
- **Type:** project
- **Readers:** PO/PM · SA · Tech Lead
- **Scope / Stage:** project · S1 Workspace Detection
- **Freshness:** Current
- **Verified against:** pending first hub commit

## Profile

- **Entry:** greenfield
- **Scope:** full-product
- **Initial work type:** slice
- **Requirements authoring path:** user-story
- **Topology:** single-repo

## Governance defaults

- **UI/UX final approver:** PO/PM (`thaonguyenaitoken-arch` · `solo`, confirmed `INT-0001`)
- **Business document language:** vi
- **Design System baseline:** `zmp-ui@1.6.0-rc.6`
- **Human QA required:** yes — trigger: device/UX testing (Zalo Mini App trên iOS & Android)
- **Approved defaults:** none
- **Activation policy:** manual PO/PM

## Applicable contract types

REST (tích hợp Airtable / Backend API tùy chọn; hiện tại fallback về seed data local `src/data/texasRoadhouseData.ts`), Zalo Mini App SDK (`zmp-sdk`), ZaloPay / QR payment (Open — pending backend & Zalo Mini App ID)

## Installed AI-DLC identity (spec §10.4)

- **Methodology version:** 2.3.0
- **Source:** installed from local files: `aidlc-main.zip` (`Quoc-Org/aidlc` v2.3.0)
- **Bundle verification:** built with `tools/release.py build` after `tools/check.py` passed (`0 finding(s)`)
- **Adapter:** claude-code, antigravity
- **Last operation:** install · completed (manual onboarding seed)
- **Previous version:** none

## Open items

- Open — pending PO/PM: Xác nhận vai trò, người duyệt UI/UX và Zalo Mini App ID (`OI-0001`, `INT-0001`).
- Open — pending PO/PM: Cung cấp bảng giá VNĐ chính thức của Texas Roadhouse Landmark 81 cho các món đang dùng giá tham khảo từ `texasroadhouse.com/global-menu` (`OI-0002`).
- Open — pending Tech Lead: Cấu hình `API_SERVER`, `API_TOKEN` và backend tạo chữ ký `mac` cho thanh toán ZaloPay (`OI-0003`).
- Open — pending DevOps / SRE: Đã có Zalo Mini App ID `1787027345236730248` (`SOL Dining S79`) và đã deploy Testing tại commit `9208f3f`; chờ `OI-0002`/`OI-0003` và kiểm thử trước khi gửi duyệt PROD (`OI-0004`).
- Open — pending Tech Lead: Xây dựng context store bằng `/aidlc-context` sau lần triển khai PROD đầu tiên (`OI-0005`).
