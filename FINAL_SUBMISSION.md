# Bộ nộp cuối OMS Day22 — 3Kings

**RELEASE_WITH_APPROVED_ROSTER_EXCEPTION**: đã tích hợp actual after của Minh, Văn và Vũ; đủ bốn XML, QC chung và báo cáo. Không có thay đổi nhãn để sửa số đếm trong proof. Không có chấm gold/accuracy/PCK.

Repo giữ nguyên `HawDinh/K5-L23-Day22-3Kings-OMS`. Tag nộp là `day22-submission`, gắn vào commit tích hợp toàn nhóm, không dùng riêng commit Vũ7797a91. Đầu vào tích hợp từ main b244cb5 và phần Minh cục bộ đã được export trước đó.

## Nội dung và kết quả

| Bộ | Ảnh OMS | Image node Pose | Box | Skeleton | ERROR | REVIEW |
|---|---:|---:|---:|---:|---:|---:|
| Before đóng băng | 20 | 8 | 41 | 9 | 0 | 9 |
| After thực xuất đã ghép | 20 | 8 | 41 | 8 | 0 | 8 |

8 REVIEW cuối đều R_PENDING từ 8 child có can_review=true, đã có bằng chứng và quyết định trong [review log](qc/review_log.csv); không tắt cờ để làm sạch cảnh báo. Toàn bộ 8 skeleton cuối đủ17 ID, IN_SCOPE và khớp person/seat. w03/S3 và w05/S3 OUT_OF_SCOPE: giữ box OMS, không skeleton cuối; image node Pose vẫn có đủ. Before có thêm R_SCOPE của snapshot trước review, không sửa hồi tố.

- [Bốn XML nộp](exports/), [manifest nguồn/đầu ra](qc/submission_sources.json).
- [QC đủ8 câu](qc/qc_form.csv), [checker before/after](qc/checker/), [kết quả kiểm cuối](qc/submission_verification.json).
- [TEAM](TEAM.md), [báo cáo nhóm](report/team/group_report.md), [Minh](report/team/2A202603129_Minh.md), [Văn](report/team/2A202603058_Van.md), [Vũ](report/team/2A202603173_Vu.md).
- [8 cặp review](handoff/GroupReview/paired_review.md), [bảng17 điểm](handoff/GroupReview/pose_targets.md).

## Ngoại lệ sĩ số và chạy lại kiểm tra

Mentor đã xác nhận giữ đúng **3 thành viên thực tế** trong TEAM.md. [Bằng chứng](docs/MENTOR_ROSTER_EXCEPTION.md). Checker gốc giữ nguyên: `python -m oms_lab verify-submission` trả exit2 do yêu cầu4–5 MSSV. Không báo lệnh mặc định là PASS.

Lệnh kiểm bộ đầy đủ với ngoại lệ đã được ghi nhận:

```powershell
python scripts/verify_3kings_submission.py
python -m pytest -q
```

Lệnh riêng trả `PASS_WITH_APPROVED_ROSTER_EXCEPTION`: kiểm đúng3 MSSV/báo cáo/bằng chứng mentor, đủ4 XML, manifest20/8, CSV, ERROR/REVIEW, scope/linkage,18hash nguồn và phép ghép không đổi nhãn. Nó gọi checker gốc nguyên trạng để ghi chính xác lỗi sĩ số, không monkeypatch hoặc sửa module của đề. Kết quả kiểm mặc định và kết quả theo ngoại lệ được tách trong JSON.

## Nguồn và checksum

Minh before là mẫu AI đã nhập trước lượt Minh rà, không phải export CVAT lịch sử. Snapshot CVAT thật trước hai sửa cuối nằm riêng tại handoff/Minh/snapshots/pre_final_review. Báo cáo công khai AI hỗ trợ và phần rà/sửa của người làm. Không suy mức cải thiện gold từ nguồn before này.

Hash tích hợp tính trên **Git blob LF**, kiểm được trên Windows/Linux. Manifest Minh dùng sha256/sha256_git_lf cho blob Git LF và giữ original_source_bytes_sha256 của byte nguồn ban đầu; khác CRLF/LF không làm đổi tọa độ/state. Before/independent của Văn/Vũ giữ nguyên theo b244cb5. Proof Vũ đính chính w08/S3=16 vàS5=14 điểm thay đổi có hiệu lực; số13/13 chỉ tái lập nếu bỏ dịch nhỏ<=0,5px, ngưỡng mà proof cũ chưa khai. Không sửa XML hoặc nhận giả tác giả đã dùng ngưỡng đó.

Gói công khai không thêm ảnh lớp, ZIP thô, prelabel gốc hoặc thông tin đăng nhập. Các báo cáo kiểm trước trong handoff là lịch sử; tệp có thẩm quyền cho lần nộp này là exports/, qc/submission_verification.json và báo cáo nhóm.
