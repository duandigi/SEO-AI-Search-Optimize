---
name: micro-paragraph
description: Micro skill đoạn văn citable cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Đoạn văn citable

## Mục đích

Mỗi đoạn một ý, tự đứng được khi bị AI trích xuất khỏi bài.

## Quy tắc triển khai

1. Câu đầu là claim/đáp án, các câu sau là bằng chứng và giới hạn.
2. Nhắc lại entity/ngữ cảnh thay vì đại từ mơ hồ.
3. Độ dài vừa đủ chứa bằng chứng; tách đoạn khi đổi ý.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Đoạn nhiều ý trộn lẫn, đại từ không rõ chỉ ai, claim không bằng chứng cạnh nó.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
