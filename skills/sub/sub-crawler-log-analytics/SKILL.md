---
name: sub-crawler-log-analytics
description: Sub-skill crawler log analytics thuộc module 10 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "10"
---

# Sub-skill — Crawler log analytics

## Mục đích

Theo dõi search bot ghé trang và lỗi truy cập.

## Quy tắc thực thi

1. Tách bot theo mục đích, xác minh IP.
2. Cảnh báo 403 và trang quan trọng không được crawl.
3. Đối chiếu thay đổi robots/WAF.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 10 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Kết luận từ user-agent giả mạo.
