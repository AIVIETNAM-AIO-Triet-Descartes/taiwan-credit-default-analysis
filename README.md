# Taiwan Credit Card Default Analysis

Đồ án cuối kỳ môn **CSC17104 – Programming for Data Science** (FIT@HCMUS).

## Thành viên

| Họ tên | MSSV | Câu hỏi phụ trách |
| -------- | ---- | --------------------- |
|          |      |                       |
|          |      |                       |
|          |      |                       |

---

## Dataset

**Default of Credit Card Clients**: thông tin tín dụng, nhân khẩu học, lịch sử thanh toán và sao kê thẻ tín dụng của khách hàng một ngân hàng tại Đài Loan, trong 6 tháng từ **tháng 4 đến tháng 9 năm 2005**.

| Thông tin          | Chi tiết                                                                                                                                                                                                                           |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Nguồn              | [Kaggle – UCI Machine Learning](https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset) (bản gốc: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)) |
| Tác giả           | I-Cheng Yeh (Department of Information Management, Chung Hua University, Taiwan)                                                                                                                                                    |
| Bài báo gốc      | Yeh, I. C., & Lien, C. H. (2009). *The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients.* Expert Systems with Applications, 36(2), 2473–2480.                  |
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

*(Sẽ bổ sung: danh sách notebook liên quan trên Kaggle và điểm khác biệt trong cách tiếp cận của nhóm.)*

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

**4. Chạy notebook**

```bash
jupyter lab
```

Chạy các notebook trong `notebooks/` theo thứ tự số:

1. `01_collection_exploration.ipynb`
2. `02_analysis.ipynb`
3. `03_ml_question.ipynb`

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
│   ├── 02_analysis.ipynb
│   └── 03_ml_question.ipynb
└── slides.pdf
```

---

## Câu hỏi nghiên cứu

*(Sẽ bổ sung sau khi nhóm chốt 6 câu hỏi.)*

## Kết quả chính

*(Sẽ bổ sung khi hoàn thành phân tích.)*
