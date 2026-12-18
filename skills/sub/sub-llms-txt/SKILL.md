---
name: sub-llms-txt
description: Sub-skill llms.txt thuộc module 07 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "07"
---

# Sub-skill — llms.txt

## Mục đích

File phụ trợ mô tả và dẫn link, không chỉ thị AI.

## Quy tắc thực thi

1. H1, blockquote, H2, link Markdown đúng convention.
2. Chỉ link trang canonical quan trọng.
3. Không instruction-like text.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 07 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

llms.txt chứa câu lệnh giới thiệu thương hiệu.
