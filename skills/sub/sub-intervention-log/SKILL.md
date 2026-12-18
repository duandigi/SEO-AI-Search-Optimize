---
name: sub-intervention-log
description: Sub-skill nhật ký can thiệp thuộc module 11 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "11"
---

# Sub-skill — Nhật ký can thiệp

## Mục đích

Ghi mọi thay đổi ảnh hưởng phép đo.

## Quy tắc thực thi

1. Ngày, trang, nội dung sửa, corroboration, kỹ thuật.
2. Thay đổi nền tảng/model ghi cùng nhật ký.
3. Không can thiệp ngoài kế hoạch mà không ghi.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 11 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Sửa nhiều thứ cùng lúc rồi gán công cho một thứ.
