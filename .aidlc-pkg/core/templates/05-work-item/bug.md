# Bug {{BUG-03}} — {{tên ngắn của bug}}

<!-- Template guidance, never copied into the artifact: Core whenever a bug is found (spec §11.4).
     Written by `aidlc-bug` (§8.5), which fills the header, Symptoms, Trace and Impact and leaves the
     root cause `Chưa điều tra`; a Dev runs `aidlc-next BUG-NN` (§8.3), which fills Root cause
     analysis and Execution plan, then — after the Dev approves — Resolution & verification. Class: Work record. Language: vi — logs, stack traces, code,
     commands and file paths stay as the source writes them; field labels stay English. ONE file per
     bug at `delivery/bug/BUG-NN.md`; `BUG-NN` is reserved through registry.md before it is cited
     (§13.4). The folder is created with the first bug.

     A bug is behaviour that is wrong against an APPROVED document. `Parents:` names each violated
     document `@ APPR-NN` — the approval whose body the code no longer matches. If the fix would need
     that body changed, it is not a bug: set `Status: Cancelled`, say why under Resolution, and raise
     the change through `aidlc-cr` (§3.5). A bug changes no approved document, so it has no gate
     and no approver; the Tech Lead is informed through `status tl`, never asked.

     The fix rides the work item the spec already names — the open work item, a remediation Slice,
     or a Hotfix (§3.5, §14) — and Trace cites it. This file opens none.

     Every field is mandatory. Cite only IDs read in the Hub in this session; none → `—`. Unknown →
     `Open — pending <role>`, never a blank or a guess. The root-cause analysis states only what was
     reproduced or observed; an unconfirmed cause is written `Giả thuyết — chưa xác nhận`.
     Status: Open → In progress → Resolved (only with `Result: PASS`) or Cancelled (with the
     reason). A closed bug moves once into `archive/<YYYY-MM>/delivery/bug/` (§11.11). -->

> {{Tối đa 5 dòng: bug gì, ở đâu, nghiêm trọng thế nào, đang ở bước nào, tiếp theo ai làm gì.}}

- **ID:** {{BUG-03}}
- **Type:** bug
- **Readers:** Dev · Tech Lead · QA · BA
- **Scope / Stage:** {{SLICE-012}} · {{verify}}      <!-- the work item that carries the fix, or `—` while it is still to be opened; then its `Status:` as its index writes it, or its stage code where its work log names one; `production` for a production incident, so an incident whose Hotfix is not open yet reads `— · production` -->
- **Status:** {{Open | In progress | Resolved | Cancelled}}
- **Severity:** {{Critical | High | Medium | Low}}      <!-- one token; why goes under Impact -->
- **Source:** {{user | test | ci | uat | production | review}}
- **Owner:** {{Dev · Trần Văn A | Open — pending Dev}}      <!-- the carrying work item's Assignment; else `Open — pending Dev`, taken by the Dev who runs `aidlc-next BUG-NN` -->
- **Raised by:** {{role · tên}}
- **Date:** {{YYYY-MM-DDTHH:MM:SS±HH:MM}}      <!-- the machine clock when the record is written, with its real UTC offset and the colon (`date '+%Y-%m-%dT%H:%M:%S%:z'`); never a time from the report -->
- **Parents:** {{US-07 @ APPR-00 · REQ-001 @ APPR-00}}      <!-- each approved document the behaviour violates; a contract, design or data model whose violation depends on the cause stays under Trace `Design:` until the cause is confirmed in code that implements it, then joins here -->
- **Verified against:** {{commit SHA or build the reporter tested · or Open — pending QA}}      <!-- nothing after the token; a note goes under Open items -->

## 1. Symptoms

<!-- Hiện tượng quan sát được, chưa giải thích nguyên nhân. -->

- **Reported issue:** {{người dùng thấy gì, ở màn hình hoặc API nào}}
- **Steps to reproduce:** {{bước 1}} → {{bước 2}} → {{bước 3}}
- **Expected:** {{kết quả mà tài liệu trong Parents quy định, trích AC nếu có — US-07 AC-2}}
- **Actual:** {{kết quả thực tế}}
- **Logs / stack trace:**

```text
{{đoạn log hoặc stack trace liên quan — hoặc Open — pending <role>}}
```

## 2. Trace

<!-- Chỉ ID có thật trong Hub; không có thì `—`. -->

