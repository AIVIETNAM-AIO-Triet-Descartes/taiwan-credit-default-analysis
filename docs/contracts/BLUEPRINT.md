# Blueprint đồ án — Taiwan Credit Card Default Analysis

> CSC17104 – Programming for Data Science · Final Project · Nhóm 3 thành viên
> Dataset: [Default of Credit Card Clients (UCI, qua Kaggle)](https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset)

Đây là bản kế hoạch ở mức tổng quát: mỗi giai đoạn chỉ ghi **mục tiêu** và **đầu ra**, không đi vào kỹ thuật cụ thể. Nhóm tự chia nhỏ thành task khi bắt đầu từng giai đoạn.

---

## 0. Ràng buộc từ đề bài cần nhớ

| Ràng buộc           | Với nhóm mình                                                                                                                   |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Số câu hỏi         | **6 câu** (2 × 3), mỗi câu có **1 người phụ trách**, mỗi người **2 câu**                            |
| Câu ML               | **Ít nhất 1 câu** trả lời bằng mô hình học máy                                                                     |
| Độ sâu câu non-ML | Mỗi câu dùng **≥ 2** tiêu chí D1–D6; cả bộ câu phủ **≥ 4/6** tiêu chí                                    |
| Mỗi câu             | Tiền xử lý (có báo số dòng sau mỗi bước) → phân tích → **≥ 2 biểu đồ** + trả lời bằng số cụ thể      |
| Công trình có sẵn | Liệt kê các notebook Kaggle liên quan trong README và nói rõ câu hỏi của mình khác ở đâu                            |
| LLM                   | Chỉ dùng như **gia sư**; ghi lại mọi lần dùng đáng kể vào `LLM_USAGE.md` (bao gồm cả bản blueprint này)    |
| Q&A                   | Ai cũng phải giải thích được **mọi phần** của đồ án; điểm cá nhân dựa vào Q&A và **lịch sử Git** |

Nhắc lại các tiêu chí: **D1** ghép dữ liệu · **D2** reshape/thời gian · **D3** biến dẫn xuất · **D4** kiểm soát biến gây nhiễu · **D5** định lượng độ bất định · **D6** kiểm tra độ vững.

---

## 1. Các giai đoạn thực hiện

Giai đoạn 3–5 là **vòng lặp**: hiểu dữ liệu sâu hơn thì quay lại sửa câu hỏi và cách tiền xử lý.

```
[1] Khởi động ─► [2] Thu thập & mô tả ─► [3] Khám phá ─► [4] Chốt câu hỏi ─► [5] Phân tích (+ ML) ─► [6] Tổng kết ─► [7] Bàn giao & thuyết trình
                                              ▲                                    │
                                              └──────────── lặp lại ───────────────┘
```

### Giai đoạn 1 — Khởi động dự án

- **Mục tiêu:** cả nhóm làm việc trên cùng một môi trường và một quy trình chung.
- **Đầu ra:** repo có đúng cấu trúc đề yêu cầu; `environment.yml` chạy được trên máy cả 3 người; quy ước làm việc (nhánh, commit, review, lịch họp); khung `README.md` và `LLM_USAGE.md`.

### Giai đoạn 2 — Thu thập & mô tả nguồn dữ liệu

- **Mục tiêu:** trả lời 5 mục của phần 3.1: chủ đề, nguồn, giấy phép, cách thu thập, lý do chọn.
- **Đầu ra:** phần đầu của `01_collection_exploration.ipynb`; cách tải dữ liệu tái lập được (dữ liệu thô không commit); danh sách các notebook Kaggle đã có để so sánh.

### Giai đoạn 3 — Khám phá dữ liệu

- **Mục tiêu:** hiểu cấu trúc, chất lượng và đặc điểm của dữ liệu. Đi sâu vào các cột liên quan đến câu hỏi; các cột khác chỉ tóm tắt.
- **Đầu ra:** 3–5 nhận xét chính, các vấn đề chất lượng dữ liệu, kế hoạch tiền xử lý và những pattern có thể dẫn tới câu hỏi.

### Giai đoạn 4 — Chốt bộ câu hỏi

- **Mục tiêu:** từ ngân hàng câu hỏi ở mục 3 (cộng ý tưởng của nhóm), chọn 6 câu đạt yêu cầu độ sâu, và chia mỗi người 2 câu.
- **Đầu ra:** mỗi câu có phát biểu chính xác, động lực (ai quan tâm, câu trả lời phục vụ quyết định gì) và các tiêu chí D đã đánh dấu. Ghi danh sách câu hỏi và người phụ trách vào README.

