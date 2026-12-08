# Bàn giao Lab22 — Văn — 2A202603058

Phần cá nhân, chưa phải bộ export toàn nhóm để nộp. Bản chính và độc lập đã export thật từ CVAT online, CVAT for images 1.1, Save images tắt; XML đã bỏ meta.

- `before/oms.xml`: 7 ảnh w04,w05,w06,w13,w15,w16,w18; 16 box.
- `before/pose.xml`: 3 ảnh w04,w05,w13; 2 skeleton trên w04,w13. w05 cần chốt scope.
- `independent/oms.xml`: w08, 3 box; `independent/pose.xml`: w20, 1 skeleton. Hai lượt độc lập được vẽ từ ảnh trống, không nhập prelabel.
- `qc_local.csv`: đủ 8 câu; `qc_evidence_1_4.md`: bằng chứng người/ghế/tuổi.
- `review_log.csv`, `review_inputs_needed.json`: ca chưa chắc và dữ liệu cần để review chéo.
- `export_manifest.json`, `task_plan.json`: nguồn task/job, thời gian và hash export.

**HOLD:** chưa nhận nhãn đối chiếu của đồng đội và quyết định review; `after/` chưa có XML. Cần hai bản OMS w11,w17 và pose w08 để Văn review; cần reviewer chốt OMS w13,w15 và pose w13 của Văn. Không dùng số 0 ERROR cấu trúc làm chứng nhận đã hoàn tất nhãn.

Kiểm cục bộ: phần chính 7 ảnh/16 box/2 pose, 0 ERROR/5 REVIEW; phần độc lập 2 ảnh khác nhau/3 box/1 pose, 0 ERROR/1 REVIEW. REVIEW là các child bật can_review.

[Báo cáo cá nhân](../../report/team/2A202603058_Van.md). Nhãn/thao tác có AI hỗ trợ, chờ Văn kiểm cuối.

Ảnh gốc, ảnh bằng chứng, ZIP export/backup và kết quả normalize chi tiết được giữ cục bộ trong `Van_2A202603058/handoff/`; không nằm trên Git. Các đường dẫn `evidence/`, `cvat_archives/`, `validation/` trong phiếu và manifest tham chiếu gói bàn giao nội bộ đó. Riêng task độc lập OMS 2819098 đã có export và backup đầy đủ rồi xóa để lấy chỗ cho task w20 theo yêu cầu người dùng; giữ backup cục bộ để có thể khôi phục.
