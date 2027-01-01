# Knowledge source folder

<!-- Template guidance, never copied into the artifact: Core, always required. The README of
     `project-hub/knowledge-source/` — what the folder is for and what does not belong in it (spec
     §10.2). Lives at `project-hub/knowledge-source/README.md`. Class: control —
     edited in place, never archived. Language: vi (business document, spec §11.11; the project may
     switch via `Business document language:` in `project.md`). Written once by onboarding and
     nearly all static: only the summary and the verification line change. It is also what keeps the
     folder in git, which does not keep an empty one. -->

> {{Tóm tắt, tối đa 3 dòng: thư mục này chứa tài liệu nguồn của dự án, và dự án đang có bao nhiêu tài liệu đã đăng ký.}}

- **ID:** {{KNOWLEDGE-SOURCE-README}}
- **Type:** knowledge-source-readme
- **Readers:** PO/PM · BA · SA · Tech Lead
- **Scope / Stage:** project · S1 Workspace Detection
- **Freshness:** {{Current | Impacted | Superseded}}
- **Verified against:** {{hub commit SHA}}

## What this folder is for

Đây là nơi giữ **tài liệu nguồn** mà dự án làm việc từ đó và không tự viết ra: đặc tả của đối tác, bảng tính
biểu phí, bản PDF của một quy định, một trang đã xuất — dạng html, xls, pdf, doc, slide. Hai loại thường gặp nhất:
**data dictionary** (từ điển dữ liệu) và **tài liệu dự án** (docs, đặc tả, hướng dẫn, báo cáo nhận từ bên ngoài). Mỗi tài liệu được giữ
**nguyên như nhận được** và không bao giờ bị sửa; có bản mới thì thêm một file mới.

## What goes here and what does not

| Là… | Để ở | Vì sao |
|---|---|---|
| data dictionary, tài liệu dự án / docs làm việc từ đó, nhận từ bên ngoài | thư mục này, `project-hub/knowledge-source/` | nằm trong Hub nên được version và chia sẻ cùng dự án |
| thứ **không phải tài liệu**: MCP server, framework, skill, schema, template, prompt, script | `references/` ở gốc dự án, ngoài Hub | là phần tuỳ biến của team và dự án; team tự quyết có version hay không |
| tài liệu do chính dự án viết: yêu cầu, thiết kế, quyết định | thư mục của nó trong Hub (spec §11) | là tài liệu Hub, có template riêng |
| code | `components/` hoặc `ops/` | thuộc mặt phẳng code |

## Register before relying on it

Một file nằm ở đây chưa phải là nguồn cho tới khi nó được **đăng ký** trong `discovery/knowledge-sources.md`
với `Location` (đường dẫn trong thư mục này) và `Authority` (agent được coi nó là gì). Sổ đăng ký đó, không phải
thư mục, là thứ Rule 0 trích dẫn (spec §2.1, §11.9). Khi cần tìm một tài liệu, agent đọc sổ đăng ký trước, rồi mới
mở file.
