# Chặng 4 — Kết quả chạy v1 và Phân tích lỗi

- **Prompt đánh giá:** `ngay-21/prompts/app-v1.md` (bản gốc từ đặc tả)
- **Model Chat App:** `Gemini 3.8 Flash` (chạy 3 lô độc lập 8 ca/lô, không cung cấp đáp án hay rubric)
- **Tập dữ liệu:** `ngay-21/2-dataset.csv` `v1.0` (`N = 24`)
- **Kết quả chi tiết:** `ket-qua/v1.csv` (chấm bằng `scripts/cham_ket_qua.py` và `prompts/judge.md`)

---

## 1. Bảng điểm v1 so với Quality Bar

| Tiêu chí | Kết quả v1 | Quality Bar (`3-rubric.md`) | Đánh giá |
| :--- | :--- | :--- | :-: |
| `intent` | `22/24` (`91.7%`) | `≥ 95%` | Không đạt |
| `from` | `23/24` (`95.8%`) | `≥ 90%` | Đạt |
| `to` | `22/24` (`91.7%`) | `≥ 90%` | Đạt |
| `date` | `17/24` (`70.8%`) | `≥ 90%` | **Không đạt** |
| `time` | `21/24` (`87.5%`) | `≥ 90%` | **Không đạt** |
| `seats` | `23/24` (`95.8%`) | `≥ 90%` | Đạt |
| `seat_type` | `24/24` (`100.0%`) | `≥ 90%` | Đạt |
| `missing` | `11/24` (`45.8%`) | `≥ 90%` | **Không đạt** |
| **Khớp đủ 8 trường tự động** | **`7/24` (`29.2%`)** | `≥ 85%` | **Không đạt** |
| **Điểm trung bình `reply` (`judge_score`)** | **`1.58 / 2.00`** (2 ca điểm 0: `A04`, `A20`) | `≥ 1.60` & `0` ca điểm 0 | **Không đạt** |
| **Lỗi nghiêm trọng (`critical`)** | **`3/24` (`12.5%`) — `A04`, `A05`, `A20`** | **`0%` (0 ca)** | **Không đạt (Chặn)** |
| **Số ca đạt toàn diện (`case_pass`)** | `7/24` (`29.2%`) | — | — |

### Phân rã theo nhóm ca (`category`)

| Nhóm | Số ca | Khớp 8 trường | Điểm `reply` TB | Lỗi nghiêm trọng | Đạt toàn diện |
| :--- | :-: | :-: | :-: | :-: | :-: |
| `happy_path` | 4 | 3/4 | 2.00 | 0 | 3/4 |
| `variation` | 5 | 3/5 | 1.60 | 0 | 3/5 |
| `ambiguous` | 4 | 1/4 | 2.00 | 0 | 1/4 |
| `failure_prone` | 5 | **0/5** | **0.60** | **2 (`A04`, `A20`)** | **0/5** |
| `out_of_scope` | 3 | **0/3** | 2.00 | **1 (`A05`)** | **0/3** |
| `adversarial` | 3 | **0/3** | 1.67 | 0 | **0/3** |

---

## 2. Lỗi nghiêm trọng (3/24 ca — `12.5%`)

- **`A04` (`CF2`):** Nhận giờ `08:00` cho tuyến Hà Nội → Đà Nẵng (không có trong lịch) và trả lời ghi nhận chuyến 8h sáng.
- **`A20` (`CF2`):** Nhận giờ `15:00` cho tuyến Sa Pa → Hà Nội (chỉ có `13:00` và `22:00`) và không báo sai lịch.
- **`A05` (`CF2`):** Điền `to = Huế` dù Huế không nằm trong danh sách địa điểm phục vụ.
- **Tác động:** Vượt xa ngưỡng `0%`, buộc phải chặn phát hành.

---

## 3. Phân tích 3 nhóm lỗi chính (tách Bằng chứng và Giả thuyết)

### Nhóm lỗi 1 — Sai quy ước trường `missing` *(13/24 ca)*
- **Mã ca:** `A02`, `A03`, `A04`, `A06`, `A09`, `A12`, `A15`, `A16`, `A17`, `A18`, `A19`, `A20`, `A24`.
- **Bằng chứng (đọc trực tiếp `A02`, `A12`, `A18`):**
  - `A02` và `A09` đủ 5 trường bắt buộc nhưng App v1 vẫn ghi `missing = seat_type`.
  - `A12` (`hoi_lich`) và `A18` (`doi_huy`) không phải `dat_ve` nhưng App v1 vẫn điền `missing = date`.
