---
name: sub-mention-audit
description: Sub-skill mention audit thuộc module 08 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "08"
---

# Sub-skill — Mention audit

## Mục đích

Kiểm kê mention hiện có và độ nhất quán.

## Quy tắc thực thi

1. Phân loại nguồn, ghi URL/ngày/nhất quán.
2. Ưu tiên sửa nguồn sai.
3. So với citation gap đối thủ.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 08 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Đếm mention không kiểm tra đúng entity.
