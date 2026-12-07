# Nhật ký sử dụng AI (`AI_SUPPORT_LOG.md`)

| Việc | AI hay tôi? | Kiểm lại thế nào |
| :--- | :--- | :--- |
| Chốt đặc tả nhiệm vụ, ràng buộc và 7 ca biên (`1-task.md`) | Tôi (AI gợi ý khung) | Đối chiếu từng trường và lịch chạy theo đặc tả Bài A (Nhà xe Đồng Hành), chốt rõ quy tắc để trống khi thiếu hoặc sai lịch. |
| Sinh 18 ca bổ sung ngoài 6 ca mẫu (`2-dataset.csv`) | AI | Tự giải trước từng ca theo lịch 07/12/2026; sửa 6 ca sai ngày/giờ hoặc tự đoán trường (`A10`, `A14`, `A15`, `A17`, `A20`, `A21`); kiểm tra chéo 5 ca và chạy `scripts/kiem_dataset.py`. |
| Chạy App v1 và v2 (`Gemini 3.8 Flash`) | AI (Chat App độc lập) | Tách riêng cửa sổ chat, không đưa đáp án hay rubric vào; chấm tự động bằng `scripts/cham_ket_qua.py` cho cả hai bản. |
| Chấm điểm câu trả lời (`prompts/judge.md`) | AI Giám khảo | Chấm tay 8 ca mẫu để kiểm trước (khớp 8/8); kiểm tay ngẫu nhiên 5 dòng của `ket-qua/v1.csv` (`A04`, `A12`, `A17`, `A20`, `A23`), khớp 5/5. |
| Chốt rubric, ngưỡng đạt (`3-rubric.md`) và quyết định `Ship` (`5-decision.md`) | Tôi | Commit `ngay-21/3-rubric.md` trước khi chạy `ket-qua/v1.csv`; đối chiếu số liệu `v1` và `v2` theo từng tiêu chí trước khi chọn `Ship` và thêm 2 ca mới (`A25`, `A26`). |
