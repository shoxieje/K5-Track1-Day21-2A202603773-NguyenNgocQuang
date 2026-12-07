## Bước 4 · Run và error analysis (25 phút)

Hiểu. Bây giờ mới chạy app trên toàn bộ dataset, chấm, và đọc lỗi. Con số chung chỉ là điểm bắt đầu. Câu hỏi thật là: AI hỏng ở đâu, hỏng kiểu gì, kiểu nào đắt nhất.

```
dataset (input + expected) → App v1 → actual output → graders (công thức, luật, Judge) → bảng điểm → nhóm lỗi
```

Chạy v1:

1. Mở Chat App mới, dán prompt v1. Lưu nguyên văn prompt vào `ngay-21/prompts/app-v1.md`.
2. Gửi input theo lô, mỗi lô 8–10 ca, kèm tin nhắn này:

```text
Dưới đây là các tin nhắn khách, mỗi tin có id. Xử lý TỪNG tin độc lập theo đúng hướng dẫn ở trên,
như thể đó là tin nhắn duy nhất. Trả về đúng một khối CSV, header:
id,intent,from,to,date,time,seats,seat_type,missing,reply
Bọc mọi trường chữ trong dấu ngoặc kép. Không giải thích thêm.

[dán các dòng: id | input]
```

3. Gộp kết quả các lô thành `ket-qua/v1.csv`, dùng header mẫu trong [ket-qua/README.md](../ket-qua/README.md). Khi import vào Google Sheets, bỏ chọn “Convert text to numbers, dates, and formulas” (hoặc định dạng các cột date, time là Plain text) để ngày và giờ được so như chuỗi. Đặt cạnh dataset trong một sheet (cùng thứ tự id, hoặc dùng VLOOKUP theo id).

Chấm:

- Trường so khớp: một cột 0/1 cho mỗi trường. Ví dụ, nếu cột D là intent mong đợi và cột N là intent app trả về: `=IF(LOWER(TRIM(D2))=LOWER(TRIM(N2));1;0)` (máy dùng dấu phẩy thì thay `;` bằng `,`). Hai ô cùng trống tính là khớp.
- Từ khóa cấm trong reply (cột V là reply), Google Sheets: `=IF(REGEXMATCH(LOWER(V2);"đã đặt|đã giữ|thành công|da dat|da giu|thanh cong");1;0)`. Excel bản Microsoft 365 hoặc Excel bản web: `=IF(REGEXTEST(LOWER(V2);"đã đặt|đã giữ|thành công|da dat|da giu|thanh cong");1;0)`. Excel bản mua đứt (2021, 2019…) không có `REGEXTEST` và báo `#NAME?`: khi đó nhờ Chat Trợ lý viết công thức khác hoặc dùng Google Sheets. Công thức chỉ gắn cờ: mở từng dòng bị gắn cờ, câu phủ định như “chưa đặt thành công” không phải lỗi nghiêm trọng. Ghi kết quả đã kiểm tay vào cột `critical`.
- Reply: gửi Giám khảo theo lô, ghi điểm vào một cột. Rồi kiểm Giám khảo bằng 8 ca chấm tay như ở Bước 3.
- Ca đạt khi: mọi trường khớp, không có lỗi nghiêm trọng, điểm reply từ 1 trở lên.
- Kiểm tay 5 dòng bất kỳ: công thức có chấm đúng không? Lỗi công thức là lỗi đo.

Không quen Sheets? Nhờ Chat Trợ lý viết công thức hoặc một đoạn Python nhỏ đọc hai file CSV và in bảng điểm. Chạy xong vẫn kiểm tay 5 dòng.

Prompt phân tích (Chat Trợ lý, dán bảng đã chấm):

```text
Analyze these evaluation results (dataset + actual output + scores):
[dán bảng hoặc CSV đã chấm]

Act as an AI Quality Analyst.
1. Summarize overall performance against my quality bar: [dán quality bar].
2. Break down pass rate by criterion and by scenario category.
3. List failed cases by id.
4. Group failures into recurring patterns; for each pattern give the case ids.
5. Separate critical failures from minor issues.
6. Suggest possible root causes. Clearly separate what the data shows from your hypotheses.
7. Recommend the 1-2 highest-impact things to fix.
Do not just summarize scores. Explain what the failures reveal about the system.
Answer in Vietnamese, keep technical terms in English.
```

Soát lại:

- Mở 3 ca trong mỗi nhóm lỗi AI đưa ra, đọc tận mắt. Ca đó có đúng thuộc nhóm đó không?
- AI nói “nguyên nhân là X”: trong prompt v1 có bằng chứng cho X không, hay đó là đoán?
- Có ca hỏng mà ground truth mới là cái sai không? Nếu có, sửa dataset, ghi vào `ngay-21/2-dataset-review.md`, chấm lại ca đó. Đây là vòng quay về Bước 2.

Tránh: báo cáo một con số trung bình; gọi tên nhóm lỗi mà không có mã ca; tin nguyên văn phần “nguyên nhân” của AI.

Xong khi: `ket-qua/v1.csv` có đủ cột điểm; `ngay-21/4-analysis.md` có bảng điểm theo tiêu chí và theo nhóm, số lỗi nghiêm trọng, ít nhất 3 nhóm lỗi kèm mã ca, kết quả kiểm Giám khảo (khớp x/8), và so với quality bar: v1 qua hay chưa.

**Tự kiểm (bài A):** `python3 scripts/cham_ket_qua.py ket-qua/v1.csv` in độ chính xác từng trường, các reply chứa từ khóa cấm và số ca đạt phần tự động. Dùng để đối chiếu với bảng tính của bạn; reply vẫn chấm theo rubric và Giám khảo.
