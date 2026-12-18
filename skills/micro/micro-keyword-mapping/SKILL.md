---
name: micro-keyword-mapping
description: Micro skill từ khóa seo & mapping cho SEO AI Search Optimize, quy định cách triển khai, điều kiện đạt và lỗi trả bài.
metadata:
  version: "2.1.0"
---

# Micro — Từ khóa SEO & mapping

## Mục đích

Map từ khóa chính/phụ/liên quan theo intent và prompt fan-out, một trang một intent chính.

## Quy tắc triển khai

1. Từ khóa chính trùng khớp cụm từ, thứ tự và dấu tiếng Việt trong SEO Title, H1, Meta, Sapo theo chuẩn biên tập nội bộ của dự án; ghi rõ đây không phải điều kiện Google bắt buộc.
2. Từ khóa phụ map vào H2/H3, từ khóa liên quan rải tự nhiên trong đoạn.
3. Không dùng mật độ cố định; kiểm tra cannibalization giữa các trang cùng intent.

## Điều kiện đạt

- Áp dụng đúng cả 3 quy tắc trên trong thành phần tương ứng của bài/trang.
- Thành phần tự đứng được khi bị trích xuất khỏi ngữ cảnh bài.
- Không chứa dữ kiện bịa; claim cần bằng chứng phải có nguồn cạnh nó.

## Lỗi trả bài

Hai trang tranh cùng intent/từ khóa chính, hoặc từ khóa chính lệch dấu/thứ tự giữa Title-H1-Meta-Sapo.

## Chấm điểm

Đạt = 1, chưa đạt = 0 cho từng quy tắc; thành phần chỉ qua Micro Quality Gate khi đạt toàn bộ quy tắc áp dụng được. Lỗi trả bài là lỗi chặn của thành phần, không bù bằng điểm thành phần khác.
