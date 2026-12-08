# Bằng chứng QC cuối phần Minh

Ngày08/12/2026. Nghiệm thu phần chính theo after thực xuất từ task 39/40 sau hai sửa cuối. Các độc lập task 41/42 giữ đóng băng, được đối chiếu để ra quyết định cho task chính của chủ ảnh; không sửa hồi tố để làm hai lượt giống nhau.

OMS chính: w01 adult S3; w02 adult S5; w03 adult S3/S5; w11 adult S3/S5; w12 adult S3+itemcarton S5; w14 adult S3. Tổng8 adult+1item, không có child_seat ở6 ảnh chính. Độc lập w13 có child S3/ghế S3/túi S5; w17 có child S3/ghế S3 và ghếS5trống, tổng2 child+3ghế+1item. Cả2 child bật can_review=true.

Seat theo hông, S3 trái/S5 phải; không person trùng seat. Giữ unknown ở w03/S3,w11/S5,w12/S3 do thiếu bằng chứng ngực/dây; không suy fastened từ dây treo. Bất đồng độc lập w13/w17 đã chốt trên primary của Văn/Vũ: not_fastened, giữ snapshot độc lập Minh nguyên.

Item w12/S5 là hộp carton240×242px; túi độc lập w13/S5 329×212px; đều vượt20px, không phải bộ phận xe. Biên/cờ của after Minh đã đối chiếu, boxw11/S5 mới(552,202)-(960,640), không bật occluded chỉ do mép ảnh cắt. [Proof](final_after_change_proof.json) xác nhận mọi nhãn/điểm khác giữ nguyên.

Pose after còn w01/S3 và w03/S5, mỗi skeleton 17 ID/IN_SCOPE, khớp person OMS. w03/S3 đã bỏ khỏi task 40 sau quyết định OUT_OF_SCOPE; giữ box OMS và snapshot trước sửa. Scope cho phép mốc đầu visible hoặc occluded; w03/S3 không có cả hai vì ID1–5 outside.

Hai after thật đạt0 ERROR/0 REVIEW; hai độc lập giữ0 ERROR/2 R_PENDING ở trẻ w13/w17. Các cờ trẻ được giữ, review có lý do, không suy accuracy từ0 ERROR. [Checker](checker_final/), [manifest export](export_manifest.json). Phiếu8 câu chốt phần Minh; không chứng nhận Văn/Vũ đã áp dụng hoặc exportafter.
