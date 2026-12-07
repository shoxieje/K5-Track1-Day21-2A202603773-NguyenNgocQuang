# Nộp bài · Ngày 21

1. Từ repo lớp, chọn **Use this template → Create a new repository**. Tạo repo **Public** tên `K5-Track1-Day21-MaHocVien-HoVaTen`, viết không dấu, không cách; ví dụ `K5-Track1-Day21-2501234-NguyenVanAn`. Không có nút template thì tạo repo riêng rồi sao chép nội dung repo lớp. Clone về máy và chạy `python3 check_setup.py`.
2. Làm trên nhánh `main` của repo bạn. Không mở pull request vào repo đề bài.
3. Commit `ngay-21/3-rubric.md` **trước** khi tạo `ket-qua/v1.csv`. Giảng viên xem thứ tự commit.
4. Trước khi đẩy lần cuối:

```bash
python3 scripts/kiem_nop_bai.py
```

5. Dán link repo vào bài **Lab Submission** trên LMS trước **23:59 cùng ngày học** (giờ Việt Nam). Link có dạng `https://github.com/ten-github-cua-ban/K5-Track1-Day21-2501234-NguyenVanAn`.

| Mốc | File phải có | Chấm |
|---|---|---|
| Cuối Lab 21 | `README.md` (thông tin học viên, ba dòng trả lời sếp); `ngay-21/1-task.md`, `2-dataset.csv`, `2-dataset-review.md`, `3-rubric.md`, `4-analysis.md`, `5-decision.md`, `AI_SUPPORT_LOG.md`, `prompts/app-v1.md`, `prompts/app-v2.md`, `prompts/judge.md`; `ket-qua/v1.csv`, `ket-qua/v2.csv` | [Lab 21, 100 điểm](RUBRIC.md#lab-21-cá-nhân-100-điểm) |

Cấu trúc sau khi làm xong:

```
K5-Track1-Day21-2501234-NguyenVanAn/
├── README.md                  ← họ tên, mã HV, bài A/B/C, model, 3 dòng trả lời sếp
├── ngay-21/
│   ├── 1-task.md              ← §1
│   ├── 2-dataset.csv          ← §2, đã thêm ca mới ở Bước 5
│   ├── 2-dataset-review.md    ← §2, ca đã sửa, kết quả soát chéo
│   ├── 3-rubric.md            ← §3, commit TRƯỚC ket-qua/v1.csv
│   ├── 4-analysis.md          ← §4
│   ├── 5-decision.md          ← §5
│   ├── AI_SUPPORT_LOG.md      ← §6
│   └── prompts/app-v1.md, app-v2.md, judge.md
└── ket-qua/
    ├── v1.csv                 ← output v1 và các cột điểm
    └── v2.csv
```

Không đưa dữ liệu thật của khách hay thông tin cá nhân của người khác vào repo Public.