### Giai đoạn 5 — Phân tích từng câu

- **Mục tiêu:** mỗi người trả lời 2 câu của mình theo khung *tiền xử lý → phân tích → kết quả*.
- **Đầu ra:** mỗi câu một notebook: `02_q1_…` đến `02_q4_…` (non-ML) và `03_q5_…`, `03_q6_…` (ML). Hai notebook gộp cũ `02_analysis.ipynb` và `03_ml_question.ipynb` đã được tách bằng `scripts/split_analysis_notebooks.py`. Code dùng lại được đặt trong `src/`. Mỗi câu kết thúc bằng câu trả lời có số cụ thể, ý nghĩa thực tế và giới hạn.
- **Lưu ý:** câu ML phải đáp ứng đủ 6 yêu cầu ở mục 3.3 của đề (tránh leakage, cách chia dữ liệu, baseline và ≥ 2 mô hình trong `Pipeline`, CV, metric có giải thích, phân tích lỗi, diễn giải mô hình).

### Giai đoạn 6 — Tổng kết & nhìn lại

- **Mục tiêu:** ghép kết quả của 6 câu thành một câu chuyện chung.
- **Đầu ra:** 3–5 phát hiện chính (nêu rõ phát hiện bất ngờ nhất), các giới hạn, hướng phát triển, và phần reflection riêng của từng người.

### Giai đoạn 7 — Bàn giao & thuyết trình

- **Mục tiêu:** repo chạy lại được từ đầu và bài thuyết trình kể được câu chuyện của dữ liệu trong 15 phút.
- **Đầu ra:** README hoàn chỉnh, notebook chạy *Restart & Run All* không lỗi, `slides.pdf`. Mỗi người tự trình bày câu hỏi của mình. Trước buổi Q&A, cả nhóm đọc chéo phần của nhau.

---

## 2. Phân công tổng quát (gợi ý)

| Phần việc                    | Cách chia                                                                                                                               |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Giai đoạn 1–3 (phần chung) | Chia theo mảng: môi trường & repo · nguồn dữ liệu & giấy phép · khám phá dữ liệu. Cả nhóm review chéo                  |
| 6 câu hỏi                    | Mỗi người 2 câu. Nên cho mỗi người **1 câu nặng + 1 câu nhẹ hơn**; người làm câu ML nhận câu thứ hai nhẹ hơn |
| README, slides, tổng kết     | Mỗi người tự viết phần của mình; một người ghép và soát toàn bộ                                                          |

---

## 3. Ngân hàng câu hỏi gợi ý

> Đây là **gợi ý để nhóm lựa chọn và tự diễn đạt lại**, không phải đáp án. Đề cấm dùng LLM viết phần phân tích, nên nhóm cần tự định hình câu hỏi cuối cùng, tự đặt giả thuyết và tự phân tích. Nhớ ghi việc dùng bản gợi ý này vào `LLM_USAGE.md`.
>
> Một điểm quan trọng: bộ dữ liệu này **rất phổ biến trên Kaggle**, hầu hết các notebook chỉ làm "dự đoán default + EDA cơ bản". Câu hỏi của nhóm nên có góc nhìn riêng để dễ chứng minh sự khác biệt.

Tên cột tham chiếu: `LIMIT_BAL` (hạn mức), `SEX`, `EDUCATION`, `MARRIAGE`, `AGE`, `PAY_0, PAY_2…PAY_6` (trạng thái trả nợ, từ tháng 9 lùi về tháng 4/2005), `BILL_AMT1–6` (dư nợ sao kê), `PAY_AMT1–6` (số tiền đã trả), `default.payment.next.month` (nhãn: default tháng 10/2005).

### Chủ đề A — Hành vi trả nợ theo thời gian

