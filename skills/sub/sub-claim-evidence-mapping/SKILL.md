---
name: sub-claim-evidence-mapping
description: Sub-skill claim-evidence mapping thuộc module 06 của SEO AI Search Optimize.
metadata:
  version: "2.1.0"
  module: "06"
---

# Sub-skill — Claim-evidence mapping

## Mục đích

Mỗi claim trọng yếu gắn bằng chứng cạnh nó.

## Quy tắc thực thi

1. Claim không bằng chứng bị hạ cấp hoặc xóa.
2. Nguồn, ngày, phạm vi đi cùng claim.
3. QA truy ngược được từng claim.

## Điều kiện đạt

- Đủ 3 quy tắc, có bằng chứng thực thi kèm artifact.
- Đầu ra bàn giao theo `templates/agent-handoff-proof-of-work.md`.
- QA độc lập của module 06 xác nhận; người làm không tự duyệt.

## Lỗi trả bài

Claim lớn chỉ có tính từ quảng cáo.
