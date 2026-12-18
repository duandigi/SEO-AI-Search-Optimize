# Methodology

1. **Nền tảng trước, mẹo sau.** Ưu tiên tài liệu chính thức của Google, OpenAI, Perplexity, Microsoft, Anthropic; khi khuyến nghị cộng đồng mâu thuẫn nguồn gốc, theo nguồn gốc và ghi mâu thuẫn trong báo cáo.
2. **Tách mục đích crawler.** Search, training và user-triggered fetch là ba quyết định độc lập.
3. **Entity một nguồn sự thật.** Một canonical entity record, một @id ổn định cho mỗi entity, sameAs chỉ chứa hồ sơ đúng entity.
4. **Citability bằng bằng chứng.** Trả lời trực tiếp, đoạn tự đứng được, bằng chứng cạnh claim, dữ liệu gốc; không nhồi từ khóa, không chunking máy móc.
5. **Đo thật, chạy lặp.** Prompt set cố định có version, nhiều run, mã hóa recognition/mention/citation/recommendation tách biệt, báo cáo kèm n và khoảng tin cậy.
6. **Khuyến nghị kiểm chứng được.** Mỗi khuyến nghị có mức bằng chứng, dependency, failure check và leading indicator.
7. **Thử nghiệm có kiểm soát.** Giả thuyết, baseline, một biến thay đổi, thời gian chờ đủ dài, không kết luận từ một lần hỏi AI.
