# Bàn giao Lab22 — Vũ — 2A202603173

Trạng thái: **READY** — đã áp dụng các quyết định từ `AFTER_INSTRUCTIONS.md` & `review_targets/Vu/` lên Task chính trên CVAT local (`Tasks 35, 36`), rà canvas, lưu và export thật `CVAT for images 1.1` (tắt `Save images`), bỏ `<meta>`. Các bản `before/` và `independent/` giữ nguyên.

## Nội dung bàn giao

- `before/oms.xml`, `before/pose.xml`: lượt chính đóng băng trước review (7 ảnh OMS / 16 box; 3 ảnh Pose / 4 skeleton).
- `independent/oms.xml`, `independent/pose.xml`: lượt gán độc lập từ ảnh trống (2 ảnh OMS / 5 box; 1 ảnh Pose / 1 skeleton), giữ nguyên không sửa.
- `after/oms.xml`, `after/pose.xml`: bản xuất thật từ CVAT sau sửa theo review (7 ảnh OMS / 16 box; 3 ảnh Pose / 4 skeleton `IN_SCOPE`).
- `export_manifest.json`, `final_after_change_proof.json`: lưu task/job ID, thời gian, SHA-256 của ZIP thô và XML sạch.
- `qc_local.csv`: đủ 8 câu QC đã cập nhật theo bản `after/`.
- `qc_evidence_5_7.md`: bằng chứng câu QC 5–7 (Belt, Item, Box/Occluded) cho phần Vũ và bản `after/`.
- `review_log.csv`: log xử lý prelabel, kết quả áp dụng review và kiểm tra `after/`.

## Kết quả tự kiểm `oms_lab` (sau `after/`)

- `handoff/Vu/after`: `7` ảnh khác nhau (`7` OMS, `3` Pose), `16` box, `4` skeleton, **`0 ERROR`**, `3 REVIEW` (`R_PENDING` do giữ `can_review=true` cho 3 trẻ ở `wa08`, `wa17`, `wa20`).
- `handoff/Vu/independent`: `3` ảnh, `5` box, `1` skeleton, **`0 ERROR`**, `1 REVIEW` (`R_PENDING` ở `wa15`).

[Báo cáo cá nhân](../../report/team/2A202603173_Vu.md)
