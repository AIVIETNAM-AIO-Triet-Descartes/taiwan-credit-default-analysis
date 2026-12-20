# Taiwan Credit Card Default Analysis

Đồ án cuối kỳ môn **CSC17104 – Programming for Data Science** (FIT@HCMUS).

**Repo GitHub:** <https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis>

## Thành viên

| Họ tên | MSSV | Câu hỏi phụ trách |
|---|---|---|
| Phạm Trường Quỳnh | 24120426 | Q1 (A1), Q4 (D-2) |
| Thân Nguyễn Quang Triệu | 24120475 | Q2 (B2), Q6 (M2) |
| Trịnh Vỹ Triết | 24120474 | Q3 (C4), Q5 (M1) |

### Phân công công việc

| Thành viên | Module trong `src/` | Notebook 01 (3.1, 3.2) | Câu hỏi và slide | Việc khác |
|---|---|---|---|---|
| Phạm Trường Quỳnh | `config.py`, `data.py`, `reshape.py` (đọc, làm sạch, chuyển dạng; kiểm thử trong `tests/`) | 3.1.4 Collection method · 3.2.1 Overview · cột `PAY_*` trong 3.2.3 · tổng hợp 3.2.6 Summary | Q1, Q4 và slide Q1, Q4 | Tìm và kiểm chứng nguồn dữ liệu ngoài FSC cho Q4; rà soát M3 cho Q3, Q5; tích hợp Q2, Q6 và xuất `slides.pdf` bản nộp |
| Thân Nguyễn Quang Triệu | `features.py`, `modeling.py` (biến dẫn xuất, `Pipeline` học máy dùng chung cho Q5, Q6) | 3.1.1 Subject · 3.1.2 Source · `BILL_AMT`, `PAY_AMT` trong 3.2.2 · 3.2.4 Missing data | Q2, Q6 và slide Q2, Q6 | Đọc chéo Q3, Q5 |
| Trịnh Vỹ Triết | `stats.py`, `plotting.py`, `evaluation.py` | 3.1.3 License · 3.1.5 Motivation · `LIMIT_BAL`, `AGE` trong 3.2.2 · `SEX`, `EDUCATION`, `MARRIAGE` và nhãn trong 3.2.3 · 3.2.5 Relationships | Q3, Q5 và slide Q3, Q5 | Lập kế hoạch, quy trình phân tích và các milestone (`docs/`); khung slide; mục *Các phân tích công khai đã có*; đọc chéo Q1, Q4 |

Cả nhóm cùng thống nhất quy tắc làm sạch dữ liệu, chọn 3–5 phát hiện chính ở mục 3.5 và hoàn thiện README.

---

## Dataset

**Default of Credit Card Clients**: thông tin tín dụng, nhân khẩu học, lịch sử thanh toán và sao kê thẻ tín dụng của khách hàng thẻ tín dụng tại Đài Loan, trong 6 tháng từ **tháng 4 đến tháng 9 năm 2005**.

