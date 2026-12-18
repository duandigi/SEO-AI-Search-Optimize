---
name: sub-platform-registry-maintenance
description: Sub-skill bảo trì platform registry thuộc module 01 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "01"
---

# Sub-skill — Bảo trì platform registry

## Mục đích

Giữ registry bot/nền tảng đúng theo tài liệu hãng.

## Quy tắc thực thi

1. Mỗi thay đổi ghi nguồn, ngày kiểm chứng, trạng thái kiểm chứng thật.
2. Chưa kiểm chứng thì ghi not_verified, không ghi ngày giả.
3. Rà soát registry trước mỗi audit khách hàng.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 01 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Registry ghi verified_date cho nền tảng chưa kiểm chứng.
