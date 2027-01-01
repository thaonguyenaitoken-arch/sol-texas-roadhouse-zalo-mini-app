# Release Notes — {{release / date}}

<!-- Template guidance, never copied into the artifact: applicability — Triggered, one per
     activated release as part of the required document set (spec §11.8, §14.1). Not Applicable
     for an internal-only release with no release surface — record the reason in
     `artifact-index.md`. Class: Living — superseded by the next release's notes. Lives at
     `activation/release-notes.md` (one current file; the superseded one moves to `archive/`
     per §11.11). Language: vi. Every "Added"/"Changed" line cites the `US-NN` it delivers. Known
     issues: only issues PO/PM has accepted as non-blocking ship here (§14). -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{RELEASE-NOTES-03}}
- **Type:** release-notes
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{release 2026-09-20: SLICE-11 · SLICE-12}} · S17
- **Status:** {{Draft | In review | Approved | Superseded}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{uat-report.md @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** {{RELEASE-NOTES-02}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Highlights

{{Tóm tắt dành cho người dùng về những gì bản phát hành này mang lại.}}

## Added

- {{năng lực mới}} ({{US-07}})

## Changed / Fixed

- {{thay đổi hoặc sửa lỗi}} ({{US-09}})

## Known issues

Chỉ liệt kê tại đây những vấn đề đã được PO/PM chấp nhận là không chặn phát hành. Một lỗi chặn bắt
buộc (an toàn, toàn vẹn, bảo mật nghiêm trọng, hợp đồng giao tiếp, build, migration/khôi phục bắt
buộc) không bao giờ được xếp là vấn đề đã biết — nó chặn gate (§5.3).

| ID | Mức độ | Mô tả | Cách khắc phục tạm | Xử lý / mục tiêu sửa |
|---|---|---|---|---|
| {{KI-1}} | {{thấp}} | {{xuất báo cáo thanh toán bù trừ chậm > 10.000 dòng}} | {{lọc theo khoảng ngày}} | {{SLICE-13, bản phát hành kế tiếp}} |
| {{KI-2}} | {{trung bình}} | {{...}} | {{...}} | {{deferred — INT-0014}} |

{{... hoặc "không có"}}
