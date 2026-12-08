# Bàn giao Lab22 — Vũ — 2A202603173

Phần cá nhân của Vũ (nhóm 3Kings, ca sáng `class-a`). Các XML đã export từ CVAT local (`CVAT for images 1.1`, tắt `Save images`) và bỏ khối `<meta>`.

## Nội dung đã đóng băng (`before/` và `independent/`)

- `before/oms.xml`: 7 ảnh (`d22_wa07.jpg`, `d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa10.jpg`, `d22_wa17.jpg`, `d22_wa19.jpg`, `d22_wa20.jpg`), tổng 16 box (`7 child_seat`, `6 person`, `3 item`).
- `before/pose.xml`: 3 ảnh (`d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa20.jpg`), 4 skeleton 17 điểm (`IN_SCOPE`, khớp `seat` với OMS).
- `independent/oms.xml`: 2 ảnh (`d22_wa11.jpg`, `d22_wa15.jpg`), tổng 5 box, vẽ từ ảnh trống không nhập prelabel.
- `independent/pose.xml`: 1 ảnh (`d22_wa13.jpg`), 1 skeleton 17 điểm (`S3`, `IN_SCOPE`), vẽ từ ảnh trống.
- `qc_local.csv`: tự kiểm đủ 8 câu QC trên phần việc của Vũ.
- `qc_evidence_5_7.md`: tổng hợp bằng chứng câu QC 5–7 (Belt, Item, Box/Occluded) trên phần Vũ phụ trách.
- `review_log.csv`: ghi các lỗi prelabel đã xử lý và các ca chờ review chéo.

## Kết quả tự kiểm cục bộ (`oms_lab`)

- `before/`: `0 ERROR`, `3 REVIEW` (`R_PENDING` do 3 box trẻ `wa08`, `wa17`, `wa20` bật `can_review=true`).
- `independent/`: `0 ERROR`, `1 REVIEW` (`R_PENDING` do box trẻ `wa15` bật `can_review=true`).

## Trạng thái chờ phối hợp

- `after/` chưa có XML vì đang chờ review chéo từ Minh (`OMS w08`, `OMS w15`, `Pose w20` / tổng hợp) và Văn (`OMS w17`, `Pose w08`).
- Vũ chờ nhận đủ 2 bản `OMS w13` (chính của Văn + độc lập của Minh) để thực hiện review và chốt `w13`.

[Báo cáo cá nhân](../../report/team/2A202603173_Vu.md)
