---
name: sub-recheck-after-fix
description: Sub-skill kiểm tra lại sau sửa thuộc module 12 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "12"
---

# Sub-skill — Kiểm tra lại sau sửa

## Mục đích

Xác minh bản sửa và lỗi phát sinh mới.

## Quy tắc thực thi

1. Chấm lại trên phiên bản mới, không dùng điểm cũ.
2. Kiểm tra cả vùng lân cận thay đổi.
3. Chỉ Approved khi mọi cổng đạt trên bản cuối.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 12 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Duyệt dựa trên bản trước khi sửa.
