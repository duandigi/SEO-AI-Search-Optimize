---
name: 01-platform-crawler-policy
description: Registry nền tảng và bot theo mục đích; quyết định allow/block có lý do.
license: Pending owner decision (see repository LICENSE)
metadata:
  version: "2.1.0"
  parent: seo-ai-search-optimize
---

# Platform & Crawler Policy

## Mission

Registry nền tảng và bot theo mục đích; quyết định allow/block có lý do.

## Inputs

Website/domain, robots.txt, cấu hình WAF/CDN, log crawler nếu có, chính sách dữ liệu của chủ site.

## Process

Tách search crawler, training crawler và user-triggered fetcher; không gộp thành một nhóm AI bot. Kiểm tra cả robots.txt lẫn firewall/CDN vì robots cho phép mà WAF chặn 403 vẫn mất visibility. Đối chiếu user-agent và IP range chính thức của từng nền tảng, ghi ngày kiểm chứng. Không tự mở toàn bộ crawler; quyết định training là lựa chọn chính sách dữ liệu của chủ site, tách khỏi quyết định search visibility.

## Outputs

Bảng bot theo mục đích (search/training/user-fetch/ads), trạng thái allow/block, xung đột robots với WAF, hành động sửa ưu tiên.

## Quality criteria

- Mọi claim có bằng chứng, nguồn và ngày kiểm chứng; phân biệt rõ dữ kiện, suy luận và giả thuyết.
- Không bịa dữ liệu, review, mention, quan hệ entity hay kết quả AI.
- Đầu ra truy vết được về artifact đầu vào; thiếu dữ kiện thì ghi rõ thiếu, không tự điền.

## Return conditions

Trả lại module trước khi thiếu đầu vào cốt lõi, bằng chứng mâu thuẫn hoặc điều kiện đo không xác định được. Nêu rõ thiếu gì, tiêu chí nào fail và module chịu trách nhiệm sớm nhất.

## Scoring (trong nhóm crawler policy 15 điểm readiness)

- Search bot được phép ở cả robots.txt và WAF/CDN: 6 điểm. Bị chặn một trong hai là mất toàn bộ 6 điểm và gắn cờ chặn.
- Training bot có quyết định rõ ràng, tách khỏi search: 3 điểm.
- User-fetch được hiểu đúng cơ chế từng nền tảng, không hứa robots chặn được: 3 điểm.
- Có Sitemap directive và log/IP verification: 3 điểm.

## Worked example

`examples/synthetic-site/robots.txt` chặn OAI-SearchBot và GPTBot, cho phép PerplexityBot trừ `/private/`. Kết luận đúng: mất điều kiện ChatGPT Search (lỗi chặn), quyết định training hợp lệ, Perplexity đạt có giới hạn. Chạy `scripts/audit_robots.py` để tái lập.

## Blocking errors

- Báo search bot "allowed" khi robots hoặc WAF đang chặn.
- Gộp search/training/user-fetch thành một quyết định.
- Khuyên mở toàn bộ crawler hoặc tắt WAF để tăng visibility.
