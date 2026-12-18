# Evidence Registry

Mỗi claim phải truy ngược được về nguồn. Cột nguồn ghi tài liệu gốc và bản kiểm chứng đã đọc; ngày là ngày Muse kiểm chứng, không phải ngày xuất bản của nguồn.

| ID | Claim | Mức | Nền tảng | Nguồn kiểm chứng | Hệ quả trong skill | Ngày kiểm chứng |
|---|---|---|---|---|---|---|
| E01 | Tối ưu generative AI Search trên Google về bản chất vẫn là SEO; không cần llms.txt/schema đặc biệt | A | Google | Google Search Central, "Optimizing your website for generative AI features"; bản tổng hợp đã đọc: https://kristianole.com/optimize-google-ai-overviews-ai-mode/ | llms.txt tối đa 3/100 readiness; ưu tiên eligibility và nội dung gốc | 2026-12-18 |
| E02 | Trang phải index được, đủ điều kiện snippet và site không tắt Search generative AI control | A | Google | Google Search Central AI optimization guide; bản tổng hợp: https://roughworks.ca/blog/google-ai-overviews-seo/ | Module 02 là cổng cứng | 2026-12-18 |
| E03 | OAI-SearchBot (search), GPTBot (training), ChatGPT-User (user fetch) là cài đặt độc lập | A | OpenAI | OpenAI crawler documentation; bản đối chiếu: https://iabig.com/guides/ai-crawlers/gptbot-vs-oai-searchbot-vs-chatgpt-user/ | Module 01 tách bot theo mục đích | 2026-12-18 |
| E04 | PerplexityBot tuân robots.txt; Perplexity-User thường bỏ qua robots.txt | A | Perplexity | Perplexity crawler documentation; bản đối chiếu: https://freeseobot.com/blog/perplexity-bot-user-robots-txt-citations | Không dùng robots để hứa chặn user fetch | 2026-12-18 |
| E05 | Anthropic có ClaudeBot (training), Claude-SearchBot (search), Claude-User (user fetch), đều tôn trọng robots.txt theo tài liệu hãng | A | Anthropic | Anthropic help center về crawling; bản đối chiếu: https://iabig.com/guides/ai-crawlers/claudebot-vs-claude-searchbot-vs-claude-user/ | Module 01 tách ba token Anthropic | 2026-12-18 |
| E06 | Bingbot là crawler chuẩn của Microsoft, index của nó phục vụ Bing, Copilot và grounding; không có token Copilot riêng | A | Microsoft | Bing Webmaster help về crawler; bản đối chiếu: https://iabig.com/bots/bingbot/ | Muốn hiện trong Copilot thì không chặn Bingbot; kiểm soát Copilot bằng meta directive | 2026-12-18 |
| E07 | Thêm citation/quotation/statistics tăng visibility trong thí nghiệm GEO KDD 2024, tới khoảng 40% tương đối | B | Nghiên cứu | Aggarwal et al., GEO: Generative Engine Optimization, KDD 2024; bản tóm tắt: https://www.aisyndicate.com/blog/what-the-geo-study-found/ | Ưu tiên bằng chứng cạnh claim; không cam kết ngoài đời | 2026-12-18 |
| E08 | Quy tắc tối ưu phụ thuộc engine/domain (AutoGEO, ICLR 2026) | B | Nghiên cứu | AutoGEO, ICLR 2026; bối cảnh: https://getcollab.in/blog/how-geo-evolved-2027/ | Đo riêng từng nền tảng; học lại khi đổi bối cảnh | 2026-12-18 |
| E09 | Chưa có kỹ thuật GEO nào chứng minh hiệu quả nhân quả ổn định dài hạn xuyên nền tảng | B/C | Khảo sát phản biện | Khảo sát 45 nghiên cứu 2023–2026, tóm tắt tại https://getcollab.in/blog/how-geo-evolved-2027/ | Mọi mẹo D/E là giả thuyết cần thử nghiệm | 2026-12-18 |
| E10 | Brand mention tương quan với AI visibility mạnh hơn backlink trong nghiên cứu Ahrefs trên 75.000 thương hiệu (2025-12-12) | D | Vendor (Ahrefs) | Ghi nhận qua skill claude-seo khi kiểm tra tĩnh 2026-12-18; chưa đọc trực tiếp báo cáo Ahrefs, không trích số tương quan cụ thể | Ưu tiên corroboration thật; không suy ra nhân quả, không mention giả | 2026-12-18 |

Quy tắc: claim mới phải thêm dòng vào bảng này trước khi đưa vào module. Số liệu bên thứ ba chỉ trích kèm nguồn và ngày, hoặc bỏ ra. Claim mức D chưa đọc nguồn gốc phải ghi rõ giới hạn như E10.
