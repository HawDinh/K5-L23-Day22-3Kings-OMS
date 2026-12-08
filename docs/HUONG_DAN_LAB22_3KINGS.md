# Lab22 — Hướng dẫn thực hiện cho nhóm 3Kings (L2)

**Bộ cuối đã tích hợp:** xem [FINAL_SUBMISSION.md](../FINAL_SUBMISSION.md). Dùng `python scripts/verify_3kings_submission.py` để kiểm nội dung với ngoại lệmentor, checker gốc vẫn giữ nguyên. Giữ đúng tên repo K5-L23-Day22-3Kings-OMS theo yêu cầu Minh; không đổi theo tên mẫu cũ.

Minh `2A202603129` là trưởng nhóm; Văn `2A202603058`, Vũ `2A202603173` là thành viên. Dùng gói `class-a-student.zip`, ảnh gốc `d22_wa01.jpg`–`d22_wa20.jpg`. Trong tài liệu, `w08` nghĩa là `d22_wa08.jpg`.

## 1. Đọc trước khi bắt đầu

- Đề và checker yêu cầu nhóm **4–5 người**, trong khi nhóm hiện có **3 người**. Minh cần hỏi Coach cách nộp hợp lệ cho 3 người. Checker gốc sẽ từ chối danh sách 3 MSSV, kể cả khi nhãn đầy đủ. Giữ nguyên checker, không thêm người giả.
- Người dùng chọn **CVAT cá nhân local**. Mỗi người có thể tạo task trên máy riêng từ gói riêng, không cần dùng chung tài khoản hay đợi Minh tạo task. Hướng dẫn chính thức đề nghị CVAT lớp cấp; Minh cần báo Coach nếu lớp yêu cầu dùng đúng workspace đó.
- Repo hiện có tên `K5-L23-Day22-3Kings-OMS`; quy ước nộp L2 là **`K5-L2-DAY22-3Kings-OMS`**. Minh đổi tên fork trên GitHub trước khi nộp, rồi cập nhật origin và URL trong TEAM.md. Chưa đổi tên remote trong bước setup.
- Nhãn phải do nhóm nhìn ảnh và gán. Gói bàn giao chỉ có dữ liệu, prelabel có lỗi và tài liệu; chưa có kết quả nhãn/QC được xác nhận.

## 2. Phân công độc lập

| Người | OMS chính (vẽ/sửa box) | Pose chính | OMS gán độc lập từ ảnh trống | Pose gán độc lập |
|---|---|---|---|---|
| Minh | w01,w02,w03,w11,w12,w14 (6 ảnh) | w01,w03 (2) | w13,w17 | w08 |
| Văn | w04,w05,w06,w13,w15,w16,w18 (7 ảnh) | w04,w05,w13 (3) | w08 | w20 |
| Vũ | w07,w08,w09,w10,w17,w19,w20 (7 ảnh) | w08,w09,w20 (3) | w11,w15 | w13 |

Minh nhận ít ảnh chính hơn để tổng hợp. Văn tập hợp bằng chứng QC người/ghế/tuổi (câu 1–4); Vũ tập hợp belt/item/box (câu 5–7); Minh kiểm export (câu 8), ghép XML, chạy checker, viết báo cáo nhóm và nộp. Mỗi người vẫn kiểm đủ 8 câu trên phần mình, ghi `qc_local.csv`, `review_log.csv` riêng và viết báo cáo cá nhân.

**Ranh giới công việc:** mỗi ảnh chính có đúng một chủ sở hữu; chủ ảnh làm cả box và pose nên tự xác định seat từ ảnh, không phải chờ người khác gửi box. Không cùng sửa một task/file, không cùng sửa QC chung. Lượt độc lập làm trong task riêng từ ảnh trống, không nhập prelabel, không xem nhãn chính trước khi cả hai lượt đã export. Chỉ gộp và đối chiếu khi hoàn tất; khâu này cần chờ đủ sản phẩm theo yêu cầu đề.

Các lượt độc lập bao phủ đúng 5 ảnh OMS và 3 ảnh pose đề yêu cầu. Khi cả hai bản đã đóng băng, giao người thứ ba chốt:

| Loại và ảnh | Chủ ảnh | Người gán độc lập | Người đối chiếu/chốt |
|---|---|---|---|
| OMS w08 | Vũ | Văn | Minh |
| OMS w11 | Minh | Vũ | Văn |
| OMS w13 | Văn | Minh | Vũ |
| OMS w15 | Văn | Vũ | Minh |
| OMS w17 | Vũ | Minh | Văn |
| Pose w08 | Vũ | Minh | Văn |
| Pose w13 | Văn | Vũ | Minh |
| Pose w20 | Vũ | Văn | Minh |

