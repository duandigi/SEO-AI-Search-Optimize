---
name: sub-crawler-log-verification
description: Sub-skill xác minh crawler log thuộc module 01 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "01"
---

# Sub-skill — Xác minh crawler log

## Mục đích

Phân biệt bot thật với giả mạo user-agent.

## Quy tắc thực thi

1. Đối chiếu IP với danh sách chính thức hoặc reverse DNS.
2. Ghi tần suất, trang được crawl, lỗi status.
3. Không kết luận bot đã crawl chỉ từ user-agent.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 01 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Báo bot đã vào trang dựa trên UA giả mạo.
