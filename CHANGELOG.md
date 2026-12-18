# Changelog

## v2.1.0 — 2026-12-18

Rà soát đa góc nhìn: người dùng, QA gắt, kỹ thuật, red team, biên tập, khách hàng, bảo mật, pháp lý, dữ liệu.

- Sửa micro_check báo lỗi gây hiểu lầm khi thiếu front matter; bắt nhồi từ khóa trong sapo.
- readiness_score từ chối điểm boolean/chuỗi.
- citability_check trần 40 điểm cho claim đáng ngờ kiểu 999% hiệu quả.
- Đào sâu 8 skill mỏng nhất, cập nhật roadmap hết cũ.
- Thêm `docs/multi-perspective-audit-v2.0.md` và test hồi quy cho từng lỗi.


## v2.0.0 — 2026-12-18

Tự rà soát v1.1.0, sửa điểm yếu thật thay vì thêm skill mỏng.

- Thêm `readiness_score.py` chấm rubric v1 với hard gate BLOCKED bất kể tổng điểm.
- Thêm `micro_check.py` kiểm tra micro gate trên bản thảo Markdown thật.
- Thêm playbook đầu-cuối 12 artifact với agent/QA từng bước, hướng dẫn cài đặt, tự rà soát chất lượng ghi rõ điểm còn mở.
- Thêm prompt set tiếng Việt 20 prompt, entity record mẫu, bài mẫu qua micro gate, audit input mẫu.
- Ghi trung thực các mục còn mở: case thật, dữ liệu GSC thật, kiểm chứng trực tiếp tài liệu hãng, license/thương hiệu.


## v1.1.0 — 2026-12-18

- Thêm `scripts/gsc_analyze.py` đọc export Google Search Console thật do chủ site cung cấp: striking distance, CTR thấp, cannibalization, branded/non-branded; kèm ví dụ synthetic ghi rõ và `docs/gsc-data-guide.md` nêu trung thực hệ thống chưa đọc dữ liệu GSC thật của site nào.
- Thêm tầng góc nhìn/kinh nghiệm: Perspective Analyst, Experience Synthesizer, GSC Data Analyst agent; sub-skill phân tích đa góc nhìn, tổng hợp bài học kinh nghiệm, phân tích kịch bản, recommendation engine, khai thác cơ hội GSC.
- Tổng 124 SKILL.md.


## v1.0.0 — 2026-12-18

Nâng cấp thành hệ multi-agent thực thi và kiểm duyệt gắt, từ 31 lên 116 SKILL.md.

- Thêm 25 agent skill: 18 agent thực thi chuyên trách và 7 QA độc lập gồm QA Final Controller.
- Thêm 48 sub-skill chuyên sâu, mỗi module 4 sub-skill thực thi cụ thể.
- Mở rộng tầng micro từ 18 lên 30 skill thành phần.
- Tài liệu tổ chức agent và cổng chất lượng: tổng tối thiểu 95/100, từng QA tối thiểu 95/100, Hard Gates 17/17, còn P0/P1 là REJECTED, P2/P3 xử lý hết, không tự duyệt, Proof of Work bắt buộc.
- Template agent handoff/proof of work và QA scorecard/hard gates.
- `check_consistency.py` kiểm tra toàn bộ SKILL.md trong repo và yêu cầu tối thiểu 100 skill.


## v0.3.0 — 2026-12-18

- Bổ sung đủ 6 module còn thiếu, hoàn thiện hệ 12 module: 04 prompt/fan-out research, 06 evidence/information gain, 07 structured data/machine readability, 08 corroboration/mentions, 10 analytics GSC/GA4, 11 experiment/longitudinal. Mỗi module có năng lực chuyên sâu, quy trình, thang điểm, worked example và lỗi chặn.
- Thêm tầng micro gồm 18 micro skill: insight, information gain, semantic/entity, từ khóa SEO, SEO title, meta description, sapo, tam giác ngược, cấu trúc heading, mô tả sau heading, đoạn citable, list, bảng, ảnh, FAQ, internal link, nguồn tham khảo ngoài, kết luận/CTA; kèm Micro Quality Gate.
- Thêm template evidence dossier, mention log, experiment plan, analytics report.
- Master skill routing đủ 12 module + tầng micro, thứ tự chạy chuẩn từ baseline tới QA cuối.
- `check_consistency.py` kiểm tra cả 12 module và 18 micro skill.


## v0.2.0 — 2026-12-18

Sửa toàn bộ lỗi P1 và P2 từ rà soát v0.1.0, trừ license/thương hiệu sở hữu vẫn chờ chủ dự án chốt.

- `audit_robots.py`: sửa nhóm nhiều User-agent dùng chung rule, ưu tiên Allow/Disallow theo longest-match và wildcard, đọc Sitemap directive, truy vấn theo `--path`.
- `validate_jsonld.py`: node trong `@graph` thừa hưởng `@context`, kiểm tra entity lồng nhau.
- `visibility_score.py`: dữ liệu hỏng fail rõ ràng; kiểm tra thiếu cột, trùng run_id, trộn prompt set; thêm share of voice và citation domain.
- Thêm `citability_check.py`, `validate_llms_txt.py`, `validate_data.py` thực thi schema.
- `check_consistency.py` đào sâu: frontmatter, path nội bộ, CSV ragged, đồng bộ version, rubric docs khớp code.
- Evidence registry thêm nguồn kiểm chứng; registry ghi đúng trạng thái kiểm chứng, Gemini chưa kiểm chứng; bổ sung Anthropic và Microsoft Bingbot/Copilot.
- 6 module đào sâu: thang điểm, worked example, lỗi chặn. Test tăng từ 8 lên 19.


## v0.1.0 — 2026-12-18

- Khởi tạo repo local SEO-AI-Search-Optimize sau khi nghiên cứu và kiểm tra tĩnh 5 repo nhóm A (không chạy code bên thứ ba, không sao chép nội dung).
- Master skill `seo-ai-search-optimize` và 6 module lõi: platform/crawler policy, technical eligibility, entity/brand facts, citability, visibility measurement, independent QA.
- Ba lớp điểm tách biệt: Readiness, Citability, Observed Visibility; rubric có version.
- 4 script local: `audit_robots.py`, `validate_jsonld.py`, `visibility_score.py`, `check_consistency.py`.
- JSON Schema cho entity record, prompt set, visibility run, audit report.
- Ví dụ synthetic cài lỗi sẵn, báo cáo audit mẫu, dữ liệu visibility mẫu và test tự động.
- License/thương hiệu sở hữu: chờ chủ dự án chốt, chưa đăng công khai.
