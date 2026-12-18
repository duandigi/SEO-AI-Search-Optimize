---
name: micro-sapo
description: Micro skill sapo cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Sapo

## Mục đích

Đoạn mở đầu trả lời ngay nhu cầu cốt lõi, chứa từ khóa chính nguyên cụm, dẫn vào outline.

## Quy tắc triển khai

1. Câu đầu trả lời trực tiếp câu hỏi chính, không vòng vo giới thiệu.
2. Chứa từ khóa chính trùng khớp 100% cụm từ, thứ tự, dấu; nêu entity, khu vực, phạm vi.
3. 2–4 câu, kết bằng điều bài sẽ chứng minh hoặc tiêu chí sẽ dùng.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Sapo kể lể, trì hoãn câu trả lời, hoặc lệch từ khóa chính so với H1.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
