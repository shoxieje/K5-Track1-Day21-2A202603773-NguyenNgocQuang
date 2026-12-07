# Chấm điểm · Ngày 21

Chấm quy trình và bằng chứng, không chấm việc v2 cao hay thấp. Lab cá nhân, thang 100 điểm.

## Lab 21 (cá nhân, 100 điểm)

| Phần | Điểm | Đạt khi | Không có điểm khi |
|---|---|---|---|
| §1 Task | 10 | Input và output có giá trị hợp lệ rõ, có ràng buộc, ít nhất 5 ca biên | Đầu ra là “câu trả lời hay”; không có ca biên |
| §2 Dataset | 25 | Ít nhất 20 ca, ít nhất 5 nhóm, ca đa dạng (10); ground truth có dấu vết soát tay: ca đã sửa, lý do (10); soát chéo 5 ca với bạn (5) | Nguyên dataset AI sinh, không sửa ca nào; ca diễn đạt lại nhau |
| §3 Rubric và graders | 20 | Tiêu chí quan sát được, thang 0–2 có ví dụ (6); lỗi nghiêm trọng tách riêng (4); quality bar bằng số và luật quyết định, commit trước v1 (5); mỗi tiêu chí có cách chấm, ưu tiên luật, Judge đã kiểm với nhãn tay (5) | Ngưỡng viết sau khi có kết quả; Judge chấm mọi thứ; Judge chưa kiểm |
| §4 Chạy và phân tích | 20 | Bảng điểm theo tiêu chí và theo nhóm (6); lỗi nghiêm trọng đếm riêng (4); ít nhất 3 nhóm lỗi có mã ca (6); tách quan sát và giả thuyết (4) | Chỉ một con số trung bình; nhóm lỗi không có mã ca |
| §5 Sửa và quyết định | 15 | Thay đổi gắn với nhóm lỗi (4); chạy lại toàn bộ dataset, chỉ ra ca cải thiện và ca thụt lùi (5); quyết định theo luật viết trước (4); thêm ít nhất 2 ca mới vào dataset (2) | Chỉ chạy lại ca hỏng; Ship khi lỗi nghiêm trọng tăng |
| §6 AI log | 10 | Khai đủ, ranh giới AI và bạn rõ, có kiểm lại | Một dòng “dùng ChatGPT” |

## Tự soi trước khi nộp

| # | Câu hỏi |
|---|---|
| 1 | Chat App có bao giờ thấy đáp án không? |
| 2 | Có ít nhất 20 ca, ít nhất 5 nhóm, và tôi đã sửa ít nhất vài ca ground truth AI tạo sai? |
| 3 | Rubric còn chữ nào kiểu “phù hợp”, “tốt”, “tự nhiên” mà chưa có điều kiện nhìn thấy được không? |
| 4 | `ngay-21/3-rubric.md` có commit trước file kết quả v1 không? |
| 5 | Giám khảo đã được kiểm với nhãn tay chưa, khớp bao nhiêu? |
| 6 | Lỗi nghiêm trọng có được đếm riêng, không gộp vào trung bình? |
| 7 | v2 chạy trên toàn bộ dataset, cùng model, cùng cách chấm với v1? |
| 8 | Quyết định Ship, Iterate hay Revert khớp với luật tôi viết trước? |

`python3 scripts/kiem_nop_bai.py` kiểm tự động các câu 2, 4 và 7 (số ca, số nhóm, thứ tự commit, v2 đủ ca). Các câu còn lại tự trả lời.
