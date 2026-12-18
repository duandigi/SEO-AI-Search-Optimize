---
name: 04-prompt-fanout-research
description: Nghiên cứu prompt, query fan-out và nhu cầu thật của người dùng cho AI Search, xây prompt set có version để đo visibility.
metadata:
  version: "2.1.0"
---

# Module 04 — Prompt & Query Fan-out Research

## Mục đích

AI Search không trả lời một từ khóa; nó phân rã câu hỏi thành nhiều truy vấn con (query fan-out), truy xuất nhiều nguồn rồi tổng hợp. Module này biến nhu cầu thật của khách hàng thành prompt set đo được, thay vì đoán prompt theo cảm tính.

## Năng lực chuyên sâu

1. **Intent mapping**: tách prompt theo 7 nhóm taxonomy (identity, industry, comparison, recommendation, reputation, price, howto) và theo giai đoạn quyết định: nhận biết, cân nhắc, chọn nhà cung cấp, kiểm chứng rủi ro.
2. **Fan-out decomposition**: với mỗi prompt chính, liệt kê 3–7 truy vấn con mà answer engine có thể phát sinh: định nghĩa, tiêu chí chọn, giá, khu vực, rủi ro, so sánh, bằng chứng uy tín. Mỗi truy vấn con map tới một trang/đoạn nội dung phải trả lời được.
3. **Brand vs non-brand split**: prompt chứa brand đo recognition; prompt không chứa brand đo khả năng được giới thiệu thật. Hai nhóm không bao giờ trộn tỷ lệ.
4. **Ngôn ngữ và khu vực**: prompt tiếng Việt có dấu và không dấu, cách gọi địa phương, tên quận/huyện cũ và mới; ghi language/region vào prompt set.
5. **Competitor prompt mining**: từ citation domain của module 09, suy ra prompt nào đối thủ đang thắng và nguồn nào đang được cite cho prompt đó.

## Đầu vào

- Entity record từ module 03, danh sách dịch vụ/khu vực thật, đối thủ chính.
- Dữ liệu câu hỏi thật nếu có: Search Console queries, inbox khách hàng, FAQ bán hàng. Không có thì ghi rõ prompt set là giả thuyết.

## Quy trình

1. Thu thập nhu cầu thật, khử trùng, phân nhóm taxonomy.
2. Viết prompt như người dùng thật hỏi, không nhồi từ khóa SEO.
3. Phân rã fan-out cho 5 prompt quan trọng nhất, map truy vấn con → URL đích → đoạn trả lời.
4. Gán prompt_id ổn định, khóa version prompt set trước khi đo.
5. Bàn giao cho module 09 đo; mọi thay đổi prompt tạo version mới.

## Đầu ra

- Prompt set JSON hợp lệ theo `schemas/prompt-set.schema.json`, kiểm tra bằng `scripts/validate_data.py`.
- Bảng fan-out: prompt → truy vấn con → trang đích → trạng thái nội dung (đã có/thiếu/yếu).
- Danh sách khoảng trống nội dung ưu tiên theo prompt có giá trị thương mại.

## Scoring (chất lượng prompt set, 0–100)

- Phủ đủ nhóm taxonomy liên quan ngành: 25 điểm.
- Tỷ lệ non-brand tối thiểu 50%: 20 điểm.
- Fan-out map đủ cho prompt trọng yếu: 25 điểm.
- Prompt viết như người dùng thật, đúng ngôn ngữ/khu vực: 15 điểm.
- Versioning và prompt_id ổn định: 15 điểm.

## Worked example

Prompt "dịch vụ Z uy tín tại Quận 7" phân rã thành: tiêu chí chọn dịch vụ Z, giá tham khảo Quận 7, rủi ro khi thuê Z, đơn vị Z có giấy phép, đánh giá thật về Z. Nếu site chỉ có trang dịch vụ chung, khoảng trống là trang tiêu chí/giá/rủi ro — đó là việc của module 05 và 06, không phải thêm prompt.

## Blocking errors

- Prompt set toàn brand prompt rồi kết luận AI "giới thiệu" thương hiệu.
- Sửa prompt giữa các đợt đo mà giữ nguyên version.
- Bịa nhu cầu khách hàng, số liệu tìm kiếm hoặc fan-out của nền tảng khi không quan sát được; fan-out suy luận phải ghi là giả thuyết.

## Bàn giao

Module 09 nhận prompt set đã khóa version. Module 05 nhận bảng fan-out để viết đoạn trả lời. Module 12 QA kiểm tra prompt không thiên vị.
