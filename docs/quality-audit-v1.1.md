# Tự rà soát v1.1.0 và nâng cấp v2.0.0

## Điểm yếu thật của v1.1.0

1. Nhiều skill nhưng sub/micro còn mỏng, chủ yếu quy tắc ngắn, ít ví dụ đạt/trả bài.
2. Chưa có script chấm readiness theo rubric và hard gate; điểm vẫn tính tay.
3. Chưa có script kiểm tra micro gate trên bản thảo thật.
4. Ví dụ rời rạc, chưa có playbook đầu-cuối với artifact đánh số và phân công agent/QA.
5. Chưa có hướng dẫn cài đặt, prompt set tiếng Việt đủ lớn, entity record mẫu máy đọc.
6. Chưa đọc dữ liệu GSC thật, chưa chạy case thật, evidence còn qua bản tổng hợp thứ cấp.
7. License và thương hiệu sở hữu chưa chốt nên chưa đăng công khai được.

## Đã sửa trong v2.0.0

- `readiness_score.py`: chấm rubric v1, hard gate fail là BLOCKED bất kể tổng điểm.
- `micro_check.py`: kiểm tra từ khóa chính Title/H1/Meta/Sapo, sapo, heading, mô tả sau heading, alt ảnh, anchor link.
- `docs/end-to-end-playbook.md`: 12 artifact, agent và QA từng bước.
- `docs/install.md`, prompt set tiếng Việt 20 prompt, entity record mẫu, bài mẫu qua micro gate, audit input mẫu bị BLOCKED đúng thiết kế.
- Test tăng và kiểm tra nhất quán toàn repo.

## Còn mở, không che giấu

Case thật, dữ liệu GSC thật, kiểm chứng trực tiếp tài liệu hãng gồm Gemini, license/thương hiệu. Các mục này cần dữ liệu/quyết định của chủ dự án, không tự bịa để đóng.
