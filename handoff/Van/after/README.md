# After của Văn — đã áp dụng và export CVAT thật

- `oms.xml`: task2819102/job4804998, 7 ảnh/16 box; sửa biên túi w13 và child S5 w15.
- `pose.xml`: task2819106/job4805003, 3 ảnh/2 skeleton. w13 đủ17 ID: 11visible/3occluded/3outside, IN_SCOPE. w05 giữ image node, không skeleton theo OUT_OF_SCOPE.

Đã import target vào đúng task chính bằng Replace, kiểm canvas, Save cả hai task rồi export CVAT for images 1.1, Save images off; tải ZIP và lấy annotations.xml, bỏ meta. Không đổi tên target thành after. ZIP gốc giữ cục bộ; thời gian/hash trong ../export_manifest.json và quy trình/so sánh trong ../final_after_change_proof.json. Bốn file before/independent giữ nguyên SHA256.

Checker dùng manifest từ gói tổng hợp: 7 ảnh khác nhau, 16 box, 2 pose, 0 ERROR, 5 R_PENDING. Cả5 là child can_review=true có chủ đích; giữ cờ. Sẵn sàng để Minh ghép, không tự tuyên bố Release theo gold hoặc bài nhóm đã qua verify-submission.
