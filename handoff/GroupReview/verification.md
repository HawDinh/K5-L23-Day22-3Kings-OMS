# Kết quả kiểm tra — 08/12/2026

**Lịch sử:** trạng thái nộp hiện hành là [FINAL_SUBMISSION.md](../../FINAL_SUBMISSION.md); actualafter cả3 người đã được tích hợp. Các mục chờ bên dưới phản ánh thời điểm kiểm cũ.

**Bản ghi lịch sử:** trạng thái hiện hành sau export Minh và xác nhận mentor nằm tại [verification_final_after.md](verification_final_after.md). Không dùng các mục “Minh cần export lại” hoặc “chờ xin sĩ số” bên dưới làm việc còn lại.

**Cập nhật mới:** kết quả sau khi chốt8 cặp/w05scope và dựng XMLtarget nằm ở [verification_review.md](verification_review.md). Các số liệu dưới đây giữ cho snapshot trước review; không phải trạng thái quyết định hiện tại.

## Kiểm tra riêng phần Minh

- Bốn XML thực xuất: after OMS 6 ảnh/9 box, after Pose 2 ảnh/3 skeleton; independent OMS 2 ảnh/6 box, independent Pose 1 ảnh/2 skeleton.
- Normalize/check: tất cả **0 ERROR**. OMS độc lập có **2 R_PENDING** ở child w13/S3,w17/S3; ba tệp còn lại 0 REVIEW. Không tắt can_review để giảm số REVIEW.
- SHA256 của 6 snapshot Minh (2 before + 4 hiện hành) khớp [manifest](../Minh/export_manifest.json); không sửa tọa độ/thuộc tính khi viết báo cáo.
- QC đủ 8 câu, log 15 dòng; qua `_check_qc_form` và `_check_review_log` của checker gốc. QC5/QC7 là no vì chưa chốt bất đồng, không bị ép thành yes.
- w03/S3 được kiểm lại bằng parser và `pose_scope`: 5 visible, không có mốc đầu visible → OUT_OF_SCOPE. Vẫn giữ person OMS và snapshot skeleton truy vết.

## Kiểm tra phần Văn và Vũ đã push

Đã fetch/fast-forward main tới `9572a8a49cda1683ec8097a0e37622b30b3d3a5a`, có bàn giao Văn và Vũ. 8 XML before/independent của hai bạn đúng lát ảnh theo kế hoạch, đều 0 ERROR. REVIEW của Văn: before OMS 5, independent OMS 1; Vũ: before OMS 3, independent OMS 1; Pose đều 0 REVIEW. Giữ nguyên các tệp gốc và báo cáo hai bạn.

Candidate từ Minh after + Văn before + Vũ before có 20 ảnh OMS/8 ảnh Pose, 41 box/9 skeleton, 0 ERROR/8 R_PENDING; 8 skeleton IN_SCOPE, 1 OUT_OF_SCOPE. Tất cả 9 skeleton khớp person/seat và đủ 17 ID. w05/S3 có person nhưng chưa skeleton, scope còn open; không tự suy thiếu pose bắt buộc. Các cặp độc lập khác biệt tại [paired_review.md](paired_review.md), số liệu đầy đủ tại [audit.json](audit.json).

## Kiểm tra hồ sơ và mã hỗ trợ

- `python -m pytest -q`: **38 test PASS**, exit 0, hiển thị 100%.
- QC nhóm đủ 8 câu và log 44 dòng: đúng schema CSV của bài. Đây là kiểm cấu trúc, không xác nhận các câu no đã được xử lý.
- 16 XML trong handoff đều không có meta. Kiểm liên kết Markdown trong các hồ sơ vừa viết; báo cáo cũ Văn/Vũ có tham chiếu bằng chứng ảnh nội bộ được tác giả giải thích, không được hiểu là có ảnh trong repo sạch.
- [Kết quả máy đọc](verification.json), kết quả XML chi tiết tại `checker/`. Không chạy gold scoring hoặc suy accuracy từ IoU giữa hai người.

## Kiểm tra gate nộp bài

`python -m oms_lab verify-submission` **chưa qua**; kiểm trực tiếp subprocess xác nhận CLI exit2 (báo cáo cũ ghi mã shell1), báo:

```text
invalid input: missing or empty submission file: exports/after/oms.xml
```

Kiểm riêng `_check_reports` cũng chưa qua:

```text
TEAM.md: list 4 or 5 members with distinct MSSVs in the Thành viên table
```

Hai điều kiện độc lập: chưa có bộ export cuối toàn nhóm và roster chỉ có 3 người. Không tạo after giả, không thêm thành viên giả, không sửa checker. Còn review/scope cần chốt; trạng thái chung **HOLD**. Việc hoàn thiện báo cáo/QC và đóng gói đối chiếu đã làm xong không đồng nghĩa bài đã sẵn sàng nộp.