| #  | Câu hỏi gợi ý                                                                                                                                                                                                                                                                                   | Tiêu chí     | Ai quan tâm                          |
| -- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | ------------------------------------- |
| A1 | Phân loại khách theo **quỹ đạo trả nợ 6 tháng** (đang cải thiện / đang xấu đi / ổn định tốt / ổn định xấu). Nhóm nào có tỉ lệ default cao nhất, và kết luận có còn đúng khi so sánh những khách có **cùng trạng thái ở tháng gần nhất**? | D2, D3, D4, D5 | Bộ phận quản lý rủi ro           |
| A2 | Khách **từng trễ hạn rồi quay lại trả đúng hạn** có rủi ro tương đương khách chưa bao giờ trễ không? "Lỡ một lần" để lại dấu vết bao lâu?                                                                                                                      | D2, D3, D5     | Chính sách xóa/giữ lịch sử xấu |
| A3 | Thông tin trả nợ **gần nhất** quan trọng hơn bao nhiêu so với các tháng xa hơn? Sức dự báo giảm dần theo độ trễ như thế nào?                                                                                                                                           | D2, D5, D6     | Thiết kế hệ thống chấm điểm    |
| A4 | **Chuỗi trễ hạn liên tiếp** (số tháng trễ liền nhau) so với **tổng số tháng trễ** rải rác: cách đo nào phản ánh rủi ro tốt hơn?                                                                                                                                 | D2, D3, D6     | Bộ phận thu hồi nợ                |

### Chủ đề B — Mức sử dụng hạn mức & khả năng trả

| #  | Câu hỏi gợi ý                                                                                                                                                                                                                                        | Tiêu chí | Ai quan tâm                                 |
| -- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | -------------------------------------------- |
| B1 | **Tỉ lệ sử dụng hạn mức** (dư nợ / hạn mức) có "ngưỡng nguy hiểm" không? Ngưỡng đó có giữ nguyên ở các mức hạn mức khác nhau, và có đổi khi thay cách định nghĩa (tháng gần nhất hay trung bình 6 tháng)? | D3, D4, D6 | Quyết định nâng hoặc hạ hạn mức      |
| B2 | Khách **trả toàn bộ dư nợ**, khách **trả một phần** và khách **gần như không trả** khác nhau thế nào về rủi ro? (Ghép số tiền trả tháng sau với sao kê tháng trước.)                                    | D2, D3, D5 | Thiết kế mức trả tối thiểu             |
| B3 | Khách có **dư nợ phình ra liên tục** trong 6 tháng có rủi ro cao hơn khách dư nợ cao nhưng ổn định không?                                                                                                                       | D2, D3, D4 | Cảnh báo sớm                              |
| B4 | Nhóm khách **"không hoạt động"** (dư nợ bằng 0 hoặc âm) và các mã trạng thái −2/−1/0: chúng thật sự mang nghĩa gì về hành vi? Gộp hay tách các nhóm này có làm đổi kết luận không?                            | D3, D5, D6 | Chất lượng dữ liệu, bộ phận marketing |

### Chủ đề C — Nhân khẩu học, hạn mức & công bằng

| #  | Câu hỏi gợi ý                                                                                                                                                                                                | Tiêu chí | Ai quan tâm                       |
| -- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ---------------------------------- |
| C1 | Học vấn cao hơn có thật sự gắn với default thấp hơn không, hay chỉ vì người học vấn cao **được cấp hạn mức cao hơn**? Kiểm soát hạn mức thì khác biệt còn lại bao nhiêu? | D4, D5     | Chính sách cấp tín dụng       |
| C2 | Khác biệt rủi ro giữa **nam và nữ** có còn khi so sánh người cùng tuổi, cùng học vấn, cùng hạn mức? (Liên quan đến tính công bằng nếu dùng giới tính khi xét duyệt.)        | D4, D5, D6 | Cơ quan quản lý, đạo đức AI |
| C3 | Rủi ro thay đổi theo **vòng đời** ra sao (tuổi × tình trạng hôn nhân)? Quan hệ với tuổi là tuyến tính hay hình chữ U?                                                                  | D3, D4, D5 | Phân khúc sản phẩm             |
| C4 | Ngân hàng có **cấp hạn mức tương xứng với rủi ro** không? Tìm những nhóm được cấp hạn mức cao nhưng default cũng cao, và ngược lại.                                             | D3, D4, D5 | Ban điều hành ngân hàng       |

### Chủ đề D — Ghép dữ liệu ngoài (phủ tiêu chí D1)

Bộ dữ liệu chỉ có một bảng, nên **D1 là tiêu chí khó nhất**. Có thể bỏ qua D1 vì đề chỉ cần phủ 4/6 tiêu chí. Nếu muốn phủ D1 thì có các hướng sau:

