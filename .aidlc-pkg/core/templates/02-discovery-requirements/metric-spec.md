# MET-01 · {{Tên metric}}

<!-- Template guidance, never copied into the artifact, this Applicability line included
     (_conventions.md §1). Applicability: Triggered by a requirement that asks for a dashboard or a
     report with computed numbers, or by a DA holder named in `team.md` (not `none`) (spec §6,
     §11.6); a holder names no metric. One living file per computed number a requirement asks for,
     at `requirements/metric-spec/MET-NN.md`, written at the end of S4 after the REQ it serves and
     before epics. DA is Responsible; PO/PM approves it at the Requirements gate (§5.1); DA has
     no gate of its own (§4.2). A Slice edits it in place; a Hotfix keeps
     `delivery/<kind>/<ID>/requirements/metric-spec/MET-NN.md` in its dossier, only new and affected
     metrics, citing `MET-NN @ <source path>@<blob>` in `Supersedes:` (§13.2).
     Class: living. Language: vi; source table and column names stay as the source writes them.

     Reserve MET-NN in registry.md before any file cites it (§13.4). The number the analysis file
     gives the metric goes in `Analysis ref:`, never in the ID. There is no summary or index file:
     listing `requirements/metric-spec/` is the index.

     Every MET cites the REQ it serves in `Parents:` — no orphan metric. The PRD is reached through
     the REQ and is not cited again (§10.3: an edge is written once, at the consumer). A number
     a REQ states in words, in its Description (Statement) or Acceptance criteria, is
     `Status: Draft` even though no REQ cites a MET ID. `Proposed` is only for a number no REQ asks
     for: the DA proposes it, `Parents:` still cites the REQ whose dashboard or report it would
     join, and it stays `Proposed` until PO/PM confirms it and a REQ names it. `Business rule:`
     lists BR-NN IDs only; the rule's text lives once in `requirements/business-rules.md` (§12
     no-copy rule). Logic several metrics share is cited from a BR-NN or another MET-NN, never restated here.

     `Status:` is this document's own state and the body never restates it. Approval binds the
     body blob and git is the version, so no version number is written (§5.3). `Data readiness:`
     is a header field because it moves when data arrives, and a header edit voids no approval; the
     period range that has data and the tables still missing are content, written in Parameter
     mapping.

     The body has six sections, in this order: Description · Rationale · Formula · Parameter
     mapping · Validation checks · Open items. Every bullet field inside a section is mandatory.
     Write formulas as plain math or condition tables over source fields. NO SQL or query code
     anywhere: a MET says in words how to test. The SQL implementing it is production code in the
     component repo (S14a); the SQL tests from its checks live there too (S14b), each one a TC-NN
     in the Slice's `test-case.md` with `Verifies: MET-NN VC-NN-NN` and Type `data-reconciliation`.

     The three validation methods:
     - Checksum — the metric's total over a period equals the same total computed independently
       from the source table (a sum, a count of rows, a count of distinct keys).
     - Cross-query — the number computed one way equals the same number computed another way:
       another source, another MET-NN, or a report the business already trusts.
     - Data quality — the source fields the formula reads hold what it assumes: no null where a
       value is required, no duplicate key, values in range, no missing period.
     Every MET has at least one Checksum or Cross-query with a measurable expectation, plus the Data
     quality checks its formula needs. A check that needs a reference set (a calendar of trading
     days, a code list) names that set in Parameter mapping, from a registered source; with no such
     source the check is `Open — pending {role}` for it, never a set you assume.

     Charter and MET: the Project Charter keeps the success measures the project is judged by. A
     MET defines a number a dashboard or a report computes. A success measure that is such a number
     cites the MET-NN; neither restates the other.

     Parameter mapping may cite a document in `knowledge-source/` registered in
     `discovery/knowledge-sources.md` (§12.3) — a data dictionary mapping the database, for example
     — as path · section · revision. Never cite a source you did not read.

     Unknown = `Open — pending {role}`, never a blank or a guess. Name only a role §4.2 holds: DA,
     BA, SA, PO/PM, Tech Lead, Dev. -->

> {{Tóm tắt, tối đa 5 dòng: metric này đo gì, cho dashboard hoặc báo cáo nào, đang ở đâu, tiếp theo ai làm gì.}}

