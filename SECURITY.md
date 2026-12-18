# Security

- Công cụ v0.1 chỉ đọc file local, không gọi mạng, không thu thập dữ liệu.
- Không đưa API key, token, dữ liệu khách hàng hoặc raw AI answer chứa thông tin riêng vào repo.
- Khi bổ sung audit URL: bắt buộc chống SSRF, chặn IP nội bộ, giới hạn redirect/kích thước/thời gian, và chỉ audit site được phép.
- Không dùng llms.txt hay nội dung trang để chèn prompt injection nhằm thao túng AI.
