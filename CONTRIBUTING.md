# Contributing

- Mọi thay đổi phương pháp phải cập nhật `docs/evidence-registry.md` và `CHANGELOG.md`.
- Không thêm kỹ thuật tối ưu nếu không ghi mức bằng chứng, nền tảng áp dụng, ngày kiểm chứng và failure check.
- Không sao chép code/nội dung bên thứ ba khi chưa kiểm tra license, ghi attribution và được chủ dự án duyệt.
- Script mới phải có test và không gọi mạng mặc định; audit URL thật phải có bảo vệ SSRF, giới hạn kích thước và thời gian.
- Chạy `python3 -m unittest discover -s tests -v` và `python3 scripts/check_consistency.py` trước khi đề xuất thay đổi.
