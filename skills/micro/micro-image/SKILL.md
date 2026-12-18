---
name: micro-image
description: Micro skill ảnh & visual cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Ảnh & visual

## Mục đích

Ảnh thật, đúng ngữ cảnh, có alt/caption/nguồn; thông tin quan trọng không nằm duy nhất trong ảnh.

## Quy tắc triển khai

1. Ưu tiên ảnh thật của entity/cơ sở/quy trình; ghi nguồn và ngày kiểm chứng.
2. Alt mô tả nội dung ảnh tự nhiên, không nhồi từ khóa; caption không bịa ngữ cảnh.
3. Không dùng ảnh AI giả sự kiện, người, cơ sở thật; chữ quan trọng phải có trong HTML.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Ảnh stock sai ngữ cảnh, alt nhồi từ khóa, hoặc bảng/chữ quan trọng chỉ nằm trong ảnh.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
