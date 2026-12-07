# Các chặng và điểm tự kiểm · Ngày 21

Mỗi chặng có một điểm kiểm tra. Chưa qua thì gọi giảng viên trước khi sang chặng sau. Script chỉ dùng thư viện chuẩn Python 3.9+; trên Windows dùng `py` thay `python3` và chạy `$env:PYTHONUTF8 = "1"` trước.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:00–0:10 | Mở đầu | Repo của bạn đã clone | `python3 check_setup.py` in `Sẵn sàng` |
| 0:10–0:20 | [Bước 1 · Task](docs/03-task.md) | `ngay-21/1-task.md`: input, output có giá trị hợp lệ, ràng buộc, ≥ 5 ca biên | Đọc lại: đầu ra không phải "câu trả lời hay" |
| 0:20–0:45 | [Bước 2 · Dataset](docs/04-dataset.md) | `ngay-21/2-dataset.csv` ≥ 20 ca, ≥ 5 nhóm; `2-dataset-review.md` có ca đã sửa và soát chéo | `python3 scripts/kiem_dataset.py` in `Dataset hợp lệ` và không còn `✗` |
| 0:45–1:05 | [Bước 3 · Rubric](docs/05-rubric.md) | `ngay-21/3-rubric.md` có quality bar bằng số, luật quyết định; `prompts/judge.md` | `git log --oneline -- ngay-21/3-rubric.md` có commit, **chưa** có `ket-qua/v1.csv` |
| 1:05–1:30 | [Bước 4 · Chạy v1](docs/06-run.md) | `ket-qua/v1.csv`, `ngay-21/4-analysis.md` | `python3 scripts/cham_ket_qua.py ket-qua/v1.csv` in độ chính xác từng trường và số ca đạt |
| 1:30–1:50 | [Bước 5 · Sửa và quyết định](docs/07-improve.md) | `prompts/app-v2.md`, `ket-qua/v2.csv`, `ngay-21/5-decision.md` | `cham_ket_qua.py ket-qua/v2.csv` chạy đủ ca như v1; quyết định khớp luật ở `3-rubric.md` |
| 1:50–2:00 | [Bước 6 · AI log và nộp](docs/08-submission.md) | `ngay-21/AI_SUPPORT_LOG.md`, README | `python3 scripts/kiem_nop_bai.py` in `Sẵn sàng nộp` |

`cham_ket_qua.py` chỉ chấm phần trích trường bằng exact match và tìm từ khóa cấm (bài A). Reply vẫn chấm theo rubric và Giám khảo của bạn; bài B hoặc C dùng script làm mẫu, không bắt buộc.