- **Work item:** {{SLICE-012 | HOTFIX-01 | —}}      <!-- the work item that carries the fix; `—` alone while it is still to be opened — who opens it goes under Open items -->
- **REQ:** {{REQ-001}}
- **US / UC:** {{US-07}}
- **BR:** {{BR-03 — or —}}
- **NFR / MET:** {{NFR-02 · MET-01 — or —}}
- **TC:** {{TC-45 — test case fail, or "chưa có TC"}}
- **Design:** {{design.md §… · data-model.md · contract CTR-NN — or —}}

## 3. Root cause analysis

<!-- Written by `aidlc-next BUG-NN`, never by `aidlc-bug`: until then Component and Reproduction read
     `Open — pending aidlc-next BUG-NN`, the table has no row, and `RCA status: Chưa điều tra`.
     Done by the agent, not left to the Dev (spec §11.4): find the code through the work item's code.md,
     reproduce, then ask why one link at a time, each answer citing what was read or run. Stop at the first
     cause whose fix keeps the bug from coming back — at most five links, fewer when the chain is complete.
     A link with no evidence is written `Giả thuyết — chưa xác nhận` with what would confirm it, and ends the
     chain: never pad the table with `Open — pending` rows. -->

- **Component:** {{repo · file · function gây lỗi}}
- **Reproduction:** {{lệnh hoặc bước đã chạy, ở revision nào, với giá trị nào, và output quan sát được — or "không có code trong workspace"}}
- **5 Whys:**

| # | Why | Because | Evidence |
|---|---|---|---|
| 1 | {{Vì sao màn hình hiện 9.500.000đ?}} | {{API trả số dư sổ cái trừ khoản ghi nợ đang xử lý}} | {{output đã chạy}} |
| 2 | {{Vì sao API trừ khoản đang xử lý?}} | {{hàm gọi helper của thanh toán}} | {{src/…/balance.py:6 @ 1a2b3c4}} |
| 3 | {{Vì sao gọi helper đó?}} | {{commit refactor thay hàm cuối ngày bằng helper tức thời}} | {{commit 1a2b3c4 · tác giả · ngày}} |

- **Why not caught earlier:** {{test nào phủ đường này và nó thiếu gì; test case nào của work item còn thiếu — có trích dẫn}}
- **RCA status:** {{Chưa điều tra | Đã xác nhận | Giả thuyết — chưa xác nhận}}      <!-- Đã xác nhận only when the bug was reproduced and every row cites evidence -->

## 4. Impact

- **Severity reason:** {{vì sao mức Severity ở header, trích REQ/NFR nếu có}}
- **Scope affected:** {{slice, component, người dùng hoặc dữ liệu bị ảnh hưởng}}
- **Re-run after fix:** {{S14b Automated Tests · S14c Verification · TC-45}}
- **Workaround:** {{biện pháp tạm thời cho người dùng — or —}}

## 5. Execution plan

<!-- Viết bởi aidlc-next BUG-NN cùng RCA, và Dev duyệt trước khi fix. Thay đổi nhỏ nhất ở đúng lớp gây lỗi. Không sửa tài liệu đã duyệt: nếu cần, bug là Cancelled
     và thay đổi đi qua aidlc-cr. -->

1. Tái hiện lỗi và khoanh vùng lớp gây lỗi.
2. {{fix ở đâu, thay đổi gì}}
3. Thêm test hồi quy cho đúng lỗi này: {{TC-NN mới, hoặc test trong component repo}}.
4. Chạy lại: {{lệnh hoặc stage ở Impact}}.

## 6. Resolution & verification

- **Fix applied:** {{đã sửa gì — or Open — pending aidlc-next BUG-NN}}
- **Branch / PR:** {{bugfix/SLICE-012-BUG-03-<tên-ngắn> (bugfix/<ID work item mang bản sửa>-BUG-NN-<slug>) hoặc nhánh của work item · link PR}}
- **Commit:** {{SHA}}
- **Files changed:** {{đường dẫn file, cách nhau bởi ·}}
- **Verification method:** {{lệnh đã chạy, test nào pass}}
- **Result:** {{PASS | FAIL | Open — pending aidlc-next BUG-NN}}
- **Verified by:** {{agent run, approved by Dev · tên — or —}}      <!-- QA's re-test is an Open items line, not a condition of Resolved -->
- **Closed on:** {{YYYY-MM-DD — or —}}
- **Cancelled because:** {{chỉ khi Status là Cancelled: lý do, và INT-NN của change intake nếu có — or —}}

## Open items

- {{Open — pending Dev | Tech Lead | QA | BA: điểm còn mở — or None}}
