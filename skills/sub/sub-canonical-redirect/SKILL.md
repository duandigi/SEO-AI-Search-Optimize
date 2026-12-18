---
name: sub-canonical-redirect
description: Sub-skill canonical & redirect thuộc module 02 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "02"
---

# Sub-skill — Canonical & redirect

## Mục đích

URL chính tắc rõ ràng, không chuỗi redirect thừa.

## Quy tắc thực thi

1. Canonical tự trỏ cho trang đích, khớp sitemap và internal link.
2. Redirect một bước, status cuối 200.
3. Trang trùng nội dung có canonical quyết định rõ.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 02 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Canonical trỏ trang khác intent.
