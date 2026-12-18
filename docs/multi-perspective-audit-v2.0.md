# Rà soát đa góc nhìn v2.0.0 → v2.1.0

Tự thay đổi góc nhìn liên tục để tìm lỗi, mỗi góc một câu hỏi tấn công khác nhau.

| Góc nhìn | Câu hỏi tấn công | Lỗi tìm thấy | Đã sửa |
|---|---|---|---|
| Người dùng cuối | Bài không front matter thì báo gì? | micro_check báo lỗi sapo gây hiểu lầm thay vì thiếu khai báo từ khóa | Báo rõ thiếu trường front matter |
| QA gắt | Nhồi từ khóa vào sapo có qua không? | Sapo lặp từ khóa 3 lần vẫn qua micro gate | Lặp quá 2 lần là lỗi stuffing |
| Kỹ thuật | Điểm readiness nhập sai kiểu thì sao? | Boolean True được tính thành 1 điểm | Từ chối bool/chuỗi, chỉ nhận số |
| AI engine / red team | Đoạn bịa 999% hiệu quả chấm citability bao nhiêu? | 100/100, heuristic bị game | Claim đáng ngờ bị trần 40 điểm |
| Biên tập | Skill nào mỏng nhất? | 8 skill góc nhìn/kinh nghiệm/GSC chỉ 26 dòng | Bổ sung quy trình chi tiết và ví dụ đạt/trả bài |
| Khách hàng | Roadmap còn đúng hiện tại không? | Roadmap vẫn ghi v0.3 là hiện tại | Cập nhật roadmap tới v2.1 |
| Bảo mật | Script có gọi mạng/ghi file ngoài ý muốn? | Không; mọi script local, chỉ đọc file được chỉ định | Giữ nguyên, ghi rõ trong install |
| Pháp lý | Đăng công khai được chưa? | License/thương hiệu chưa chốt | Giữ trạng thái chưa đăng, chờ chủ dự án |
| Dữ liệu | Đã có GSC/case thật chưa? | Chưa; mọi ví dụ synthetic | Ghi mở trung thực, chờ export/quyền thật |

Nguyên tắc rút ra: mỗi vòng nâng cấp phải đổi góc nhìn trước khi thêm tính năng; lỗi tìm thấy phải có test tái lập.
