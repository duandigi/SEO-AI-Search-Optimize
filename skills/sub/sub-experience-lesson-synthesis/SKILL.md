---
name: sub-experience-lesson-synthesis
description: Tổng hợp bài học kinh nghiệm trong hệ SEO AI Search Optimize.
metadata:
  version: "2.1.0"
---

# Tổng hợp bài học kinh nghiệm

## Sứ mệnh

Rút bài học kèm điều kiện áp dụng từ case/dữ liệu thật.

## Quy tắc thực thi

1. Bài học gồm bối cảnh, hành động, kết quả, điều kiện chuyển giao.
2. Ghi trường hợp bài học không áp dụng.
3. Nguồn bài học truy ngược được.

## Đầu ra và Proof of Work

Artifact kèm nguồn dữ liệu, kỳ/phạm vi, phương pháp, giới hạn và điều chưa kiểm chứng. Bàn giao theo `templates/agent-handoff-proof-of-work.md`; QA độc lập xác nhận, người làm không tự duyệt.

## Lỗi trả bài / REJECTED

Bài học chung chung không bối cảnh.

## Quy trình chi tiết

1. Nhận đầu vào, xác nhận đủ dữ liệu thật; thiếu thì ghi chưa đủ điều kiện, không suy đoán lấp chỗ trống.
2. Tách sự kiện quan sát, phân tích, phán đoán và lời khuyên thành bốn lớp riêng trong artifact.
3. Đối chiếu ít nhất một nguồn hoặc góc nhìn trái chiều trước khi kết luận.
4. Ghi điều kiện áp dụng, điều kiện không áp dụng và tiêu chí kiểm tra lại sau một kỳ.
5. Bàn giao kèm Proof of Work cho QA độc lập; sửa theo lỗi P0-P3 và kiểm tra lại bản mới.

## Ví dụ đạt và trả bài

Đạt: kết luận gắn dữ kiện cụ thể, nêu giới hạn và hành động tiếp theo đo được. Trả bài: kết luận chắc chắn từ dữ liệu mỏng, không nguồn, không điều kiện áp dụng.
