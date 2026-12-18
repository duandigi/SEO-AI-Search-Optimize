---
name: sub-rendering-content-access
description: Sub-skill rendering & content access thuộc module 02 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "02"
---

# Sub-skill — Rendering & content access

## Mục đích

Nội dung chính đọc được không cần tương tác.

## Quy tắc thực thi

1. Nội dung cốt lõi có trong HTML/render đầu, không ẩn sau click/login.
2. Bảng/list là HTML thật, không ảnh.
3. Kiểm tra bản render thật, không chỉ mã nguồn.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 02 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Nội dung chính chỉ hiện sau JavaScript tương tác.
