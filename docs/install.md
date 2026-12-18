# Cài đặt và sử dụng

## Dùng như repo skill

Sao chép thư mục `skills/seo-ai-search-optimize/` vào thư mục skills của agent bạn dùng, giữ nguyên `references/`. Các tầng `skills/modules/`, `skills/sub/`, `skills/micro/`, `skills/agents/` là thư viện chuyên sâu để Master routing tới khi nhiệm vụ cần; không cần nạp toàn bộ vào ngữ cảnh cùng lúc.

## Chạy script kiểm tra

Mọi script chạy local bằng Python 3, không gọi mạng, không cần cài thêm thư viện:

```bash
python3 scripts/audit_robots.py examples/synthetic-site/robots.txt
python3 scripts/validate_jsonld.py examples/synthetic-site/page.html
python3 scripts/readiness_score.py examples/audit-input-mau.json
python3 scripts/micro_check.py examples/article-mau.md
python3 scripts/gsc_analyze.py examples/gsc-export-mau.csv --brand "example brand"
python3 scripts/visibility_score.py examples/visibility-runs-mau.csv
python3 -m unittest discover -s tests -v
```

Ví dụ synthetic cố ý cài lỗi: `validate_jsonld.py` và `readiness_score.py` trả exit code 1 là đúng.

## Dữ liệu thật

GSC/GA4 chỉ đọc khi chủ site cấp quyền hoặc cung cấp export. Xem `docs/gsc-data-guide.md`. Không có dữ liệu thật thì báo cáo ghi chưa có, không dùng số mẫu.