| #   | Câu hỏi gợi ý                                                                                                                                                                                                                                                     | Tiêu chí | Ghi chú                                                                                   |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------ |
| D-1 | Ghép thống kê **thu nhập trung bình theo nhóm tuổi/học vấn** của Đài Loan năm 2005 (nguồn DGBAS) để tạo biến "hạn mức so với thu nhập ước tính". Biến này có giải thích rủi ro tốt hơn hạn mức thô không?                  | D1, D3, D4 | Cần kiểm tra số dòng và các khóa không khớp sau khi ghép                         |
| D-2 | Đặt 6 tháng dữ liệu vào bối cảnh **khủng hoảng thẻ tín dụng/thẻ tiền mặt Đài Loan 2005–2006**: diễn biến trễ hạn và dư nợ theo tháng có đi cùng chỉ báo vĩ mô (lãi suất, thất nghiệp, nợ xấu thẻ toàn ngành) không? | D1, D2     | Chỉ có 6 điểm thời gian, nên chủ yếu mang tính mô tả; phải nêu rõ giới hạn |

### Chủ đề E — Câu hỏi học máy (chọn ít nhất 1)

| #  | Câu hỏi gợi ý                                                                                                                                                                                                                  | Điểm khác biệt so với Kaggle                                                                                    |
| -- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| M1 | Ngân hàng có ngân sách gọi điện nhắc nợ cho **top X% khách**: mô hình nào bắt được nhiều người sẽ default nhất trong giới hạn đó, và vì sao accuracy là thước đo sai trong bài toán này? | Đánh giá theo bài toán ra quyết định có ràng buộc ngân sách, không chỉ báo một điểm số           |
| M2 | **Cảnh báo sớm:** nếu chỉ có dữ liệu 3 tháng đầu (tháng 4–6) thì dự đoán kém đi bao nhiêu so với có đủ 6 tháng? Cần quan sát ít nhất bao nhiêu tháng thì dự đoán mới "đủ tốt"?        | Trả lời trực tiếp câu hỏi "biết được khi nào", và đặt yếu tố thời điểm dự đoán làm trung tâm |
| M3 | Bỏ hẳn các biến nhân khẩu học nhạy cảm (giới tính, tuổi, hôn nhân) thì mô hình mất bao nhiêu hiệu năng, và lỗi có dồn vào một nhóm khách nào không?                                                 | Kết hợp với C2; trọng tâm là phân tích lỗi theo nhóm                                                       |

Cho câu ML, cần nhớ: mỗi khách chỉ có một dòng nên không cần chia theo nhóm. Dữ liệu là ảnh chụp tại một thời điểm, nên khi viết phần "các đặc trưng có sẵn tại thời điểm dự đoán" phải giải thích vì sao chọn cách chia dữ liệu như vậy.

---

## 4. Cách chọn bộ 6 câu

1. Mỗi người chọn 3–4 câu mình thích nhất trong ngân hàng câu hỏi (hoặc tự đề xuất), sau đó cả nhóm họp để chốt 6 câu.
2. Kiểm tra bộ 6 câu bằng ma trận dưới đây: mỗi câu non-ML có **≥ 2 dấu ✓**, mỗi cột tiêu chí có **ít nhất 1 dấu ✓** ở tối thiểu **4 cột**.

| Câu | Người phụ trách | D1 | D2 | D3 | D4 | D5 | D6 | ML |
| ---- | ------------------- | -- | -- | -- | -- | -- | -- | -- |
| Q1   |                     |    |    |    |    |    |    |    |
| Q2   |                     |    |    |    |    |    |    |    |
| Q3   |                     |    |    |    |    |    |    |    |
| Q4   |                     |    |    |    |    |    |    |    |
| Q5   |                     |    |    |    |    |    |    |    |
| Q6   |                     |    |    |    |    |    |    |    |

### 4.1. Bộ 6 câu nhóm đã chốt

Nhóm chốt 6 câu từ ngân hàng câu hỏi ở mục 3: **A1, B2, C4, D-2, M1, M2**. Phát biểu dưới đây vẫn là bản gợi ý; người phụ trách cần tự diễn đạt lại, tự đặt giả thuyết và ghi động lực trước khi đưa vào README.

