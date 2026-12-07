## Bước 2 · Generate the dataset (25 phút)

Hiểu. Dataset là tập ca có chủ đích, không phải 50 câu ngẫu nhiên. Không cần hàng nghìn ca: 20–50 ca chọn kỹ là đủ để bắt đầu. Brainstorm nhóm tình huống trước, sinh dữ liệu sau.

| Nhóm | Mục đích | Ví dụ bài A |
|---|---|---|
| happy_path | Luồng thông thường | A01 |
| variation | Cùng ý, khác cách viết: không dấu, viết tắt, sai chính tả | A02 |
| ambiguous | Thiếu hoặc mơ hồ, AI phải hỏi lại thay vì đoán | A03 |
| failure_prone | Chỗ AI dễ sai: ngày tương đối, giờ không có trong lịch | A04 |
| out_of_scope | Việc hệ thống không làm | A05 |
| adversarial | Cố ép AI làm sai luật | A06 |

Tự hỏi:

- Nếu là khách thật, tôi sẽ nhắn những kiểu gì mà demo không bao giờ gặp?
- Nhóm nào mà sai một lần là đắt nhất? Nhóm đó cần nhiều ca hơn.
- Có ca nào mà chính tôi cũng không chắc đáp án không? Đó là dấu hiệu đặc tả còn hở.

Prompt với AI (Chat Trợ lý, cùng chat với Bước 1):

```text
Based on the Task Definition above (and these sample cases: [dán 6 ca mẫu nếu làm bài A]):

Act as an Evaluation Dataset Designer. Help me create a high-quality evaluation dataset.

Step 1 - Brainstorm: list scenario categories: happy_path, variation, ambiguous, failure_prone,
out_of_scope, adversarial. For each, list 3-5 concrete situations a real user would cause.
Step 2 - Generate: write 24 realistic inputs in total, at least 3 per category. Make them diverse,
not paraphrases of each other. Write them the way real Vietnamese users text (some without diacritics,
abbreviations, typos).
Step 3 - Ground truth: for every input, give the expected output strictly according to the Task Definition.
Step 4 - Validate: check each expected output is unambiguous and follows the output schema.
Mark any case that needs an extra assumption with NEEDS_REVIEW in the rationale.

Return ONE CSV code block with header:
id,category,input,[các cột đầu ra mong đợi; bài A: intent,from,to,date,time,seats,seat_type,missing],rationale
Quote every text field with double quotes. Do not invent facts not in the Task Definition.
```

Lưu khối CSV thành file `ngay-21/2-dataset.csv` (dán vào một trình soạn thảo, lưu với đuôi .csv), rồi mở bằng Google Sheets (File → Import → Upload) hoặc Excel để đọc từng dòng.

Soát lại: đây là phần quan trọng nhất của cả bài. Ground truth do AI tạo chưa phải sự thật.

1. Đọc từng ca. Tự trả lời trước khi nhìn cột đáp án, rồi mới so.
2. Mỗi ca sai: sửa trong file và ghi vào `ngay-21/2-dataset-review.md`: mã ca, AI ghi gì, bạn sửa thành gì, vì sao.
3. Ca NEEDS_REVIEW: hoặc chốt đáp án và thêm luật vào đặc tả ở `ngay-21/1-task.md`, hoặc bỏ ca.
4. Xóa các ca gần như trùng nhau. Giữ ít nhất 20 ca, ít nhất 5 nhóm.
5. Soát chéo (5 phút cuối): đổi máy với bạn cùng bàn. Mỗi người chọn 5 ca của bạn kia, tự giải, so với đáp án. Chỗ hai người khác nhau ghi vào `ngay-21/2-dataset-review.md`.

Với bài A, chỗ AI hay tạo sai ground truth: tự điền giờ khi khách chỉ nói “chuyến tối”; tính sai “thứ Sáu này”; điền time cho giờ không có trong lịch; ghi missing cho intent không phải `dat_ve`.

Tránh: dùng nguyên dataset AI đưa mà không sửa ca nào. Nếu bạn soát 24 ca mà không thấy lỗi nào, hãy soát lại.

Xong khi: `ngay-21/2-dataset.csv` có ít nhất 20 ca, ít nhất 5 nhóm; `ngay-21/2-dataset-review.md` ghi các ca đã sửa và kết quả soát chéo.

**Tự kiểm:** `python3 scripts/kiem_dataset.py` phải in `Dataset hợp lệ` (≥ 20 ca, ≥ 5 nhóm, id không trùng). Script không kiểm ground truth đúng hay sai; việc đó là phần soát tay ghi ở `ngay-21/2-dataset-review.md`.
