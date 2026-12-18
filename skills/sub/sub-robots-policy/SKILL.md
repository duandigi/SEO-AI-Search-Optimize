---
name: sub-robots-policy
description: Sub-skill robots policy theo mục đích thuộc module 01 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "01"
---

# Sub-skill — Robots policy theo mục đích

## Mục đích

Tách quyết định search/training/user-fetch cho từng nền tảng.

## Quy tắc thực thi

1. Search bot mặc định cho phép nếu muốn visibility; training là quyết định riêng của chủ site.
2. Nhóm nhiều User-agent dùng chung rule phải kiểm tra đúng RFC 9309.
3. Ghi quyết định và lý do vào báo cáo, không để mặc định mơ hồ.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 01 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Một rule chặn cả search lẫn training mà chủ site không biết.
