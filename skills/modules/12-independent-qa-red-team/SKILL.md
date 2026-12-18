---
name: 12-independent-qa-red-team
description: Kiểm duyệt độc lập trước bàn giao; module sản xuất không tự duyệt đầu ra của mình.
license: Pending owner decision (see repository LICENSE)
metadata:
  version: "2.1.0"
  parent: seo-ai-search-optimize
---

# Independent QA & Red Team

## Mission

Kiểm duyệt độc lập trước bàn giao; module sản xuất không tự duyệt đầu ra của mình.

## Inputs

Toàn bộ artifact audit/đo lường, nguồn bằng chứng, entity record, raw run, báo cáo dự thảo.

## Process

Kiểm tra claim có bằng chứng cạnh nó không, số liệu có truy ngược được về raw run không, entity có xung đột không, crawler policy có tách mục đích không, schema có khớp nội dung nhìn thấy không, có tuyên bố quá mức như đảm bảo citation không. Lỗi bịa dữ liệu hoặc tuyên bố AI recommendation không có run đo là lỗi chặn, phải trả lại sửa.

## Outputs

Phán quyết pass/return, danh sách lỗi theo mức độ, điểm QA và điều kiện sửa.

## Quality criteria

- Mọi claim có bằng chứng, nguồn và ngày kiểm chứng; phân biệt rõ dữ kiện, suy luận và giả thuyết.
- Không bịa dữ liệu, review, mention, quan hệ entity hay kết quả AI.
- Đầu ra truy vết được về artifact đầu vào; thiếu dữ kiện thì ghi rõ thiếu, không tự điền.

## Return conditions

Trả lại module trước khi thiếu đầu vào cốt lõi, bằng chứng mâu thuẫn hoặc điều kiện đo không xác định được. Nêu rõ thiếu gì, tiêu chí nào fail và module chịu trách nhiệm sớm nhất.

## QA scoring

QA chấm 0–100 theo 5 nhóm, mỗi nhóm 20 điểm: bằng chứng, entity, crawler/technical, số liệu đo, tuyên bố không quá mức. Đạt khi tổng tối thiểu 90, không nhóm nào dưới 16, và không còn lỗi chặn. Điểm trung bình không che được lỗi chặn.

## Blocking errors

- Bịa dữ liệu, review, mention, quan hệ entity hoặc kết quả AI.
- Tuyên bố AI recognition/recommendation không có raw run.
- Báo cáo không ghi rubric version, prompt set version hoặc điều kiện đo.
- Module sản xuất tự duyệt đầu ra của chính mình.
