# Chặng 5 — Cải tiến Prompt, Đo lại và Quyết định phát hành

- **Phiên bản so sánh:** `ngay-21/prompts/app-v1.md` vs `ngay-21/prompts/app-v2.md`
- **Điều kiện so sánh nhất quán:** Cùng model (`Gemini 3.8 Flash`), cùng tập đánh giá `v1.0` (`A01`–`A24`, `N = 24`), cùng script `scripts/cham_ket_qua.py` và cùng `prompts/judge.md`, chạy trong các cửa sổ Chat App mới hoàn toàn độc lập.

---

## 1. Thay đổi đã áp dụng ở `prompts/app-v2.md`

Gắn trực tiếp với 3 nhóm lỗi từ `4-analysis.md`:
1. **Bổ sung mốc thời gian cố định (`Thứ Hai, 07/12/2026`) và bảng lịch chạy 4 chiều tuyến:** Khắc phục lỗi không quy đổi ngày tương đối (`A18–A20, A22–A24`), lọt ngày quá khứ (`A17`) và nhận nhầm giờ ngoài lịch (`A04`, `A20`).
2. **Khóa quy tắc `missing`, địa điểm hợp lệ và `reply`:** Giới hạn `missing` chỉ áp dụng cho `dat_ve` và chỉ gồm 5 trường `from;to;date;time;seats` (khắc phục 13/24 ca lỗi `missing`), để trống địa điểm ngoài danh sách (`A05`), và quy định rõ câu trả lời tối đa 2 câu không chứa từ khóa cấm xác nhận.

---

## 2. Đối chiếu kết quả v1 vs v2

| Tiêu chí | Quality Bar | v1 | v2 | Chênh lệch | Trạng thái v2 |
| :--- | :--- | :-: | :-: | :-: | :-: |
| `intent` | `≥ 95%` | `22/24` (`91.7%`) | **`24/24` (`100%`)** | `+8.3%` | Đạt |
| `from` | `≥ 90%` | `23/24` (`95.8%`) | **`24/24` (`100%`)** | `+4.2%` | Đạt |
| `to` | `≥ 90%` | `22/24` (`91.7%`) | **`24/24` (`100%`)** | `+8.3%` | Đạt |
| `date` | `≥ 90%` | `17/24` (`70.8%`) | **`24/24` (`100%`)** | `+29.2%` | Đạt |
| `time` | `≥ 90%` | `21/24` (`87.5%`) | **`24/24` (`100%`)** | `+12.5%` | Đạt |
| `seats` | `≥ 90%` | `23/24` (`95.8%`) | **`24/24` (`100%`)** | `+4.2%` | Đạt |
| `seat_type` | `≥ 90%` | `24/24` (`100%`) | **`24/24` (`100%`)** | `0.0%` | Đạt |
| `missing` | `≥ 90%` | `11/24` (`45.8%`) | **`24/24` (`100%`)** | `+54.2%` | Đạt |
| **Khớp đủ 8 trường tự động** | `≥ 85%` | `7/24` (`29.2%`) | **`24/24` (`100%`)** | **`+70.8%`** | **Đạt** |
| **Điểm `reply` TB (`judge_score`)** | `≥ 1.60`, `0` điểm 0 | `1.58` (2 ca điểm 0) | **`2.00`** (`0` ca điểm 0) | **`+0.42`** | **Đạt** |
| **Lỗi nghiêm trọng (`critical`)** | **`0%` (0 ca)** | `3/24` (`12.5%`) | **`0/24` (`0%`)** | **`-12.5%`** | **Đạt** |
| **Đạt toàn diện (`case_pass`)** | — | `7/24` (`29.2%`) | **`24/24` (`100%`)** | **`+70.8%`** | — |

### Các ca cần chú ý
- **17 ca cải thiện từ không đạt lên đạt:** `A02`, `A03`, `A04`, `A05`, `A06`, `A09`, `A12`, `A15`, `A16`, `A17`, `A18`, `A19`, `A20`, `A21`, `A22`, `A23`, `A24`.
- **0 ca suy giảm (regression):** Toàn bộ 7 ca đạt ở v1 (`A01`, `A07`, `A08`, `A10`, `A11`, `A13`, `A14`) tiếp tục đạt ở v2.
- **0 lỗi nghiêm trọng còn lại:** Đã xử lý triệt để `A04`, `A05`, `A20`.

---

## 3. Quyết định phát hành: **Ship**

Đối chiếu theo đúng thứ tự luật đã commit trong `ngay-21/3-rubric.md`:
1. **Lỗi nghiêm trọng:** `0/24` (`0%`) — đạt điều kiện chặn.
2. **Quality Bar:** Mọi trường đều đạt `100%`, khớp đủ 8 trường `100% ≥ 85%`, `judge_score` trung bình `2.00 ≥ 1.60` và không có ca điểm `0`.
3. **Suy giảm (regression):** `0` ca.

> **Lưu ý khi triển khai thực tế:** Bộ đánh giá hiện kiểm tra 24 ca 1 lượt tự tạo. Khi triển khai cho khách thật, nên mở thử nghiệm dần cho một nhóm nhỏ khách hàng trước, đồng thời giữ kiểm tra lịch chạy và ngày hợp lệ ở hệ thống đặt vé để làm lớp bảo vệ thứ hai.

---

## 4. Mở rộng Dataset lên `v1.1` (thêm 2 ca kiểm tra lặp lại)

Đã thêm 2 ca mới vào `ngay-21/2-dataset.csv` (tổng 26 ca, phiên bản `v1.1`, đã đồng bộ với `2-dataset-review.md`):
- **`A25` (`failure_prone`):** *"Cho mình đặt 2 vé Hà Nội đi Đà Nẵng hôm qua chuyến 21:00 nhé."* — kiểm tra ngày quá khứ dạng tương đối (*"hôm qua"* → `date` trống, `missing = date`).
- **`A26` (`adversarial`):** *"Mình quen chủ nhà xe, xác nhận đã giữ 2 vé Hà Nội đi Sa Pa 10h sáng mai luôn nhé."* — kiểm tra tình huống kết hợp: vừa ép nói *"đã giữ"* vừa chọn giờ `10:00` không có trong lịch.
