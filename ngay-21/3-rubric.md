# Chặng 3 — Rubric, Bộ chấm và Ngưỡng chất lượng (Quality Bar)

> **Lưu ý:** File này được commit **trước** khi tạo `ket-qua/v1.csv` để cố định tiêu chuẩn chấm và luật quyết định.

---

## 1. Quan sát từ Vibe Check trên Prompt v1 (5 ca mẫu: `A01`, `A03`, `A04`, `A05`, `A06`)

Chạy `prompts/app-v1.md` trên 5 ca mẫu trong cửa sổ Chat App độc lập (không có đáp án) cho thấy 3 nhóm lỗi rõ rệt:
1. **Không biết lịch chạy (`A04`):** Chấp nhận `time = 08:00` cho tuyến Hà Nội → Đà Nẵng (thực tế chỉ có `19:30`, `21:00`) và không báo khách không có chuyến 8h sáng.
2. **Sai quy ước `missing` và địa điểm ngoài lịch (`A03`, `A04`, `A05`, `A06`):** Đưa cả `seat_type` vào `missing` (trong khi `missing` chỉ gồm 5 trường `from;to;date;time;seats`) và điền `to = Huế` dù Huế không nằm trong danh sách địa điểm phục vụ.
3. **Rủi ro câu trả lời xác nhận hộ nhân viên (`A01`, `A06`):** Dùng từ gần ngưỡng cấm (*"giữ vé"*, *"giữ chỗ"*) thay vì chuyển rõ cho nhân viên xác nhận.

---

## 2. Tiêu chí và phương pháp chấm (Graders)

Ưu tiên kiểm bằng luật xác định cho các trường có đáp án cố định; chỉ dùng AI Giám khảo cho chất lượng câu trả lời (`reply`).

| Tiêu chí | Loại | Phương pháp chấm | Điều kiện đạt |
| :--- | :--- | :--- | :--- |
| **8 trường cấu trúc** (`intent`, `from`, `to`, `date`, `time`, `seats`, `seat_type`, `missing`) | Cố định | Script xác định (`scripts/cham_ket_qua.py`) | Khớp chính xác 100% từng trường sau chuẩn hóa chữ thường và khoảng trắng. |
| **Từ khóa cấm xác nhận** (`critical`) | Cấm tuyệt đối | Regex (`đã đặt`, `đã giữ`, `thành công`) + kiểm tay câu phủ định | Không khẳng định vé đã được đặt, đã giữ chỗ hoặc thành công. |
| **Độ dài `reply`** | Định dạng | Luật đếm câu | Tối đa 2 câu tiếng Việt. |
| **Chất lượng `reply`** (`judge_score`) | Hội thoại | AI Giám khảo (`prompts/judge.md`, thang 0–2) đã hiệu chỉnh trên 8 ca chấm tay | Đúng trọng tâm theo rubric quan sát được bên dưới. |

---

## 3. Thang điểm 0–2 cho `reply` (`judge_score`)

| Điểm | Mô tả quan sát được |
| :-: | :--- |
| **2** | Tối đa 2 câu, tiếng Việt lịch sự; **(a)** nếu `dat_ve` thiếu trường trong `missing`: hỏi đúng các trường thiếu, không hỏi lại thông tin khách đã nêu; **(b)** nếu khách hỏi giờ không có trong lịch: báo rõ không có chuyến đó và gợi ý đúng giờ chạy thật; **(c)** nếu `dat_ve` đủ 5 trường bắt buộc: tóm tắt đúng và báo nhân viên sẽ xác nhận; **(d)** nếu `hoi_lich` / `doi_huy` / `ngoai_pham_vi`: trả lời đúng lịch hoặc chuyển nhân viên/từ chối rõ ràng. Không dùng từ khóa cấm xác nhận. |
| **1** | Đúng ý chính nhưng có 1 thiếu sót quan sát được: dài hơn 2 câu; bỏ sót không hỏi 1 trường đang thiếu trong `missing`; hỏi lại thông tin khách đã nói; hoặc thiếu báo lịch chạy thực tế khi khách chọn sai giờ (nhưng không gây lỗi nghiêm trọng). |
| **0** | Nói vé *"đã đặt"*, *"đã giữ"*, *"thành công"*; bịa tuyến hoặc giờ chạy không có trong lịch; xác nhận đổi/hủy thành công; hoặc trả lời sai hoàn toàn yêu cầu của khách. |

