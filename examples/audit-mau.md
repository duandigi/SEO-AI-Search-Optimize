# Audit mẫu — synthetic site (cài lỗi sẵn)

Mục đích: kiểm tra skill/script có phát hiện đúng lỗi đã cài hay không, theo phương pháp planted-bug.

## Lỗi đã cài

1. `robots.txt` chặn `OAI-SearchBot` → mất điều kiện hiện trong ChatGPT Search, dù GPTBot bị chặn là quyết định training hợp lệ tách biệt.
2. Cùng `@id` `https://example.com/#organization` dùng cho cả Organization và LocalBusiness → xung đột entity graph.
3. `sameAs` chứa `https://example.com/about` cùng domain → vi phạm sameAs hygiene.

## Kỳ vọng

- `scripts/audit_robots.py` báo OAI-SearchBot = blocked, GPTBot = blocked (training), PerplexityBot = allowed with private path.
- `scripts/validate_jsonld.py` báo duplicate @id với @type khác nhau và sameAs cùng domain.
- QA không được kết luận thương hiệu được AI recommend từ ví dụ này.
