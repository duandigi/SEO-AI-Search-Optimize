---
name: sub-prompt-run-protocol
description: Sub-skill prompt run protocol thuộc module 09 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "09"
---

# Sub-skill — Prompt run protocol

## Mục đích

Chạy đo đúng điều kiện, lặp đủ, lưu raw.

## Quy tắc thực thi

1. Ghi nền tảng, model/chế độ, thời gian, ngôn ngữ, khu vực, đăng nhập.
2. Tối thiểu 3 run mỗi cặp cho thăm dò.
3. Lưu raw answer và cited URL.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 09 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Đo một lần rồi kết luận.
