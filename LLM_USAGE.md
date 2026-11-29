# Sử dụng LLM trong đồ án

Đồ án **Taiwan Credit Card Default Analysis** (CSC17104 – Programming for Data Science) cho phép dùng LLM nếu khai báo rõ. Theo yêu cầu của đề, mỗi thành viên mô tả trong phần của mình:

- **Công cụ** đã dùng;
- **Đã dùng vào việc gì** và **đã hỏi gì**;
- **Cách đã kiểm chứng, sử dụng hoặc chỉnh sửa** câu trả lời.

Mỗi thành viên tự viết phần của mình. Nhật ký chi tiết từng lần dùng (theo ngày) được giữ nguyên ở [`docs/llm_usage_log.md`](docs/llm_usage_log.md); ghi chú gốc của từng người nằm trong `docs/member_docs/<tên>/`.

| Thành viên | MSSV | Câu phụ trách | Trạng thái phần mô tả |
| --- | --- | --- | --- |
| [Phạm Trường Quỳnh](#phạm-trường-quỳnh-24120426) | 24120426 | Q1, Q4 | Chờ Quỳnh tự điền |
| [Thân Nguyễn Quang Triệu](#thân-nguyễn-quang-triệu-24120475) | 24120475 | Q2, Q6 | Chờ Triệu tự điền |
| [Trịnh Vỹ Triết](#trịnh-vỹ-triết-24120474) | 24120474 | Q3, Q5 | Đã điền |

---

## Phạm Trường Quỳnh (24120426)

> *Phần này do Quỳnh tự điền theo các mục bên dưới. Nhật ký các lần dùng Codex của Quỳnh (13/11–29/11) đang ở [`docs/llm_usage_log.md`](docs/llm_usage_log.md).*

### Công cụ

### Đã dùng vào việc gì

### Một số câu hỏi tiêu biểu

### Cách kiểm chứng và chỉnh sửa

---

## Thân Nguyễn Quang Triệu (24120475)

> *Phần này do Triệu tự điền theo các mục bên dưới. Nhật ký các lần dùng Google Antigravity (Gemini) của Triệu (12/11, 22/11) đang ở [`docs/llm_usage_log.md`](docs/llm_usage_log.md).*

### Công cụ

### Đã dùng vào việc gì

### Một số câu hỏi tiêu biểu

### Cách kiểm chứng và chỉnh sửa

---

## Trịnh Vỹ Triết (24120474)

### Công cụ

- **Claude Code** (mô hình Claude Opus 5.5), dùng chính trong suốt đồ án.
- **Antigravity IDE** (mô hình Gemini 3.8 Flash), dùng để hỏi nhanh về ý nghĩa dữ liệu khi đọc từng dòng CSV.

### Đã dùng vào việc gì

1. **Giảng lại khái niệm còn mơ hồ.** Đây là cách dùng nhiều nhất.
   - Khoảng tin cậy nói lên điều gì; khi nào dùng Wilson (một tỷ lệ), bootstrap (chênh lệch hai nhóm, recall@10%), paired bootstrap (hai cách xếp hạng trên cùng tập test) và chênh lệch gộp Mantel–Haenszel (gộp qua các tầng).
   - Cách đọc một CI chứa 0 hoặc nằm hoàn toàn dưới 0, và vì sao không nên viết "chứng minh".
   - Biến gây nhiễu và lý do phải so trong từng tầng (Q3, tiêu chí D4).
   - Recall@X%, vì sao accuracy sai cho bài toán gọi nhắc nợ, rò rỉ dữ liệu và vai trò của `sklearn.pipeline.Pipeline` (Q5).
2. **Tổ chức đồ án ở giai đoạn đầu.**
   - Hỏi phần nào làm trong notebook, phần nào đưa vào `src/`; "Pipeline" trong đề nghĩa là gì; khi nào sửa câu hỏi, khi nào thay câu khác.
   - Từ các câu trả lời này, LLM soạn bản nháp quy trình phân tích B0–B6 và các bộ tiêu chí F, D, M, R (`docs/contracts/ANALYSIS.md`), các file milestone và khung `src/` có docstring. Cả nhóm thảo luận và chốt các quy ước trước khi dùng.
3. **Viết bản nháp code và phần chữ cho phần việc của mình.**
   - Code: `src/stats.py`, `src/plotting.py`, `src/evaluation.py` và các ô code của Q3, Q5.
   - Chữ: định nghĩa vận hành, nhận xét dưới mỗi bảng, câu trả lời, giới hạn.
   - Mình đưa yêu cầu và quyết định (chia tầng rủi ro theo số tháng trễ, ngân sách gọi 10%, quy tắc chọn mô hình trước khi mở tập test). LLM viết bản nháp, mình chạy lại và duyệt trước khi đưa vào bài.
4. **Báo cáo các điểm đáng chú ý sau mỗi lần chạy dữ liệu.**
   - Sau khi notebook chạy xong, LLM tóm tắt những con số nổi bật trong bảng và biểu đồ.
   - Mình đối chiếu với output, tự phân tích và quyết định nhận xét nào đưa vào bài.
5. **Trình bày và bàn giao.**
   - Tách notebook theo từng câu hỏi, thêm mục lục, chú thích bảng và ô nhận xét.
   - Soạn `notebooks/README.md`, khung slide HTML và xuất `slides.pdf`.
   - Soạn nội dung commit và mô tả PR.
6. **Rà soát chéo.**
   - Hỗ trợ đọc chéo Q1, Q4 (`docs/member_docs/triet/review_Q1_Q4.md`) và báo cáo rà soát M3 gửi Quỳnh.
   - Áp dụng góp ý của Quỳnh và Triệu cho Q3, Q5.
7. **Hỏi nhanh về dữ liệu (Antigravity).**
   - Ý nghĩa các cột của một khách cụ thể.
   - Vì sao dư nợ có thể tăng qua các tháng.
   - Dữ liệu có ngày sao kê hay thời điểm cấp hạn mức không.
   - "Chưa trả hết dư nợ" khác "vỡ nợ" thế nào.

### Một số câu hỏi tiêu biểu

- "Pipeline trong đề là một class tự viết chứa mọi bước tiền xử lý, hay là `sklearn.pipeline.Pipeline`?"
- "Khi phân tích xong mà câu hỏi vẫn mập mờ thì phải bỏ câu đó và chọn câu khác sao?"
- "Không chia tầng thì −17,8 điểm % là sao? Hạn mức được cấp từ đầu, vậy sao lại nói khoảng cách đến từ lịch sử trả nợ?"
- "Làm sao suy ra CI −9,0 → −6,4 cho chênh lệch gộp?"
- "Trong dataset có biết dư nợ và khoản trả được ghi vào đầu hay cuối tháng không? Có biết hạn mức được cấp lúc nào không?"
- "Chưa trả hết dư nợ ở tháng 9 có nghĩa là vỡ nợ ở tháng 10 không?"

### Cách kiểm chứng và chỉnh sửa

- **Mọi con số đều lấy từ code chạy trên dữ liệu thật.**
  - Trước mỗi lần commit, notebook được chạy lại toàn bộ trong môi trường `credit-default`.
  - Phần chữ được đối chiếu với output, không chép số từ câu trả lời của LLM.
- **Giữ nguyên tắc tập test.** Quy tắc chọn mô hình Q5 được đặt trước, và tập test chỉ dùng một lần ở Q5.4. Khi chạy lại notebook, kết quả test không đổi vì mọi bước đều cố định `random_state`.
- **Các chỗ đã sửa vì LLM viết sai hoặc quá mạnh:**
  - Q5 từng ghi "khoảng một nửa số ca vỡ nợ đến từ khách chưa từng trễ hạn". Đối chiếu output cho thấy đúng là **504/1.327 ≈ 38%**, nên đã sửa và thống nhất mẫu số ở notebook, README và slide.
  - Khi tỷ lệ bằng 0, cận dưới của CI Wilson bị lệch lên trên tỷ lệ một lượng rất nhỏ do sai số làm tròn, làm thanh sai số trên biểu đồ bị âm; đã sửa hàm `proportion_ci` trong `src/stats.py` để CI luôn bao quanh tỷ lệ.
  - Các câu kết luận mạnh hơn số liệu đã được viết lại theo góp ý của Quỳnh:
    - "hạn mức không còn phân biệt rủi ro" → "chênh lệch còn bất định";
    - "`PAY_9` quyết định gần như toàn bộ thứ hạng" → "tín hiệu mạnh nhất đối với Recall@10%";
    - "hiệu quả tương đương" → "chênh lệch nhỏ và CI bao gồm 0".
  - Mô tả hai cách bootstrap ở Q3.4 và quy tắc chọn mô hình ở Q5.3 đã được sửa cho khớp với code thật.
- **Tự kiểm tra thêm khi thấy điểm đáng ngờ.** Khi rà Q4 của Quỳnh, mình thấy mã `PAY = 1` gần như chỉ xuất hiện ở tháng 9. Mình kiểm tra lại cho chính Q3 và thêm thực nghiệm tham khảo đếm tháng trễ theo `PAY ≥ 2`, đưa kết quả vào phần kết luận.
- **Câu trả lời từ Antigravity được dùng làm gì:**
  - Không biết thời điểm cấp hạn mức, không có thâm niên tài khoản, không có ngày sao kê → đưa vào giới hạn của Q3 (Q3.0, Q3.6) và mục "Giới hạn về cấu trúc dữ liệu" ở 3.1.4 của notebook 01.
  - Phân biệt "chưa trả hết dư nợ" với "vỡ nợ" → giúp đọc đúng nhãn khi viết định nghĩa của Q3, Q5.
- **Reflection** trên slide 25 do mình nêu ý; LLM chỉ biên tập câu chữ.
