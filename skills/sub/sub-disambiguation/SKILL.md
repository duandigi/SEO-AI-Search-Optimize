---
name: sub-disambiguation
description: Sub-skill disambiguation trùng tên thuộc module 03 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "03"
---

# Sub-skill — Disambiguation trùng tên

## Mục đích

Phân biệt entity trùng tên/gần tên.

## Quy tắc thực thi

1. Ghi alias, ngành, khu vực, dấu hiệu phân biệt trong entity record.
2. Nội dung nhắc entity kèm ngữ cảnh xác định.
3. Theo dõi mention nhầm entity khác.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 03 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

AI trộn hai thương hiệu trùng tên mà không xử lý.
