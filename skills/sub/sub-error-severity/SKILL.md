---
name: sub-error-severity
description: Sub-skill phân cấp lỗi p0-p3 thuộc module 12 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "12"
---

# Sub-skill — Phân cấp lỗi P0-P3

## Mục đích

Xếp lỗi theo mức nghiêm trọng và xử lý triệt để.

## Quy tắc thực thi

1. P0 bịa/sai sự thật, P1 sai intent/thiếu ý lớn, P2/P3 sửa hết trước xuất bản.
2. Mỗi lỗi vị trí, nguyên nhân, yêu cầu sửa.
3. Kiểm tra lại sau sửa kể cả lỗi mới.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 12 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Hạ cấp lỗi nghiêm trọng để kịp tiến độ.