Reviewer chốt bằng cách đối chiếu **ảnh gốc**, ghi bất đồng/lý do; chủ ảnh sửa task chính của mình rồi export `after`. Không chép đè lượt độc lập vào `before`, không lấy đa số làm đáp án tự động.

## 3. Những gì đã chuẩn bị trên máy Minh

- Repo: `C:\VinUni\lab22\K5-L23-Day22-3Kings-OMS`.
- Python riêng: `.venv\Scripts\python.exe`. Dùng trực tiếp, không cần sửa ExecutionPolicy.
- CVAT trên máy Minh: **http://localhost:8090**. Khi setup ngày 08/12/2026, giao diện trả HTTP 200 và API `/api/server/about` trả phiên bản 2.81.0. Chưa kiểm đăng nhập, tạo task, import/export trong giao diện.
- Gói lớp giải nén ngoài repo: `C:\VinUni\lab22\class-a-student`.
- Bộ bàn giao riêng: `C:\VinUni\lab22\Lab22_3Kings_BanGiao`, gồm `Minh_2A202603129`, `Van_2A202603058`, `Vu_2A202603173`.
- Mỗi thư mục có `BAT_DAU.md`, ảnh chính, ảnh độc lập, label JSON, prelabel riêng cho OMS chính, 4 ảnh calibration, `docs/` chứa hướng dẫn, giấy phép và mẫu ghi nhận.
- Đã tạo báo cáo cá nhân theo MSSV và TEAM.md. Các mẫu chưa chứng nhận hoàn thành nhãn hay QC.

Minh bàn giao cho Văn/Vũ đúng ZIP riêng qua kênh nội bộ được lớp cho phép. Các ZIP nằm **ngoài repo**, không đẩy ảnh hay prelabel lên fork public. Không cần gửi nhãn chính của người khác khi đang gán độc lập.

## 4. Chuẩn bị CVAT và thống nhất nhãn (0–40 phút)

1. Minh mở **http://localhost:8090**; Văn/Vũ mở CVAT local của từng người. Thử đăng nhập, tạo một task, sửa shape và export được trước khi làm thật. `localhost` trên máy Minh không phải máy của Văn/Vũ; mỗi người dùng CVAT local của họ hoặc workspace lớp cấp. Không cần công khai CVAT ra Internet.
2. Cùng xem 4 ảnh `calibration/d22_c01.jpg`–`d22_c04.jpg` và đọc [GUIDELINE.md](GUIDELINE.md). Ghi quy ước nội bộ, không nộp nhãn calibration.
3. Seat: S3 trái ảnh, S4 giữa, S5 phải ảnh, dựa vào hông đặt trên ghế. S1/S2 không thấy trên camera này. Đừng suy seat từ tâm box.
4. `person`: seat, age, belt, can_review; `child_seat`: seat; `item`: seat/floor/other. Ghế trẻ trống vẫn vẽ. Box ôm phần nhìn thấy, gán cờ occluded đúng. Trẻ có căn cứ thì `age=child`, bật `can_review`.
5. Belt chỉ `fastened` khi thấy dây chéo vai–hông; vùng quan sát được không thấy dây thì `not_fastened`; thiếu căn cứ thì `unknown`.

## 5. Mỗi người tạo 4 task riêng (40–60 phút)

Mỗi người tạo **2 task chính + 2 task độc lập**. Tổng cộng 12 task nhỏ cho nhóm. Đây là cách chia khác gợi ý 2 task chung trong đề, nhằm làm trên CVAT riêng và ghép XML sau; tên ảnh, nhãn, phạm vi bài nộp và yêu cầu review vẫn giữ nguyên. Nếu Coach bắt buộc đúng 2 task, cần chuyển kế hoạch sang workspace chung trước khi gán.

| Tên task, thay `<Ten>` bằng Minh/Van/Vu | Chọn ảnh từ gói cá nhân | Labels → Raw | Nhập annotation |
|---|---|---|---|
| `L2-Day22-3Kings-<Ten>-Primary-OMS` | `primary/oms/images/` | `labels/cvat_oms_labels.json` | `primary/oms/prelabels_oms.xml`, CVAT 1.1 |
| `L2-Day22-3Kings-<Ten>-Primary-Pose` | `primary/pose/images/` | `labels/cvat_pose_labels.json` | Không nhập |
| `L2-Day22-3Kings-<Ten>-Independent-OMS` | `independent/oms/images/` | `labels/cvat_oms_labels.json` | Không nhập |
| `L2-Day22-3Kings-<Ten>-Independent-Pose` | `independent/pose/images/` | `labels/cvat_pose_labels.json` | Không nhập |

Ở màn hình tạo task, dán JSON tương ứng trong **Labels → Raw** trước khi Create. Chỉ chọn JPEG trực tiếp trong thư mục images của task đó, giữ tên và kích thước gốc. Có thể đặt Segment size = 100, Overlap = 0 để mỗi task nhỏ có một job; nếu phiên bản local dùng mặc định thì vẫn chỉ người sở hữu đó sửa các job bên trong.