| Thông tin          | Chi tiết                                                                                                                                                                                                                           |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Nguồn              | [Kaggle – UCI Machine Learning](https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset) (bản gốc: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)) |
| Tác giả           | I-Cheng Yeh (Department of Information Management, Chung Hua University, Taiwan)                                                                                                                                                    |
| Bài báo gốc      | Yeh, I. C., & Lien, C. H. (2009). *The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients.* Expert Systems with Applications, 36(2), 2473–2480. [DOI](https://doi.org/10.1016/j.eswa.2007.12.020) |
| Giấy phép         | Kaggle: CC0 Public Domain · UCI: CC BY 4.0                                                                                                                                                                                         |
| Kích thước       | 30.000 dòng × 25 cột; mỗi dòng là **một khách hàng**                                                                                                                                                                 |
| Định dạng        | `UCI_Credit_Card.csv`                                                                                                                                                                                                             |
| Đơn vị tiền tệ | Đài tệ (NT$)                                                                                                                                                                                                                     |

### Các nhóm cột

| Nhóm                 | Cột                                          | Ý nghĩa                                                                                     |
| --------------------- | --------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Định danh           | `ID`                                        | Mã khách hàng                                                                              |
| Hạn mức             | `LIMIT_BAL`                                 | Hạn mức tín dụng được cấp (cho cá nhân và gia đình)                              |
| Nhân khẩu học      | `SEX`, `EDUCATION`, `MARRIAGE`, `AGE` | Giới tính, trình độ học vấn, tình trạng hôn nhân, tuổi                            |
| Trạng thái trả nợ | `PAY_0`, `PAY_2` … `PAY_6`             | Tình trạng thanh toán từng tháng, từ tháng 9 (`PAY_0`) lùi về tháng 4 (`PAY_6`) |
| Dư nợ sao kê       | `BILL_AMT1` … `BILL_AMT6`                | Số dư trên sao kê từng tháng, từ tháng 9 lùi về tháng 4                            |
| Số tiền đã trả   | `PAY_AMT1` … `PAY_AMT6`                  | Số tiền khách thanh toán từng tháng, từ tháng 9 lùi về tháng 4                     |
| Nhãn                 | `default.payment.next.month`                | 1 = vỡ nợ (default) vào tháng 10/2005, 0 = không                                         |

### Các phân tích công khai đã có

Bộ dữ liệu này rất phổ biến: trang Kaggle của dataset có khoảng 580 notebook công khai (xem ngày 13/11/2026). Dưới đây là 4 notebook được bình chọn nhiều nhất, sắp theo số lượt vote.

| Notebook | Tác giả | Hướng tiếp cận |
| -------- | ------- | -------------- |
| [Credit Card Default: a very pedagogical notebook](https://www.kaggle.com/code/lucabasa/credit-card-default-a-very-pedagogical-notebook) | lucabasa | Notebook học tập: chạy cây quyết định trước khi xử lý dữ liệu, sau đó khám phá biến phân loại và biến số, làm sạch, tạo đặc trưng, thử các cách lấy mẫu để cân bằng nhãn, rồi so sánh Random Forest, AdaBoost và Gradient Boosting |
| [Default of Credit Card Clients - Predictive Models](https://www.kaggle.com/code/gpreda/default-of-credit-card-clients-predictive-models) | gpreda | Khám phá ngắn (hạn mức, tương quan, giới tính/học vấn/hôn nhân theo hạn mức), trọng tâm là so sánh các mô hình cây (Random Forest, AdaBoost, CatBoost, XGBoost…) bằng AUC, feature importance và confusion matrix |
| [Credit Card Default Prediction](https://www.kaggle.com/code/bansodesandeep/credit-card-default-prediction) | bansodesandeep | EDA theo từng biến, cân bằng nhãn bằng SMOTE, one-hot encoding, so sánh Logistic Regression, SVC, Decision Tree, Random Forest và XGBoost (có tuning) bằng ROC AUC |
| [EDA and Logistic Regression](https://www.kaggle.com/code/fegadeharish/eda-and-logistic-regression) | fegadeharish | EDA mô tả rồi dự đoán default bằng Logistic Regression |

**Điểm chung của các notebook trên:** mục tiêu là *dự đoán default cho chính xác nhất*; phần EDA mô tả từng biến một; mô hình được đánh giá bằng accuracy hoặc AUC trên toàn bộ tập kiểm tra.

**Điểm khác của nhóm:**

- **Câu hỏi non-ML là câu hỏi phân tích, không phải bước đệm cho mô hình.** Nhóm khai thác chiều thời gian 6 tháng (quỹ đạo trả nợ, mức trả so với dư nợ kỳ trước), kiểm soát biến gây nhiễu (so sánh trong từng tầng) và báo khoảng tin cậy cho mọi con số dùng để kết luận.
- **Câu hỏi ML gắn với một quyết định cụ thể:** chọn top X% khách để gọi nhắc nợ trong giới hạn ngân sách, và cần quan sát bao nhiêu tháng thì cảnh báo sớm mới đủ tốt. Mô hình được đánh giá theo quyết định đó (recall trong top X%), không chỉ bằng một điểm AUC.
- **Quy trình ML chặt hơn:** toàn bộ tiền xử lý nằm trong `Pipeline`, mô hình được so với baseline tầm thường, và tập test chỉ dùng một lần.

*(Danh sách câu hỏi cụ thể: xem mục [Câu hỏi nghiên cứu](#câu-hỏi-nghiên-cứu).)*

---

## Cài đặt môi trường

Yêu cầu: đã cài [Miniconda](https://docs.conda.io/en/latest/miniconda.html) hoặc Anaconda.

**1. Clone repo**

```bash
git clone https://github.com/<owner>/taiwan-credit-default-analysis.git
cd taiwan-credit-default-analysis
```

**2. Tạo và kích hoạt môi trường**

```bash
conda env create -f environment.yml
conda activate credit-default
```

Khi `environment.yml` có thay đổi, cập nhật môi trường bằng:

```bash
conda env update -f environment.yml --prune
```

**3. Tải dữ liệu**

Tải file `UCI_Credit_Card.csv` từ [trang Kaggle của dataset](https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset), giải nén nếu cần, rồi đặt vào:

```
data/raw/UCI_Credit_Card.csv
```

> Thư mục `data/` không được commit lên Git.

**Dữ liệu ngoài cho Q4 (FSC, tháng 4–9/2005)**

Từ thư mục gốc repo:

```bash
python scripts/download_q4_sources.py
python scripts/download_q4_sources.py --verify-only
```

Các PDF được lưu tại `data/raw/q4_fsc/` và không commit. Xem
[nguồn, định nghĩa, giấy phép và đánh giá E1–E4](docs/member_docs/quynh/Q4_SOURCES.md).
Notebook Q4 dùng bảng trích FSC để ghép số liệu theo tháng. [Xem kết quả chính của Q4](#kết-quả-chính).

**4. Chạy notebook**

```bash
jupyter lab
```

Chạy `01_collection_exploration.ipynb` trước. Sau đó mỗi câu hỏi có một notebook riêng, chạy độc lập với nhau:

| Notebook | Câu hỏi |
| --- | --- |
| `02_q1_repayment_trajectory.ipynb` | Q1 — quỹ đạo trả nợ (non-ML) |
| `02_q2_payment_behavior.ipynb` | Q2 — trả toàn bộ / một phần / gần như không trả (non-ML) |
| `02_q3_limit_vs_risk.ipynb` | Q3 — hạn mức và rủi ro (non-ML) |
| `02_q4_macro_context.ipynb` | Q4 — bối cảnh ngành thẻ (non-ML) |
| `03_q5_call_budget.ipynb` | Q5 — ngân sách gọi nhắc nợ (ML) |
| `03_q6_early_warning.ipynb` | Q6 — cảnh báo sớm (ML) |

Hai notebook ML chia train/test bằng cùng `random_state`, nên dùng đúng một tập test.

Cách đọc các notebook (quy trình phân tích và ý nghĩa các mã B0–B6, D1–D6, F, E, M, R xuất hiện trong notebook): xem [`notebooks/README.md`](notebooks/README.md).

**5. Cập nhật slide**

Slide được viết bằng HTML trong `slides/slides.html` (mở bằng trình duyệt, dùng ← → để chuyển slide). Sau khi chạy lại notebook, xuất lại biểu đồ dùng trong slide:

```bash
python scripts/export_slide_figures.py
```

Rồi in `slides/slides.html` ra `slides.pdf` ở thư mục gốc: mở bằng Chrome, Ctrl+P → *Save as PDF*, khổ giấy mặc định của trang (1920 × 1080), lề *None*, bật *Background graphics*.

---

## Cấu trúc thư mục

```
taiwan-credit-default-analysis/
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── data/
│   ├── raw/          # dữ liệu gốc (không commit)
│   └── processed/    # dữ liệu sau tiền xử lý (không commit)
├── src/              # module Python dùng lại
├── notebooks/
│   ├── README.md                          # cách đọc notebook, ý nghĩa các mã quy trình
│   ├── 01_collection_exploration.ipynb
│   ├── 02_q1_repayment_trajectory.ipynb   # câu hỏi non-ML, mỗi câu một notebook
│   ├── 02_q2_payment_behavior.ipynb
│   ├── 02_q3_limit_vs_risk.ipynb
│   ├── 02_q4_macro_context.ipynb
│   ├── 03_q5_call_budget.ipynb            # câu hỏi ML
│   └── 03_q6_early_warning.ipynb
└── slides.pdf
```

---

## Câu hỏi nghiên cứu

| Câu | Chủ đề | Người phụ trách |
| --- | --- | --- |
| Q1 | Quỹ đạo trả nợ sáu tháng và tỷ lệ default trong cùng nhóm trạng thái trả nợ tháng gần nhất | Phạm Trường Quỳnh |
| Q2 | Rủi ro default theo nhóm trả toàn bộ, trả một phần hoặc gần như không trả | Thân Nguyễn Quang Triệu |
| Q3 | Mối liên hệ giữa hạn mức tín dụng được cấp và rủi ro default | Trịnh Vỹ Triết |
| Q4 | Diễn biến trễ hạn và dư nợ trong mẫu Đài Loan theo tháng, đối chiếu với số liệu ngành thẻ tín dụng | Phạm Trường Quỳnh |
| Q5 | Khả năng phát hiện khách hàng default khi chỉ có ngân sách gọi nhắc nợ cho một tỷ lệ khách nhất định | Trịnh Vỹ Triết |
| Q6 | Mức thay đổi khả năng dự báo default khi chỉ quan sát ba tháng đầu và số tháng tối thiểu cần có | Thân Nguyễn Quang Triệu |

Xem [Blueprint, mục 4.1](docs/contracts/BLUEPRINT.md#41-bộ-6-câu-nhóm-đã-chốt) để biết phạm vi và tiêu chí của từng câu.

## Kết quả chính

### Q1 · Lịch sử trả nợ và tỷ lệ vỡ nợ tháng sau

Hai khách có thể có cùng mã trả nợ tháng 9 nhưng có lịch sử trễ hạn khác nhau. Q1 so số tháng trễ trong **tháng 4–6** với **tháng 7–9/2005** để xếp khách vào bốn nhóm: *cải thiện*, *xấu đi*, *ổn định tốt* và *ổn định xấu*. Phần so sánh chính gồm **20.423 khách** có mã tháng 9 bằng **−1 hoặc 0**, vì mỗi mã có đủ khách và ca vỡ nợ ở cả bốn nhóm.

Trong cả hai mã, nhóm *ổn định tốt* có tỷ lệ vỡ nợ tháng 10 thấp nhất. Nhóm có tỷ lệ cao nhất quan sát được thay đổi theo mã: *xấu đi* ở mã −1 (**33,83%**) và *ổn định xấu* ở mã 0 (**28,64%**).

Ví dụ, trong số khách cùng mã **−1**, có **180/532** khách nhóm *xấu đi* vỡ nợ vào tháng 10 (**33,83%**), so với **653/4.746** khách nhóm *ổn định tốt* (**13,76%**). Chênh lệch là **20,08 điểm phần trăm** (khoảng tin cậy 95% từ **15,94 đến 24,04 điểm phần trăm**). Ở mã **0**, chênh lệch giữa hai nhóm này là **12,51 điểm phần trăm** (khoảng tin cậy 95% từ **8,59 đến 16,51 điểm phần trăm**). Trong mẫu này, lịch sử trả nợ giúp nhận ra những nhóm có tỷ lệ vỡ nợ khác nhau ngay cả khi họ có cùng mã tháng gần nhất.

[Xem bảng, biểu đồ và phương pháp của Q1](notebooks/02_q1_repayment_trajectory.ipynb).

### Q2 · Hành vi trả toàn bộ, trả một phần và gần như không trả

Q2 ghép khoản trả kỳ tháng 5–9/2005 với sao kê kỳ trước, rồi phân nhóm **30.000 khách** theo trung vị của các tỷ lệ tính được khi sao kê kỳ trước dương. Tỷ lệ vỡ nợ tháng 10/2005 là **14,69%** ở nhóm trả đủ (1.164/7.926), **20,53%** ở nhóm trả một phần (1.999/9.739) và **27,77%** ở nhóm gần như không trả (3.035/10.929). So với nhóm trả đủ, hai nhóm sau cao hơn lần lượt **5,84 điểm phần trăm** (CI 95% **4,70–6,94**) và **13,08 điểm phần trăm** (CI 95% **11,98–14,25**).

Thứ tự này giữ ở cả năm kỳ thanh toán. Khi dùng ngưỡng phân tích dưới 3% cho nhóm gần như không trả, **619/1.341 (46,16%)** khách trong nhóm vỡ nợ. Trong nhóm `no_bill`, tỷ lệ chung là **438/1.406 (31,15%)**. Tách nhóm này cho thấy **299/795 (37,61%)** khách có cả sáu sao kê và sáu khoản trả bằng 0 vỡ nợ, so với **139/611 (22,75%)** ở phần còn lại.

[Xem bảng, biểu đồ và phương pháp của Q2](notebooks/02_q2_payment_behavior.ipynb).

### Q3 · Hạn mức tín dụng có tương xứng với rủi ro không

Q3 chia khách thành **4 nhóm hạn mức** (theo tứ phân vị) và **3 tầng rủi ro** theo số tháng trễ hạn trong tháng 4–9/2005 (0, 1–2, 3–6 tháng), rồi so tỷ lệ vỡ nợ tháng 10 trong từng ô.

Hạn mức trung vị thấp hơn ở các tầng có nhiều tháng trễ hơn: giảm từ **160.000 NT$** (chưa trễ tháng nào) xuống **120.000** và **60.000 NT$**. Trên toàn bộ dữ liệu, nhóm hạn mức cao nhất (> 240k) vỡ nợ ít hơn nhóm thấp nhất (≤ 50k) **17,8 điểm phần trăm**. Khi so khách trong cùng tầng số tháng trễ rồi gộp ba tầng (Mantel–Haenszel), nhóm hạn mức cao có tỷ lệ vỡ nợ thấp hơn **7,6 điểm phần trăm** (khoảng tin cậy 95%: thấp hơn từ **6,4 đến 9,0** điểm). Mức giảm từ 17,8 còn 7,6 mô tả kết quả sau phân tầng, chưa định lượng tác động của hạn mức hay lịch sử trễ. Khi đếm tháng trễ theo `PAY ≥ 2` để bỏ mã 1 (gần như chỉ xuất hiện ở tháng 9), con số gộp là **6,6 điểm phần trăm**, nên kết luận không đổi.

Phát hiện bất ngờ: ở nhóm **trễ hạn 3–6 tháng**, tỷ lệ vỡ nợ cao ở mọi nhóm hạn mức (**56–62%**), còn chênh lệch giữa hai đầu hạn mức là **−4,7 điểm phần trăm** với khoảng tin cậy từ **−11,0 đến +1,3**, tức còn bất định; theo `PAY ≥ 2`, chênh lệch này là **+0,5 điểm phần trăm** (khoảng tin cậy từ −6,3 đến +7,6). **808 khách** có hạn mức trên 140.000 NT$ trong nhóm này (336/542 và 149/266 vỡ nợ, gấp khoảng **2,5–2,8 lần** mức chung 22,1%) là nhóm hồ sơ đáng rà kỹ. Kết quả chỉ mô tả mối liên hệ trong mẫu, không kết luận nhân quả.

[Xem bảng, biểu đồ và phương pháp của Q3](notebooks/02_q3_limit_vs_risk.ipynb).

### Q4 · Diễn biến trễ hạn và dư nợ trong mẫu UCI và toàn ngành thẻ

Q4 ghép dữ liệu theo **sáu tháng từ tháng 4 đến tháng 9/2005**. Mỗi tháng, UCI cho biết tỷ lệ trễ hạn và dư nợ sao kê trung bình của **30.000 khách trong mẫu**. FSC công bố **tổng dư nợ xoay vòng toàn ngành thẻ tín dụng Đài Loan**. Phép ghép giữ đủ sáu tháng, với **0 tháng lệch** giữa hai nguồn.

Từ tháng 4 đến tháng 9, dư nợ sao kê trung bình tăng **12.351,57 NT$ mỗi khách** và tổng dư nợ xoay vòng toàn ngành tăng **14.665.900 nghìn NT$**. Trong mẫu UCI, tỷ lệ khách có `PAY ≥ 1` tăng **12,46 điểm phần trăm**, chủ yếu do số khách mã `1` tăng từ **0 lên 3.688**. Với ngưỡng `PAY ≥ 2`, mức tăng còn **0,17 điểm phần trăm** (CI 95% từ **−0,22 đến +0,58**). FSC cung cấp bối cảnh toàn ngành cùng kỳ. Hai nguồn chưa cho biết vì sao mã `1` tập trung ở tháng 9.

Riêng từ **tháng 7 sang tháng 8**, số khách có `PAY ≥ 1` tăng từ **4.213 lên 4.438 trên cùng 30.000 khách**, tương ứng từ **14,04% lên 14,79%**. Tỷ lệ theo `PAY ≥ 2` cũng tăng từ **14,03% lên 14,70%**. Dư nợ sao kê trung bình tăng **2.165,92 NT$ mỗi khách**, trong khi tổng dư nợ xoay vòng FSC giảm **2.765.589 nghìn NT$**. Đây là một cặp tháng đáng xem kỹ hơn ở cấp khách hàng, vì hai chỉ tiêu của mẫu và chỉ tiêu toàn ngành đi khác hướng. Kết quả mô tả diễn biến trong sáu tháng quan sát được.

[Xem bảng, biểu đồ và phương pháp của Q4](notebooks/02_q4_macro_context.ipynb).

### Q5 · Gọi nhắc nợ cho top X% khách với ngân sách giới hạn

Q5 giả định ngân hàng chỉ gọi được **10% khách** và đo **recall@10%**: tỷ lệ ca vỡ nợ nằm trong 10% khách có điểm rủi ro cao nhất. Accuracy không phù hợp vì đoán "không ai vỡ nợ" đã đạt **77,9%**. Mô hình cuối (**HistGradientBoosting**) được chọn bằng kiểm định chéo 5-fold trên tập train, rồi đánh giá **một lần** trên tập test 6.000 khách.

Trên tập test, gọi 600 khách theo mô hình bắt được **31,7%** số ca vỡ nợ (khoảng tin cậy 95% từ **30,0% đến 33,5%**), với **70%** cuộc gọi trúng khách sắp vỡ nợ, gấp **3,2 lần** gọi ngẫu nhiên. Tuy nhiên, quy tắc đơn giản "gọi khách đang trễ lâu nhất ở tháng 9" bắt được **31,2%**; chênh lệch ước lượng **+0,5 điểm phần trăm** nhỏ và khoảng tin cậy bao gồm 0. Ở 20%, 30% và 50%, mô hình có recall cao hơn quy tắc (**+2,85**, **+8,43** và **+13,15 điểm phần trăm**), với khoảng tin cậy của chênh lệch đều nằm trên 0.

Phân tích lỗi cho thấy ở ngân sách 10%, mô hình chỉ chọn khách đang trễ ở tháng 9, và `PAY_9` là tín hiệu mạnh nhất đối với recall@10%. Vì vậy **667 ca vỡ nợ ở khách không ghi nhận trễ ở tháng 9** (`PAY_9 ≤ 0`; 667/906 = 73,6% số ca bị bỏ sót) không được gọi.

[Xem bảng, biểu đồ và phương pháp của Q5](notebooks/03_q5_call_budget.ipynb).

### Q6 · Cảnh báo sớm rủi ro vỡ nợ theo số tháng quan sát

Q6 dùng dữ liệu từ tháng 4 đến hết tháng 6, 7, 8 hoặc 9/2005 để xếp hạng rủi ro vỡ nợ tháng 10. Mỗi cửa sổ chọn mô hình bằng 5-fold CV trên **24.000 khách train** và đánh giá trên **6.000 khách test, trong đó có 1.327 ca vỡ nợ**. ROC-AUC trên test theo bốn cửa sổ là **0,7114, 0,7284, 0,7478 và 0,7807**. Average Precision (AP) lần lượt là **0,4552, 0,4747, 0,4998 và 0,5535**.

**3 tháng** là mốc sớm nhất đã thử vượt quy tắc `PAY_9` (**0,7114 so với 0,6762**, chênh **+3,51 điểm phần trăm AUC**, CI 95% theo cặp **+1,62 đến +5,55**). **6 tháng** là mốc đầu tiên đạt tiêu chí giữ ít nhất 90% phần ROC-AUC vượt mức ngẫu nhiên 0,5 theo ước lượng điểm. Mốc 5 tháng giữ **88,29%** trên test (CI 95% **85,27–91,18%**).

Ở ngưỡng danh sách khoảng 20%, hai mô hình 3 và 6 tháng lần lượt chọn **1.200 và 1.203 khách** do giữ đồng điểm ở ngưỡng. Với nhóm không ghi nhận trễ tháng 6 và có trễ tháng 9, tỷ lệ bỏ sót giảm từ **260/353 (73,65%)** xuống **69/353 (19,55%)**. Xáo trộn `PAY_9` ở mốc 6 tháng làm ROC-AUC giảm **0,0824**. Ở mốc 3 tháng, `LIMIT_BAL` có mức giảm cao nhất **0,0338** và phân tích giả định hạn mức đã được ghi nhận vào lúc dự báo.

[Xem bảng, biểu đồ và phương pháp của Q6](notebooks/03_q6_early_warning.ipynb).

### Phân tích mở rộng và kế hoạch hành động (mục Qx.E trong từng notebook)

Mỗi notebook câu hỏi có thêm mục **Qx.E** gồm các câu hỏi phụ, biểu đồ, nhận xét *Insight → Hành động đề xuất* và bảng kế hoạch hành động. Các con số then chốt:

| Câu | Câu hỏi phụ chính | Con số then chốt | Hành động đề xuất |
|---|---|---|---|
| Q1 | Rủi ro thay đổi thế nào theo thời gian kể từ lần trễ cuối, chuỗi trễ liên tiếp, khả năng hồi phục | Tháng trễ đầu tiên: 13,8% → 39,7%; vừa hồi phục vẫn 35,7%; trễ ≥ 3 tháng chỉ 10,4% tự hồi phục mỗi tháng | Liên hệ nhẹ từ tháng trễ đầu; giữ cờ theo dõi ≥ 3 tháng sau khi hồi phục |
| Q2 | Mức trả bao nhiêu thì rủi ro giảm; số kỳ trả 0 đồng; hành vi trả kết hợp trạng thái trễ | Trả 0 đồng tháng 9: 52,5% vỡ nợ, chứa 17,6% số ca; 1 kỳ trả 0 đồng: 15,7% → 36,0% | Cảnh báo ngay khi trả 0 đồng; khuyến khích trích nợ tự động |
| Q3 | Mức dùng hạn mức trong từng tầng; tiền chịu rủi ro theo ô hạn mức × tầng | Tầng 0 dùng > 100% hạn mức: 17,7% so với 8,2%; tầng 3–6 tháng hạn mức > 50k chứa 29,6% dư nợ vỡ nợ | Ngưỡng rà soát khi dùng ≥ 90% hạn mức; rà soát hạn mức nhóm trễ nặng trước |
| Q4 | Dòng vào/ra trễ hạn; rủi ro của mã 1; nguồn tăng dư nợ | Tháng 9: +2.380 khách trễ theo `PAY ≥ 1` nhưng −1.280 theo `PAY ≥ 2`; mã 1: 33,9%; 85,3% phần tăng dư nợ từ khách chưa từng trễ | Theo dõi dòng vào/ra; tầng cảnh báo riêng cho mã 1 |
| Q5 | Precision theo ngân sách; ngưỡng hòa vốn theo chi phí; hiệu chỉnh điểm; trùng lặp với quy tắc | 70% cuộc gọi trúng ở 10%; điểm ≥ 60% gồm 21,5% khách nhưng 52,6% số ca; hai danh sách 10% trùng 92% | Xếp kênh liên hệ theo điểm; ngân sách ≤ 10% dùng quy tắc `PAY_9` là đủ |
| Q6 | Recall theo ngân sách cho từng cửa sổ; độ ổn định danh sách; thời gian báo trước | Danh sách top 20% từ cuối T6 bắt 41% số ca sớm ~4 tháng; trùng 62% với danh sách cuối T9; 39% số ca không bao giờ được cảnh báo | Lập danh sách từ cuối tháng thứ 3, chấm lại mỗi tháng |

Các con số là quan hệ trong mẫu năm 2005, chưa phải hiệu quả của can thiệp. Ngưỡng chi phí ở Q5.E2 là kịch bản minh họa.

## Bộ xử lý dữ liệu chung

Xem [hướng dẫn phần B](docs/member_docs/quynh/DATA_WORKFLOW.md) để dùng `load_clean()`, quy ước
tên cột/mã phân loại và cách chuyển bảng sáu tháng sang dạng dài.
Trong môi trường dự án, chạy kiểm tra bằng `python -m unittest discover -s tests -v`.
