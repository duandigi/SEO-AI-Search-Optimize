---
name: sub-recommendation-engine
description: Recommendation engine trong hệ SEO AI Search Optimize.
metadata:
  version: "2.1.0"
---

# Recommendation engine

## Sứ mệnh

Lời khuyên theo công thức Dữ liệu + Phân tích + Bối cảnh + Điều kiện + Hành động.

## Quy tắc thực thi

1. Mỗi lời khuyên có hành động cụ thể và điều kiện áp dụng.
2. Y tế/pháp luật/tài chính giới hạn theo bằng chứng và chuyên môn.
3. Ưu tiên theo tác động và bằng chứng, không theo cảm tính.

## Đầu ra và Proof of Work

Artifact kèm nguồn dữ liệu, kỳ/phạm vi, phương pháp, giới hạn và điều chưa kiểm chứng. Bàn giao theo `templates/agent-handoff-proof-of-work.md`; QA độc lập xác nhận, người làm không tự duyệt.

## Lỗi trả bài / REJECTED

Lời khuyên chung chung không điều kiện.

## Quy trình chi tiết

1. Nhận đầu vào, xác nhận đủ dữ liệu thật; thiếu thì ghi chưa đủ điều kiện, không suy đoán lấp chỗ trống.
2. Tách sự kiện quan sát, phân tích, phán đoán và lời khuyên thành bốn lớp riêng trong artifact.
3. Đối chiếu ít nhất một nguồn hoặc góc nhìn trái chiều trước khi kết luận.
4. Ghi điều kiện áp dụng, điều kiện không áp dụng và tiêu chí kiểm tra lại sau một kỳ.
5. Bàn giao kèm Proof of Work cho QA độc lập; sửa theo lỗi P0-P3 và kiểm tra lại bản mới.

## Ví dụ đạt và trả bài

Đạt: kết luận gắn dữ kiện cụ thể, nêu giới hạn và hành động tiếp theo đo được. Trả bài: kết luận chắc chắn từ dữ liệu mỏng, không nguồn, không điều kiện áp dụng.
