---
name: micro-heading-description
description: Micro skill mô tả sau heading cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Mô tả sau heading

## Mục đích

Đoạn ngay sau heading tóm tắt đáp án của mục trước khi vào list/bảng/chi tiết.

## Quy tắc triển khai

1. 1–3 câu trả lời trực tiếp heading, chứa entity và ngữ cảnh tự đứng được.
2. Nêu tiêu chí hoặc bằng chứng chính của mục.
3. Không mở đầu bằng 'Như đã nói ở trên' khiến đoạn mất ngữ cảnh khi bị trích xuất.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Heading xong nhảy thẳng vào list không có đoạn tóm tắt, đoạn bị cite mất ngữ cảnh.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
