---
name: sub-sitemap-internal-crawl
description: Sub-skill sitemap & internal crawl thuộc module 02 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "02"
---

# Sub-skill — Sitemap & internal crawl

## Mục đích

Trang quan trọng được khám phá qua sitemap và link nội bộ.

## Quy tắc thực thi

1. Sitemap chỉ URL 200, canonical, index được.
2. Trang đích không orphan, độ sâu crawl hợp lý.
3. Anchor mô tả đúng intent trang đích.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 02 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Sitemap chứa URL noindex/redirect/404.
