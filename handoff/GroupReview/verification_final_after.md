# Kiểm tra và bàn giao cuối phần Minh — 08/12/2026

**Lịch sử:** trạng thái nộp hiện hành là [FINAL_SUBMISSION.md](../../FINAL_SUBMISSION.md); actualafter cả3 người đã được tích hợp. Các mục chờ bên dưới phản ánh thời điểm kiểm cũ.

## Kiểm tra thao tác và export CVAT

Task 39/job 38 đã nhập chỉnh boxw11/S5 thành(552,202)-(960,640), lưu. Trước nhập đã tải export live và so với snapshot cũ: khớp toàn bộ. Task 40/job 39 đã bỏ đúng skeletonw03/S3 qua UI, lưu, giữ S5. Cả hai export mới tải qua Requests sau trạng thái Finished, CVAT for images1.1, Save images off.

Parser xác nhận actual export khớp target và chỉ có đúng hai thay đổi đã yêu cầu; mọi nhãn/thuộc tính/điểm khác nguyên. Meta được bỏ khi lưu tệp sạch. [Proof/hash](../Minh/final_after_change_proof.json), [manifest](../Minh/export_manifest.json). Các snapshot before/independent không đổi; export trước sửa cuối giữ trong snapshots/pre_final_review.

## Checker riêng phần Minh

| Bộ tệp | Ảnh khác nhau | Box | Skeleton | ERROR | REVIEW |
|---|---:|---:|---:|---:|---:|
| OMS after | 6 | 9 | 0 | 0 | 0 |
| Pose after | 2 | 0 | 2 | 0 | 0 |
| After ghép | 6 | 9 | 2 | 0 | 0 |
| OMS độc lập | 2 | 6 | 0 | 0 | 2 |
| Pose độc lập | 1 | 0 | 2 | 0 | 0 |

Hai skeleton after là w01/S3,w03/S5, đủ17 ID/IN_SCOPE và khớp person/seat. Hai REVIEW độc lập là can_review ở trẻ w13/w17, đã có quyết định review và giữ cờ. [Checker](../Minh/checker_final/). Không suy gold accuracy/PCK.

## Kiểm tra tổng hợp nhóm

Current candidate dùng Minh after mới + Văn/Vũ before:20 ảnh OMS/8 ảnh Pose,41 box/8 skeleton,0 ERROR/8 R_PENDING. Reviewed candidate theo quyết định cuối cũng cùng số lượng, nhưng Văn/Vũ chưa áp dụng các sửa review. Đã fetch lại origin/main, vẫn9572a8a; thư mục after của hai bạn chỉ có README, chưa XML.

8/8quyết định review và w05/S3 scope đã chốt; Minh đã thực thi phần mình. Giữ lịch sử nguồn audit ở snapshot immutable, không coi bộ target là after của hai bạn. Nhóm còn chờ actualafter Văn/Vũ.

## QC, kiểm hồi quy và ngoại lệ sĩ số

Phiếu Minh8 câu đã chốt trên after thực xuất; log ghi fixed cho hai sửa đã có export. QC nhóm5/7/8 còn no do chưa có after thật của Văn/Vũ. Schema CSV, hash,17 ID, linkOMS/pose, metadata và kết quả pytest được ghi ở [verification_final_after.json](verification_final_after.json).

[Mentor đã chấp nhận nhóm3 người](../../docs/MENTOR_ROSTER_EXCEPTION.md); trạng thái roster ACCEPTED_EXCEPTION, không còn là việc cần xin lại. `TEAM.md` giữ đúng Minh/Văn/Vũ. Checker gốc vẫn kiểm4–5 nên kết quả mặc định được ghi riêng, không sửa code hoặc nhận là đã PASS mặc định. Xác nhận mentor không thay cho after còn thiếu.

**Kết luận: phần Minh READY; nhóm chờ after Văn/Vũ.** Chưa commit/push cập nhật của lượt này. Gói bàn giao được cập nhật với actualexport mới, QC/log/báo cáo và xác nhận mentor.

Kết quả hồi quy thực tế: python -m pytest -q — 38 test PASS (100%, exit0). Không sửa checker gốc để bỏ điều kiện roster.
