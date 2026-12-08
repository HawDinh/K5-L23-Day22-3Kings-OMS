# Kiểm tra sau review 8 cặp — 08/12/2026

**Lịch sử:** trạng thái nộp hiện hành là [FINAL_SUBMISSION.md](../../FINAL_SUBMISSION.md); actualafter cả3 người đã được tích hợp. Các mục chờ bên dưới phản ánh thời điểm kiểm cũ.

**Bản ghi lịch sử:** trạng thái hiện hành sau export Minh và xác nhận mentor nằm tại [verification_final_after.md](verification_final_after.md). Không dùng các mục “Minh cần export lại” hoặc “chờ xin sĩ số” bên dưới làm việc còn lại.

## Kiểm tra quyết định và phạm vi

8 cặp có quyết định DECIDED_PENDING_OWNER_APPLY tại review_decisions.json. Codex thực hiện theo yêu cầu Minh; chưa ký thay Văn/Vũ. w05/S3 OUT_OF_SCOPE do không định vị chắc mốc đầu, không đủ căn cứ cho>=6 visible; giữ box người/ghế OMS, image node Pose vẫn có nhưng không skeleton. w03/S3 bỏ skeleton ở target cuối, giữ snapshot cũ và box OMS.

Scope đúng: >=6 visible và>=1mốc đầu visible **hoặc occluded**. Đã sửa mô tả thiếu “occluded” trong hồ sơ Minh. Hai ca OUT_OF_SCOPE không có mốc đầu được suy đủ tin cậy; không dùng quy tắc “phải visible ở đầu” để loại nhầm.

## Kiểm tra XML mục tiêu

6 XML owner target đúng lát ảnh/kích thước/schema;2 XML reviewed_candidate ghép đủ20 ảnh OMS/8 ảnh Pose. Reviewed candidate:41 box,8 skeleton đều IN_SCOPE,0 ERROR/8 R_PENDING. Mọi skeleton 17 ID và khớp person/seat; không có skeleton w03/S3,w05/S3. XML target không có meta.

Snapshot nguồn và independent không bị sửa. Script `scripts/apply_team22_review.py` kiểm hash nguồn trước khi dựng target và không viết after. Kiểm tái dựng cho cùng hash đầu ra. Tọa độ target được xem lại overlay theo ảnh, không phải gold; không báo PCK/accuracy từ checker.

## Kiểm tra QC và hồi quy

QC Minh8 câu/log18 dòng; QC nhóm8 câu/log57 dòng, đúng schema gốc. QC5/7/8 còn no do chờ áp dụng/export thật; bằng chứng đã cập nhật “đã chốt, chưa thực thi”, không còn ghi quyết định8 cặp chưa rõ. Log tác giả Văn/Vũ và trước/độc lập giữ nguyên; các dòng waiting cũ là lịch sử, không giả chữ ký đóng log cho hai bạn.

Kết quả chạy thực tế, hash, checker từng owner và pytest tại [verification_review.json](verification_review.json). Báo cáo kiểm tra cũ vẫn giữ ở verification.md để truy vết.

`python -m pytest -q`: **38 test PASS**, exit0, hiển thị100%. `verify-submission` trả CLI exit2 do chưa có exports/after/oms.xml; kiểm roster riêng vẫn báo cần4–5 MSSV. Kết quả này được ghi bằng subprocess trực tiếp, không suy từ mã thoát của shell.

## Gate nộp và bước tiếp

Đây là gói review có thể áp dụng, chưa là tập after đã export trên CVAT. Cần Văn/Vũ sửa và exportafter, Minh export lại2 task chính; sau đó kiểm/ghép và cập nhật hash. Gate4–5 MSSV vẫn chưa đạt với3 người; xử lý theo hướng dẫn Coach, không thêm người giả hoặc sửa checker. [Hướng dẫn Văn](../Van/AFTER_INSTRUCTIONS.md), [Vũ](../Vu/AFTER_INSTRUCTIONS.md).
