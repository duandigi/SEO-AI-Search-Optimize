---
name: sub-stopping-rules
description: Sub-skill stopping rules thuộc module 11 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "11"
---

# Sub-skill — Stopping rules

## Mục đích

Định trước khi dừng/mở rộng thử nghiệm.

## Quy tắc thực thi

1. Tiêu chí thành công/bác bỏ viết trước.
2. Không dừng sớm vì kết quả đẹp.
3. Kết quả âm được báo cáo và lưu evidence.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 11 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Giấu kết quả âm, chọn prompt đẹp.
