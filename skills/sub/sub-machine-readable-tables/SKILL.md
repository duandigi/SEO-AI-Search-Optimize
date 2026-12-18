---
name: sub-machine-readable-tables
description: Sub-skill bảng máy đọc thuộc module 07 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "07"
---

# Sub-skill — Bảng máy đọc

## Mục đích

Dữ liệu bảng là HTML thật, trích xuất được.

## Quy tắc thực thi

1. Header cột rõ, đơn vị và ngày dữ liệu.
2. Không bảng bằng ảnh.
3. Ô bảng dữ kiện cụ thể.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 07 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Bảng ảnh khiến máy không đọc được dữ liệu.
