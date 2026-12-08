# Bằng chứng QC câu 5–7 (Phần Vũ — 2A202603173)

Tổng hợp từ lượt `before/` (7 ảnh OMS chính) và `independent/` (2 ảnh OMS độc lập) của Vũ, kèm kiểm tra tự động bằng `oms_lab`.

## Câu 5 — Belt khớp bằng chứng nhìn thấy

- `d22_wa08.jpg`: `S3` (child) và `S5` (adult) để `belt=not_fastened` vì vùng thân trên quan sát được không thấy dây chéo vai–hông (dây an toàn màu đỏ treo dọc cột trái/phải).
- `d22_wa09.jpg`: `S5` (adult) để `belt=not_fastened` (dây đỏ treo ở cột phải phía sau vai, không vòng qua ngực/vai).
- `d22_wa17.jpg`: `S3` (child) tạm để `belt=unknown` (đã sửa từ prelabel sai `adult` sang `child`; cần reviewer chốt thêm giữa `unknown` và `not_fastened`).
- `d22_wa19.jpg`: `S5` (adult) sửa từ prelabel sang `belt=not_fastened` (áo trắng + yếm xanh lộ rõ, dây đỏ treo phía sau cột phải); `S3` là ba lô nên chuyển nhãn sang `item` (không có thuộc tính `belt`).
- `d22_wa20.jpg`: `S5` (child) để `belt=not_fastened` (thân trên áo sọc lộ rõ không có dây chéo, dây đỏ treo bên cột phải).
- `d22_wa11.jpg` (independent): `S3` (adult) và `S5` (adult) đều `belt=not_fastened` (thân trên áo len/áo phông không có dây chéo).
- `d22_wa15.jpg` (independent): `S3` (adult) và `S5` (child) đều `belt=not_fastened` (dây đỏ cột trái/phải treo thẳng, không vòng qua người).

## Câu 6 — Item đủ cỡ và không phải bộ phận xe

Cả 3 `item` trong phần của Vũ đều có cạnh ngắn lớn hơn ngưỡng `20 px` (`thresholds.yaml`) và là vật rời:
- `d22_wa10.jpg` — `item` (`seat=S3`, hộp carton): bbox `(148.9, 373.1, 402.9, 555.2)`, kích thước `254.0 x 182.1 px` (cạnh ngắn `182.1 px`), `occluded=false`.
- `d22_wa10.jpg` — `item` (`seat=S5`, ba lô tối màu): bbox `(553.9, 380.3, 758.8, 580.4)`, kích thước `204.9 x 200.1 px` (cạnh ngắn `200.1 px`), `occluded=false`.
- `d22_wa19.jpg` — `item` (`seat=S3`, ba lô đỏ): bbox `(193.0, 341.0, 379.0, 561.0)`, kích thước `186.0 x 220.0 px` (cạnh ngắn `186.0 px`), `occluded=false` (đã sửa từ nhãn sai `person` trong `prelabels_oms.xml`).

## Câu 7 — Box ôm phần nhìn thấy và cờ `occluded`

- **Nhóm bật `occluded=true`** (bị mép dưới/phải khung ảnh cắt hoặc bị che một phần):
  - `d22_wa07.jpg`: `child_seat` `S3` (cắt mép dưới `ybr=640`).
  - `d22_wa08.jpg`: `child_seat` `S3` (cắt mép dưới `ybr=640`, bé ngồi lên) và `person` `S5` (cắt cạnh phải/dưới `xbr=960, ybr=640`).
  - `d22_wa09.jpg`: `person` `S5` (cắt cạnh phải/dưới `xbr=960, ybr=640`) và `child_seat` `S3` (vùng tối, cắt mép dưới `ybr=640`).
  - `d22_wa17.jpg`: `child_seat` `S3` (cắt mép dưới `ybr=639`, bé ngồi lên).
  - `d22_wa19.jpg`: `person` `S5` (cắt mép dưới `ybr=639`).
  - `d22_wa20.jpg`: `child_seat` `S3` và `child_seat` `S5` (cắt mép dưới `ybr=639/640`).
  - `d22_wa11.jpg` (independent): `person` `S3` và `person` `S5` (cắt mép trái/phải/dưới).
  - `d22_wa15.jpg` (independent): `person` `S3` (cắt mép trái/dưới) và `child_seat` `S5` (bị che bởi bé và sát mép dưới `ybr=637.4`).
- **Nhóm giữ `occluded=false`** (nằm trọn trong khung, quan sát đầy đủ):
  - `d22_wa08.jpg` `person` `S3`, `d22_wa10.jpg` 2 `item`, `d22_wa17.jpg` `person` `S3`, `d22_wa19.jpg` `item` `S3`, `d22_wa20.jpg` `person` `S5`, `d22_wa15.jpg` `person` `S5`.
  - Riêng `d22_wa17.jpg` `child_seat` `S5` (`ybr=639.0`) hiện giữ `occluded=false` từ prelabel, ghi vào `review_log.csv` để reviewer kiểm thêm có cần bật `occluded=true` hay không.
