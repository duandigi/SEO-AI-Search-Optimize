---
name: sub-prompt-versioning
description: Sub-skill prompt versioning thuộc module 04 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "04"
---

# Sub-skill — Prompt versioning

## Mục đích

Khóa prompt set để đo so sánh được.

## Quy tắc thực thi

1. prompt_id ổn định, version tăng khi đổi bất kỳ prompt nào.
2. Lưu prompt set cùng raw runs.
3. Không so sánh hai version như một phép đo.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 04 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Sửa prompt giữa đợt đo giữ nguyên version.
