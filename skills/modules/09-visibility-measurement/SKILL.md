---
name: 09-visibility-measurement
description: Đo kết quả thật trên bộ prompt cố định, chạy lặp, mã hóa nhất quán.
license: Pending owner decision (see repository LICENSE)
metadata:
  version: "2.1.0"
  parent: seo-ai-search-optimize
---

# Visibility Measurement

## Mission

Đo kết quả thật trên bộ prompt cố định, chạy lặp, mã hóa nhất quán.

## Inputs

Prompt set có version, danh sách nền tảng, alias thương hiệu và đối thủ, lịch chạy, điều kiện ngôn ngữ/khu vực.

## Process

Phân biệt recognition, mention, citation website và recommendation; không suy diễn lớp này từ lớp kia. Ghi nền tảng, model/chế độ khi xác định được, thời gian, ngôn ngữ, khu vực, prompt set version. Đổi prompt/model/điều kiện thì ghi thay đổi và không so sánh như cùng phép đo. Một lần hỏi AI không phải bằng chứng; dùng nhiều run và khoảng tin cậy.

## Outputs

Bảng tỷ lệ recognition/mention/citation/recommendation/share of voice kèm n, khoảng tin cậy, citation domain và raw run để truy vết.

## Quality criteria

- Mọi claim có bằng chứng, nguồn và ngày kiểm chứng; phân biệt rõ dữ kiện, suy luận và giả thuyết.
- Không bịa dữ liệu, review, mention, quan hệ entity hay kết quả AI.
- Đầu ra truy vết được về artifact đầu vào; thiếu dữ kiện thì ghi rõ thiếu, không tự điền.

## Return conditions

Trả lại module trước khi thiếu đầu vào cốt lõi, bằng chứng mâu thuẫn hoặc điều kiện đo không xác định được. Nêu rõ thiếu gì, tiêu chí nào fail và module chịu trách nhiệm sớm nhất.

## Measurement gates

- Tối thiểu 3 run cho mỗi cặp prompt–nền tảng để báo cáo thăm dò; kết luận so sánh cần nhiều run hơn và khoảng tin cậy không chồng lấn quá rộng.
- Một prompt set version cho mỗi lần tính điểm; trộn version là lỗi dữ liệu, script phải từ chối.
- Báo cáo luôn kèm n, nền tảng, model/chế độ, ngày, ngôn ngữ, khu vực.

## Worked example

`examples/visibility-runs-mau.csv` có 3 run ChatGPT và 3 run Perplexity, kèm competitors_mentioned và cited_urls để tính share of voice và citation domain bằng `scripts/visibility_score.py`. Dữ liệu synthetic, không kết luận về thương hiệu thật.

## Blocking errors

- Kết luận AI recommend thương hiệu từ một lần hỏi.
- Trộn mention, citation và recommendation thành một tỷ lệ.
- Sửa prompt giữa chừng rồi so sánh như cùng phép đo.
