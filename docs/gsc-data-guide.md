# GSC Data Guide

## Trạng thái thật

Hệ thống **chưa đọc dữ liệu GSC thật của bất kỳ site nào** trong quá trình xây dựng. Module 10 và agent GSC Data Analyst quy định cách đọc; `scripts/gsc_analyze.py` phân tích file export chủ site cung cấp. Số trong `examples/gsc-export-mau.csv` là synthetic, chỉ để kiểm tra script.

## Cách lấy dữ liệu thật

1. Chủ site cấp quyền Search Console cho property sở hữu, hoặc export Performance report (Queries/Pages) thành CSV.
2. Ghi kỳ dữ liệu, bộ lọc, ngày export và property vào báo cáo.
3. Chạy: `python3 scripts/gsc_analyze.py <export.csv> --brand "<tên thương hiệu>"`
4. Phân tích striking distance (vị trí 4–20), CTR thấp dù top 10, cannibalization, branded vs non-branded.
5. Map cơ hội tới prompt/fan-out và trang đích; so sánh kỳ trước trước khi kết luận tăng/giảm.

## Giới hạn

- GSC chỉ áp dụng website sở hữu có quyền, không áp dụng nền tảng bên thứ ba như Tinhte.
- Không có dữ liệu thật thì báo cáo ghi "chưa có dữ liệu GSC", không thay bằng số ước tính hay synthetic.
- Dữ liệu GSC là Google Search; không tự suy thành AI citation/recommendation.
