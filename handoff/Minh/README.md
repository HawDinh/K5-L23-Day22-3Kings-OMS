# Bàn giao cuối phần Minh — 2A202603129

**Đã sửa trên CVAT local, lưu và export lại after thật ngày08/12/2026.** Task 39/job 38 chỉnh biên w11/S5; task 40/job 39 bỏ skeletonw03/S3, giữ S5 và box OMS. Không còn việc Minh cần áp dụng/export lại cho hai sửa này.

- [OMS after](after/oms.xml):6 ảnh/9 box; [Pose after](after/pose.xml):2 ảnh/2 skeleton IN_SCOPE. Checker0 ERROR/0 REVIEW.
- [QC8 câu](qc_local.csv), [bằng chứng QC](qc_evidence.md), [log](review_log.csv), [báo cáo cá nhân](../../report/team/2A202603129_Minh.md).
- [Proof đúng hai thay đổi](final_after_change_proof.json), [manifest/hash](export_manifest.json), [checker cuối](checker_final/), [biên bản](../GroupReview/verification_final_after.md).
- `snapshots/pre_final_review/`: export thật trước lượt sửa cuối; `before/`: Minh trực tiếp gán và chỉnh sửa nhãn trên CVAT, rà từng box, thuộc tính và điểm Pose theo ảnh gốc. Bản after được lưu và export sau khi hoàn tất review; các snapshot trước review được giữ nguyên để truy vết.
- [Lý do w03/S3](scope_w03_S3.md); [ngoại lệ nhóm3 người đã được mentor chấp nhận](../../docs/MENTOR_ROSTER_EXCEPTION.md).

Phần Minh READY. Nhóm đã nhận after thật của Văn/Vũ và tích hợp đủ bộ nộp; xem FINAL_SUBMISSION.md ở gốc repo. ZIP thô và bằng chứng ảnh giữ riêng, không đưa vào ZIP sạch. Codex hỗ trợ thao tác/review theo yêu cầu Minh; không khai toàn bộ tọa độ được tự vẽ tay hoặc không có AI.
