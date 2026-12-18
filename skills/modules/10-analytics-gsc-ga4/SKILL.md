---
name: 10-analytics-gsc-ga4
description: Phân tích Search Console, GA4 và referral từ AI Search để nối visibility với traffic và chuyển đổi thật.
metadata:
  version: "2.1.0"
---

# Module 10 — Analytics: GSC & GA4

## Mục đích

Visibility đo bằng prompt chỉ là một nửa; nửa còn lại là traffic và chuyển đổi thật. Module này nối dữ liệu Search Console, GA4 và log máy chủ để biết AI Search đang mang lại gì, trang nào được truy xuất, và thay đổi nào có tác động.

## Năng lực chuyên sâu

1. **GSC generative AI data**: khi Google cung cấp báo cáo AI Overviews/AI Mode cho site sở hữu, theo dõi impression/click theo trang và query; ghi rõ phạm vi dữ liệu Google công bố, không suy diễn phần không có.
2. **AI referral trong GA4**: tách session từ chatgpt.com, perplexity.ai, copilot.microsoft.com, gemini.google.com và nguồn AI khác; so sánh engagement và chuyển đổi với organic thường.
3. **Crawler log analysis**: tần suất OAI-SearchBot, PerplexityBot, Claude-SearchBot, Bingbot, Googlebot ghé trang; phát hiện 403 từ WAF, trang quan trọng không được crawl.
4. **Landing page mapping**: trang nhận AI referral đối chiếu với prompt set và fan-out map; trang được cite nhưng không chuyển đổi cần sửa nội dung/CTA, không sửa prompt.
5. **Attribution honesty**: AI visibility có thể tạo nhu cầu không click; báo cáo tách rõ đo được, suy luận và không đo được.

## Đầu vào

- Quyền truy cập GSC/GA4 của site sở hữu; không có quyền thì ghi rõ giới hạn, không bịa số.
- Prompt set và visibility runs từ module 04/09; log máy chủ nếu chủ site cung cấp.

## Quy trình

1. Kiểm tra quyền và phạm vi dữ liệu thật trước khi hứa báo cáo.
2. Thiết lập segment AI referral, lưu định nghĩa segment kèm ngày.
3. Đối chiếu ba lớp: prompt visibility, crawler log, traffic/chuyển đổi.
4. Chỉ ra trang thắng/thua theo từng lớp và giả thuyết nguyên nhân.
5. Bàn giao giả thuyết cho module 11 thử nghiệm, không kết luận nhân quả từ tương quan.

## Đầu ra

- Báo cáo analytics theo kỳ: AI referral, trang đích, chuyển đổi, crawler activity, giới hạn dữ liệu.
- Danh sách trang cần sửa theo bằng chứng traffic thật.
- Định nghĩa segment và truy vấn có thể tái lập.

## Scoring (độ trưởng thành analytics, 0–100)

- GSC và GA4 truy cập được, segment AI referral định nghĩa rõ: 30 điểm.
- Crawler log được theo dõi định kỳ: 25 điểm.
- Nối được visibility với trang đích và chuyển đổi: 25 điểm.
- Báo cáo ghi giới hạn attribution trung thực: 20 điểm.

## Worked example

Prompt visibility tăng nhưng AI referral không đổi: khả năng là mention không kèm link, hoặc người dùng chuyển sang tìm brand trên Google. Kiểm tra branded query trong GSC trước khi kết luận thất bại.

## Blocking errors

- Bịa số GSC/GA4 khi không có quyền truy cập, hoặc dùng số của site khác.
- Khẳng định doanh thu từ AI Search khi attribution không đo được.
- Áp dụng GSC cho nền tảng không sở hữu như Tinhte; GSC chỉ cho website sở hữu có quyền.

## Bàn giao

Module 11 nhận giả thuyết từ analytics. Module 09 nhận danh sách trang cần đo prompt sâu hơn.
