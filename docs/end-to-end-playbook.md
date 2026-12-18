# End-to-End Playbook

Quy trình chạy một dự án AI Search từ đầu tới cuối, mỗi bước một artifact có số thứ tự, một agent chịu trách nhiệm và một QA độc lập.

| Artifact | Nội dung | Agent | QA |
|---|---|---|---|
| 01-brief.md | Mục tiêu, entity, khu vực, giới hạn, quyền dữ liệu | Master | QA Lead |
| 02-research-dossier.md | Tối thiểu 30 URL đối thủ, nguồn được cite, khoảng trống | Research Lead + SERP | QA Research |
| 03-crawler-technical-audit.md | Robots/WAF/log, eligibility cổng cứng | Crawler + Technical Auditor | QA Technical |
| 04-entity-record.json | Canonical entity, @id graph, sameAs | Entity Architect | QA Technical |
| 05-prompt-set.json | Prompt khóa version, fan-out map | Prompt + Fan-out | QA Measurement |
| 06-visibility-baseline.csv | Raw runs, tỷ lệ kèm n và CI | Visibility Measurer | QA Measurement |
| 07-evidence-dossier.md | Claim-evidence, góc nhìn, bài học kinh nghiệm | Evidence + Perspective + Experience | QA Research |
| 08-content-draft.md | Bản thảo qua micro gate | Writer + Micro/Visual Editor | QA Content + Visual |
| 09-schema-llms-report.md | JSON-LD, llms.txt validate | Schema Engineer | QA Technical |
| 10-corroboration-log.md | Mention log, nguồn sửa/tạo | Corroboration PR | QA Red Team |
| 11-experiment-report.md | Trước/sau, CI, kết luận đúng mức | Experiment + Analytics + GSC | QA Measurement |
| 12-qa-final-decision.md | Scorecard, hard gates, Approved/Rejected | QA Final Controller | — |

Không artifact nào được bỏ qua lặng lẽ: thiếu đầu vào thì ghi trạng thái chưa đủ điều kiện và lý do. Dữ liệu synthetic chỉ dùng kiểm tra công cụ, không thay dữ liệu thật trong artifact dự án.
