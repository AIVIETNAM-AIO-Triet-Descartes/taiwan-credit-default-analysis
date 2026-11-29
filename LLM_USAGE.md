# Sử dụng LLM trong đồ án

Đồ án **Taiwan Credit Card Default Analysis** (CSC17104 – Programming for Data Science) cho phép dùng LLM nếu khai báo rõ. Theo yêu cầu của đề, mỗi thành viên mô tả trong phần của mình:

- **Công cụ** đã dùng;
- **Đã dùng vào việc gì** và **đã hỏi gì**;
- **Cách đã kiểm chứng, sử dụng hoặc chỉnh sửa** câu trả lời.

Mỗi thành viên tự viết phần của mình. Nhật ký chi tiết từng lần dùng (theo ngày) được giữ nguyên ở [`docs/llm_usage_log.md`](docs/llm_usage_log.md); ghi chú gốc của từng người nằm trong `docs/member_docs/<tên>/`.

| Thành viên | MSSV | Câu phụ trách | Trạng thái phần mô tả |
| --- | --- | --- | --- |
| [Phạm Trường Quỳnh](#phạm-trường-quỳnh-24120426) | 24120426 | Q1, Q4 | Có bản nháp, chờ Quỳnh xác nhận |
| [Thân Nguyễn Quang Triệu](#thân-nguyễn-quang-triệu-24120475) | 24120475 | Q2, Q6 | Có bản nháp, chờ Triệu xác nhận |
| [Trịnh Vỹ Triết](#trịnh-vỹ-triết-24120474) | 24120474 | Q3, Q5 | Đã điền |

---

## Phạm Trường Quỳnh (24120426)

> Bản nháp dựa trên [nhật ký chi tiết của Quỳnh](docs/llm_usage_log.md), chờ Quỳnh xác nhận.

### Công cụ

- **Codex** hỗ trợ phần B, khám phá dữ liệu và hoàn thiện Q1/Q4.

### Đã dùng vào việc gì

1. **Chuẩn bị quy trình đọc và làm sạch dữ liệu.** Codex hỗ trợ viết mã đọc dữ liệu, đổi tên cột theo tháng, chuyển bảng từ dạng rộng sang khách–tháng, viết kiểm thử và hướng dẫn. Các quy ước giữ ID, giữ giá trị quan sát và nhóm mã nhân khẩu học ngoài mô tả được chốt theo cách làm chung của nhóm.
2. **Khám phá dữ liệu và đối chiếu nguồn cho Q4.** Codex hỗ trợ viết ô thống kê, vẽ hình, soạn bản nháp nhận xét ở Notebook 01 và tìm sáu báo cáo tháng của FSC. Codex cũng hỗ trợ viết tài liệu và script để tải lại, xác minh đúng bản nguồn.
3. **Đọc kết quả và chỉnh cách trình bày Q1/Q4.** Codex hỗ trợ đối chiếu số khách, số ca vỡ nợ và khoảng tin cậy, đề xuất câu chữ cho notebook, README và slide. Sau góp ý của Triết, Codex giúp kiểm tra mã `PAY = 1` vào tháng 9 và bổ sung phép thử Q4 theo ngưỡng `PAY ≥ 2`.

### Một số câu hỏi tiêu biểu

Các câu dưới đây diễn đạt lại yêu cầu trong nhật ký.

- Đổi tên các cột `PAY` theo tháng và chuyển sang bảng khách–tháng thế nào để mỗi quan sát vẫn gắn đúng ID?
- Có thể dùng chỉ tiêu nào của FSC để đặt dư nợ và tỷ lệ trễ của mẫu UCI cạnh số liệu ngành thẻ?
- Làm sao giải thích chênh lệch vỡ nợ giữa hai quỹ đạo khi khách có cùng mã tháng 9?
- Nếu chỉ đếm `PAY ≥ 2`, kết luận Q4 cho tháng 4–9 và tháng 7–8 có đổi không?

### Cách kiểm chứng và chỉnh sửa

- **Kiểm tra trên dữ liệu thật.** Codex hỗ trợ chạy thử phần đọc và chuyển dạng, đối chiếu ID, số dòng và hàm băm CSV. Quỳnh xem các đoạn nhận xét, đối chiếu số liệu và duyệt nội dung trước khi tích hợp.
- **Kiểm tra kết quả Q1.** Đối chiếu số khách và số ca vỡ nợ trong từng mã tháng 9, giữ mã −1 và 0 vì đủ mẫu trong cả bốn quỹ đạo. Đọc chênh lệch cùng khoảng tin cậy và đối chiếu với phép thử xếp quỹ đạo bằng tháng 4–8.
- **Kiểm tra nguồn và độ vững của Q4.** Đối chiếu dòng `Total` trong sáu báo cáo FSC, xác minh hàm băm của các PDF và kiểm tra phép ghép đủ sáu tháng. Sau đọc chéo, Q4 giữ ngưỡng chính `PAY ≥ 1` và báo kết quả `PAY ≥ 2` trong notebook. Quỳnh duyệt cách trình bày slide theo ngưỡng chính để khớp biểu đồ.

---

## Thân Nguyễn Quang Triệu (24120475)

> Bản nháp dựa trên [nhật ký chi tiết](docs/llm_usage_log.md) và [ghi chép M3 Triệu viết trong PR #22](https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/f6ac1c5682015a448b7dbf0744ee3d5ba4f80bcb/LLM_USAGE.md), chờ Triệu xác nhận.

### Công cụ

- **Google Antigravity (Gemini)** hỗ trợ khám phá dữ liệu, chuẩn bị đặc trưng và trình bày Q2/Q6.

### Đã dùng vào việc gì

1. **Rà và gỡ lỗi các hàm tạo đặc trưng.** Hỏi về cách xử lý sao kê không dương khi tính tỷ lệ trả, lỗi trộn kiểu trong `np.select` và cách giữ chỉ mục khi gán nhóm hành vi trả nợ.
2. **Khám phá dữ liệu và hoàn thiện Q2.** Nhờ gợi ý cách đối chiếu nguồn, thống kê và vẽ hình cho các cột tiền, nhận diện các mã ngoài mô tả, và tính khoảng tin cậy bootstrap cho chênh lệch tỷ lệ vỡ nợ giữa các nhóm.
3. **Thiết kế quy trình Q6.** Hỏi cách đưa bước tạo đặc trưng và tiền xử lý vào `Pipeline`, chọn cột theo cửa sổ quan sát, chốt mô hình bằng CV và đọc bootstrap theo cặp, bảng lỗi và độ quan trọng theo hoán vị.
4. **Trình bày và đọc chéo.** Nhờ gợi ý cấu trúc phần đọc chéo Q3/Q5 và cách trình bày kết quả Q2/Q6 trong notebook, README và slide.

### Một số câu hỏi tiêu biểu

Các câu dưới đây diễn đạt lại yêu cầu trong nhật ký.

- Vì sao `np.select` báo lỗi khi nhãn nhóm là chuỗi và giá trị mặc định là `NaN`? Làm thế nào để giữ đúng chỉ mục khách?
- Khi sao kê kỳ trước bằng 0 hoặc âm, nên xử lý mẫu số thế nào trong tỷ lệ trả nợ Q2?
- Làm sao tính khoảng tin cậy của hiệu tỷ lệ vỡ nợ giữa hai nhóm hành vi trả nợ?
- Khi chỉ quan sát dữ liệu đến tháng 6, 7 hoặc 8, làm sao để Pipeline chỉ giữ các đặc trưng đã có ở từng mốc?
- Cách chốt mô hình bằng CV rồi so kết quả giữa các cửa sổ quan sát trên cùng tập test là gì?

### Cách kiểm chứng và chỉnh sửa

- **Kiểm thử hàm trên CSV thật.** Triệu ghi nhận đã đổi các hàm phân nhóm sang trả về `pd.Series` để giữ chỉ mục, xử lý sao kê không dương trước phép chia và kiểm lại kích thước cùng phân bố nhóm trên 30.000 khách.
- **Đối chiếu các con số với output.** Triệu ghi nhận đã so lại tỷ lệ vỡ nợ, số ca, kết quả đổi ngưỡng Q2 và khoảng tin cậy với notebook trước khi đưa vào phần chữ.
- **Tách chọn mô hình và đánh giá.** Theo ghi chép M2/M3, Triệu thu gọn lưới siêu tham số, kiểm tra các cột tháng tương lai và dùng 5-fold CV trên 24.000 khách train. Ở M3, Triệu ghi nhận đã đánh giá mô hình đã chốt trên 6.000 khách test và đối chiếu ROC-AUC, Average Precision, bảng lỗi cùng kết quả hoán vị.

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