Sau khi tạo OMS chính, **Actions → Upload annotations → CVAT 1.1** và chọn prelabel riêng. Mở một ảnh w11 trở lên thuộc mình để kiểm box/thuộc tính đã vào đúng ảnh. Không nhập `work_noisy.xml` đầy đủ 10 ảnh vào task chia nhỏ. Các ảnh w01–w10 trong prelabel riêng là ảnh trống để tự vẽ; w11–w20 chứa lỗi cố ý để sửa.

Nếu menu CVAT local có tên khác, tìm thao tác tương đương ở cấp **task**, không export riêng một job. Chưa xác minh thao tác UI của phiên bản CVAT trên máy.

## 6. Gán và đóng băng before (60–170 phút, cả ba làm song song)

1. Tự làm lượt chính và lượt độc lập theo bảng, không mở nhãn của người khác. Có thể tự chọn làm lượt nào trước.
2. Pose chỉ trên ảnh được phân công: mỗi người đủ scope có skeleton `person`, thuộc tính `seat` khớp OMS của người đó. Scope: ít nhất 6/17 điểm visible và ít nhất một mốc đầu 1–5 visible hoặc occluded. Có đầu nhưng dưới 6 visible: ghi `UNCERTAIN_SCOPE` và bằng chứng để review, giữ box OMS.
3. Pose đủ ID 1–17: 1 mũi; 2/3 mắt; 4/5 tai; 6/7 vai; 8/9 khuỷu; 10/11 cổ tay; 12/13 hông; 14/15 gối; 16/17 cổ chân. ID chẵn là bên **phải ảnh**, ID lẻ từ 3 là bên **trái ảnh**. Không dùng trái/phải giải phẫu hoặc COCO 0-based.
4. Điểm visible khi thấy; occluded khi còn căn cứ; outside khi ngoài ảnh hoặc không suy được. Không đặt điểm không biết tại (0,0) rồi để visible.
5. Save rồi **Actions → Export task dataset → CVAT for images 1.1**, tắt Save images. Giải nén, lấy `annotations.xml` và đổi tên. Hai task chính lưu thành `handoff/before/oms.xml`, `handoff/before/pose.xml`; hai task độc lập lưu trong `handoff/independent/` với hai tên tương tự.
6. Giữ nguyên các bản before và independent. Chỉ sau khi cả hai lượt đã export mới mở đối chiếu. Mỗi người điền bằng chứng thực tế vào `handoff/qc_local.csv` và ghi các vấn đề trong `handoff/review_log.csv`.

Minh nhận sản phẩm vào repo theo cây sau; **không** đặt lượt độc lập cạnh XML chính trong thư mục dùng để normalize, vì sẽ đếm đôi nhãn.

```text
work/handoff/
  Minh/before/{oms.xml,pose.xml}
  Minh/after/{oms.xml,pose.xml}
  Minh/independent/{oms.xml,pose.xml}
  Van/before/{oms.xml,pose.xml}
  Van/after/{oms.xml,pose.xml}
  Van/independent/{oms.xml,pose.xml}
  Vu/before/{oms.xml,pose.xml}
  Vu/after/{oms.xml,pose.xml}
  Vu/independent/{oms.xml,pose.xml}
```

## 7. Đối chiếu và export after (170–220 phút)

Reviewer dùng bảng phân công ở mục 2 để so hai lượt với ảnh gốc, ghi tên ảnh, loại nhãn, ID/seat, bất đồng và lý do chốt. Chủ ảnh sửa task chính sau review rồi xuất vào `handoff/after/`. Những ảnh khác cũng cần tự kiểm toàn bộ người, ghế, item và pose; checker không phát hiện được mọi người bị bỏ sót.

Văn gửi bằng chứng câu QC 1–4, Vũ gửi câu 5–7, Minh kiểm câu 8. Minh tổng hợp đủ 8 dòng vào `qc/qc_form.csv`, giữ đúng header; answer dùng yes/no/N/A, có evidence và reviewer. Hợp nhất review log thủ công vào `qc/review_log.csv`, giữ một header, không ghi đè file của nhau. Status chỉ dùng open/confirmed/ignored/fixed. Không đánh yes nếu chưa đối chiếu.

## 8. Minh ghép XML và chạy checker (220–250 phút hoặc lâu hơn tùy thực tế)

Mở PowerShell tại repo:

```powershell
Set-Location 'C:\VinUni\lab22\K5-L23-Day22-3Kings-OMS'
$labPython = '.\.venv\Scripts\python.exe'
& $labPython scripts/team22.py merge --stage before
& $labPython scripts/team22.py merge --stage after
& $labPython -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
& $labPython -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
& $labPython -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
& $labPython -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
& $labPython -m oms_lab compare --before reports/before --after reports/after --out reports/compare
```

