# Bằng chứng QC câu 5–7 (Phần Vũ — 2A202603173, đã cập nhật theo `after/`)

Tổng hợp từ bản cuối `handoff/Vu/after/oms.xml` (7 ảnh OMS chính, 16 box) và bản đóng băng `handoff/Vu/independent/oms.xml` (2 ảnh độc lập, 5 box), đã kiểm chứng bằng `oms_lab check --fail-on-confirmed-errors` (`0 ERROR`).

## Câu 5 — Belt khớp bằng chứng nhìn thấy

- **Bản chính (`after/oms.xml`)**: cả 6 `person` trên 7 ảnh đều chốt **`belt=not_fastened`** dựa trên bằng chứng nhìn thấy vùng vai–ngực:
  - `d22_wa08.jpg`: `S3` (`child`) và `S5` (`adult`) đều lộ phần thân trên không có dây chéo vai–hông; dây đai đỏ treo dọc cột xe hai bên.
  - `d22_wa09.jpg`: `S5` (`adult`) thấy rõ vai–lưng áo tím, dây đỏ treo ở cột phải phía sau.
  - `d22_wa17.jpg`: `S3` (`child`) **đã chốt sửa từ `unknown` (ở `before`) sang `not_fastened`** (lộ rõ ngực áo xanh dương không có dây chéo, dây đỏ treo dọc cột trái).
  - `d22_wa19.jpg`: `S5` (`adult`) áo trắng yếm xanh lộ rõ không có dây chéo, dây đỏ treo phía sau cột phải (`S3` là ba lô → `item`).
  - `d22_wa20.jpg`: `S5` (`child`) áo sọc lộ rõ không có dây chéo, dây đỏ treo bên cột phải.
- **Bản độc lập (`independent/oms.xml`, giữ nguyên)**: `d22_wa11.jpg` (`S3`, `S5`) và `d22_wa15.jpg` (`S3`, `S5`) đều là `not_fastened`.

## Câu 6 — Item đủ cỡ và không phải bộ phận xe

Cả 3 `item` trong phần Vũ đều có cạnh ngắn lớn hơn ngưỡng `20 px` (`config/thresholds.yaml`) và là vật rời (không gán tựa đầu, dây đai hay tay nắm xe):
- `d22_wa10.jpg` — `item` (`seat=S3`, hộp carton): bbox `(148.9, 373.1, 402.9, 555.2)`, kích thước `254.0 × 182.1 px` (cạnh ngắn `182.1 px`), `occluded=false`.
- `d22_wa10.jpg` — `item` (`seat=S5`, ba lô tối màu): bbox `(553.9, 380.3, 758.8, 580.4)`, kích thước `204.9 × 200.1 px` (cạnh ngắn `200.1 px`), `occluded=false`.
- `d22_wa19.jpg` — `item` (`seat=S3`, ba lô đỏ): bbox `(193.0, 341.0, 379.0, 561.0)`, kích thước `186.0 × 220.0 px` (cạnh ngắn `186.0 px`), `occluded=false` (đã sửa từ nhãn sai `person` trong `prelabels_oms.xml`).

## Câu 7 — Box ôm phần nhìn thấy và cờ `occluded`

- **Chỉnh biên box trong `after/oms.xml`**:
  - `d22_wa08.jpg`: nới `person S3` từ `(108.3, 249.8, 358.7, 552.9)` sang **`(97.0, 248.0, 364.0, 562.0)`** để ôm trọn tóc, khuỷu và giày; chỉnh `child_seat S3` sang **`(135.0, 209.0, 405.0, 640.0)`**; chỉnh `person S5` sang **`(523.0, 91.0, 960.0, 640.0)`**.
- **Áp dụng quy ước `occluded` thống nhất toàn nhóm** *(không bật `occluded` chỉ vì box chạm mép ảnh hoặc vùng tối; ghế trẻ em bị trẻ ngồi lên che vẫn bật `true`)*:
  - **`occluded=true` (3 box trong `after/oms.xml`)**: chỉ 3 ghế trẻ em có trẻ ngồi che là `d22_wa08.jpg` `child_seat S3`, `d22_wa17.jpg` `child_seat S3`, và `d22_wa20.jpg` `child_seat S5`.
  - **`occluded=false` (13 box còn lại trong `after/oms.xml`)**: gồm các ghế trống chạm mép dưới (`wa07 S3`, `wa09 S3`, `wa17 S5`, `wa20 S3`), các `person` chỉ chạm mép khung hình (`wa08 S5`, `wa09 S5`, `wa19 S5`), các trẻ ngồi phía trước không bị vật che (`wa08 S3`, `wa17 S3`, `wa20 S5`), và 3 `item` (`wa10 S3/S5`, `wa19 S3`).
- *(Lưu ý: `independent/oms.xml` giữ nguyên trạng thái đóng băng từ trước khi thống nhất quy ước mới cho `after/`, không chỉnh sửa lại).*
