---
name: micro-internal-link
description: Micro skill internal link cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Internal link

## Mục đích

Liên kết theo quan hệ entity/chủ đề, anchor mô tả đúng trang đích.

## Quy tắc triển khai

1. Anchor chứa entity/intent của trang đích, không 'xem thêm' trần.
2. Link từ đoạn liên quan ngữ nghĩa, không chèn máy móc cuối bài.
3. Kiểm tra orphan page và trang đích trả 200, đúng intent.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Anchor mơ hồ, link tới trang sai intent, hoặc nhồi link không liên quan.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
