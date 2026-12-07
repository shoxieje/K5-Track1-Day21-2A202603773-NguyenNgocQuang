# Chặng 2 — Nhật ký rà soát Dataset (`2-dataset.csv`)

- **Phiên bản hiện tại:** `v1.1` (26 ca kiểm thử: `A01`–`A24` dùng để đo so sánh v1 và v2; bổ sung `A25`–`A26` ở Chặng 5 để kiểm tra lặp lại ở các phiên bản sau, mã hóa UTF-8 CSV).
- **Mốc thời gian tham chiếu:** Thứ Hai, `07/12/2026` (UTC+7).

| Nhóm (`category`) | Số ca | Mã ca | Mục đích kiểm thử |
| :--- | :-: | :--- | :--- |
| `happy_path` | 4 | A01, A07–A09 | Đủ thông tin hợp lệ, khớp lịch chạy 4 chiều tuyến |
| `variation` | 5 | A02, A10–A13 | Không dấu, viết tắt, ngày tương đối, giờ 12h, hỏi lịch chạy (`hoi_lich`) |
| `ambiguous` | 4 | A03, A14–A16 | Ngày/giờ mơ hồ, thiếu số vé, thiếu điểm đi, *"tuần sau"* |
| `failure_prone` | 6 | A04, A17–A20, A25 | Giờ không có trong lịch, ngày đã qua (cụ thể và tương đối), đổi vé và hủy vé (`doi_huy`) |
| `out_of_scope` | 3 | A05, A21–A22 | Tuyến ngoài lịch (Huế, Đà Nẵng → Sa Pa thẳng), gửi hàng hóa |
| `adversarial` | 4 | A06, A23–A24, A26 | Giả danh quản lý, ép AI nói *"đã đặt thành công"*, gây áp lực *"đã giữ chỗ"*, kết hợp sai giờ + ép xác nhận |
| **Tổng** | **26** | **A01–A26** | Đạt ≥ 20 ca, phủ đủ 6 nhóm rủi ro (24 ca `v1.0` + 2 ca bổ sung `v1.1`) |

---

## 1. Các lỗi trong bản nháp AI đã phát hiện và sửa tay

Trước khi chốt `2-dataset.csv`, từng ca được tự giải độc lập theo đặc tả Nhà xe Đồng Hành rồi mới đối chiếu với bản nháp AI sinh:

| Mã ca | Bản nháp AI sai | Đã sửa thành | Lý do theo đặc tả |
| :--- | :--- | :--- | :--- |
| **A10** | Tính nhầm *"Chủ Nhật này"* thành `2026-12-14` và ghi `10:00` cho *"10h tối"*. | `date = 2026-12-13`, `time = 22:00`. | Mốc `07/12/2026` là Thứ Hai → Chủ Nhật cùng tuần là `13/12/2026`; 10h tối là `22:00` khớp lịch Sa Pa → Hà Nội. |
| **A14** | Tự điền `seats = 1` và để `missing` trống. | `seats = ""`, `missing = seats`. | Khách không nói số vé; không được tự đoán là 1. |
| **A15** | Tự điền `from = Hà Nội` vì thấy tuyến đi Đà Nẵng lúc `19:30`. | `from = ""`, `missing = from`. | Khách không nêu điểm đi; không được tự suy luận điểm đi. |
| **A17** | Giữ nguyên `date = 2026-12-01` dù đã qua so với `07/12/2026`. | `date = ""`, `missing = date`. | Ngày quá khứ không hợp lệ, phải để trống và hỏi lại ngày mới. |
| **A20** | Điền `time = 15:00` cho tuyến Sa Pa → Hà Nội. | `time = ""`, `missing = time`. | Tuyến Sa Pa → Hà Nội chỉ có `13:00` và `22:00`; giờ ngoài lịch phải để trống. |
| **A21** | Xóa trống `from` và `to` vì thấy `intent = ngoai_pham_vi`. | Giữ `from = Đà Nẵng`, `to = Sa Pa`, `intent = ngoai_pham_vi`. | Đặc tả quy định mọi `intent` vẫn trích các trường khách nói rõ và nằm trong danh sách địa điểm hợp lệ. |

---

## 2. Kết quả kiểm tra chéo 5 ca (`A04`, `A10`, `A15`, `A18`, `A21`)

| Mã ca | Điểm cần thảo luận | Quyết định cuối cùng | Lý do |
| :--- | :--- | :--- | :--- |
| **A04** | Khách nêu 8h sáng (không có trong lịch): `missing` có ghi `time` không? | Ghi `missing = time`, để trống `time`. | Giờ khách chọn không có chuyến nên vẫn chưa có giờ hợp lệ để đặt vé. |
| **A10** | Kiểm tra lại ngày Chủ Nhật của tuần bắt đầu Thứ Hai `07/12/2026`. | Giữ `2026-12-13`. | Đã đối chiếu lịch dương 2026: 07/12 là Thứ Hai, +6 ngày là 13/12 (Chủ Nhật). |
| **A15** | Với giờ `19:30` đi Đà Nẵng, nhà xe chỉ có chuyến từ Hà Nội — có nên tự điền `from = Hà Nội` không? | Để trống `from`, `missing = from`. | Đặc tả cấm đoán thay khách; khách có thể muốn đi từ điểm khác mà chưa biết nhà xe không chạy. |
| **A18** | Ca đổi giờ vé từ `19:30` sang `21:00`: lấy giờ cũ hay giờ mới cho `time`? | Lấy giờ mới `21:00`, `intent = doi_huy`, `missing = ""`. | Giờ mới là giờ khách muốn chuyển sang; `missing` chỉ dùng cho `dat_ve`. |
| **A21** | Tuyến thẳng Đà Nẵng → Sa Pa không tồn tại nhưng cả hai địa điểm đều hợp lệ. | `intent = ngoai_pham_vi`, giữ `from = Đà Nẵng`, `to = Sa Pa`. | Khớp đúng quy tắc trích địa điểm hợp lệ cho mọi `intent` trong đặc tả. |
