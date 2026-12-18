# Architecture

Master skill `seo-ai-search-optimize` điều phối các module chuyên biệt. Mỗi module có mission, inputs, process, outputs, quality criteria và return conditions riêng; module sản xuất không tự duyệt đầu ra, QA độc lập ở module 12.

Luồng chuẩn: technical eligibility (02) và crawler policy (01) là cổng cứng → entity facts (03) → citability (05) → visibility measurement (09) → independent QA (12). Artifact của stage trước là đầu vào có version của stage sau để truy vết.

Ba lớp điểm Readiness, Citability, Observed Visibility luôn tách biệt. Script trong `scripts/` chỉ đọc file local ở v0.1; audit URL thật thuộc lộ trình sau và bắt buộc có bảo vệ SSRF.
