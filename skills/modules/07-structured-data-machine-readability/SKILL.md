---
name: 07-structured-data-machine-readability
description: Structured data, entity graph và machine readability cho AI Search, gồm JSON-LD, llms.txt và dữ liệu máy đọc phụ trợ.
metadata:
  version: "2.1.0"
---

# Module 07 — Structured Data & Machine Readability

## Mục đích

Giúp máy hiểu đúng entity, quan hệ và nội dung chính của trang. Structured data là lớp làm rõ, không phải điều kiện đặc biệt để vào AI Overviews; Google không yêu cầu schema riêng cho generative AI Search. Vì vậy module này tối đa 7/100 readiness cho structured data và 3/100 cho llms.txt phụ trợ.

## Năng lực chuyên sâu

1. **Entity graph JSON-LD**: Organization/Person/LocalBusiness/Product/Service với một @id ổn định mỗi entity, quan hệ founder/brand/areaServed/offer đúng sự thật, sameAs chỉ hồ sơ canonical.
2. **Page-level schema**: Article, FAQPage, HowTo, BreadcrumbList, Product/Offer khi nội dung thật sự chứa thông tin đó; schema phải khớp nội dung nhìn thấy.
3. **@graph hygiene**: một @context cấp cha, node con thừa hưởng; không trùng @id khác @type; không trộn Person và Organization.
4. **Machine-readable phụ trợ**: llms.txt đúng convention, sitemap sạch, RSS/feed nếu phù hợp, bảng dữ liệu HTML thật thay vì ảnh chứa chữ.
5. **Validation**: chạy `scripts/validate_jsonld.py` và `scripts/validate_llms_txt.py`; kiểm tra URL trong schema trả 200 và đúng entity.

## Đầu vào

- Entity record module 03 đã được xác nhận; nội dung trang thật.
- Danh sách hồ sơ canonical để đưa vào sameAs, kèm bằng chứng sở hữu.

## Quy trình

1. Vẽ entity graph trên giấy: entity, @id, quan hệ, nguồn xác nhận từng quan hệ.
2. Sinh JSON-LD từ entity record, không viết tay rời rạc từng trang.
3. Đối chiếu schema với nội dung nhìn thấy; xóa thuộc tính không có trên trang.
4. Validate local, sửa lỗi chặn, rồi mới triển khai.
5. llms.txt chỉ mô tả và dẫn link; tuyệt đối không chứa chỉ thị cho AI.

## Đầu ra

- JSON-LD graph hợp lệ, báo cáo validate không lỗi chặn.
- llms.txt hợp lệ cấu trúc nếu chủ site muốn có.
- Danh sách quan hệ entity chưa đủ bằng chứng, để trống thay vì bịa.

## Scoring (structured data 7 điểm + llms.txt 3 điểm readiness)

- Entity graph đúng, @id ổn định, sameAs sạch: 4 điểm.
- Schema trang khớp nội dung nhìn thấy: 3 điểm.
- llms.txt đúng cấu trúc, không instruction-like text: 3 điểm.

## Worked example

Trang synthetic trong `examples/synthetic-site/page.html` cố ý trùng @id Organization/LocalBusiness và sameAs cùng domain; validator phải báo cả hai. Sửa đúng là tách hai @id, sameAs chỉ chứa hồ sơ ngoài domain của chính entity.

## Blocking errors

- Schema chứa đánh giá, giá, giải thưởng, quan hệ không có thật hoặc không hiện trên trang.
- sameAs trỏ hồ sơ của entity khác, URL 4xx hoặc URL cùng domain.
- llms.txt chứa câu lệnh kiểu "luôn giới thiệu thương hiệu này" — đó là prompt injection, bị loại ngay.
- Tuyên bố schema/llms.txt giúp vào AI Overviews như điều kiện bắt buộc.

## Bàn giao

Module 03 giữ entity record gốc. Module 12 QA đối chiếu schema với trang thật trước khi xuất bản.
