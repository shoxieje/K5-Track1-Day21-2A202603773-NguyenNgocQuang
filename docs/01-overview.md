# Lab Ngày 21 · AI Evaluation Playbook: dựng bộ eval từ con số 0, có AI đồng hành

120 phút · Làm cá nhân · Nộp link repo GitHub trước 23:59 cùng ngày học

Không cần API key, không cần biết code. Chỉ cần một công cụ chat AI (ChatGPT, Claude hoặc Gemini, bản miễn phí là đủ) và Google Sheets hoặc Excel. Được dùng AI thoải mái, miễn là khai trong AI log.

## Đề bài

Bạn có một tính năng AI. Sếp hỏi đúng câu của buổi sáng:

> “Làm sao em biết nó chạy ổn với 10.000 khách?”

Trong 120 phút, bạn dựng một bộ eval nhỏ nhưng thật cho tính năng đó, chạy nó, sửa AI một lần, đo lại, rồi trả lời sếp bằng một quyết định có số: Ship, Iterate hay Revert.

Bạn đi qua 5 bước, mỗi bước tạo ra một artifact mà bước sau dùng tiếp:

```
1 Task  →  2 Dataset  →  3 Rubric + Graders  →  4 Run + Error analysis  →  5 Improve + Decide
  ↑                                                                              │
  └──────────── lỗi mới tìm được thành ca mới trong dataset (vòng lặp) ──────────┘
```

Đây không phải đường một chiều. Ground truth mơ hồ thì quay lại sửa Task. Giám khảo chấm sai thì quay lại sửa Rubric. Quay lại là bình thường, miễn ghi lại.

Đối chiếu với slide: Bước 2 gộp Tasks và Expected Outcomes; Bước 3 gộp Criteria/Rubric, Graders và Quality Threshold. Khi chọn tiêu chí, rà đủ bốn chiều chất lượng trong slide: Correctness, Experience, Reliability & Safety, Efficiency.

| Phần | Bạn làm gì | Điểm |
|---|---|---|
| §1 Task | Một nhiệm vụ cụ thể, có input, output, ràng buộc, ca biên | 10 |
| §2 Dataset | Ít nhất 20 ca, ít nhất 5 nhóm tình huống, ground truth đã soát tay | 25 |
| §3 Rubric và graders | Tiêu chí quan sát được, lỗi nghiêm trọng tách riêng, ngưỡng chốt trước, mỗi tiêu chí có cách chấm | 20 |
| §4 Chạy và phân tích | Kết quả theo tiêu chí và theo nhóm, nhóm lỗi có mã ca dẫn chứng | 20 |
| §5 Sửa và quyết định | Một thay đổi, chạy lại toàn bộ dataset, so v1 với v2, quyết định theo luật viết trước | 15 |
| §6 AI log | Việc AI làm, việc bạn làm, bạn kiểm lại thế nào | 10 |

Bài chấm quy trình eval của bạn, không chấm điểm số của AI. Bản v2 tệ hơn v1, bạn bắt được và quyết định Revert có bằng chứng: vẫn đủ điểm.

Một nguyên tắc cho cả bài:

> AI giúp bạn dựng eval rất nhanh. Nhưng AI không tự làm cho bộ eval đáng tin. Task có đúng nhu cầu thật không, ground truth có đúng không, giám khảo có chấm đúng không, ngưỡng nào thì ship: bốn việc đó là của bạn.

## Thuật ngữ cần nhớ (từ video 01–06 và buổi present)

| Thuật ngữ | Nghĩa | Nguồn |
|---|---|---|
| Evaluation gap | Khoảng hở giữa “demo chạy tốt” và “chứng minh được nó tốt” | Video 01, present |
| Test case / Dataset | Một tình huống kiểm thử có input và đầu ra mong đợi / tập các ca có chủ đích | Video 04 |
| Ground truth, golden output | Đầu ra đúng, chốt trước khi chạy, để so (slide gọi là Expected Outcomes) | Video 04, present |
| Rubric | Luật chấm, rõ tới mức hai người chấm ra cùng kết luận | Video 04 |
| Quality bar | Ngưỡng chất lượng tối thiểu để phát hành, viết bằng số | Video 04, 05 |
| Critical failure | Lỗi mức nghiêm trọng cao (severity) không được phép xảy ra, đếm riêng, không để con số trung bình che đi | Present (99% illusion) |
| Code-based grader | Chấm bằng luật hoặc công thức khi đúng sai xác định được | Present |
| LLM-as-a-Judge | Nhờ một model khác chấm theo rubric, dùng cho phần cần đánh giá ngôn ngữ | Present |
| Error analysis | Đọc đầu ra thật để biết AI hỏng ở đâu, rồi mới quyết định đo gì | Video 06 |
| Regression | Thay đổi mới làm hỏng thứ trước đây đang chạy tốt | Video 05, present |
| Ship / Iterate / Revert | Ba nhánh quyết định viết sẵn trước khi xem kết quả | Video 05 |
| Offline eval / Online eval | Chạy lại bộ ca cố định mỗi lần thay đổi / theo dõi lượt dùng thật (slide: release gate / production monitoring) | Video 03, present |

## Chuẩn bị (trước giờ lab, 5 phút)

Mở sẵn ba cửa sổ chat, đặt tên để không lẫn:

| Cửa sổ | Vai trò | Lưu ý |
|---|---|---|
| Chat Trợ lý | AI đồng hành giúp bạn dựng eval (Bước 1, 2, 3, 4, 5) | Chat này biết đáp án |
| Chat App | Đóng vai tính năng AI đang được đo | Không bao giờ cho chat này xem đáp án. Mỗi phiên bản (v1, v2) mở một chat mới |
| Chat Giám khảo | LLM-as-a-Judge chấm theo rubric | Mở chat mới, chỉ đưa rubric và dữ liệu cần chấm |

Vì sao tách? Nếu chat đóng vai app đã thấy đáp án, kết quả đo vô nghĩa. Đây là lỗi “rò đáp án” hay gặp nhất.

Dùng cùng một công cụ và cùng một model cho Chat App ở v1 và v2, ghi tên model vào README. Đổi model giữa chừng thì không biết điểm thay đổi vì prompt hay vì model.

Tạo repo theo mục Cách nộp ở cuối bài ngay từ đầu. Bước 3 cần commit trước khi chạy v1.
