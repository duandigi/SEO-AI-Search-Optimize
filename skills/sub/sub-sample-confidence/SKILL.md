---
name: sub-sample-confidence
description: Sub-skill mẫu & khoảng tin cậy thuộc module 11 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "11"
---

# Sub-skill — Mẫu & khoảng tin cậy

## Mục đích

Mẫu lặp đủ và báo cáo bất định trung thực.

## Quy tắc thực thi

1. Báo n, tỷ lệ thô, Wilson interval.
2. Kết luận so sánh cần CI không chồng lấn quá rộng.
3. Tăng run thay vì tuyên bố sớm.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 11 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Báo phần trăm trần từ mẫu nhỏ.
