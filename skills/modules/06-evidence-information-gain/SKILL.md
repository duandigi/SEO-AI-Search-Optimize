---
name: 06-evidence-information-gain
description: Xây bằng chứng gốc và information gain cho nội dung AI Search, gắn claim với nguồn kiểm chứng được.
metadata:
  version: "2.1.0"
---

# Module 06 — Evidence & Information Gain

## Mục đích

Answer engine cite nguồn có thông tin mà nguồn khác không có, hoặc bằng chứng mạnh hơn cho cùng một claim. Module này tạo khác biệt thật: dữ liệu gốc, quan sát thực tế, phân tích riêng — không viết lại nội dung đối thủ bằng từ đồng nghĩa.

## Năng lực chuyên sâu

1. **Claim–evidence mapping**: mỗi claim quan trọng gắn một bằng chứng cạnh nó: số liệu, ngày, nguồn, phạm vi áp dụng. Claim không bằng chứng bị hạ cấp thành nhận định hoặc xóa.
2. **Dữ liệu gốc**: khảo sát nhỏ có phương pháp ghi rõ, thống kê vận hành thật được phép công bố, bảng giá/khu vực/điều kiện cập nhật theo ngày.
3. **Trải nghiệm kiểm chứng được**: quy trình làm việc thật, ảnh thật có nguồn, case thật có đồng ý công bố; không bịa trải nghiệm cá nhân.
4. **Phân tích riêng**: so sánh theo tiêu chí công khai, mô hình chi phí, checklist rủi ro rút ra từ dữ liệu; nêu giả định của mô hình.
5. **Phản biện và giới hạn**: mỗi nội dung nêu điều kiện không áp dụng, điểm yếu của phương pháp, quan điểm trái chiều đáng kể.

## Đầu vào

- Bảng fan-out và khoảng trống nội dung từ module 04.
- Nguồn đang được cite cho prompt đích (module 09) để biết mức bằng chứng phải vượt.
- Dữ liệu nội bộ được phép dùng; dữ liệu chưa xác nhận ghi "chưa xác nhận", không đưa vào claim.

## Quy trình

1. Liệt kê claim dự định, chấm mức bằng chứng hiện có A–E theo `docs/evidence-registry.md`.
2. Tìm bằng chứng gốc hoặc nguồn cấp cao hơn cho claim yếu nhất trước.
3. Viết đoạn trả lời theo module 05, bằng chứng nằm cạnh claim, không dồn xuống cuối bài.
4. Ghi nguồn, ngày kiểm chứng, phạm vi và giới hạn ngay trong nội dung hoặc chú thích.
5. QA module 12 kiểm tra từng claim truy ngược được.

## Đầu ra

- Evidence dossier: claim → bằng chứng → nguồn → ngày → giới hạn.
- Nội dung có information gain nêu rõ khác biệt so với nguồn đang được cite.
- Danh sách claim bị loại vì không đủ bằng chứng.

## Scoring (trong nhóm evidence/information gain 15 điểm readiness)

- Claim trọng yếu có bằng chứng cạnh claim: 6 điểm.
- Có ít nhất một đóng góp gốc kiểm chứng được: 5 điểm.
- Giới hạn và điều kiện áp dụng rõ ràng: 2 điểm.
- Nguồn và ngày kiểm chứng đầy đủ: 2 điểm.

## Worked example

Thay vì "dịch vụ uy tín hàng đầu", nội dung viết: "Trong 3 tháng đầu 2026, 120 gia đình dùng thử; 94% đặt lịch lại trong 30 ngày (số liệu vận hành nội bộ, cập nhật 2026-04-01; mẫu chưa đại diện toàn thị trường)". Chỉ dùng khi số liệu thật và được phép công bố; ví dụ synthetic phải ghi synthetic.

## Blocking errors

- Bịa thống kê, khảo sát, trích dẫn chuyên gia, case khách hàng hoặc trải nghiệm.
- Dùng số liệu vendor/case study như sự thật phổ quát, không ghi nguồn và ngày.
- Sao chép cấu trúc và dữ liệu của nguồn đang được cite rồi đổi từ.

## Bàn giao

Module 05 nhận evidence dossier để viết đoạn citable. Module 12 nhận danh sách claim để red-team.
