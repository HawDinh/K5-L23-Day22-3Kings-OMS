# Phạm vi Pose — d22_wa03.jpg / S3

Ngày08/12/2026; nguồn đếm điểm là task 40/job 39 trước lượt sửa cuối, [snapshot Pose](snapshots/pre_final_review/pose.xml); [after hiện hành](after/pose.xml) đã bỏ skeleton S3. [Box OMS](after/oms.xml) vẫn giữ người. Minh đã xác nhận rà bản nền; Codex đối chiếu ảnh/XML và thực hiện sửa cuối theo yêu cầu Minh. Kết luận **OUT_OF_SCOPE**.

Người cúi về mép trái ảnh, tóc che mặt; không có mốc mũi/mắt/tai nhìn thấy đáng tin cậy. Vùng da có thể là cổ không đủ để nhận là tai. Tất cả mốc đầu ID 1–5 outside. Tọa độ còn lưu của điểm outside không là bằng chứng điểm nhìn thấy.

| Trạng thái | ID | Số lượng |
|---|---|---:|
| visible | 6,8,10,11,12 | 5 |
| occluded | 7,9,13 | 3 |
| outside | 1,2,3,4,5,14,15,16,17 | 9 |
| Tổng | 1–17, không trùng | 17 |

`oms_lab.qc.pose_scope` yêu cầu >=6 visible và >=1 visible hoặc occluded trong HEAD_IDS (1–5) để IN_SCOPE. Ca này có 5 visible và 0 visible ở đầu, không đạt cả hai. outside được ưu tiên khi đọc, kể cả ID4 còn cờ occluded=1; vẫn không cộng điểm này vào visible hoặc occluded.

Giữ person box seat=S3. Snapshot skeleton được giữ nguyên để truy vết, không tính vào 8 skeleton IN_SCOPE của candidate nhóm. Không bổ sung mốc đầu giả. Đã chốt sau review: bỏ skeleton S3 ở target cuối, giữ snapshot cũ để truy vết; Minh đã áp dụng trên CVAT task 40/job 39, lưu và export lại Pose thật; skeleton S3 không còn trong after hiện hành. Chỉ xóa skeleton S3, giữ S5 và cả hai box OMS. Đủ 17 ID chỉ là điều kiện cấu trúc; 0 ERROR không thay việc kiểm scope và ghi lý do.
