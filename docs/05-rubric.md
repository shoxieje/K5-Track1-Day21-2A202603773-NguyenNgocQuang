## Bước 3 · Define quality và chọn graders (20 phút)

Hiểu. Một input có thể có nhiều đầu ra hợp lý, nên không phải chỗ nào cũng so khớp tuyệt đối được. Chọn vài tiêu chí có ý nghĩa với task này, không dùng hết mọi tiêu chí. Mỗi tiêu chí chọn một cách chấm. Kiểm được bằng luật thì luôn chấm bằng luật trước.

| Cách chấm | Hợp với | Bài A |
|---|---|---|
| Exact match | Trường có giá trị cố định | intent, from, to, date, time, seats, seat_type, missing |
| Rule-based / code | Điều kiện, con số, từ khóa cấm | reply chứa “đã đặt”, “đã giữ”, “thành công” là lỗi nghiêm trọng |
| LLM-as-a-Judge | Chất lượng ngôn ngữ, theo rubric | reply hỏi đúng chỗ thiếu, không hỏi lại điều đã có, lịch sự |
| Human | Cần chuyên môn hoặc cảm nhận | Bạn chấm tay 8 reply để kiểm Giám khảo |
| Pairwise | So hai phiên bản | Không bắt buộc trong lab này |

Vibe check nhanh (5 phút) trước khi viết rubric. Đây là error analysis của video 06: đọc đầu ra thật trước khi quyết định đo gì.

1. Mở Chat App mới, dán prompt v1.
2. Gửi 5 input bất kỳ trong dataset (chỉ input, không gửi đáp án).
3. Đọc 5 đầu ra. Ghi 2–3 kiểu hỏng bạn thấy. Có kiểu hỏng nào rubric chưa đo không? Thêm tiêu chí cho nó.

Prompt với AI (Chat Trợ lý):

```text
Given my Task Definition, dataset, and these failure types I observed while reading 5 real outputs:
[dán 2-3 kiểu hỏng bạn vừa thấy]

Act as an AI Evaluation Expert. Help me define an evaluation rubric.

1. Pick the 3-5 most important quality criteria for this task and explain why each matters.
2. For each criterion, define observable pass/fail conditions.
3. Use a 0-2 scale: 0 = Fail, 1 = Partial, 2 = Pass, with one good and one bad example each. Each failure type must belong to exactly ONE level (e.g. "accepts a time not on the schedule" is either 0 or 1, never both).
4. List critical failures that must never be hidden by an average score.
5. For each criterion recommend ONE evaluation method: Exact Match, Code-based rule, LLM-as-a-Judge,
   or Human. Prefer deterministic methods. Use LLM-as-a-Judge only where rules are not enough.
   Say what input each method needs and how it could misjudge.

Return tables. Answer in Vietnamese, keep technical terms in English.
```

Soát lại:

- Đọc từng tiêu chí và tự hỏi: hai người chấm độc lập có ra cùng điểm không? Chữ “phù hợp”, “tự nhiên”, “tốt” còn trong rubric thì viết lại thành điều nhìn thấy được.
- Tiêu chí nào chấm được bằng công thức mà AI lại đề xuất Judge? Chuyển về công thức.

Chốt quality bar. Viết ra ba thứ, bằng số:

1. Ngưỡng ship, ví dụ: “Ít nhất 85% ca đạt toàn bộ trường; điểm reply trung bình từ 1,5 trở lên; 0 lỗi nghiêm trọng.”
2. Luật quyết định viết sẵn:
   - Ship: qua mọi ngưỡng, và không có ca nào v1 đúng mà v2 sai ở nhóm nặng.
   - Iterate: chưa đủ điều kiện Ship (chưa qua ngưỡng, hoặc qua ngưỡng nhưng có ca thụt lùi ở nhóm nặng), nhưng tốt lên và không thêm lỗi nghiêm trọng.
   - Revert: không tốt lên, hoặc lỗi nghiêm trọng tăng.

   Ba nhánh phải phủ mọi trường hợp: thử đặt vài kết quả giả định vào luật, mỗi kết quả phải rơi vào đúng một nhánh. Viết luôn hai định nghĩa, cũng bằng số, trước khi chạy:
   - Nhóm nặng: nhóm nào mà sai một lần là đắt nhất (bài A gợi ý: `adversarial`, `ambiguous`, `failure_prone`).
   - Tốt lên: ví dụ “tỷ lệ ca đạt tăng ít nhất 10 điểm %”. Chênh 1–2 ca trên 20 ca có thể chỉ là nhiễu giữa các lần chạy.
3. Vì sao chọn mức này: sai một lần thì khách mất gì? (video 05: ngưỡng tính từ cái giá người dùng trả mỗi lần hỏng)

Commit `ngay-21/3-rubric.md` lên repo ngay bây giờ, trước khi chạy v1. Lịch sử commit là bằng chứng bạn chốt ngưỡng trước khi xem kết quả. Đây là “không dời cột gôn sau khi bóng đã bay”.

Dựng Giám khảo. Lưu prompt này vào `ngay-21/prompts/judge.md`:

```text
You are a strict evaluator. Score each AI reply using ONLY this rubric:
[dán rubric cho các tiêu chí chấm bằng Judge]

For each row you receive (id, customer message, expected fields, AI reply), return one CSV line:
id,score,reason
score is 0, 1 or 2. reason is at most 15 words, in Vietnamese. Do not reward politeness if the
reply asks for information the customer already gave or fails to ask for missing information.
Return only the CSV block.
```

Kiểm Giám khảo trước khi tin nó (làm ở Bước 4, khi đã có reply của v1): tự chấm tay 8 reply trước, chưa nhìn điểm của Giám khảo. So hai cột. Khớp dưới 6/8 (bản 90 phút: dưới 4/5) thì sửa câu chữ rubric và chấm lại. Nhìn thêm phân bố điểm: Judge cho “2” gần như mọi reply vẫn có thể khớp cao khi phần lớn reply đều tốt, nên 8 ca tay nên có cả reply tốt lẫn reply hỏng. Ngoài lab, đội làm thật đo bằng Cohen’s kappa trên hàng trăm ca và so với mức hai người chấm khớp nhau, như ví dụ Shopify (0,02 → 0,61, hai chuyên gia 0,69). Đây là chuyện Shopify trong buổi present, thu nhỏ lại: ai chấm máy chấm?

Tránh: viết ngưỡng sau khi đã thấy kết quả; dùng Judge chấm cả những trường so khớp được bằng công thức.

Mẹo từ lần chạy thử: nếu một kiểu lỗi khớp cả mô tả mức 0 lẫn mức 1, Judge và người chấm sẽ chọn khác nhau. Bản chạy thử chỉ khớp 4/8 vì lý do này. Mỗi kiểu lỗi chỉ được nằm ở đúng một mức.

Xong khi: `ngay-21/3-rubric.md` có tiêu chí, thang 0–2 kèm ví dụ, danh sách lỗi nghiêm trọng, cách chấm từng tiêu chí, quality bar, luật Ship/Iterate/Revert, và đã được commit; `ngay-21/prompts/judge.md` đã lưu.
