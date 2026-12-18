---
name: sub-waf-cdn-access
description: Sub-skill waf/cdn access thuộc module 01 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "01"
---

# Sub-skill — WAF/CDN access

## Mục đích

Đảm bảo bot được phép ở robots không bị firewall chặn 403.

## Quy tắc thực thi

1. Đối chiếu log status theo user-agent/IP của search bot.
2. Allowlist theo IP list chính thức của hãng khi cần.
3. Không tắt WAF/bảo mật để đổi visibility.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 01 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Robots cho phép nhưng WAF trả 403 cho OAI-SearchBot.
