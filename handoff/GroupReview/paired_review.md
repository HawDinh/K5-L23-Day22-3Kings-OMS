# Kết luận review 8 cặp gán — 08/12/2026

**8/8 cặp đã chốt và đã nhận after thật của cả3 người; XML khớp target.** Lượt chốt có Codex hỗ trợ theo yêu cầu Minh; việc kiểm/lưu/export của chủ task theo báo cáo và manifest cá nhân, không nhận là tích hợp đã tự kiểm lại live canvas.

## Quy tắc dùng khi chốt

- Scope đúng guideline: >=6 điểm visible và >=1 mốc đầu ID1–5 **visible hoặc occluded**. Có căn cứ mốc đầu nhưng <6 visible mới là UNCERTAIN_SCOPE. Không suy được mốc đầu thì OUT_OF_SCOPE. Báo cáo trước mô tả thiếu lựa chọn occluded của mốc đầu; đã đính chính, kết luận w03/S3 không đổi vì ID1–5 đều outside.
- Quy ước vận hành nhóm: occluded cho bị vật khác che; không tự bật chỉ vì chạm mép ảnh hoặc vùng tối. Đây là quyết định nhóm làm rõ chỗ guideline chưa tách truncation, không phải câu trích nguyên văn guideline. Ghế bị trẻ ngồi che vẫn true.
- Giữ nguyên before/independent. Tọa độ dưới đây là target sửa theo ảnh 960×640, không phải gold; kiểm tâm khớp visible ±5 px, occluded ±20 px khi áp dụng trên CVAT. Không lấy trung bình hai bản hoặc dùng số điểm visible để ép scope.

## OMS — 5 cặp đã chốt

| Ảnh | Chủ task | Quyết định cuối | Bằng chứng |
|---|---|---|---|
| w08 | Vũ | Person S3 box (97,248)-(364,562), occ=false; ghế S3 (135,209)-(405,640), occ=true; person S5 (523,91)-(960,640), occ=false. Giữ belt/age/can_review | Bản chính cắt một phần giày trẻ; lấy đủ tóc/khuỷu/giày. Ghế bị trẻ che. Adult chỉ bị biên ảnh cắt |
| w11 | Minh | S3 giữ not_fastened/occ=false; S5 giữ unknown/occ=false, box (552,202)-(960,640) | S5 cúi sang phải, ngực trước không đủ quan sát để kết luận không dây; không dùng lưng/áo bên thay bằng chứng ngực. Nới biên đầu để không cắt tóc |
| w13 | Văn | Trẻ S3 not_fastened, occ=false; ghế true. Túi S5 box (494,310)-(824,525), occ=false; giữ các box khác của Văn | Thân trên trẻ thấy được không có dây chéo. Túi gồm cả phần tối/quai trái, bản chỉ lấy xmin537 bị thiếu phần túi |
| w15 | Văn | Adult S3 occ=false. Child S5 box (596,230)-(815,572), occ=false; ghế S5 true. Giữ belt not_fastened và child/can_review | Cần bao tóc trái và đỉnh đầu, không thu ymin xuống233,68 làm cắt tóc. Giữ đủ giày. Adult không bị vật khác che |
| w17 | Vũ | Trẻ S3 belt=not_fastened, occ=false; ghế S3 true, ghế S5 trống false; giữ box chính | Áo/ngực trẻ nhìn được, không có dây chéo. Ghế S5 không bị người/vật khác che, mép dưới không là lý do bật occ |

Các lớp, seat, age khớp ở cả 5 cặp; không thêm/xóa object OMS từ các cặp này. Chỉ điều chỉnh biên/cờ/thuộc tính như bảng. Độc lập giữ nguyên, kể cả belt/cờ khác kết luận cuối.

## Pose — 3 cặp đã chốt

