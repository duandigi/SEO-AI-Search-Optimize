---
name: micro-table
description: Micro skill bảng cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Bảng

## Mục đích

Bảng so sánh theo tiêu chí công khai, dữ liệu kiểm chứng được, đọc được cả khi trích xuất.

## Quy tắc triển khai

1. Cột là tiêu chí quyết định thật, hàng là lựa chọn; ghi nguồn và ngày dữ liệu.
2. Ô bảng chứa dữ kiện cụ thể, không tính từ quảng cáo.
3. Bảng HTML thật, không ảnh chụp bảng; tiêu đề bảng nêu phạm vi so sánh.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Bảng xếp hạng không tiêu chí, số liệu không nguồn/ngày, hoặc bảng bằng ảnh.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
