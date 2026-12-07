## Bước 5 · Improve, đo lại và quyết định (20 phút)

Hiểu. Sửa dựa trên bằng chứng, rồi chứng minh bằng chính bộ eval. Chạy lại toàn bộ dataset, không chỉ những ca đã hỏng: đó là regression test. Có nhiều hướng cải thiện (prompt, model, dữ liệu tri thức, tool, workflow, guardrail). Trong lab này chỉ sửa prompt, và chỉ một lần.

Prompt với AI (Chat Trợ lý):

```text
Based on my Failure Analysis:
[dán 4-analysis.md]

Act as a Senior AI Engineer. Propose an evidence-driven improvement plan.
For each failure pattern:
1. The observed issue (with case ids).
2. The likely root cause, marking assumptions clearly.
3. Whether to change the prompt, model, knowledge, tools, workflow or data.
4. A specific change.
5. Which dataset cases should validate it.
6. Possible trade-offs or regressions.
Prioritize by severity, impact and effort. Do not recommend changing the model unless the evidence
shows the current model is insufficient. Then write prompt v2 that applies only the top 1-2 changes.
```

Chạy v2:

1. Đọc prompt v2 AI viết. Bỏ những gì không nhắm vào nhóm lỗi bạn chọn. Lưu vào `ngay-21/prompts/app-v2.md`.
2. Mở Chat App mới (không dùng lại chat v1), cùng model, chạy lại toàn bộ dataset theo đúng cách ở Bước 4. Lưu `ket-qua/v2.csv`, chấm bằng đúng công thức và đúng Giám khảo.

Prompt so sánh (Chat Trợ lý):

```text
Compare baseline (v1) and new version (v2) results on the same dataset:
[dán bảng điểm v1 và v2]
My quality bar and decision rules, written before any results: [dán từ 3-rubric.md]

Act as an AI Release Quality Reviewer.
1. Compare performance per criterion and per category.
2. List cases that improved and cases that regressed (passed in v1, failed in v2), by id.
3. Check whether any critical failures remain or increased.
4. Check v2 against the quality bar.
5. Recommend exactly one decision: Ship, Iterate or Revert, using my decision rules.
Never recommend Ship because the average improved if critical failures increased.
```

Soát lại: so lời khuyên của AI với luật bạn đã commit ở Bước 3. Quyết định là của bạn, theo luật đã viết, không theo cảm giác lúc thấy điểm.

Đóng vòng lặp: chọn ít nhất 2 kiểu lỗi mới bạn gặp trong lúc chạy (hoặc ca khó bạn nghĩ ra khi đọc lỗi), viết thành ca mới, thêm vào cuối `ngay-21/2-dataset.csv` với mã mới. Ghi ở `ngay-21/5-decision.md`: “dataset v1.1 thêm ca …”. Ca v1.1 không đưa vào bảng so v1 và v2, để hai bản vẫn được so trên cùng một bộ ca; chúng được dùng từ lần chạy sau. Lần sau ai sửa prompt cũng phải qua các ca này. Lỗi không phải thất bại của eval; lỗi là nguyên liệu của eval.

Tránh: chỉ chạy lại các ca hỏng; đổi cả prompt lẫn model cùng lúc; quyết định Ship khi lỗi nghiêm trọng tăng dù trung bình tăng.

Xong khi: `ngay-21/5-decision.md` có thay đổi đã làm và nhắm vào nhóm lỗi nào, bảng so v1 và v2 (theo tiêu chí, theo nhóm, lỗi nghiêm trọng), danh sách ca cải thiện và ca thụt lùi, quyết định Ship, Iterate hoặc Revert kèm lý do theo luật, và các ca mới thêm vào dataset.
