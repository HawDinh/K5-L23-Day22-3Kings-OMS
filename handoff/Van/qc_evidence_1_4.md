# Bằng chứng QC câu 1–4 — Văn (Export CVAT, AI hỗ trợ; chờ review chéo)

| Ảnh chính | Person | Child seat | Căn cứ seat/age và việc chờ |
|---|---|---|---|
| w04 | b1 child S3 | b2 S3 | Trẻ ngồi ghế trẻ trái ảnh; can_review=true. Kiểm tai bị che/cờ occluded và pose. |
| w05 | b1 child S3 | b2 S3 | Trẻ nằm ngược trong ghế sơ sinh; tối, belt unknown, biên/scope chưa chắc. |
| w06 | 0 | b1 S3 trống | Ghế trẻ trống bên trái; không vẽ thêm người. |
| w13 | b1 child S3 | b2 S3 | Trẻ trong ghế sơ sinh trái; prelabel bỏ sót. b3 là túi S5. |
| w15 | b1 adult S3; b2 child S5 | b3 S5 | Hông adult trái, child phải trong ghế trẻ; bản before sửa adult sai ở S5. |
| w16 | 0 | b1 S3 trống; b2 S5 trống | Nháp bỏ person giả ở S3; cần kiểm vùng tối. |
| w18 | b1 child S3 | b2 S3; b3 S5 trống | Trẻ nằm quay ngược trong ghế S3; prelabel bỏ sót. |

OMS độc lập w08: b1 child S3, b2 child_seat S3, b3 adult S5; chưa đối chiếu với Vũ. Tất cả child trong bản before bật can_review=true. Chưa gán S1/S2 hoặc person trùng seat. Phân biệt person và child_seat cùng ghế là hợp lệ.

Đối chiếu overlay `evidence/export_before_oms_d22_waXX.jpg` với ảnh gốc. Không đưa kết quả này thành QC yes toàn nhóm khi chưa kiểm các ảnh đồng đội và các mục open trong review log.
