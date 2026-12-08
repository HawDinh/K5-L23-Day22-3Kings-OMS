# Quyết định scope — d22_wa05.jpg / S3

Ngày08/12/2026; Codex thực hiện theo yêu cầu Minh. **OUT_OF_SCOPE**, quyết định review đã chốt; chờ Văn áp dụng/ghi nhận trong bản after. Đây không phải xác nhận Văn đã ký hoặc export lại.

Nguồn: JPEG gốc class-a 960×640 (SHA256 ở review_decisions.json), person child S3 và child_seat S3 trong before OMS của Văn. Đã xem ảnh gốc và crop x0–430/y330–640 với gamma1,0;0,5;0,3. Các bản tăng sáng chỉ phục vụ quan sát, không thay ảnh/tọa độ task. Bằng chứng hình giữ nội bộ tại `work/peer_review_20261208/w05_scope_gamma.png` và gói ảnh review riêng trên máy.

Một phần thân/chân nằm trong ghế quay ngược hiện ra ở vùng tối. Không định vị được mũi/mắt/tai ID1–5 đáng tin cậy, kể cả coi là occluded với sai số20px; phần tối/biên ảnh không đủ căn cứ suy vị trí đầu. Không xác nhận được >=6 khớp visible từ ảnh. Không tạo mốc đầu hoặc skeleton chỉ từ hình dáng ghế.

Guideline yêu cầu >=6 visible và >=1 mốc đầu visible **hoặc occluded**. UNCERTAIN_SCOPE chỉ dành cho ca đã có căn cứ mốc đầu nhưng <6 visible. Ca này không có căn cứ mốc đầu đủ tin cậy, nên OUT_OF_SCOPE. “Không định vị được mốc đầu” không có nghĩa không có người.

Văn giữ box person `seat=S3,age=child,belt=unknown,can_review=true`, giữ child_seat S3; không thêm skeleton w05/S3. Export pose.xml vẫn có image node w05 với đúng filename/kích thước, không xóa ảnh khỏi task. Lý do được ghi vào QC/log/báo cáo nhóm; không cố làm đủ skeleton bằng điểm suy đoán.
