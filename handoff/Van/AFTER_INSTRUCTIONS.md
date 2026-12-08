# Văn — sửa task chính và export after

**Đã hoàn tất:** tích hợp đã nhận after thật theo manifest/báo cáo của chủ task và xác nhận XML khớp target. Không cần làm lại các bước dưới; giữ hướng dẫn để truy vết. [Bộ nộp cuối](../../FINAL_SUBMISSION.md).

Review8 cặp và w05/S3 đã có quyết định theo yêu cầu Minh. Codex hỗ trợ review theo ảnh; chưa ghi Văn đã áp dụng hoặc đồng thuận. Giữ nguyên before và independent đã đóng băng.

## Nội dung cần áp dụng

1. OMS w13: person child S3 giữ belt=not_fastened, can_review=true, occluded=false. Túi item S5 đổi box thành **(494,310)-(824,525)** để bao phần tối/quai trái; ghế S3 occluded=true.
2. OMS w15: adult S3 occluded=false; child S5 box **(596,230)-(815,572)**, child/can_review=true, not_fastened, occluded=false; ghế S5 occluded=true. Các ảnh/nhãn khác giữ theo bản chính.
3. Pose w13/S3: sửa theo [đủ17 điểm](../GroupReview/pose_targets.md). ID3 occluded, ID12/13 occluded, ID5/16/17 outside; các điểm khác theo bảng, không gán cổ chân vào vùng chân sát đáy không xác định chắc. Sau sửa11 visible/3 occluded/3 outside, IN_SCOPE.
4. **w05/S3 OUT_OF_SCOPE**: không vẽ skeleton, giữ ảnh w05 trong task Pose. Giữ person child S3/belt unknown/can_review=true và child_seat S3 trong OMS. [Lý do](../GroupReview/scope_w05_S3.md). Mốc đầu được phép visible hoặc occluded nhưng ca này không định vị được cả hai cách.

## Thao tác và đầu ra

Task chính trước đây: OMS2819102/job4804998; Pose2819106/job4805003. Dùng task chứa đúng ảnh của Văn, không thao tác trên task độc lập.

1. Giữ before/independent và backup hiện tại. Mở task OMS chính, sửa các mục trên hoặc import [XML mục tiêu OMS](../GroupReview/review_targets/Van/oms.xml) định dạng CVAT for images1.1. Target thay toàn bộ annotation của đúng task chính này; không thêm nhãn lên nhãn cũ thành trùng box.
2. Làm tương tự với [XML mục tiêu Pose](../GroupReview/review_targets/Van/pose.xml). Kiểm canvas theo ảnh gốc: filename/seat/17ID/state; chỉnh tâm khớp visible±5px, occluded±20px theo guideline. Tọa độ target là hướng dẫn sửa theo ảnh, không gold.
3. Lưu cả hai task. Export **CVAT for images1.1**, tắt Save images. Giải nén annotations.xml và lưu vào `handoff/Van/after/oms.xml`, `handoff/Van/after/pose.xml`; bỏ meta khi bàn giao nhưng giữ nhãn/tọa độ.
4. Cập nhật manifest task/job/time/hash của export mới; QC cá nhân và log chỉ ghi fixed sau khi đã áp dụng. Chưa có after thật thì không copy target/before vào after.
5. Kiểm từ repo đã cài dữ liệu:

```powershell
.\.venv\Scripts\python.exe -m oms_lab normalize --input handoff/Van/after --manifest work/images.jsonl --out work/Van_after
.\.venv\Scripts\python.exe -m oms_lab check --input work/Van_after --out reports/Van_after --config config/lab.yaml --fail-on-confirmed-errors
```

Mong đợi7 ảnh OMS/16 box, 3 ảnh Pose/2 skeleton. Normalize chung hiển thị7 ảnh khác nhau vì Pose là tập con OMS. 0 ERROR, 5 R_PENDING từ trẻ chính là hợp lệ khi can_review còn bật; ghi lý do review, không tắt cờ. Commit/push hai XML after đã bỏ meta cùng manifest/QC/log cập nhật, không push JPEG/ZIP gốc. Báo Minh để ghép lại.
