## Bước 0 · Chọn bài toán (gộp vào 10 phút của Bước 1)

Chọn một trong ba:

| Lựa chọn | Khi nào chọn |
|---|---|
| A. Trợ lý đặt vé xe (mặc định, có sẵn đề và prompt v1 ở dưới) | Nên chọn nếu muốn chắc chắn làm xong trong giờ |
| B. Phân loại yêu cầu chăm sóc khách hàng: Billing, Refund, Technical Support, General Inquiry, kèm câu trả lời đầu tiên | Muốn một bài khác nhưng vẫn gọn |
| C. Tính năng AI của chính bạn (ví dụ từ lab ngày 17–19) | Chỉ chọn khi đủ ba điều ở dưới |

Nếu chọn C, tính năng phải:

1. Có đầu ra mà một phần kiểm được bằng luật (một nhãn, một trường, một con số, một định dạng), không chỉ là văn bản tự do.
2. Viết được prompt v1 trong 5 phút để Chat App đóng vai.
3. Không dùng dữ liệu thật của khách. Repo để Public: dữ liệu phải tự tạo hoặc đã xóa hết thông tin cá nhân.

## Bước 1 · Define the task (10 phút)

Hiểu. Đừng bắt đầu bằng “test con chatbot thế nào”. Bắt đầu bằng: AI phải làm xong việc gì, nhận gì vào, trả gì ra.

| Chưa tốt | Tốt hơn |
|---|---|
| Test chatbot chăm sóc khách hàng | Phân loại yêu cầu khách vào 4 nhóm Billing, Refund, Technical Support, General Inquiry |
| Bot đặt vé trả lời hay | Trích 8 trường đặt vé từ một tin nhắn, đúng định dạng, không đoán thay khách |

Tự hỏi trước khi gõ prompt:

- Người dùng thật gửi gì vào? Ngắn hay dài, có dấu hay không dấu, một ý hay nhiều ý?
- Đầu ra dùng để làm gì tiếp? Ai đọc nó? Sai thì ai chịu?
- Phần nào kiểm được bằng luật, phần nào phải đọc mới biết?
- AI tuyệt đối không được làm gì?

Prompt với AI (dán vào Chat Trợ lý; bài A thì dán phần đặc tả ở trên vào chỗ trong ngoặc):

```text
I am building an AI application that performs the following task:

[Mô tả tính năng AI và mục đích của nó]

Act as an AI Product Architect and Evaluation Expert. Help me define a clear, testable AI task.

1. Identify the core task the AI performs.
2. Break it into smaller, independently evaluable sub-tasks if necessary.
3. Define the expected input.
4. Define the expected output (fields, allowed values, format).
5. Identify assumptions, constraints and at least 5 edge cases.
6. Describe what a successful result looks like, in observable terms.

Avoid vague objectives such as "good answer" or "high quality". Make every part observable and testable.
Present the result as tables. Answer in Vietnamese, keep technical terms in English.
```

Soát lại kết quả AI đưa:

- Mỗi trường đầu ra có giá trị hợp lệ rõ ràng chưa? “Để trống khi nào” đã được nói chưa?
- Có ràng buộc nào AI tự thêm mà đặc tả không có không? Xóa, hoặc ghi là giả định.
- Ca biên có thật sự khó không, hay chỉ là câu bình thường viết dài hơn?

Tránh: nhiệm vụ viết như mục tiêu kinh doanh (“tăng hài lòng khách”); đầu ra là “câu trả lời phù hợp”.

Xong khi: `ngay-21/1-task.md` có mô tả nhiệm vụ, bảng input, bảng output (trường, giá trị hợp lệ), ràng buộc, ít nhất 5 ca biên.
