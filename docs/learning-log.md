# Learning Log — kiểm tra tĩnh 5 repo nhóm A (2026-12-18)

Phương pháp: shallow clone, chỉ đọc cấu trúc/file, **không chạy code, không cài đặt, không sao chép nội dung**. Cả 5 repo đều MIT tại thời điểm kiểm tra; repo này vẫn viết nội dung gốc và chờ chủ dự án chốt license/thương hiệu.

| Repo | Commit kiểm tra | Quy mô | Bài học đã chưng cất | Điều tránh |
|---|---|---|---|---|
| AgriciDaniel/claude-seo | f599db7 (2026-12-16) | 646 file, 38 SKILL.md, 232 file test | Master routing, references theo skill, primary-source framing cho GEO, số liệu kèm ngày tái kiểm chứng, caveat tương quan ≠ nhân quả, SECURITY/PRIVACY/CITATION | Ôm toàn bộ SEO làm loãng trọng tâm; install/hook/extension làm tăng bề mặt rủi ro |
| zubair-trabzada/geo-seo-claude | 989cae0 (2026-10-05) | 71 file, 16 SKILL.md, 3 file test | Cây geo/ + skills/ + agents/ + scripts/ + schema/, tách citability/crawlers/llmstxt/schema/report | Repo cũ hơn, ít test, heuristic độ dài đoạn dễ bị biến thành luật cứng, overweight llms.txt |
| Auriti-Labs/geo-optimizer-skill | 49de369 (2026-12-17) | 457 file, 2 SKILL.md, 145 file test | Engine deterministic, rubric versioning, conformance fixtures, capabilities.json, research/calibration, MCP/CLI, nói rõ readiness ≠ citation | File tự phong như .well-known/ai.txt không được cho điểm cao khi nền tảng chưa xác nhận |
| elmohq/elmo | 1ae48ea (2026-12-17) | 1.826 file, 3 SKILL.md, 216 file test | Lưu raw run/citation/fan-out để tính lại metric, share of voice, evals, skills/aeo tách references theo chủ đề | Monorepo hạ tầng nặng, chi phí API/scraper, judge model có thể sai; không đưa platform vào v0.1 |
| zhuyansen/geo-seo-skills | 8005d14 (2026-12-15) | 17 file, 11 SKILL.md, 0 file test trong repo | Module hẹp đầu ra cụ thể, entity @id graph, sameAs hygiene nghiêm, bidirectional bio links, probe đa engine | Tuyên bố blind test không có test artifact trong repo; reddit playbook phải có guardrail đạo đức riêng |

Kết luận áp dụng vào v0.1: master + module hẹp, references tách khỏi thân skill, rubric có version, conformance/planted-bug example, raw-run schema cho đo lường, evidence registry, và test tự động ngay từ bản đầu.
