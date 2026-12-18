# Agent Orchestration & QA Gates

Hệ thống vận hành như một phòng SEO AI Search chuyên nghiệp: agent thực thi làm việc, QA độc lập kiểm duyệt, QA Final Controller giữ cổng cuối. Không agent nào tự duyệt đầu ra của mình.

## Tổ chức

- **Master Orchestrator** điều phối, phân việc, không miễn trừ cổng.
- **Research**: Research Lead, SERP & Competitor, Prompt Researcher, Fan-out Analyst, Evidence Researcher.
- **Audit**: Crawler Auditor, Technical Auditor, Entity Architect, Schema Engineer.
- **Production**: Citability Writer, Micro Editor, Visual Editor, Corroboration & PR.
- **Measurement**: Visibility Measurer, Analytics Analyst, Experiment Designer.
- **Independent QA Department**: QA Lead, QA Research & Evidence, QA Content & Semantic, QA Technical & Entity, QA Measurement, QA Visual & Presentation, QA Red Team, QA Final Controller.

## Pipeline chuẩn

1. Master nhận yêu cầu, kiểm tra đầu vào, phân việc kèm QA độc lập.
2. Research Lead + SERP Agent nghiên cứu tối thiểu 30 URL đối thủ cho audit/bài quan trọng.
3. Crawler/Technical/Entity audit cổng cứng trước.
4. Prompt/Fan-out khóa prompt set, Visibility Measurer đo baseline.
5. Evidence, Writer, Micro Editor, Visual Editor, Schema, Corroboration can thiệp.
6. Experiment Designer đo lại cùng điều kiện, Analytics Analyst nối traffic thật.
7. QA Department chấm độc lập cùng phiên bản, không xem điểm nhau trước.
8. QA Final Controller quyết định Approved/Rejected; bài đạt chuyển chủ dự án duyệt trước xuất bản khi là nội dung nhân danh thương hiệu.

## Cổng chất lượng gắt

- Tổng điểm có trọng số tối thiểu **95/100**.
- Mỗi nhóm tiêu chí và **từng QA Agent tối thiểu 95/100** trong phạm vi phụ trách.
- **Hard Gates 17/17**, Macro Gate 18/18, Micro Gate đạt toàn bộ tiêu chí áp dụng được.
- Còn lỗi **P0/P1 là REJECTED** bất kể điểm; **P2/P3 phải xử lý hết** trước xuất bản.
- Không tính trung bình để che điểm yếu. Master không miễn trừ.
- Sau sửa phải kiểm tra lại trên phiên bản mới, kể cả lỗi phát sinh mới.
- Thiếu dữ liệu nghiên cứu/đầu vào bắt buộc thì trạng thái là **chưa đủ điều kiện kiểm duyệt**, không bịa để lấp.

## Phân cấp lỗi

- **P0**: bịa/sai sự thật, review/mention giả, prompt injection, tuyên bố AI không bằng chứng.
- **P1**: sai intent, thiếu ý lớn, nội dung mỏng, không information gain, eligibility fail, entity sai, đo lường sai phương pháp.
- **P2**: thành phần micro lỗi, nguồn yếu, trình bày/link/ảnh chưa đạt.
- **P3**: lỗi nhỏ về nhất quán, định dạng, diễn đạt.

## Proof of Work

Mỗi agent bàn giao theo `templates/agent-handoff-proof-of-work.md`. Không bằng chứng thì coi như chưa làm. Agent không tự chuyển Submitted thành Verified/Approved.
