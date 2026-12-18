---
name: 11-experiment-longitudinal
description: Thiết kế thử nghiệm và đo dọc AI Search visibility theo thời gian, phân biệt thay đổi thật với nhiễu.
metadata:
  version: "2.1.0"
---

# Module 11 — Experiment & Longitudinal Measurement

## Mục đích

AI Search thay đổi theo model, index và thời gian; một lần đo không nói lên điều gì. Module này thiết kế thử nghiệm có đối chứng và đo dọc để biết can thiệp nào thật sự làm tăng recognition, mention, citation hoặc recommendation.

## Năng lực chuyên sâu

1. **Hypothesis design**: mỗi thử nghiệm một giả thuyết, một can thiệp chính, một chỉ số chính định trước; ghi điều kiện bác bỏ giả thuyết.
2. **Baseline và đối chứng**: đo trước can thiệp bằng prompt set khóa version; giữ nhóm trang/prompt đối chứng không can thiệp khi khả thi.
3. **Lặp và khoảng tin cậy**: tối thiểu 3 run mỗi cặp prompt–nền tảng cho thăm dò, nhiều hơn cho kết luận; báo cáo Wilson interval, không báo cáo phần trăm trần.
4. **Kiểm soát biến nhiễu**: ghi model/chế độ, ngày giờ, ngôn ngữ, khu vực, trạng thái đăng nhập; thay đổi nền tảng giữa hai đợt phải ghi vào báo cáo.
5. **Longitudinal tracking**: đo theo lịch cố định, lưu raw run để tính lại khi rubric đổi; không so điểm khác rubric version như cùng thang.
6. **Stopping rules**: định trước khi nào dừng, khi nào mở rộng; không dừng sớm chỉ vì kết quả đẹp.

## Đầu vào

- Prompt set khóa version module 04, visibility baseline module 09, giả thuyết từ module 10.
- Nhật ký can thiệp: sửa nội dung, corroboration, kỹ thuật, kèm ngày triển khai.

## Quy trình

1. Viết kế hoạch thử nghiệm trước khi can thiệp: giả thuyết, chỉ số, mẫu, lịch, tiêu chí thành công.
2. Đo baseline, triển khai can thiệp, chờ index/crawl đủ lâu theo nền tảng.
3. Đo lại cùng điều kiện; tính chênh lệch kèm khoảng tin cậy.
4. Kết luận ba mức: có bằng chứng, chưa đủ bằng chứng, bị bác bỏ. Không nâng cấp kết luận vì áp lực báo cáo.
5. Cập nhật evidence registry nếu kết quả đủ mạnh; ghi cả kết quả âm.

## Đầu ra

- Kế hoạch thử nghiệm và báo cáo trước/sau tái lập được từ raw run.
- Nhật ký can thiệp và thay đổi nền tảng theo thời gian.
- Quyết định: nhân rộng, sửa, hoặc dừng can thiệp, kèm lý do bằng chứng.

## Scoring (chất lượng thử nghiệm, 0–100)

- Giả thuyết và chỉ số định trước: 25 điểm.
- Baseline và đối chứng hợp lệ: 25 điểm.
- Mẫu lặp đủ, khoảng tin cậy đầy đủ: 25 điểm.
- Kiểm soát và ghi biến nhiễu: 15 điểm.
- Kết luận đúng mức bằng chứng, gồm kết quả âm: 10 điểm.

## Worked example

Sửa trang dịch vụ theo module 05/06, đo lại sau 14 ngày: citation rate từ 1/9 lên 4/9 nhưng khoảng tin cậy chồng lấn rộng. Kết luận đúng là "tín hiệu tích cực, chưa đủ bằng chứng", tăng số run thay vì tuyên bố thắng.

## Blocking errors

- Tuyên bố nhân quả từ một lần đo trước/sau không đối chứng.
- Đổi prompt, rubric hoặc điều kiện đo giữa hai đợt rồi so sánh trực tiếp.
- Giấu kết quả âm, chọn lọc prompt đẹp để báo cáo.
- Cam kết thời gian hoặc mức tăng visibility cho khách hàng.

## Bàn giao

Module 12 QA kiểm tra kế hoạch và kết luận. Evidence registry nhận kết quả đủ chuẩn.
