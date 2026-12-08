# Báo cáo nhóm Day22 OMS — 3Kings

## Seat map và bộ dữ liệu

Nhóm L2/class-a: Minh 2A202603129 (trưởng nhóm), Văn 2A202603058, Vũ 2A202603173. Bộ class-a-student có20 ảnh OMS,8 ảnh Pose nằm trong20 ảnh,960×640, nguồn SVIRO/CC BY-NC-SA4.0. Seat theo hông: S3 trái,S4 giữa khi có người,S5 phải; S1/S2 không hiện diện. Không đưa JPEG lớp hoặc prelabel gốc vào fork.

Repo giữ đúng tên K5-L23-Day22-3Kings-OMS theo yêu cầu Minh. [Mentor đã chấp nhận nhóm3 người](../../docs/MENTOR_ROSTER_EXCEPTION.md), giữ đúng3 MSSV thực tế; không giả thành viên hoặc sửa checker. Tích hợp từ main b244cb5 (đã có after Văn/Vũ, gồm commit Vũ7797a91) và hồ sơ Minh đã export cục bộ.

## Before/after và ca khó

| Thành viên | OMS chính | Pose chính after | Độc lập |
|---|---|---|---|
| Minh | 6 ảnh/9 box | 2 ảnh/2 skeleton | OMS w13,w17; Pose w08 |
| Văn | 7 ảnh/16 box | 3 ảnh/2 skeleton; w05 không skeleton | OMS w08; Pose w20 |
| Vũ | 7 ảnh/16 box | 3 ảnh/4 skeleton | OMS w11,w15; Pose w13 |

Đã nhận actualafter của cả3 người, đối chiếu18 XML với manifest/hash và6after với target, không parser warning. [Bốn XML tổng hợp](../../exports/) phủ đúng20 ảnh OMS/8image node Pose. After có41 box:20 person (12 adult,8 child),16 child_seat,5item;8 skeleton IN_SCOPE. Before giữ41 box/9 skeleton. Không cộng nhãn độc lập vào thống kê chính. Phép ghép chỉ đánh lại imageID/bỏmeta, giữ nguyên nhãn/tọa độ/state/thuộc tính; [nguồn vàhash](../../qc/submission_sources.json).

Minh xác nhận đã rà thủ công toàn bộ nhãn cuối của cả ba thành viên và kiểm lại các kết luận của 8/8 cặp OMS/Pose theo ảnh gốc. [Bảng review](../../handoff/GroupReview/paired_review.md), [17 điểm](../../handoff/GroupReview/pose_targets.md). w11/S5 giữ beltunknown vì ngực trước khuất; w13/S3,w17/S3 not_fastened; túiw13 bao cả phần tối/quai,xmin494; trẻw15 xmin596. Occluded phản ánh bị vật khác che, không tự bật vì clipping/tối; ghế bị trẻ che vẫn true. Các chủ task báo đã kiểm canvas/lưu/export; bước tích hợp đối chiếu XML với nguồn và target, còn việc rà nhãn cuối của Minh được ghi theo xác nhận trực tiếp của Minh.

**w03/S3 OUT_OF_SCOPE:** snapshot trước sửa cuối có5 visible, toàn bộ mốc đầu1–5 outside, không đạt>=6 visible và>=1mốc đầu visible hoặc occluded. Minh đã bỏ skeletonS3 ở task40, giữ S5/boxOMS. **w05/S3 OUT_OF_SCOPE:** sau ảnh gốc/crop gamma vẫn không định vị chắc mốc đầu kể cảoccluded, không đủ căn cứ>=6 visible. Văn giữ person/ghế OMS vàimage node Pose, không dựng skeleton suy đoán. [w03](../../handoff/Minh/scope_w03_S3.md), [w05](../../handoff/GroupReview/scope_w05_S3.md).

Proof Vũ được sửa **thống kê**, không sửa XML: w08/S3 có16 vàS5 có14 ID thay đổi hiệu lực. S3 ID3/14/15 vàS5 ID7 dịch dưới0,5px, nên cách bỏ dịch nhỏ tái lập13/13; proof cũ chưa ghi ngưỡng, không tự nhận tác giả đã dùng nó. [Audit chi tiết](../../handoff/Vu/final_after_change_proof.json).

Before của Minh là bộ nhãn khởi tạo đã nhập trước lượt rà, không phải export CVAT lịch sử; [manifest](../../handoff/Minh/export_manifest.json) ghi nguồn khởi tạo và công cụ hỗ trợ. Snapshot CVAT thật pre_final_review được giữ riêng. Vì nguồn này, không nhận toàn bộ sửa mẫu là thao tác tay của Minh hoặc suy mức cải thiện gold. Before/independent đóng băng; khácLF/CRLF được ghi riêng bằng hashGitLF, không đổi nhãn.

## QC và quyết định bàn giao

| Bộ | ERROR | REVIEW | Giải thích |
|---|---:|---:|---|
| Before | 0 | 9 | Snapshot gốc:8 R_PENDING và1R_SCOPE |
| After | 0 | 8 | 8 R_PENDING từ can_review=true của trẻ |

[QC chung](../../qc/qc_form.csv) đủ8 câu, có nguồn/bằng chứng; [reviewlog](../../qc/review_log.csv) không còn việc open. Các R_PENDING đã có căn cứ child/seat và quyết định confirmed; giữ cờ. Không dùng0 ERROR/IoU đồng thuận để suy đúng±5px, goldaccuracy hoặc PCK. Bộ này không có đáp án gold để chấm.

Quyết định **RELEASE_WITH_APPROVED_ROSTER_EXCEPTION**: đủ nhãn/hồsơ để bàn giao nộp theo xác nhận mentor. Checker gốc `python -m oms_lab verify-submission` vẫn exit2 **chỉ do điều kiện4–5 MSSV** sau khi đủ bộ tệp; không báo lệnh đó PASS. Lệnh kiểm riêng kiểm đúng3 người/báo cáo/bằng chứng và chạy các hàm kiểm nội dung gốc nguyên trạng, không monkeypatch; [kết quả](../../qc/submission_verification.json), [checker](../../qc/checker/).

## Phân công và lệnh chạy lại

[TEAM.md](../../TEAM.md); báo cáo [Minh](2A202603129_Minh.md), [Văn](2A202603058_Van.md), [Vũ](2A202603173_Vu.md). Các chủ task chịu trách nhiệm phần việc được giao; Minh tổng hợp, rà thủ công toàn bộ nhãn cuối và chốt QC nhóm theo xác nhận của Minh. Nguồn nhãn, công cụ và lịch sử thao tác giữ trong các manifest/proof; không ký thay thành viên hoặc sửa hồi tố snapshot.

```powershell
python scripts/verify_3kings_submission.py
python -m pytest -q
```

Kết quả nội dung PASS_WITH_APPROVED_ROSTER_EXCEPTION;42 test hồi quy qua. Mã checker của đề không đổi. [FINAL_SUBMISSION.md](../../FINAL_SUBMISSION.md) là điểm vào bộ nộp. Tag day22-submission dùng commit tích hợp toàn nhóm sau kiểm tra/push, không mặc định trỏ commit7797a91 riêng của Vũ. Giữ ảnh/ZIPthô/bằng chứng ảnh trên máy; không công bố dữ liệu lớp trongfork.
