---
name: sub-sameas-hygiene
description: Sub-skill sameas hygiene thuộc module 03 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "03"
---

# Sub-skill — sameAs hygiene

## Mục đích

sameAs chỉ hồ sơ canonical đúng entity.

## Quy tắc thực thi

1. Kiểm tra từng URL trả 200 và đúng entity.
2. Không URL cùng domain, không hồ sơ entity khác.
3. Hồ sơ trùng/ cũ phải hợp nhất hoặc loại bỏ.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 03 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

sameAs chứa hồ sơ của thương hiệu khác.
