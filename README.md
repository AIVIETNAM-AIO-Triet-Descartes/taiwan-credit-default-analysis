# Taiwan Credit Card Default Analysis

Đồ án cuối kỳ môn **CSC17104 – Programming for Data Science** (FIT@HCMUS).

## Thành viên

| Họ tên | MSSV | Câu hỏi phụ trách |
|---|---|---|
| Phạm Trường Quỳnh | 24120426 | Q1 (A1), Q4 (D-2) |
| Thân Nguyễn Quang Triệu | 24120475 | Q2 (B2), Q6 (M2) |
| Trịnh Vỹ Triết | 24120474 | Q3 (C4), Q5 (M1) |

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

**Dữ liệu ngoài đề xuất cho Q4 (FSC, tháng 4–9/2005)**

Từ thư mục gốc repo:

```bash
python scripts/download_q4_sources.py
python scripts/download_q4_sources.py --verify-only
```

Các PDF được lưu tại `data/raw/q4_fsc/` và không commit. Xem
[nguồn, định nghĩa, giấy phép và đánh giá E1–E4](docs/member_docs/quynh/Q4_SOURCES.md).
Nguồn/chỉ báo chờ nhóm review; phép ghép và phân tích Q4 chưa thực hiện.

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

*(Sẽ bổ sung khi hoàn thành phân tích.)*

## Bộ xử lý dữ liệu chung

Xem [hướng dẫn phần B](docs/member_docs/quynh/DATA_WORKFLOW.md) để dùng `load_clean()`, quy ước
tên cột/mã phân loại và cách chuyển bảng sáu tháng sang dạng dài.
Trong môi trường dự án, chạy kiểm tra bằng `python -m unittest discover -s tests -v`.
