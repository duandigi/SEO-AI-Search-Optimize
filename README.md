# SEO AI Search Optimize

**SEO AI Search Optimize** là hệ thống skill và công cụ kiểm chứng để tối ưu khả năng được tìm thấy, trích dẫn và giới thiệu trong AI Search: Google AI Overviews/AI Mode, ChatGPT Search, Perplexity, Gemini, Copilot và các answer engine khác.

Phiên bản hiện tại: **v2.1.0**, công khai trên GitHub tại `duandigi/SEO-AI-Search-Optimize`. Tác giả: Duẩn Digi (https://duandigi.com). License: all rights reserved, chưa cấp phép mã nguồn mở; xem `LICENSE`.

## Mô tả

SEO AI Search Optimize is an evidence-based skill and multi-agent system for AI Search optimization (GEO/AEO): readiness audits, citability, entity SEO, crawler policy, structured data, Google Search Console analysis, and mention/citation/recommendation measurement across Google AI Overviews, ChatGPT Search, Perplexity, Gemini, and Copilot.

Hệ thống gồm 124 skill (1 master, 12 module, 53 sub-skill, 30 micro skill, 28 agent thực thi/QA độc lập), 10 script kiểm tra chạy local, JSON Schema, template, ví dụ synthetic cài lỗi sẵn và 28 test tự động. Từ khóa chính: SEO AI Search Optimize, tối ưu AI Search, GEO, AEO, AI visibility, citability, entity SEO, Google AI Overviews, ChatGPT Search, Perplexity, Gemini, Copilot, Google Search Console.

## Nguyên tắc cốt lõi

Ba lớp điểm tách biệt, không bao giờ trộn thành một "GEO Score" duy nhất:

1. **Readiness** — website có đủ điều kiện kỹ thuật để được crawl, index, hiện snippet và truy xuất hay không.
2. **Citability** — từng trang/đoạn nội dung có rõ entity, trả lời trực tiếp và có bằng chứng cạnh claim hay không.
3. **Observed Visibility** — trên bộ prompt cố định, AI thực tế có nhận diện, mention, cite và recommend thương hiệu hay không.

Điểm sẵn sàng không phải xác suất được trích dẫn. Mention không phải citation. Citation không phải recommendation. Không cam kết thứ hạng hay vị trí AI đề xuất.

## Cấu trúc

- `skills/seo-ai-search-optimize/` — master skill điều phối.
- `skills/modules/` — đủ 12 module chuyên sâu: crawler policy, technical eligibility, entity, prompt/fan-out, citability, evidence/information gain, structured data, corroboration/mentions, visibility measurement, analytics GSC/GA4, experiment/longitudinal, independent QA.
- `skills/sub/` — 53 sub-skill chuyên sâu theo module, gồm phân tích đa góc nhìn, tổng hợp kinh nghiệm, kịch bản, recommendation và khai thác cơ hội GSC.
- `skills/micro/` — 30 micro skill quy định từng thành phần nội dung: insight, information gain, semantic/entity, từ khóa, title, meta, sapo, tam giác ngược, cấu trúc heading, mô tả sau heading, đoạn citable, list, bảng, ảnh, FAQ, internal link, nguồn ngoài, kết luận/CTA, tác giả/E-E-A-T, độ mới, khu vực, so sánh, review, video, accessibility, URL, breadcrumb, trích dẫn, số liệu, HowTo. Cổng kiểm tra ở `docs/micro-quality-gate.md`.
- `skills/agents/` — 28 agent: 21 agent thực thi (Master, Research, SERP, Crawler, Technical, Entity, Prompt, Fan-out, Writer, Evidence, Schema, PR, Visibility, Analytics, Experiment, Micro Editor, Visual, QA Lead) và 7 QA độc lập (Research/Evidence, Content/Semantic, Technical/Entity, Measurement, Visual/Presentation, Red Team, Final Controller). Tổ chức và cổng gắt ở `docs/agent-orchestration-and-qa-gates.md`.
- `docs/` — kiến trúc, methodology, evidence registry, platform registry, scoring rubric, learning log.
- `data/` — registry crawler, nền tảng AI, taxonomy prompt, kèm trạng thái kiểm chứng.
- `schemas/` — JSON Schema cho entity record, prompt set, visibility run, audit report; `scripts/validate_data.py` thực thi kiểm tra prompt set và entity record theo schema.
- `scripts/` — công cụ kiểm tra chạy local, không gọi mạng: audit robots, validate JSON-LD, tính visibility, citability heuristic, validate llms.txt, validate dữ liệu, kiểm tra nhất quán repo.
- `templates/`, `examples/`, `tests/` — mẫu báo cáo, site synthetic cài lỗi sẵn, test tự động.

## Chạy thử

```bash
python3 scripts/audit_robots.py examples/synthetic-site/robots.txt
python3 scripts/validate_jsonld.py examples/synthetic-site/page.html
python3 scripts/visibility_score.py examples/visibility-runs-mau.csv
python3 scripts/citability_check.py examples/passage-mau.md
python3 scripts/validate_llms_txt.py examples/llms.txt
python3 scripts/validate_data.py prompt-set examples/prompt-set-mau.json
python3 scripts/gsc_analyze.py examples/gsc-export-mau.csv --brand "example brand"
python3 scripts/readiness_score.py examples/audit-input-mau.json
python3 scripts/micro_check.py examples/article-mau.md
python3 -m unittest discover -s tests -v
```

Lưu ý: `validate_jsonld.py` trên ví dụ synthetic trả exit code 1 và in 2 PROBLEM — đó là kết quả đúng vì trang mẫu cố ý cài lỗi entity graph.

## Chuẩn bằng chứng

Mọi khuyến nghị phải gắn mức bằng chứng (A: tài liệu chính thức của nền tảng; B: paper peer-reviewed; C: nghiên cứu thực nghiệm mẫu lớn; D: dữ liệu vendor; E: giai thoại), nguồn kiểm chứng, ngày kiểm chứng, failure check và leading indicator. Xem `docs/evidence-registry.md`.

Google cho biết tối ưu cho generative AI Search về bản chất vẫn là SEO và không yêu cầu llms.txt hay schema đặc biệt; vì vậy llms.txt trong rubric này chỉ chiếm tối đa 3/100 điểm sẵn sàng.
