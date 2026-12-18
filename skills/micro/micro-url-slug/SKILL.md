---
name: micro-url-slug
description: Micro skill url & slug cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — URL & slug

## Mục đích

URL ngắn, mô tả intent, ổn định.

## Quy tắc triển khai

1. Slug chứa entity/intent chính, không dấu, gạch nối.
2. Đổi URL phải redirect 301 và cập nhật link nội bộ.
3. Không nhồi từ khóa vào slug.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trong thành phần tương ứng.
- Thành phần tự đứng được khi bị trích xuất.
- Không dữ kiện bịa; claim có nguồn cạnh nó.

## Lỗi trả bài

Đổi slug không redirect làm mất trang.

## Chấm điểm

Đạt = 1, chưa đạt = 0 từng quy tắc; chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được.
