---
name: sub-direct-answer-passage
description: Sub-skill direct answer passage thuộc module 05 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "05"
---

# Sub-skill — Direct answer passage

## Mục đích

Đoạn trả lời trực tiếp tự đứng được.

## Quy tắc thực thi

1. Câu đầu là đáp án, entity và phạm vi rõ.
2. Bằng chứng và giới hạn trong cùng đoạn.
3. Không đại từ mơ hồ.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 05 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Đáp án nằm cuối đoạn sau phần dẫn dài.
