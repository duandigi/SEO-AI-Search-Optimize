---
name: micro-inverted-pyramid
description: Micro skill cấu trúc tam giác ngược cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Cấu trúc tam giác ngược

## Mục đích

Thông tin quan trọng nhất lên đầu, chi tiết và bối cảnh xếp sau theo mức giảm dần.

## Quy tắc triển khai

1. Đoạn đầu chứa kết luận/đáp án đầy đủ nhất có thể tự đứng được.
2. Mỗi H2 mở đầu bằng đáp án của mục đó trước khi giải thích.
3. Bằng chứng và giới hạn đặt cạnh claim, không dồn cuối bài.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Kết luận nằm cuối bài, người đọc/AI phải đọc hết mới biết đáp án.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
