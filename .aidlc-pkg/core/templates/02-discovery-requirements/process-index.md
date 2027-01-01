# Process — {{Product / Project name}}

<!-- Template guidance, never copied into the artifact: Triggered with the to-be process (spec
     §11.6). Lives at `requirements/process/README.md`, beside the `.bpmn` files it lists; a Slice
     edits it in place; a Hotfix keeps `delivery/<kind>/<ID>/requirements/process/README.md` in its
     dossier instead, listing only the flows the Hotfix changes, each copied flow named in
     `Supersedes:` as `<path>@<blob>` — never merged back (spec §11.4, §13.2). Class: living.
     Language: vi. The file is NAMED, not numbered: it carries no `ID:` line.

     The `.bpmn` files are drawn only with the BPMN scripts of `aidlc-next` and carry no control fields
     (spec §10, §11.2). This index carries the header of the process as a whole: its `Status:`,
     its `Freshness:` (a changed parent marks THIS file `Impacted`, never a `.bpmn` file) and its
     `Approved:`. PO/PM approves it at the Requirements gate together with the business and system
     rules; the approval binds this index and the blob of every file it lists (spec §5.3, §11.2).

     The table lists every `.bpmn` file of the folder, one row each, no other rows:
     - `File`: the file name, `overview.bpmn` or `<flow-slug>.bpmn`.
     - `Flow`: the flow's name in business language, as the file's collaboration names it.
     - `Level (L0/L1)`: `L0` for `overview.bpmn`, `L1` for a flow.
     - `Blob`: the git blob SHA of the file as presented (`git hash-object <file>`). Redrawing a file
       changes its blob, so this cell and the approval change with it.
     - `Changes`: the store flow file the to-be flow is copied from and changes, as its path under the
       store's `diagrams/` (`<code>/<flow>.bpmn`, or `overview.bpmn` for the L0), or `new`. `WF-nn` is a
       screen in the store, never a flow. -->

> {{Tóm tắt, tối đa 5 dòng: tài liệu này là gì, đang ở đâu, tiếp theo ai làm gì.}}

- **Type:** process-index
- **Readers:** PO/PM · BA · SA · QA
- **Scope / Stage:** {{project | SLICE-NN | HOTFIX-NN}} · S4 Requirements Analysis
- **Status:** {{Draft | In review | Approved}}
- **Freshness:** {{Current | Impacted | Superseded}}
- **Parents:** {{PRD-NN @ APPR-00 · REQ-NN @ APPR-00}}      <!-- the parent's approval record; @ draft while the parent is unapproved -->
- **Supersedes:** —
- **Decisions:** {{ADR-NN, INT-NN}}
- **Verified against:** {{hub commit SHA}}
- **Approved:** {{APPR-NN · YYYY-MM-DD · or —}}

## Flows

| File | Flow | Level (L0/L1) | Blob | Changes |
|---|---|---|---|---|
| overview.bpmn | {{Tổng quan quy trình}} | L0 | {{blob SHA}} | {{new}} |
| {{nop-tien.bpmn}} | {{Nộp tiền}} | L1 | {{blob SHA}} | {{pt/nop-tien.bpmn · hoặc new}} |

## Open items

- Open — pending BA: {{luồng chưa vẽ, hoặc bước chưa có nguồn}}
