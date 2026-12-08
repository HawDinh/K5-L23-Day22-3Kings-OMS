# Vũ — sửa task chính và export after

**Đã hoàn tất:** tích hợp đã nhận after thật theo manifest/báo cáo của chủ task và xác nhận XML khớp target. Không cần làm lại các bước dưới; giữ hướng dẫn để truy vết. [Bộ nộp cuối](../../FINAL_SUBMISSION.md).

Review8 cặp đã có quyết định theo yêu cầu Minh. Codex hỗ trợ review theo ảnh, chưa ghi Vũ đã áp dụng hoặc đồng thuận. Giữ nguyên before/independent.

## Nội dung cần áp dụng

1. OMS w08: child S3 box **(97,248)-(364,562)** occ=false; child_seat S3 **(135,209)-(405,640)** occ=true; adult S5 **(523,91)-(960,640)** occ=false. Giữ age/belt/can_review.
2. OMS w17: child S3 **belt=not_fastened**, can_review=true, occ=false; ghế S3 true vì bị trẻ che; ghế S5 trống false dù chạm đáy ảnh. Giữ box chính.
3. Áp dụng quy ước occluded nhất quán: w07 ghế S3=false; w09 ghế S3=false và person S5=false; w19 person S5=false; w20 ghế S3 trống=false, ghế S5 có trẻ=true. Không bật cờ chỉ vì clipping/tối; box vẫn ôm phần nhìn thấy, không vẽ phần ngoài khung.
4. Pose w08: S3 ID1/3/7/12/13 occluded, ID5 outside; S5 ID12/13 occluded, ID4/14/15/16/17 outside. Sửa vị trí vai/tay/hip và cổ chân theo [bảng17 điểm](../GroupReview/pose_targets.md). S3 11 visible/5 occluded/1 outside; S5 10 visible/2 occluded/5 outside, đều IN_SCOPE.
5. Pose w20/S5: ID12/13 occluded, ID17 visible ở nối chân–giày, ID4 outside; sửa các khớp theo bảng. Target14 visible/2 occluded/1 outside, IN_SCOPE. Giữ Pose w09.

## Thao tác và đầu ra

Task chính trước đây trên máy Vũ: OMS35, Pose36; task37/38 là độc lập, không sửa/import vào đó. ID local không dùng để chọn task trên máy Minh hoặc tài khoản khác.

1. Giữ before/independent và backup. Mở task chính đúng ảnh, sửa từng mục hoặc import [OMS target](../GroupReview/review_targets/Vu/oms.xml) và [Pose target](../GroupReview/review_targets/Vu/pose.xml) định dạng CVAT for images1.1, mỗi file vào đúng task. Target thay annotation task chính, không thêm trùng box lên nhãn cũ.
2. Rà canvas filename/seat/17ID/state và tâm khớp theo guideline visible±5px, occluded±20px. Tọa độ target là kết quả review theo ảnh, không gold.
3. Lưu, export CVAT for images1.1, tắt Save images. Lấy annotations.xml lưu `handoff/Vu/after/oms.xml`, `handoff/Vu/after/pose.xml`; bỏ meta khi bàn giao. Không copy XML target thành after mà chưa qua task/lưu/export thật.
4. Cập nhật manifest task/job/time/hash mới, QC/log; chỉ ghi fixed sau khi áp dụng. Chạy:

```powershell
.\.venv\Scripts\python.exe -m oms_lab normalize --input handoff/Vu/after --manifest work/images.jsonl --out work/Vu_after
.\.venv\Scripts\python.exe -m oms_lab check --input work/Vu_after --out reports/Vu_after --config config/lab.yaml --fail-on-confirmed-errors
```

Mong đợi7 ảnh OMS/16 box, 3 ảnh Pose/4 skeleton. Normalize chung hiển thị7 ảnh khác nhau vì Pose là tập con. 0 ERROR, 3 R_PENDING của trẻ chính vẫn có khi can_review=true; giữ cờ và lý do review. Commit/push hai XML after sạch cùng manifest/QC/log; không push ảnh/ZIP gốc. Báo Minh để ghép.
