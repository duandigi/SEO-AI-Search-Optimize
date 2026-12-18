---
name: 03-entity-brand-facts
description: Một canonical entity record duy nhất để AI và search engine hiểu đúng thương hiệu là ai.
license: Pending owner decision (see repository LICENSE)
metadata:
  version: "2.1.0"
  parent: seo-ai-search-optimize
---

# Entity & Brand Facts

## Mission

Một canonical entity record duy nhất để AI và search engine hiểu đúng thương hiệu là ai.

## Inputs

Tên pháp lý/thương hiệu, alias có dấu/không dấu/tiếng Anh, ngành, dịch vụ, khu vực, founder, hồ sơ chính thức, website.

## Process

Mỗi entity có một Entity Home và một @id ổn định; không trộn Person với Organization vào một @id; @id được tham chiếu phải được định nghĩa. sameAs chỉ chứa hồ sơ canonical của đúng entity đó, không chứa URL cùng domain, trang 4xx/5xx, bài báo hay sản phẩm riêng. Không tự nối quan hệ giữa các thương hiệu khi chưa có bằng chứng và phê duyệt. Kiểm tra alias tiếng Việt có dấu/không dấu và nguy cơ trùng tên.

## Outputs

Entity record chuẩn, bản đồ @id, danh sách xung đột/trùng tên, checklist sửa sameAs và hồ sơ bên ngoài.

## Quality criteria

- Mọi claim có bằng chứng, nguồn và ngày kiểm chứng; phân biệt rõ dữ kiện, suy luận và giả thuyết.
- Không bịa dữ liệu, review, mention, quan hệ entity hay kết quả AI.
- Đầu ra truy vết được về artifact đầu vào; thiếu dữ kiện thì ghi rõ thiếu, không tự điền.

## Return conditions

Trả lại module trước khi thiếu đầu vào cốt lõi, bằng chứng mâu thuẫn hoặc điều kiện đo không xác định được. Nêu rõ thiếu gì, tiêu chí nào fail và module chịu trách nhiệm sớm nhất.

## Scoring (trong nhóm entity 15 điểm readiness)

- Một Entity Home và một @id ổn định cho mỗi entity: 5 điểm.
- sameAs chỉ chứa hồ sơ canonical đúng entity, không URL cùng domain/4xx: 4 điểm.
- Tên, alias có dấu/không dấu, ngành, khu vực nhất quán khắp profile: 4 điểm.
- Có nguồn độc lập xác nhận và xử lý trùng tên: 2 điểm.

## Worked example

`examples/synthetic-site/page.html` dùng cùng @id cho Organization và LocalBusiness, sameAs chứa URL cùng domain. Cả hai là lỗi entity graph phải sửa trước khi bàn corroboration. Chạy `scripts/validate_jsonld.py` để tái lập; lưu ý lệnh trả exit code 1 khi có lỗi, đó là kết quả đúng của ví dụ cài lỗi.

## Blocking errors

- Trộn Person và Organization vào một @id.
- Tự nối quan hệ giữa hai thương hiệu khi chưa có bằng chứng và phê duyệt.
- Bịa founder, giấy phép, giải thưởng hoặc hồ sơ sameAs.
