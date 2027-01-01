# Interaction — Xác nhận hồ sơ dự án và vai trò onboarding

- **ID:** INT-0001
- **Timestamp:** 2027-01-01T04-52-00Z
- **Scope:** project
- **Context refs:** project-hub/project.md · project-hub/team.md
- **Respondent / Acting role:** thaonguyenaitoken-arch · PO/PM
- **Authority status:** Valid
- **Status:** Answered
- **Kind:** onboarding
- **Supersedes:** —

## Context

Dự án **SOL × Texas Roadhouse Landmark 81 Mini Zalo App** đã được cài khung **AI-DLC v2.3.0** (`Quoc-Org/aidlc`) và khởi tạo `project-hub/`. Từ git config và repository hiện tại, agent đọc được tài khoản `thaonguyenaitoken-arch` (`355449059+thaonguyenaitoken-arch@users.noreply.github.com`), cấu trúc `single-repo`, có UI (`zmp-ui@1.6.0-rc.6`). Theo Rule 0 của AI-DLC, agent không tự suy đoán ai giữ vai trò duyệt cuối (PO/PM, SA, Designer) nên cần bạn xác nhận một lần.

## Question

Bạn có xác nhận hồ sơ dự án (`greenfield · full-product · single-repo · user-story`) và tạm giữ các vai trò `PO/PM · SA (Project) · Tech Lead · Dev · DevOps/SRE` dưới tài khoản `thaonguyenaitoken-arch` không?

## Options shown

1. Xác nhận đúng như đề xuất (`solo` tạm thời — một người nắm các vai trò chính và kiêm duyệt UI/UX).
2. Điều chỉnh lại danh sách thành viên & vai trò trong `project-hub/team.md` (cung cấp tên, email git và vai trò từng người).
3. Other (describe)

## Agent recommendation

- **Recommendation:** 1 (nếu bạn đang tự triển khai MVP một mình) hoặc 2 (nếu đã có team BA/Designer/Dev riêng).
- **Rationale:** AI-DLC v2.3.0 cho phép một người kiêm nhiều vai trò hợp lệ (`team.md` §4.2) và ghi rõ `Unverified` cho tới khi xác nhận.
- **Rests on:** project evidence: `git config` (`thaonguyenaitoken-arch`) · `package.json` (`zmp-ui@1.6.0-rc.6`).

## Answer

- **Respondent:** thaonguyenaitoken-arch · **Acting role:** PO/PM · **At:** 2027-01-01T04-57-30Z
- **Exact answer:** 1 ok, nhưng chia nhiều agent swarm và model để làm / 2. chỉ mình tôi toàn quyền

## Resulting actions

| Artifact | What the decision changes there | How | Reference |
|---|---|---|---|
| `project-hub/team.md` | Assign all roles (`solo` full authority) to `thaonguyenaitoken-arch` | applied directly | INT-0001 |
| `project-hub/project.md` | Set `UI/UX final approver` to `PO/PM (thaonguyenaitoken-arch · solo)` | applied directly | INT-0001 |
| `project-hub/overview/open-items.md` | Move `OI-0001` to `Closed` in archive | applied directly | OI-0001 |
| `project-hub/archive/2027-01/overview/open-items.md` | Record closed `OI-0001` row | applied directly | OI-0001 |
