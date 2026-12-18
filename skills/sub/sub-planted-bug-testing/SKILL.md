---
name: sub-planted-bug-testing
description: Sub-skill planted-bug testing thuộc module 12 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "12"
---

# Sub-skill — Planted-bug testing

## Mục đích

Cài lỗi biết trước để kiểm tra QA/script có bắt được không.

## Quy tắc thực thi

1. Ví dụ synthetic cài lỗi entity, robots, dữ liệu đo.
2. QA không bắt được lỗi cài là QA fail.
3. Cập nhật bộ lỗi cài khi phát hiện lỗi mới ngoài đời.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 12 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

QA chỉ kiểm tra trường hợp đúng.
