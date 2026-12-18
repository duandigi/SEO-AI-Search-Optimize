---
name: micro-review-rating
description: Micro skill review & rating cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Review & rating

## Mục đích

Đánh giá thật, phân phối điểm minh bạch.

## Quy tắc triển khai

1. Chỉ review khách thật, ghi nguồn và thời gian.
2. Không lọc chỉ review tốt khi trình bày tổng thể.
3. Schema rating khớp review hiện trên trang.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trong thành phần tương ứng.
- Thành phần tự đứng được khi bị trích xuất.
- Không dữ kiện bịa; claim có nguồn cạnh nó.

## Lỗi trả bài

Rating schema không có review thật tương ứng.

## Chấm điểm

Đạt = 1, chưa đạt = 0 từng quy tắc; chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được.
