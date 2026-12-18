---
name: micro-user-insight
description: Micro skill insight người dùng cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Insight người dùng

## Mục đích

Tìm nỗi đau, câu hỏi thật và tiêu chí quyết định ẩn sau prompt, không chỉ intent bề mặt.

## Quy tắc triển khai

1. Tách nhu cầu nói ra (giá, địa điểm) khỏi nhu cầu thật (an toàn, tin cậy, sợ rủi ro).
2. Ghi insight kèm bằng chứng: câu hỏi khách thật, review, SERP; không bịa tâm lý người dùng.
3. Mỗi insight map tới một đoạn nội dung trả lời và một prompt đo visibility.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Insight chung chung kiểu 'người dùng muốn chất lượng tốt' không có bằng chứng và không map được vào nội dung.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