| Câu | Mã gốc | Câu hỏi (tóm tắt) | Người phụ trách | D1 | D2 | D3 | D4 | D5 | D6 | ML |
| ---- | ------ | ------------------------------------------------------------------------------------------------- | --------------- | -- | -- | -- | -- | -- | -- | -- |
| Q1   | A1     | Quỹ đạo trả nợ 6 tháng và tỉ lệ default, so sánh trong cùng trạng thái tháng gần nhất          |                 |    | ✓  | ✓  | ✓  | ✓  |    |    |
| Q2   | B2     | Trả toàn bộ / trả một phần / gần như không trả: khác biệt về rủi ro                              |                 |    | ✓  | ✓  |    | ✓  |    |    |
| Q3   | C4     | Hạn mức được cấp có tương xứng với rủi ro không                                                   |                 |    |    | ✓  | ✓  | ✓  |    |    |
| Q4   | D-2    | Diễn biến trễ hạn và dư nợ theo tháng trong bối cảnh khủng hoảng thẻ Đài Loan 2005–2006 (ghép dữ liệu vĩ mô) |                 | ✓  | ✓  |    |    |    |    |    |
| Q5   | M1     | Gọi nhắc nợ cho top X% khách: mô hình nào bắt được nhiều người default nhất, vì sao accuracy là thước đo sai |                 |    |    |    |    |    |    | ✓  |
| Q6   | M2     | Cảnh báo sớm: chỉ có 3 tháng đầu thì dự đoán kém đi bao nhiêu, cần ít nhất bao nhiêu tháng      |                 |    |    |    |    |    |    | ✓  |

**Kiểm tra ma trận:**

- Mỗi câu non-ML có ≥ 2 tiêu chí: Q1 có 4, Q2 có 3, Q3 có 3, Q4 có 2. **Đạt.**
- Số tiêu chí được phủ: D1, D2, D3, D4, D5 là **5/6** (cần ≥ 4). **Đạt.** Chưa câu nào dùng D6.
- Có ≥ 1 câu ML: có **2 câu** (M1, M2). **Đạt.**

**Rủi ro cần theo dõi:**

- **Q4 (D-2) chỉ vừa đủ 2 tiêu chí** và phụ thuộc vào việc tìm được dữ liệu vĩ mô Đài Loan theo tháng năm 2005. Cần xác định nguồn ngay trong tuần 1. Nếu không ghép được thì Q4 mất D1, chỉ còn D2, và không đạt yêu cầu ≥ 2 tiêu chí.
- **Hai câu ML** đều phải đáp ứng đủ 6 yêu cầu ML của đề. Nên dùng chung một bộ tiền xử lý và `Pipeline` trong `src/`, để mỗi câu chỉ khác nhau ở cách đánh giá (M1) và ở tập đặc trưng theo số tháng (M2).
- **Q1 (A1) và Q6 (M2) cùng khai thác chiều thời gian.** Cần tách rõ góc nhìn: A1 mô tả quỹ đạo và kiểm soát nhiễu, còn M2 đo sức dự báo theo số tháng quan sát.
- **D6 chưa được dùng.** Không bắt buộc, nhưng nên thêm kiểm tra độ vững vào một câu, ví dụ đổi cách xử lý mã `PAY_*` −2/−1/0 ở Q1, hoặc đổi ngưỡng "trả một phần" ở Q2.
- **Gợi ý chia 1 nặng + 1 nhẹ:** người làm M1 nhận thêm C4, người làm M2 nhận thêm B2, người còn lại nhận A1 và D-2.

3. Tránh hai câu **trùng nhau về bản chất**. Ví dụ A3 và M2 cùng hỏi về thông tin theo thời gian; nếu chọn cả hai thì phải tách rõ góc nhìn.
4. Kiểm tra lại với các notebook Kaggle: nếu một câu đã có người làm giống hệt thì đổi góc nhìn.
5. Một bộ khung tham khảo, chỉ để thấy cách cân đối: 2 câu thời gian (A) · 1–2 câu hạn mức (B) · 1–2 câu nhân khẩu học có kiểm soát nhiễu (C) · 1 câu ML.

---

## 5. Lưu ý về dữ liệu (để đánh giá tính khả thi của câu hỏi)

