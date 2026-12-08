# Bàn giao Lab22 — Văn — sẵn sàng ghép

Đã hoàn tất áp dụng review vào hai task chính trên CVAT online, lưu và export after thật. `before/` và `independent/` giữ nguyên, `after/` đã có oms.xml và pose.xml sạch metadata.

| Bộ | OMS | Pose |
|---|---|---|
| before | 7 ảnh,16 box | 3 ảnh,2 skeleton |
| independent | w08,3 box | w20,1 skeleton |
| after | 7 ảnh,16 box | 3 ảnh,2 skeleton; w05 OUT_OF_SCOPE |

Sửa after: w13 túi xmin494; w15 trẻ S5 xmin596; pose w13 theo bảng17 điểm (11visible/3occluded/3outside), không suy cổ chân khi thiếu căn cứ. w05 giữ person/child_seat OMS và ảnh Pose không skeleton.

- [Manifest export/hash](export_manifest.json), [bằng chứng áp dụng và kiểm bản đóng băng](final_after_change_proof.json).
- [QC đủ8 câu](qc_local.csv), [bằng chứng câu1–4](qc_evidence_1_4.md), [review log](review_log.csv).
- [Checker](verification/summary.json): 0ERROR/5R_PENDING (5child can_review=true giữ theo guideline).
- [Báo cáo cá nhân](../../report/team/2A202603058_Van.md).

Nguồn quyết định là gói Lab22_3Kings_TongHop_20261208.zip của Minh, có mentor chấp nhận nhóm3 người; review AI hỗ trợ theo ảnh, không gold/không ký đồng thuận thay thành viên. Đã ghi nhận các cặp OMS w11,w17 và pose w08 không còn chờ quyết định; receipt kiểm after chủ ảnh trong proof.

Ảnh bằng chứng/ZIP export gốc/backup giữ cục bộ trong Van_2A202603058/handoff/, không push public. Task độc lập OMS2819098 đã export và backup trước khi xóa để lấy chỗ làm w20; task chínhOMS2819102,Pose2819106 còn online. Không sửa file của Minh/Vũ hoặc checker toàn nhóm; Minh ghép các after và tự kiểm bài nhóm.
