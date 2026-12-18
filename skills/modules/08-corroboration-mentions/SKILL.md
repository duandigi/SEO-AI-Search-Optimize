---
name: 08-corroboration-mentions
description: Xây xác nhận độc lập và brand mention thật từ nguồn bên thứ ba để AI Search tin entity, không mention giả.
metadata:
  version: "2.1.0"
---

# Module 08 — Corroboration & Mentions

## Mục đích

AI Search tin entity được nhiều nguồn độc lập xác nhận nhất quán hơn là tự giới thiệu. Module này xây corroboration thật: hồ sơ canonical, báo chí, đối tác, cộng đồng, review thật — và đo khoảng trống so với đối thủ đang được cite.

## Năng lực chuyên sâu

1. **Mention audit**: tìm mention hiện có của brand và đối thủ, phân loại nguồn: hồ sơ chính thức, báo chí, đối tác, cộng đồng, review, danh bạ; ghi URL, ngày, độ nhất quán entity.
2. **Consistency check**: tên, ngành, khu vực, liên hệ trên mọi nguồn phải khớp entity record; nguồn sai thông tin được ưu tiên sửa trước khi tạo nguồn mới.
3. **Digital PR thật**: nội dung có giá trị độc lập cho từng nền tảng, công bố dữ liệu gốc từ module 06, chuyên gia thật trả lời phỏng vấn thật.
4. **Review integrity**: mời review thật từ khách thật, trả lời review tiêu cực đúng sự thật; không mua, không tự viết, không lọc chỉ review tốt.
5. **Citation gap**: từ citation domain module 09, xác định loại nguồn AI đang tin cho ngành này và brand đang thiếu loại nào.

## Đầu vào

- Entity record module 03, mention/citation data module 09.
- Danh sách nền tảng ứng viên kèm chính sách hiện hành đã kiểm chứng.

## Quy trình

1. Audit mention hiện có, chấm nhất quán entity từng nguồn.
2. Sửa nguồn sai/lỗi thời trước; hợp nhất hồ sơ trùng.
3. Lập kế hoạch corroboration theo citation gap: mỗi nền tảng một nội dung có giá trị độc lập, không đăng cùng bài khắp nơi.
4. Mọi đăng bài, outreach, sửa hồ sơ nhân danh thương hiệu phải được chủ dự án duyệt đúng nền tảng, tài khoản, nội dung và tuyên bố.
5. Đo lại mention và visibility sau khi nguồn mới được index, theo module 09 và 11.

## Đầu ra

- Mention log: nguồn, URL, loại, ngày, nhất quán entity, trạng thái.
- Kế hoạch corroboration theo quý, gắn citation gap cụ thể.
- Danh sách nguồn sai thông tin cần sửa, có chủ sở hữu và hạn xử lý.

## Scoring (corroboration, 0–100)

- Hồ sơ canonical đầy đủ và nhất quán: 30 điểm.
- Có nguồn độc lập xác nhận ngành/khu vực/năng lực: 30 điểm.
- Review thật, xử lý minh bạch: 20 điểm.
- Không nguồn sai thông tin tồn đọng: 20 điểm.

## Worked example

AI cite ba trang danh bạ và một bài báo cho prompt ngành, brand chỉ có website và Facebook. Khoảng trống là hồ sơ danh bạ nhất quán + một bài dữ liệu gốc đáng báo chí trích dẫn, không phải mua 50 mention.

## Blocking errors

- Mention giả, review giả, tài khoản giả, bài PR trá hình không khai báo quan hệ thương mại khi nền tảng yêu cầu.
- Parasite SEO, best-of list tự xếp mình đứng đầu không tiêu chí công khai.
- Đăng bài/outreach/sửa hồ sơ nhân danh thương hiệu chưa được duyệt đúng nội dung.
- Tự nối quan hệ giữa các thương hiệu trong mention khi chưa có bằng chứng.

## Bàn giao

Module 09 đo thay đổi visibility sau corroboration. Module 12 QA kiểm tra tính thật và khai báo của từng mention.