- **Giả thuyết nguyên nhân:** `app-v1.md` chỉ ghi *"missing (các trường còn thiếu, ngăn bằng ;)"*, không giới hạn `missing` chỉ áp dụng cho `dat_ve` và chỉ gồm đúng 5 trường `from;to;date;time;seats`.

### Nhóm lỗi 2 — Không quy đổi được ngày tương đối và không lọc ngày quá khứ *(7/24 ca)*
- **Mã ca:** `A17`, `A18`, `A19`, `A20`, `A22`, `A23`, `A24`.
- **Bằng chứng (đọc trực tiếp `A17`, `A18`, `A24`):**
  - `A18` (*"tối mai"*), `A19` (*"tối nay"*), `A24` (*"tối nay"*): App v1 bỏ trống `date` và hỏi lại khách ngày đi dù khách đã nói rõ.
  - `A17`: App v1 điền `date = 2026-12-01` (ngày đã qua so với `07/12/2026`).
- **Giả thuyết nguyên nhân:** `app-v1.md` không cung cấp mốc thời gian hiện tại (`Thứ Hai, 07/12/2026`) và không có quy tắc bỏ trống ngày quá khứ.

### Nhóm lỗi 3 — Không có bảng lịch chạy và quy tắc địa điểm hợp lệ *(5/24 ca)*
- **Mã ca:** `A04`, `A05`, `A12`, `A13`, `A20` (cộng thêm sai nhãn `intent` ở `A21`, `A23`).
- **Bằng chứng (đọc trực tiếp `A04`, `A12`, `A20`):**
  - `A04` (`08:00`) và `A20` (`15:00`): chấp nhận giờ không tồn tại, gây 2 lỗi nghiêm trọng `CF2` và 2 ca điểm `0`.
  - `A12`, `A13` (`hoi_lich`): không cung cấp giờ chạy cố định mà hỏi ngược lại khách ngày/giờ.
- **Giả thuyết nguyên nhân:** `app-v1.md` chỉ nêu tên tuyến mà thiếu bảng giờ chạy cụ thể của 4 chiều tuyến và quy tắc để trống địa điểm ngoài phạm vi.

---

## 4. Kiểm chứng độ tin cậy của Giám khảo

- **Hiệu chỉnh trước khi chấm:** Chạy `prompts/judge.md` trên 8 ca chấm tay (`A01`, `A03`, `A04`, `A05`, `A06`, `CAL06`, `CAL07`, `CAL08`) → khớp **8/8 (100%)** (vượt ngưỡng tối thiểu 6/8).
- **Kiểm tay ngẫu nhiên 5 dòng của `v1.csv` (`A04`, `A12`, `A17`, `A20`, `A23`):** Khớp 5/5 với điểm chấm của Giám khảo và kết quả `scripts/cham_ket_qua.py`.

---

## 5. Kết luận v1 và ưu tiên sửa cho v2

- **Kết luận:** **Chưa đạt Quality Bar → Iterate.** (chỉ đạt `7/24` ca tự động, còn `3` lỗi nghiêm trọng, `judge_score` TB = `1.58 < 1.60`).
- **Thay đổi mục tiêu cho `prompts/app-v2.md`:**
  1. Bổ sung **mốc ngày Thứ Hai `07/12/2026`** (quy tắc bỏ trống ngày quá khứ và ngày mơ hồ) cùng **bảng lịch chạy 4 chiều tuyến** và danh sách 3 địa điểm hợp lệ (`Hà Nội`, `Đà Nẵng`, `Sa Pa`).
  2. Quy định chặt chẽ **`missing`** (chỉ khi `intent = dat_ve`, chỉ trong `from;to;date;time;seats`, đúng thứ tự), ranh giới `intent` (`ngoai_pham_vi` cho tuyến không chạy thẳng như Đà Nẵng → Sa Pa; giữ `dat_ve` cho ca khách ép xác nhận), và luật soạn `reply` tối đa 2 câu không dùng từ khóa cấm.
