# Nhật ký sử dụng LLM (LLM Usage Log)

Tài liệu này ghi lại các lần sử dụng công cụ AI/LLM đáng kể của các thành viên trong quá trình thực hiện đồ án **Taiwan Credit Card Default Analysis** (CSC17104 – Programming for Data Science), tuân thủ quy định của đề bài: nêu rõ **công cụ sử dụng**, **nội dung đã hỏi**, và **cách nhóm đã kiểm chứng, sử dụng hoặc chỉnh sửa câu trả lời**.

---

## Phần của TV2 — Thân Nguyễn Quang Triệu (24120475)

### 1. Rà soát và gỡ lỗi các hàm tạo biến dẫn xuất trong `src/features.py` (Milestone 1)

- **Ngày:** 2026-11-12
- **Công cụ:** Google Antigravity (Gemini)
- **Nội dung đã hỏi:**
  - Nhờ kiểm tra bản cài đặt ban đầu của 4 hàm trong `src/features.py` (`utilization_ratio`, `payment_ratio`, `payment_behavior_group`, `repayment_trajectory`) xem đã đáp ứng đúng yêu cầu trong `docs/milestones/MILESTONE1.md` chưa và cách viết lệnh kiểm thử nhanh trên dữ liệu thật `UCI_Credit_Card.csv`.
- **Tóm tắt câu trả lời của LLM:**
  - Chỉ ra rằng trong dữ liệu thật `UCI_Credit_Card.csv`, các cột `BILL_AMT_4..9` có khoảng 590–688 dòng mang giá trị âm (khách thanh toán dư kỳ trước), nên việc đặt `if (df[bill_col] < 0).any(): raise ValueError(...)` trong `utilization_ratio` và `payment_ratio` sẽ làm hàm dừng đột ngột khi chạy.
  - Chỉ ra lỗi xung đột kiểu dữ liệu trong `np.select(conditions, ["full", "partial", "minimal"], default=np.nan)` trên NumPy 2.x / Python 3.12 (`TypeError` do trộn `str` và `float`) và việc `np.select` trả về `ndarray` làm mất `index` của `DataFrame`.
  - Gợi ý dùng `pd.Series(..., index=df.index, dtype="object")` cho các hàm phân nhóm và thêm fallback `[f"PAY_{m}" for m in range(4, 10)]` khi `config.PAY_STATUS_COLS` chưa được khởi tạo.
- **Cách đã dùng / chỉnh sửa:**
  - Chỉnh lại `utilization_ratio` để giữ nguyên tỉ lệ âm mặc định (phản ánh số dư tín dụng dương của khách) và bổ sung tham số `clip_negative=False` phục vụ kiểm tra độ vững (D6) sau này.
  - Bỏ điều kiện quăng lỗi khi `BILL_AMT < 0` ở `payment_ratio`, giữ logic `.where(df[bill_col] > 0, np.nan)` để gán `NaN` cho mọi trường hợp dư nợ kỳ trước $\le 0$.
  - Chuyển `payment_behavior_group` và `repayment_trajectory` sang trả về `pd.Series` giữ nguyên `index`, sau đó chạy kiểm thử trực tiếp trên 30.000 dòng của `UCI_Credit_Card.csv` trong môi trường Conda `credit-default` để xác nhận kích thước và phân bố các nhóm.

### 2. Tổng hợp thông tin nguồn dữ liệu (3.1.1, 3.1.2) và khám phá nhóm cột tiền tệ & dữ liệu khuyết (3.2.2, 3.2.4) (Milestone 1)

- **Ngày:** 2026-11-12
- **Công cụ:** Google Antigravity (Gemini)
- **Nội dung đã hỏi:**
  - Hỏi cách đối chiếu sự khác biệt giữa phiên bản dữ liệu trên Kaggle (`UCI_Credit_Card.csv`) và bản gốc trên UCI Machine Learning Repository (`default of credit card clients.xls`) cho mục `3.1.2. Source`.
  - Nhờ gợi ý cấu trúc bảng thống kê tổng hợp (mean, median, IQR, skewness, số dòng âm, số dòng bằng 0, ngoại lai theo IQR và $|Z| > 3$) cho 12 cột `BILL_AMT_4..9`, `PAY_AMT_4..9` ở mục `3.2.2` và bảng thống kê các dạng "khuyết thông tin ẩn" (undocumented codes) ở mục `3.2.4`.
- **Tóm tắt câu trả lời của LLM:**
  - Tóm tắt điểm khác nhau về định dạng giữa bản `.xls` trên UCI (2 dòng header `X1..X23, Y`, tên cột mục tiêu có khoảng trắng) và bản `.csv` trên Kaggle (1 dòng header, tên cột mục tiêu nối bằng dấu chấm `default.payment.next.month`).
  - Cung cấp đoạn code Python tính bảng thống kê mô tả, vẽ 4 biểu đồ (boxplot `BILL_AMT`, boxplot `PAY_AMT`, xu hướng Mean vs Median qua 6 tháng, histogram `utilization_ratio` tháng 9) và đoạn code kiểm tra tần suất các mã ngoài tài liệu gốc (`EDUCATION` $\in \{0, 5, 6\}$, `MARRIAGE = 0`, `PAY_*` $\in \{-2, 0\}$) cùng nhóm 795 tài khoản không hoạt động suốt 6 tháng.
- **Cách đã dùng / chỉnh sửa:**
  - Đưa code vào `notebooks/01_collection_exploration.ipynb`, thêm cơ chế `try ... except NotImplementedError` để notebook vẫn chạy độc lập được trong khi chờ `src/data.py` của TV1 hoàn thiện.
  - Chạy thực thi toàn bộ notebook trên tập dữ liệu thật 30.000 dòng và đối chiếu, hiệu chỉnh lại toàn bộ con số trong phần nhận xét Markdown (độ lệch skewness, số lượng ngoại lai IQR/$|Z|>3$, tỉ lệ 86,46% khách có mã `PAY_*` $\in \{-2, 0\}$ và tỉ lệ default 37,61% của 795 tài khoản không hoạt động) để khớp chính xác với kết quả tính toán thực tế từ dữ liệu.
