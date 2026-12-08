# XML mục tiêu để chủ task áp dụng

Các file do script dựng theo quyết định review, **không phải export CVAT sau sửa**. Không đổi tên thành after rồi nộp. before/independent và các export cũ giữ nguyên; manifest ghi hash nguồn/đích để truy vết.

- `Van/oms.xml`, `Van/pose.xml`: 7 ảnh OMS/16 box; 3 ảnh Pose/2 skeleton, w05 không skeleton.
- `Vu/oms.xml`, `Vu/pose.xml`: 7 ảnh OMS/16 box; 3 ảnh Pose/4 skeleton.
- `Minh/oms.xml`, `Minh/pose.xml`: 6 ảnh OMS/9 box; 2 ảnh Pose/2 skeleton, w03 chỉ S5.

Áp dụng đúng file vào **task chính** cùng người/cùng loại, không task độc lập. Có thể sửa từng chi tiết theo hướng dẫn hoặc import XML CVAT for images1.1 này vào task chính đã có đúng ảnh và labels. Kiểm ảnh/seat/state và vị trí khớp trên canvas, lưu rồi export thật. Ghi nhận ai áp dụng, task/job, thời gian và hash export mới. Không báo đã sửa CVAT dựa trên những file này.

Tái dựng từ repo: `python scripts/apply_team22_review.py`. Script kiểm hash input, chỉ viết thư mục target và reviewed_candidate, không sửa before/independent/after. File `manifest.json` xác định target, không là manifest export mới.

Cập nhật: Minh đã áp dụng vào CVAT và exportafter thật, khớp target. Các file Minhtarget vẫn là hướng dẫn được giữ để truy vết; after thật ở handoff/Minh/after. Văn/Vũ còn chờ thực thi.
