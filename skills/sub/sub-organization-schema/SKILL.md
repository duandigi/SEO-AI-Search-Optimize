---
name: sub-organization-schema
description: Sub-skill organization schema thuộc module 07 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "07"
---

# Sub-skill — Organization schema

## Mục đích

Schema tổ chức khớp entity record và trang thật.

## Quy tắc thực thi

1. @id ổn định, sameAs sạch, areaServed đúng thật.
2. Thuộc tính phải có trên trang hoặc hồ sơ chính thức.
3. Validate trước triển khai.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 07 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Schema chứa giải thưởng/đánh giá không thật.
