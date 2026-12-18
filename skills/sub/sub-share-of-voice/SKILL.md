---
name: sub-share-of-voice
description: Sub-skill share of voice thuộc module 09 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "09"
---

# Sub-skill — Share of voice

## Mục đích

Tỷ lệ mention brand so với đối thủ trong cùng prompt set.

## Quy tắc thực thi

1. Cùng prompt set, cùng điều kiện cho mọi brand.
2. Báo kèm n và số mention thô.
3. Không so SOV khác prompt set.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 09 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

SOV không ghi mẫu số.
