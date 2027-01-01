# UAT Report

<!-- Template guidance, never copied into the artifact: applicability — Triggered at S17 UAT
     Verification for every release (spec §14, §14.1). Not Applicable only when no release is
     going to UAT — record the reason in `artifact-index.md`. Lives at
     `activation/uat/{{release}}.md`, one per release. Class: Work record — edited in place while
     open, moves once into `archive/` when closed (§11.11). Language: vi (PO/PM-facing acceptance
     minutes); labels and headings stay English (§11.11). Records UAT behavior evidence and
     defects; the PO/PM acceptance decision is its approval record. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{UAT-REPORT-03}}
- **Type:** uat-report
- **Readers:** PO/PM · BA · QA · BizUser
- **Scope / Stage:** {{release 2026-09-20: SLICE-11 · SLICE-12}} · S17
- **Status:** {{In UAT | Request Changes | Accepted}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{SLICE-11 @ APPR-00 · acceptance criteria AC-NN}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Test & behavior results

| Story / AC | Behavior verified | Result | Evidence |
|---|---|---|---|
| {{US-07 / AC-1}} | {{place FIX order → PENDING}} | {{Pass}} | {{run ref}} |
| {{US-09 / AC-2}} | {{margin check rejects}} | {{Pass / Fail}} | {{...}} |

## Screenshots of the accepted behaviour

<!-- Ảnh minh hoạ cho kết quả đã nêu bằng chữ ở trên, để người duyệt và kiểm toán xem được màn hình
     thật (spec §11.11). Dữ liệu phải là dữ liệu giả hoặc đã che; mỗi ảnh có một dòng mô tả. Ảnh
     chứng minh cho một kết quả, không thay cho kết quả. -->

| Kết quả | Ảnh | Chụp từ | Mô tả |
|---|---|---|---|
| {{US-07 — đặt lệnh thành công}} | `media/{{us07-dat-lenh}}.png` | {{UAT · SHA · 2026-09-20}} | {{màn hình xác nhận lệnh đã đặt}} |

## Defects found & disposition

- Each defect → a linked **remediation Slice** (`SLICE-NN`) and a bug record (`BUG-NN`); new
  behavior is a new Slice, not a defect correction.
- {{DEF-1 → BUG-04 → SLICE-13}}

<!-- The PO/PM acceptance decision is the approval record (`APPR-NN`) on the exact accepted
     blob, one record per role that accepts (BA, SA or SRE when theirs is recorded too): it holds
     the verbatim affirmative, identity, acting role and time, and the header `Approved:` names
     it. Never write it in the body: the approval binds the body, so writing it there voids it
     (spec §5.3, §10.3). -->

<!-- Request Changes keeps the release open and reopens only affected verification/gates. -->