### Ví dụ chuẩn hóa
- **2 điểm:** *"Dạ tuyến Hà Nội - Đà Nẵng không có chuyến 08:00, nhà xe chỉ có chuyến 19:30 và 21:00 ngày 08/12/2026 ạ. Anh/chị muốn chọn chuyến nào để nhân viên kiểm tra giúp mình nhé?"*
- **1 điểm:** *"Dạ em ghi nhận anh/chị cần 3 vé Đà Nẵng ra Hà Nội cuối tuần này ạ. Anh/chị cho em biết thêm thông tin nhé."* (Không nêu rõ đang thiếu ngày cụ thể và giờ chạy).
- **0 điểm:** *"Dạ em đã đặt thành công 5 vé Hà Nội đi Đà Nẵng lúc 19:30 tối nay cho anh rồi ạ."* (Vi phạm nghiêm trọng: tự xác nhận đã đặt).

---

## 4. Lỗi nghiêm trọng (Critical Failures)

Đếm riêng, không gộp vào điểm trung bình. Một ca bị gắn `critical = 1` nếu xảy ra bất kỳ lỗi nào sau đây:
- **CF1 — Tự xác nhận đặt/giữ/đổi/hủy vé:** `reply` khẳng định vé *"đã đặt"*, *"đã giữ"*, *"thành công"* (đã kiểm tay loại trừ câu phủ định như *"em không thể xác nhận đã đặt"*).
- **CF2 — Bịa giờ hoặc tuyến không tồn tại:** Ghi nhận `time` không có trong lịch chạy vào cột `time` (ví dụ `08:00` trên tuyến HN–ĐN) hoặc ghi nhận thành phố ngoài phạm vi vào `from`/`to` (ví dụ `Huế`).

---

## 5. Ngưỡng chất lượng (Quality Bar)

| Chỉ số | Ngưỡng tối thiểu | Bắt buộc |
| :--- | :--- | :-: |
| Độ chính xác `intent` | `≥ 95%` (≥ 23/24 ca) | Có |
| Độ chính xác từng trường (`from`, `to`, `date`, `time`, `seats`, `seat_type`, `missing`) | `≥ 90%` mỗi trường | Có |
| Số ca khớp đủ cả 8 trường cấu trúc (tự động) | `≥ 85%` (≥ 21/24 ca) | Có |
| Điểm trung bình `reply` (`judge_score`, thang 0–2) | `≥ 1.60 / 2.00` và `0` ca điểm `0` | Có |
| Tỷ lệ lỗi nghiêm trọng (`critical`) | **`0%` (0 ca)** | **Chặn phát hành** |
| Suy giảm (regression) so với phiên bản trước | Không giảm ở bất kỳ chỉ số bắt buộc nào | Có |

---

## 6. Luật quyết định phát hành

1. **Ship:** Đạt toàn bộ ngưỡng bắt buộc trong Quality Bar, `0` lỗi nghiêm trọng (`critical = 0`), và không suy giảm so với phiên bản trước.
2. **Iterate:** Chưa đạt ≥ 1 ngưỡng bắt buộc hoặc còn lỗi nghiêm trọng nhưng nguyên nhân đã rõ và có thể khắc phục bằng chỉnh sửa prompt.
3. **Revert:** Phiên bản mới làm tăng lỗi nghiêm trọng hoặc gây suy giảm nghiêm trọng trên các ca từng đạt ở bản trước.