- Có **mã không có trong tài liệu gốc**: `EDUCATION` có các giá trị 0, 5, 6; `MARRIAGE` có giá trị 0; `PAY_*` có −2 và 0. Phải quyết định cách xử lý và ghi lại lý do. Đây là chỗ rất hợp để làm tiêu chí D6.
- Cột tên **`PAY_0` nhưng không có `PAY_1`**, và thứ tự tháng đi **ngược** (cột 1 là tháng 9, cột 6 là tháng 4). Cần đổi tên hoặc reshape cho rõ trước khi phân tích theo thời gian.
- `BILL_AMT` có giá trị **âm** (khách trả dư), và nhãn bị **mất cân bằng** (khoảng 22% default).
- Dữ liệu là 6 tháng năm 2005 tại một ngân hàng Đài Loan, trong giai đoạn khủng hoảng thẻ tín dụng. Khả năng khái quát hóa sang bối cảnh khác bị giới hạn, cần nêu ở phần Limitations.

---

## 6. Checklist hoàn thành

- [ ] Repo đúng cấu trúc; `environment.yml` chạy được; dữ liệu thô không bị commit
- [ ] Phần 3.1 (5 mục) và phần khám phá có tóm tắt cuối
- [ ] 6 câu hỏi đã chốt, mỗi người 2 câu, ma trận tiêu chí đạt yêu cầu, có ≥ 1 câu ML
- [ ] Mỗi câu: báo số dòng sau mỗi bước tiền xử lý, ≥ 2 biểu đồ có nhãn đầy đủ, câu trả lời có số cụ thể
- [ ] Câu ML: đủ 6 yêu cầu của đề
- [ ] Tổng kết, giới hạn, hướng phát triển, reflection của từng người
- [ ] README đầy đủ (thành viên & MSSV, phân công, dataset, công trình liên quan, câu hỏi, phát hiện, cách chạy)
- [ ] `LLM_USAGE.md` cập nhật
- [ ] *Restart & Run All* tất cả notebook không lỗi
- [ ] `slides.pdf`; tập dượt 15 phút; mỗi người nắm được phần của người khác

---

## 7. Lộ trình 3 tuần — 3 milestone

Mỗi milestone chỉ ghi **đến cuối tuần phải xong tới bước nào**, không chia việc cho từng người.

### Milestone 1 — Cuối tuần 1: Hiểu dữ liệu & chốt câu hỏi

*Hoàn thành giai đoạn 1 → 4.*

- Repo, môi trường và quy ước làm việc đã sẵn sàng; cả nhóm chạy được notebook trên máy mình.
- Xong phần thu thập & mô tả nguồn dữ liệu (5 mục của 3.1) và danh sách notebook Kaggle liên quan.
- Xong phần khám phá dữ liệu, có tóm tắt cuối và kế hoạch tiền xử lý.
- **Đã chốt 6 câu hỏi**: có người phụ trách, có động lực, ma trận tiêu chí đạt yêu cầu, có ít nhất 1 câu ML. Danh sách câu hỏi đã ghi vào README.

### Milestone 2 — Cuối tuần 2: Có kết quả sơ bộ cho cả 6 câu

*Hoàn thành phần lớn giai đoạn 5.*

- Cả 6 câu đã xong tiền xử lý (có báo số dòng) và phân tích chính, có biểu đồ nháp và câu trả lời sơ bộ bằng số.
- Câu ML đã có baseline và ít nhất 2 mô hình trong `Pipeline`, đã tuning bằng CV trên tập train. **Chưa đụng tới tập test.**
- Cả nhóm đã họp xem kết quả, quyết định câu nào cần sửa câu hỏi hoặc quay lại tiền xử lý.

### Milestone 3 — Cuối tuần 3: Hoàn thiện & sẵn sàng thuyết trình

*Hoàn thành giai đoạn 5 (phần còn lại) → 7.*

- Cả 6 câu đã hoàn thiện: biểu đồ có nhãn đầy đủ, câu trả lời có số cụ thể, có ý nghĩa thực tế và giới hạn. Đã làm xong các kiểm tra độ vững và độ bất định.
- Câu ML đã đánh giá trên tập test **một lần**, có phân tích lỗi và diễn giải mô hình.
- Xong phần tổng kết, giới hạn, hướng phát triển và reflection của từng người.
- README, `LLM_USAGE.md` và `slides.pdf` hoàn chỉnh; *Restart & Run All* không lỗi.
- Đã tập dượt 15 phút và đọc chéo phần của nhau trước buổi Q&A.

> Gợi ý: giữ lại **2–3 ngày cuối tuần 3** làm vùng đệm. Giai đoạn 3–5 hay phải lặp lại, nên đừng dồn toàn bộ việc hoàn thiện vào sát hạn.
