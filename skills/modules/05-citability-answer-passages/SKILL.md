---
name: 05-citability-answer-passages
description: Làm cho từng đoạn nội dung trả lời trực tiếp, tự đứng được và có bằng chứng để AI có thể trích dẫn.
license: Pending owner decision (see repository LICENSE)
metadata:
  version: "2.1.0"
  parent: seo-ai-search-optimize
---

# Citability & Answer Passages

## Mission

Làm cho từng đoạn nội dung trả lời trực tiếp, tự đứng được và có bằng chứng để AI có thể trích dẫn.

## Inputs

Trang đích, prompt/câu hỏi đích, claim đã kiểm chứng, dữ liệu gốc, nguồn tham khảo.

## Process

Mở đoạn bằng câu trả lời trực tiếp, nêu entity và ngữ cảnh để đoạn tự đứng được, đặt bằng chứng ngay cạnh claim, dùng số liệu/ngày/nguồn cụ thể khi có thật, nêu giới hạn của claim. Heading dạng câu hỏi người dùng thật hỏi. Không chunking máy móc, không nhồi từ khóa, không bịa thống kê/trích dẫn chuyên gia. Độ dài đoạn chỉ là heuristic.

## Outputs

Đoạn trả lời đề xuất, điểm citability theo cặp trang–prompt, danh sách claim thiếu bằng chứng.

## Quality criteria

- Mọi claim có bằng chứng, nguồn và ngày kiểm chứng; phân biệt rõ dữ kiện, suy luận và giả thuyết.
- Không bịa dữ liệu, review, mention, quan hệ entity hay kết quả AI.
- Đầu ra truy vết được về artifact đầu vào; thiếu dữ kiện thì ghi rõ thiếu, không tự điền.

## Return conditions

Trả lại module trước khi thiếu đầu vào cốt lõi, bằng chứng mâu thuẫn hoặc điều kiện đo không xác định được. Nêu rõ thiếu gì, tiêu chí nào fail và module chịu trách nhiệm sớm nhất.

## Scoring (citability 0–100 theo cặp trang–prompt)

- Trả lời trực tiếp ở câu đầu: 25 điểm.
- Entity và ngữ cảnh tự đứng được: 20 điểm.
- Bằng chứng cạnh claim, số liệu/ngày/nguồn cụ thể: 25 điểm.
- Khác biệt so với nguồn đang được cite: 20 điểm.
- Nêu giới hạn của claim: 10 điểm.

`scripts/citability_check.py` chỉ chấm tín hiệu extractability heuristic; điểm script không thay phán đoán biên tập và không phải xác suất được cite. Ví dụ đạt: `examples/passage-mau.md`.

## Blocking errors

- Bịa thống kê, trích dẫn chuyên gia hoặc trải nghiệm để tăng điểm.
- Nhồi từ khóa hoặc cắt đoạn máy móc theo độ dài cố định.