`team22.py merge` chỉ đọc XML chính của từng người, kiểm tên/kích thước, ghép theo tên ảnh và đánh lại image id; giữ nguyên shape/tọa độ/thuộc tính, bỏ metadata. Kết quả mỗi stage là OMS 20 ảnh và Pose 8 ảnh. Nó không tự quyết định nhãn đúng, không kiểm đầy đủ scope, và không tự lấy lượt độc lập làm đáp án. Script từ chối ghi đè snapshot đã tồn tại. Nếu cần export lại after, lưu snapshot cũ sang thư mục riêng ngoài exports trước rồi chạy lại; before giữ nguyên.

Nếu sau sửa vẫn có ERROR, mở `reports/after/issues.csv`, giao lại đúng chủ ảnh để sửa và export. REVIEW cần đối chiếu và ghi lý do; `R_CHILD_REVIEW_FLAG` cần kiểm tuổi/can_review. Không suy tỷ lệ chính xác hay Release chỉ từ số ERROR bằng 0, vì nhóm không có gold.

## 9. Báo cáo và nộp

1. Mỗi thành viên hoàn thiện `report/team/<MSSV>_<Ten>.md` bằng đóng góp và bằng chứng thật. Minh điền đủ bốn mục của `report/team/group_report.md`, liên kết before/after, QC và review, ghi ca khó và quyết định có căn cứ.
2. Sau khi có đủ bốn XML, chạy:

```powershell
& $labPython -m oms_lab strip-metadata
& $labPython -m oms_lab verify-submission
git status --short
```

**Cập nhật theo xác nhận mentor:** nhóm3người đã được chấp nhận, giữ đúng3thành viên thực tế trong TEAM.md. [Bằng chứng ngoại lệ](MENTOR_ROSTER_EXCEPTION.md). Checker gốc vẫn có điều kiện4–5; ghi lỗi mặc định riêng cùng ngoại lệ đã chấp nhận, không cần xin lại, không thêm người giả hoặc đổi checker để báo PASS. Chưa đủ XML/QC/review vẫn phải hoàn thiện theo yêu cầu thực tế.

3. Xác nhận tên fork L2 và URL. Nếu đã đổi tên fork thành `K5-L2-DAY22-3Kings-OMS`, mới chạy `git remote set-url origin https://github.com/HawDinh/K5-L2-DAY22-3Kings-OMS.git` và cập nhật TEAM.md.
4. Kiểm tra `git var GIT_AUTHOR_IDENT`. Chỉ stage TEAM.md, 4 XML, `qc/pack_manifest.jsonl`, 2 CSV, báo cáo, hướng dẫn và công cụ nếu nộp kèm. Không dùng `git add -f` để thêm JPEG/prelabel/ZIP. Kiểm `git diff --cached --name-only` trước commit.
5. Khi hoàn tất kiểm tra và giải quyết ngoại lệ nhóm với Coach, commit/push, tạo tag `day22-submission` theo [SUBMISSION.md](../SUBMISSION.md). Mở fork public ở cửa sổ riêng tư kiểm đủ file/tag. Mỗi thành viên tự nộp cùng URL bằng tài khoản LMS cá nhân, theo hạn LMS.

## 10. Chạy lại setup trên máy khác

Không cần chạy lại trên máy Minh đã setup. Văn/Vũ chỉ cần gói ảnh nếu dùng CVAT local riêng. Nếu muốn chạy checker trên máy riêng, clone repo rồi:

```powershell
python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
& .\.venv\Scripts\python.exe -m oms_lab install-pack --pack 'DUONG_DAN_GOI_CLASS_A_DA_GIAI_NEN'
& .\.venv\Scripts\python.exe -m pytest -q
& .\.venv\Scripts\python.exe -m oms_lab preflight --config config/lab.yaml
```

Cần gói class-a đầy đủ để chạy install-pack; gói cá nhân chỉ đủ làm annotation phần mình. Có thể tái tạo bộ bàn giao vào thư mục mới bằng `& .\.venv\Scripts\python.exe scripts/team22.py prepare --out 'C:\VinUni\lab22\Lab22_3Kings_BanGiao_Moi'`.

## Nguồn và công cụ hỗ trợ

Yêu cầu lấy từ STUDENT_LAB.md, SUBMISSION.md, RULES.md, RUBRIC.md và docs/GUIDELINE.md trong repo. Codex hỗ trợ đọc đề, setup Python, tạo kế hoạch chia việc, công cụ chia ảnh/ghép XML và mẫu báo cáo. Thành viên tự gán nhãn, đối chiếu ảnh, điền QC và chịu trách nhiệm kết luận.
