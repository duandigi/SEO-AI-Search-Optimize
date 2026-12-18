---
name: 02-technical-eligibility
description: Cổng cứng kỹ thuật trước mọi tối ưu AI Search.
license: Pending owner decision (see repository LICENSE)
metadata:
  version: "2.1.0"
  parent: seo-ai-search-optimize
---

# Technical Eligibility

## Mission

Cổng cứng kỹ thuật trước mọi tối ưu AI Search.

## Inputs

URL/trang đích, trạng thái index, canonical, robots meta, sitemap, khả năng render, Search Console nếu là site sở hữu.

## Process

Trang phải crawl được, index được, đủ điều kiện hiện snippet và không bị tắt khỏi tính năng generative AI của Search Console (với Google). Kiểm tra status code cuối, canonical tự trỏ, nosnippet/max-snippet, nội dung chính có trong HTML/render được, internal link crawl được. Fail cổng này thì dừng và sửa trước, không chấm citability để che lỗi nền.

## Outputs

Kết luận pass/fail từng điều kiện, lỗi chặn, thứ tự sửa.

## Quality criteria

- Mọi claim có bằng chứng, nguồn và ngày kiểm chứng; phân biệt rõ dữ kiện, suy luận và giả thuyết.
- Không bịa dữ liệu, review, mention, quan hệ entity hay kết quả AI.
- Đầu ra truy vết được về artifact đầu vào; thiếu dữ kiện thì ghi rõ thiếu, không tự điền.

## Return conditions

Trả lại module trước khi thiếu đầu vào cốt lõi, bằng chứng mâu thuẫn hoặc điều kiện đo không xác định được. Nêu rõ thiếu gì, tiêu chí nào fail và module chịu trách nhiệm sớm nhất.

## Scoring (trong nhóm technical 25 điểm readiness)

- Index được và hiện snippet được: 10 điểm; fail là cổng cứng, dừng audit citability.
- Canonical tự trỏ, status cuối 200, không redirect chain thừa: 5 điểm.
- Nội dung chính render được và internal link crawl được: 5 điểm.
- Sitemap sạch, Search Console generative AI control đang bật (site sở hữu): 5 điểm.

## Worked example

Trang có `noindex` nhưng nội dung rất tốt: kết luận fail eligibility, không chấm citability để bù. Sửa noindex, chờ index lại, rồi mới đo visibility.

## Blocking errors

- Chấm readiness cao cho trang không index được.
- Khuyên thêm llms.txt/schema để "mở khóa" AI Overviews khi trang chưa đủ điều kiện snippet.