- **ID:** {{MET-01}}
- **Type:** metric-spec
- **Readers:** DA · BA · PO/PM
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S4 Requirements Analysis
- **Status:** {{Proposed | Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{REQ-NN @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Business rule:** {{BR-NN · BR-NN · or —}}
- **Analysis ref:** {{Metric 1.2 in <analysis file> · or —}}
- **Data readiness:** {{Ready | Blocked}}
- **Supersedes:** —
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Description

<!-- Question: câu hỏi nghiệp vụ, nguyên văn từ file phân tích.
     Business definition: định nghĩa một câu, trích BR-NN. -->
- **Question:** {{...}}
- **Business definition:** {{...}}

## Rationale

<!-- Hai ý, đều trích nguồn (INT-NN, BR-NN, file phân tích):
     1. Vì sao cần metric này: câu hỏi nghiệp vụ nào nó trả lời, ai cần.
     2. Vì sao chọn công thức và field: vì sao bảng/cột này là nguồn đúng, vì sao tính theo cách này
        mà không theo cách khác. -->
- **Vì sao cần metric này:** {{...}}
- **Vì sao chọn công thức và field:** {{...}}

## Formula

<!-- Dòng in đậm: công thức rút gọn, một dòng.
     Measure: phép tổng hợp bằng lời (số sales_code khác nhau, tổng tiền) và đơn vị (người, VND, %).
     Công thức: mỗi phương trình một dòng. Bảng điều kiện chỉ thêm khi metric phân loại hoặc có
     trường hợp đặc biệt; khi có, thêm một dòng cho phần còn lại (Unclassified) để không bỏ sót.
     Tham số: mỗi tham số xuất hiện trong công thức một dòng, nói nó là gì và trích BR-NN nếu có.
     Không viết SQL. -->
**{{công thức rút gọn}}**

- **Measure:** {{...}} · đơn vị: {{...}}

Công thức:

- {{Measure(P, chiều) = ...}}

| {{Nhãn}} | Điều kiện |
|---|---|
| {{...}} | {{...}} |
| {{Unclassified}} | {{không thuộc các dòng trên}} |

Tham số:

- **{{P}}:** {{kỳ được chọn (BR-NN)}}
- **{{tham số}}:** {{ý nghĩa}}

## Parameter mapping

<!-- Một dòng cho mỗi tham số xuất hiện trong Formula: tham số lấy từ bảng nào, field nào.
     Metric dẫn xuất ghi MET-NN cùng bảng gốc.
     Source: schema.table (các cột dùng), hoặc MET-NN khi metric dẫn xuất.
     Kỳ có dữ liệu và Bảng còn thiếu là nội dung, được duyệt cùng body; trạng thái Ready | Blocked
     nằm ở field `Data readiness:` trên header, không ghi lại ở đây.
     Tài liệu tham chiếu: tài liệu trong `knowledge-source/` đã đăng ký trong
     `discovery/knowledge-sources.md` (ví dụ data dictionary), ghi đường dẫn · mục · phiên bản. -->
| Tham số | Ý nghĩa | Bảng | Field |
|---|---|---|---|
| {{P}} | {{kỳ được chọn}} | {{schema.table}} | {{field}} |
| {{Measure(P, chiều)}} | {{...}} | {{schema.table · hoặc MET-NN}} | {{field}} |

- **Dimensions:** {{field}}
- **Source:** {{schema.table}} ({{field}})
- **Filter:** {{điều kiện lọc trên field}}
- **Kỳ có dữ liệu:** {{từ kỳ · đến kỳ}}
- **Bảng còn thiếu:** {{schema.table · hoặc không có}}
- **Tài liệu tham chiếu:** {{knowledge-source/... · mục · phiên bản · hoặc —}}

## Validation checks

<!-- Mỗi metric có ít nhất một Checksum hoặc một Cross-query, cộng các kiểm Data quality cần thiết
     (ba phương pháp định nghĩa ở guidance đầu file).
     ID: VC-NN-NN — NN đầu là số của MET này, NN sau đánh số check trong MET (VC-03-01 thuộc
     MET-03). ID này cục bộ trong file, không đăng ký ở registry.md, và được trích kèm ID của MET:
     MET-03 VC-03-01.
     Cách test: các bước kiểm viết bằng lời, không viết SQL. Kỳ vọng phải đo được (bằng nhau,
     0 dòng, chênh lệch = 0). Check đã được một check khác kiểm thì ghi `Xem VC-…` ở cột Cách test
     và Kỳ vọng. -->
| ID | Check | Phương pháp | Cách test | Kỳ vọng |
|---|---|---|---|---|
| {{VC-01-01}} | {{điều cần kiểm}} | {{Checksum | Cross-query | Data quality}} | {{các bước kiểm, bằng lời}} | {{kết quả mong đợi đo được}} |

## Open items

<!-- Điểm còn mở của metric này, kèm role cần trả lời. Một Open — pending còn chặn thì chặn gate,
     và có thêm một dòng trong `overview/open-items.md` ghi đúng role đó, để `status` báo tới
     người trả lời được (§11.6). -->
- Open — pending {{DA | BA | SA | PO/PM | Tech Lead | Dev}}: {{...}}
