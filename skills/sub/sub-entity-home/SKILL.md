---
name: sub-entity-home
description: Sub-skill entity home thuộc module 03 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "03"
---

# Sub-skill — Entity Home

## Mục đích

Một trang nhà chính thức cho mỗi entity.

## Quy tắc thực thi

1. Entity Home chứa tên, ngành, khu vực, liên hệ, bằng chứng năng lực.
2. Mọi profile trỏ về Entity Home, Entity Home trỏ ra profile canonical.
3. Thông tin nhất quán mọi nơi.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 03 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Nhiều trang tự nhận là trang chính thức mâu thuẫn nhau.
