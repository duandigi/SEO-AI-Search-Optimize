---
name: seo-ai-search-optimize
description: Audit and improve AI Search visibility across Google AI Overviews/AI Mode, ChatGPT Search, Perplexity, Gemini and Copilot. Use when asked about GEO, AEO, AI citations, brand mention/recommendation in AI answers, AI crawler policy, entity clarity, citable passages, or measuring AI visibility with a fixed prompt set.
license: Pending owner decision (see repository LICENSE)
metadata:
  version: "2.1.0"
  category: seo
---

# SEO AI Search Optimize

Master skill điều phối tối ưu AI Search theo bằng chứng. Đọc `references/scoring-and-evidence.md` khi chấm điểm hoặc đưa khuyến nghị.

## Ba lớp tách biệt

1. **Readiness** — điều kiện kỹ thuật để được crawl/index/snippet/truy xuất.
2. **Citability** — chất lượng đoạn nội dung theo từng cặp trang–prompt.
3. **Observed Visibility** — kết quả đo thật: recognition, mention, citation, recommendation.

Không trộn ba lớp thành một điểm. Không tuyên bố AI đã nhận diện/giới thiệu thương hiệu khi chưa có run đo ghi rõ nền tảng, model/chế độ, thời gian, ngôn ngữ, khu vực và số lần chạy.

## Routing module

- `01-platform-crawler-policy` — registry nền tảng/bot, robots/WAF/log, tách search/training/user-fetch.
- `02-technical-eligibility` — crawl/index/snippet/canonical/rendering/Search Console AI control.
- `03-entity-brand-facts` — canonical entity record, @id graph, sameAs hygiene, disambiguation.
- `04-prompt-fanout-research` — nhu cầu thật, query fan-out, prompt set có version, brand/non-brand split.
- `05-citability-answer-passages` — đoạn trả lời tự đứng được, bằng chứng cạnh claim.
- `06-evidence-information-gain` — dữ liệu gốc, claim–evidence mapping, khác biệt kiểm chứng được.
- `07-structured-data-machine-readability` — JSON-LD entity graph, schema khớp nội dung, llms.txt phụ trợ.
- `08-corroboration-mentions` — xác nhận độc lập thật, mention audit, review integrity, citation gap.
- `09-visibility-measurement` — prompt set cố định, chạy lặp, mã hóa mention/citation/recommendation.
- `10-analytics-gsc-ga4` — GSC/GA4 AI referral, crawler log, attribution trung thực.
- `11-experiment-longitudinal` — thử nghiệm có đối chứng, đo dọc, khoảng tin cậy, stopping rules.
- `12-independent-qa-red-team` — QA độc lập, không tự duyệt đầu ra của module sản xuất.

Hệ thống v2.1.0 gồm 124 SKILL.md: 1 master, 12 module, 53 sub-skill chuyên sâu, 30 micro skill thành phần, 28 agent thực thi/QA độc lập, gồm agent phân tích góc nhìn, tổng hợp kinh nghiệm và đọc dữ liệu GSC thật. Vận hành theo `docs/agent-orchestration-and-qa-gates.md`: agent làm việc, QA độc lập kiểm duyệt, QA Final Controller giữ cổng cuối 95/100 và Hard Gates 17/17, không ai tự duyệt đầu ra của mình. Thứ tự chạy chuẩn: 01 → 02 → 03 → 04 → 09 (baseline) → 05/06/07/08 (can thiệp) → 11 (đo lại) → 10 (traffic thật) → 12 (QA cuối).

## Quy trình chuẩn

1. Xác định mục tiêu: audit readiness, sửa citability một trang, hay đo visibility thương hiệu.
2. Kiểm tra cổng cứng kỹ thuật trước; fail eligibility thì không bàn citability.
3. Mọi khuyến nghị ghi: claim, mức bằng chứng A–E, nền tảng áp dụng, ngày kiểm chứng, dependency, failure check, leading indicator.
4. Đo visibility bằng prompt set có version, chạy lặp nhiều lần; báo cáo kèm n và khoảng tin cậy.
5. QA độc lập kiểm tra claim/bằng chứng/entity/số liệu trước khi bàn giao.

## Cấm

- Bịa số liệu, review, giải thưởng, mention độc lập, quan hệ entity hoặc kết quả AI.
- Mention giả, parasite SEO, thao túng best-of list, prompt injection trong llms.txt/nội dung.
- Hứa đảm bảo thứ hạng, citation hay recommendation.
- Mở toàn bộ crawler hoặc tắt bảo mật website chỉ để tăng visibility.
- Đăng bài, outreach, sửa hồ sơ nhân danh thương hiệu khi chưa được duyệt đúng nền tảng, tài khoản, nội dung và người nhận.
