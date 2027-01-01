# Knowledge source folder

> Thư mục lưu giữ tài liệu nguồn chính thức của dự án SOL × Texas Roadhouse Landmark 81. Hiện chưa có tài liệu nguồn được đăng ký.

- **ID:** KNOWLEDGE-SOURCE-README
- **Type:** knowledge-source-readme
- **Readers:** PO/PM · BA · SA · Tech Lead
- **Scope / Stage:** project · S1 Workspace Detection
- **Freshness:** Current
- **Verified against:** pending first hub commit

## What this folder is for

Đây là nơi giữ **tài liệu nguồn** mà dự án làm việc từ đó và không tự viết ra: đặc tả của đối tác, bảng tính biểu phí, bản PDF của một quy định, bảng giá thực đơn chính thức — dạng html, xls, pdf, doc, slide. Mỗi tài liệu được giữ **nguyên như nhận được** và không bao giờ bị sửa; có bản mới thì thêm một file mới.

## What goes here and what does not

| Là… | Để ở | Vì sao |
|---|---|---|
| data dictionary, tài liệu dự án / docs / menu PDF nhận từ bên ngoài | thư mục này, `project-hub/knowledge-source/` | nằm trong Hub nên được version và chia sẻ cùng dự án |
| thứ **không phải tài liệu**: MCP server, framework, skill, schema, template, prompt, script | `references/` ở gốc dự án, ngoài Hub | là phần tuỳ biến của team và dự án |
| tài liệu do chính dự án viết: yêu cầu, thiết kế, quyết định | thư mục của nó trong Hub | là tài liệu Hub, có template riêng |
| code | `src/` | thuộc mặt phẳng code |

## Register before relying on it

Một file nằm ở đây chưa phải là nguồn cho tới khi nó được **đăng ký** trong `discovery/knowledge-sources.md` với `Location` và `Authority`.