| Ảnh / seat | Chủ task | Chốt trạng thái và vị trí | Kết quả scope target |
|---|---|---|---|
| w08/S3 | Vũ | ID1/3 occluded (mặt cúi không rõ), ID7 occluded (vai trái khuất đầu), ID12/13 occluded (hông khuất áo/tay), ID5 outside. Sửa vai/khuỷu/cổ tay, cổ chân về chỗ nối chân–giày; không đặt giữa đế giày | 11 visible, 5 occluded, 1 outside; IN_SCOPE |
| w08/S5 | Vũ | ID12/13 occluded; ID14–17 outside vì không định vị chắc khớp trong ảnh. ID4 tai xa outside. Đặt lại vai/khuỷu/cổ tay theo thân và nếp tay áo | 10 visible, 2 occluded, 5 outside; IN_SCOPE |
| w13/S3 | Văn | ID3 mắt xa occluded, không chứng nhận visible; ID5 outside. ID12/13 occluded. ID16/17 outside: phần chân sát đáy không xác định chắc cổ chân, hai bản cũ không đủ căn cứ gán visible. Chỉnh khuỷu/cổ tay về khớp, giữ gối theo trục chân | 11 visible, 3 occluded, 3 outside; IN_SCOPE |
| w20/S5 | Vũ | ID12/13 occluded (áo/tay che); ID17 visible ở nối ống quần–giày, không lấy tâm đế giày; ID4 outside. Chỉnh vai, khuỷu, cổ tay, gối/cổ chân theo ảnh | 14 visible, 2 occluded, 1 outside; IN_SCOPE |

Toàn bộ 17 tọa độ và state của từng skeleton nằm trong [bảng điểm](pose_targets.md) và XML [review_targets](review_targets/). Các điểm chọn theo ảnh gốc; gamma chỉ hỗ trợ quan sát vùng tối. Số visible không đồng nghĩa điểm đúng theo gold.

## Scope đã chốt

**w05/S3 OUT_OF_SCOPE:** ảnh gốc và crop x0–430/y330–640, gamma0,5 và0,3 không cho định vị mốc đầu ID1–5 đủ tin cậy, kể cả mức occluded ±20 px; cũng không xác nhận được >=6 visible. Không có head evidence nên không gọi UNCERTAIN_SCOPE. Giữ person child S3, child_seat S3, belt unknown, can_review=true trong OMS; giữ image node w05 trong pose.xml nhưng không skeleton. [Phiếu scope w05](scope_w05_S3.md).

**w03/S3 OUT_OF_SCOPE:** giữ box OMS; bỏ skeleton S3 ở target cuối vì không đủ điều kiện (5 visible, ID1–5 outside). Snapshot task 40 cũ vẫn giữ nguyên để truy vết. Không xóa skeleton S5 IN_SCOPE. Minh đã áp dụng trên task 40 và export lại Pose thật; sau sửa w03 chỉ còn S5.

## Thực thi đã hoàn tất — hướng dẫn giữ để truy vết

- [Văn: sửa OMS w13,w15 và Pose w13; w05 không skeleton](../Van/AFTER_INSTRUCTIONS.md).
- [Vũ: sửa OMS w08,w17 và cờ clipping, Pose w08,w20](../Vu/AFTER_INSTRUCTIONS.md).
- Minh đã sửa biên person w11/S5 và bỏ skeleton w03/S3 trên CVAT, lưu và export lại after thật; không sửa task độc lập. Xem verification_final_after.md.
- Cả 8 trẻ trong candidate vẫn can_review=true; review xác nhận tuổi/ghế, không tắt cờ để xóa R_PENDING. Log ghi confirmed cho quyết định, chỉ ghi fixed sau khi chủ task áp dụng và có export.

[Bản mục tiêu ghép](reviewed_candidate/) có 41 box, 8 skeleton IN_SCOPE, đủ20 ảnh OMS/8 ảnh Pose; checker0 ERROR/8 R_PENDING. Đây là XML mục tiêu sau review, không phải bằng chứng đã có export CVAT mới. Candidate cũ giữ riêng tại candidate/ để so sánh. Đã nhận after thật của Văn/Vũ và ghép bộcuối; ngoại lệ3 người đã được mentor chấp nhận. Không còn treo quyết định8 cặp hoặc scopew05/S3.

**Kết quả tích hợp:** cả6 XML after khớp target; exports/after đủ20OMS/8Pose,41 box/8 skeleton,0 ERROR/8 R_PENDING. [Hồ sơ nộp cuối](../../FINAL_SUBMISSION.md). Các gạch đầu dòng hướng dẫn ở trên là lịch sử thao tác đã hoàn tất.
