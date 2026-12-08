# QC câu1–4 — Văn — after

Đã kiểm sau áp dụng review và export thật; reviewer thao tác: Codex theo yêu cầu Văn, theo quyết định nhóm từ gói Minh. Không phải kết quả chấm gold.

| Ảnh | Person | Child seat | Seat/age và bằng chứng |
|---|---|---|---|
| w04 | b1 child S3 | b2 S3 | Người nhỏ trong ghế trẻ trái ảnh; can_review=true. Giữ nhãn chính theo target. |
| w05 | b1 child S3 | b2 S3 | Trẻ nằm ghế quay ngược, can_review=true,belt unknown. OUT_OF_SCOPE pose không đồng nghĩa không có person. |
| w06 | 0 | b1 S3 trống | Giữ ghế trống; không thêm person. |
| w13 | b1 child S3 | b2 S3 | Can_review=true. b3 túi S5 có xmin494 sau review. |
| w15 | b1 adult S3; b2 child S5 | b3 S5 | Hông adult trái, trẻ phải trong ghế; can_review=true; child xmin596 sau sửa. |
| w16 | 0 | b1 S3 trống;b2 S5 trống | Giữ hai ghế trẻ; person sai của prelabel đã bỏ. |
| w18 | b1 child S3 | b2 S3;b3 S5 trống | Trẻ nằm ngược; can_review=true, không bỏ ghế trống S5. |

Tổng phần chính:6 person (5child,1adult),9child_seat. Không person trùng seat/không gán S1,S2; person+ghế cùng seat hợp lệ. OMS độc lập w08 vẫn2 person và1 ghế, không sửa sau đối chiếu. Năm R_PENDING ở after xác nhận các cờ review trẻ đã bật; không tắt để checker hết REVIEW.

Đối chiếu XML after và final_after_change_proof.json; ảnh gốc/overlay giữ trong gói nội bộ cục bộ. Bằng chứng scope w05 từ tài liệu GroupReview/scope_w05_S3.md trong gói Minh, không tự tạo head point để ép scope.
