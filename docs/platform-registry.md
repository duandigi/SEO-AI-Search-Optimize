# Platform Registry

Trạng thái kiểm chứng ghi đúng việc đã làm: "đã đối chiếu tài liệu hãng qua bản tổng hợp" khác với "đã đọc trực tiếp tài liệu hãng". Trước mỗi audit khách hàng phải kiểm chứng lại trực tiếp và ghi ngày mới.

| Nền tảng | Bề mặt AI Search | Bot search | Bot training | User fetch | Ghi chú | Kiểm chứng |
|---|---|---|---|---|---|---|
| Google | AI Overviews, AI Mode | Googlebot | Google-Extended là control token, không phải crawler riêng | Google-Agent/user-triggered fetchers | Eligibility theo Search; llms.txt bị Google Search bỏ qua | 2026-12-18, qua bản tổng hợp tài liệu Google |
| OpenAI | ChatGPT Search | OAI-SearchBot | GPTBot | ChatGPT-User | Ba cài đặt robots độc lập; thay đổi search khoảng 24 giờ | 2026-12-18, qua bản đối chiếu tài liệu OpenAI |
| Perplexity | Perplexity answers | PerplexityBot | Không dùng PerplexityBot cho training theo tài liệu hãng | Perplexity-User | User fetch thường bỏ qua robots.txt | 2026-12-18, qua bản đối chiếu tài liệu Perplexity |
| Microsoft | Copilot/Bing | Bingbot | Nội dung Bingbot thu thập có thể dùng cho AI training/grounding theo Microsoft | Không có token Copilot riêng | Chặn Bingbot là mất cả Bing lẫn Copilot; kiểm soát Copilot bằng NOARCHIVE/NOCACHE/NOINDEX | 2026-12-18, qua bản đối chiếu tài liệu Microsoft |
| Anthropic | Claude search | Claude-SearchBot | ClaudeBot | Claude-User | Cả ba tôn trọng robots.txt theo Anthropic; một IP list chung | 2026-12-18, qua bản đối chiếu tài liệu Anthropic |
| Google | Gemini | Theo cơ chế Google Search/grounding | Theo chính sách Google hiện hành | Theo sản phẩm Gemini | Chưa kiểm chứng riêng cơ chế Gemini trong đợt này | Chưa kiểm chứng — không dùng để kết luận audit |

Dữ liệu máy đọc ở `data/ai-platforms.csv` và `data/ai-crawlers.csv`, có cột `verification_status`.
