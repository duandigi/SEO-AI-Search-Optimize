# Scoring and evidence reference

## Readiness rubric v1 (0–100, nội bộ)

| Nhóm | Điểm |
|---|---:|
| Technical eligibility (index/snippet/canonical/rendering) | 25 |
| Crawler policy đúng mục đích + WAF/log | 15 |
| Entity/brand facts nhất quán | 15 |
| Citability của trang đích | 20 |
| Evidence/information gain | 15 |
| Structured data khớp nội dung nhìn thấy | 7 |
| llms.txt/machine-readable phụ trợ | 3 |

Ghi `rubric_version` trong mọi báo cáo. Đổi trọng số phải tăng version và không so điểm cũ/mới như cùng thang.

## Citability (0–100 theo cặp trang–prompt)

Trả lời trực tiếp ở đầu đoạn; entity và ngữ cảnh tự đứng được; bằng chứng cạnh claim; số liệu/ngày/nguồn cụ thể; khác biệt so với nguồn đang được cite; giới hạn của claim được nêu rõ. Độ dài đoạn là heuristic, không phải luật cứng.

## Observed Visibility

Báo cáo tỷ lệ recognition/mention/citation/recommendation và share of voice kèm số run, nền tảng, model/chế độ, ngày, ngôn ngữ, khu vực. Dùng khoảng tin cậy Wilson cho tỷ lệ.

## Mức bằng chứng

A tài liệu chính thức của nền tảng; B paper peer-reviewed/benchmark tái lập; C nghiên cứu thực nghiệm mẫu lớn độc lập; D dữ liệu vendor/case study có xung đột lợi ích; E giai thoại chưa kiểm chứng. Khuyến nghị dựa trên D/E phải ghi rõ là giả thuyết cần thử nghiệm.
