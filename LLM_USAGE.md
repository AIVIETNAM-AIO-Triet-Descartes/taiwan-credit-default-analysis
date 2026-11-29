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

### 3. Thiết kế Pipeline học máy trong `src/modeling.py` và phân tích sơ bộ Q2, Q6 (Milestone 2)

- **Ngày:** 2026-11-22
- **Công cụ:** Google Antigravity (Gemini)
- **Nội dung đã hỏi:**
  - Hỏi cách cài đặt 11 hàm trong `src/modeling.py` sao cho bước tạo biến dẫn xuất (`FunctionTransformer`) và bước tiền xử lý (`ColumnTransformer`: impute, scale, one-hot) nằm hoàn toàn trong một `sklearn.pipeline.Pipeline` và không bị rò rỉ thông tin từ các tháng tương lai khi cắt cửa sổ $k \in \{3, 4, 5, 6\}$ tháng cho câu Q6.
  - Nhờ gợi ý khung trình bày B0–B4 (định nghĩa vận hành, bảng khả thi F1–F10 / M1–M7, tiền xử lý có `log_step`, kiểm tra độ vững D6 cho Q2 và chạy 5-fold Stratified CV trên `X_train` cho Q6).
- **Tóm tắt câu trả lời của LLM:**
  - Thiết kế `feature_columns_for_months(n_months)` và `add_derived_features(X)` tạo biến dẫn xuất theo từng tháng có mặt trong cửa sổ (`utilization_ratio_4..M`, `payment_ratio_5..M`, `payment_behavior_5..M`, `repayment_trajectory_M` chỉ tính trên `PAY_4..PAY_M`), kết hợp `ColumnTransformer(remainder="drop")` để loại bỏ triệt để mọi cột của các tháng $> M$.
  - Cung cấp code kiểm증이 cho câu Q2 (`02_analysis.ipynb`) và chạy 5-fold `GridSearchCV` trên `X_train` (24.000 dòng) cho câu Q6 (`03_ml_question.ipynb`) với 2 baseline (`DummyClassifier`, `recent_status_baseline`) và 3 mô hình (`LogisticRegression`, `RandomForest`, `HistGradientBoosting`).
- **Cách đã dùng / chỉnh sửa:**
  - Đưa code vào `src/modeling.py`, thu gọn lưới tham số của `RandomForest` và `HistGradientBoosting` để thời gian chạy 5-fold CV qua 4 cửa sổ tháng nhanh và ổn định, đồng thời kiểm tra `assert` không có cột tương lai nào lọt vào từng cửa sổ $k = 3, 4, 5$ tháng.
  - Kiểm chứng toàn bộ số liệu thực tế của Q2 (tỉ lệ default theo hành vi chủ đạo: `full` 14,69%, `partial` 20,53%, `minimal` 27,77%, `no_bill` 31,15%; độ vững D6 ở ngưỡng `< 3%` đạt 46,16%) và kết quả 5-fold CV của Q6 trên `X_train` (`ROC-AUC` tăng từ `0.7200` ở 3 tháng lên `0.7355` ở 4 tháng, `0.7558` ở 5 tháng và `0.7868` ở 6 tháng; tuyệt đối chưa chạm vào `X_test`).

## 2026-11-13 — Hỗ trợ phần B, TV1 (Trường Quỳnh)

- Công cụ: Codex.
- Yêu cầu: cài đặt `config.py`, `data.py`, `reshape.py` theo kế hoạch chi tiết đã được lên ý tưởng và thảo luận chuẩn theo khung của leader.
- Cách dùng: AI sinh mã triển khai, bộ kiểm tra `tests/test_data_workflow.py` và
  hướng dẫn `docs/DATA_WORKFLOW.md`; không chỉ giải thích khái niệm.
- Quyết định triển khai: dùng mã 0 cho nhóm "không rõ", giữ nhóm "khác" riêng;
  giữ dòng và giá trị gốc ngoài các mã được quy định; phát hiện đổi tên hai lần,
  mã ngoài quy tắc và khóa khách-tháng không hợp lệ.
- Kiểm chứng do công cụ thực hiện: chạy 6 bài unittest, gồm CSV thật; đều đạt;
  kiểm tra giá trị/tháng khi chuyển dạng rồi khôi phục và SHA-256 CSV gốc.
- Trạng thái: chưa commit/push. Thành viên chưa được ghi nhận là đã tự đọc và
  xác nhận hiểu toàn bộ mã. Cần tự kiểm tra, sửa theo hiểu biết của mình và
  đối chiếu quy định dùng LLM của môn học trước khi đưa vào bài nộp.

## 2026-11-14 — Giải thích và gửi phần B để review

- Công cụ: Codex.
- Yêu cầu: phân tích luồng hoạt động các file/hàm phần B, sau đó commit và push nhánh cá nhân,
  tạo PR vào `feature/dev` theo quy trình leader.
- Cách dùng: AI giải thích luồng cấu hình, đọc/làm sạch, chuyển dạng; người dùng
  đã yêu cầu tiếp tục gửi phần B. Không ghi nhận việc này là review độc lập của nhóm.
- Kiểm tra trước khi gửi: cập nhật remote, xác nhận nhánh dựa trên `feature/dev`
  mới nhất; chạy lại 6 unittest (có CSV thật) và kiểm tra notebook 01 bằng kernel mới.
- Commit/push được thực hiện bởi Codex theo yêu cầu người dùng, dùng danh tính
  Git đã cấu hình trên máy. PR cần thành viên khác review trước khi merge;
  không tự ghi nhận bài làm đã đáp ứng quy định học thuật chỉ vì kiểm tra kỹ thuật đạt.

## 2026-11-14 — Task C: khám phá dữ liệu và mô tả nguồn, TV1

- Công cụ: Codex.
- Yêu cầu: hỗ trợ triển khai phần khám phá và mô tả dữ liệu thuộc phạm vi TV1
  trong notebook 01, bám sát yêu cầu môn học và kế hoạch của nhóm.
  Chuẩn bị code kiểm tra, bảng thống kê, biểu đồ và đối chiếu nguồn;
  giải thích phương pháp, đề xuất bản nháp nhận xét để người dùng
  xem xét và chỉnh sửa trước khi tích hợp vào notebook.
- Cách dùng: AI sinh code kiểm tra, bảng, hai biểu đồ và bảng bằng chứng nguồn.
  Sau đó AI viết bản nháp các đoạn nhận xét và mô tả; người dùng đã xem và
  đồng ý từng đoạn trước khi chèn vào notebook. Summary mới là đóng góp TV1,
  chưa thay thế tổng kết chung. Không ghi nhận các đoạn này là do người dùng tự viết.
- Giới hạn nguồn: đã đối chiếu UCI; công cụ không đọc được nội dung trang Kaggle
  hoặc toàn văn bài báo gốc. Chi tiết chưa xác minh được ghi rõ trong notebook.
- Kiểm chứng: notebook chạy lại bằng kernel credit-default mới; các kiểm tra
  số dòng, hồ sơ trùng, tỷ lệ theo tháng và SHA-256 CSV đạt; phần TV2/TV3 và
  thông tin thành viên được giữ nguyên. Hai biểu đồ đã được xem trực quan;
  sáu kiểm tra phần B đều đạt.
- Trạng thái tại thời điểm cập nhật nhật ký: chưa commit/push task C.

## 2026-11-14 — Tìm và bàn giao nguồn dữ liệu ngoài cho Q4

- Công cụ: Codex.
- Yêu cầu: phối hợp khảo sát và đánh giá nguồn dữ liệu bổ sung cho Q4,
  bám sát câu hỏi nghiên cứu và tiêu chí đã xác định trong kế hoạch nhóm.
  Hỗ trợ tìm kiếm nguồn chính thức, kiểm tra độ bao phủ thời gian,
  định nghĩa chỉ tiêu và điều kiện sử dụng; tổng hợp bằng chứng để nhóm
  thảo luận, lựa chọn nguồn và phương án khai thác phù hợp.
  Chuẩn bị hướng dẫn tải và kiểm tra dữ liệu nhằm bảo đảm khả năng tái lập.
- Cách dùng: AI tìm và tải sáu báo cáo FSC, trích dòng Total phục vụ kiểm tra nguồn,
  đọc chú thích và tuyên bố sử dụng dữ liệu; sinh bản nháp tài liệu nguồn,
  manifest URL/SHA-256 và script tải/kiểm tra. Chưa thực hiện phân tích Q4.
- Kiểm chứng: mỗi PDF được kiểm tra tháng, định dạng và hash, đã render/xem bảng;
  kiểm tra tải lại sáu file và xác nhận dữ liệu raw được gitignore.
- Bàn giao: đề xuất Revolving balance làm chỉ báo chính, tỷ lệ quá hạn 3–6 tháng
  làm chỉ báo bổ sung. E3 vẫn chờ chạy phép ghép và kiểm tra trong milestone 2;
  việc chọn nguồn/chỉ báo cuối cùng chờ nhóm review.
- Trạng thái tại thời điểm cập nhật nhật ký: chưa commit/push phần bàn giao nguồn Q4.

## 2026-11-23 — Rà soát và sửa các điểm còn lại của milestone 1

- Công cụ: Codex.
- Yêu cầu: đồng bộ nhánh cá nhân với nhánh tích hợp, rà trạng thái milestone 1
  và sửa các lỗi đã xác nhận. Mục Summary 3.2.6 chờ leader thông báo.
- Cách dùng: Codex kiểm tra nhánh Git và cập nhật bằng fast-forward, sửa đường
  dẫn manifest Q4 và các liên kết tài liệu, điền thông tin thành viên và tóm tắt
  sáu câu hỏi từ phân công hiện có. Codex đối chiếu UCI và trang nhà xuất bản
  để hiệu chỉnh DOI, giới hạn nguồn và chú thích mã PAY −2/0 trong Markdown
  của notebook 01. Các ô code và kết quả đã lưu của notebook được giữ nguyên.
- Kiểm chứng: 6/6 unittest đạt trên CSV thật, 25/25 ô code của notebook 01
  chạy bằng kernel mới và kiểm tra tính toàn vẹn dữ liệu đạt. Script xác minh
  6/6 PDF local và tải lại 6/6 PDF vào thư mục tạm, sau đó xác minh lại SHA-256.
  Các liên kết nội bộ trong tài liệu đã sửa trỏ tới đích tồn tại.
- Trạng thái: thay đổi đang ở local, chờ người dùng xem xét trước khi commit.

## 2026-11-25 — Rà soát và hoàn thiện cách trình bày Q1 cho M3

- **Công cụ.** Codex.
- Yêu cầu: rà Q1 trên bản M2 theo tiêu chí R1–R10. Giải thích cách đọc
  kết quả bằng số liệu trong notebook và trình phương án chỉnh để duyệt
  trước khi áp dụng.
- **Cách sử dụng.** Codex chạy lại notebook, trình bằng chứng và
  đề xuất cách diễn đạt. Quỳnh xem bản rà và duyệt phương án chỉnh
  Q1.3, Q1.5 và Q1.6. Theo phương án đã duyệt, Codex biên tập ba ô
  Markdown để làm rõ cỡ mẫu, thứ hạng quan sát được, cách đọc chênh
  lệch, ý nghĩa thực tế và giới hạn. Phần chỉnh sửa chỉ nằm ở nội dung
  trình bày.
- **Kiểm chứng.** Notebook 02 chạy đủ 12 ô code trong kernel mới và tạo
  lại hai hình Q1. Codex đối chiếu cỡ mẫu, thứ hạng, số ca, khoảng tin cậy
  và kết quả D6. Diff xác nhận notebook chỉ đổi ba ô Markdown của Q1.
- **Trạng thái cập nhật ngày 29/11.** Bản chỉnh đã tích hợp vào
  `feature/dev` qua PR #10. Vỹ Triết đã đọc chéo Q1.

## 2026-11-25 — Rà soát và hoàn thiện cách trình bày Q4 cho M3

- **Công cụ.** Codex.
- Yêu cầu: rà Q4 theo tiêu chí R1–R10. Kiểm tra phép ghép UCI–FSC,
  đối chiếu hai biểu đồ với bảng kết quả và trình các đề xuất chỉnh
  để duyệt trước khi áp dụng.
- **Cách sử dụng.** Quỳnh xem bản rà và duyệt phương án chỉnh Q4.
  Theo phương án đã duyệt, Codex biên tập Q4.3 và Q4.5 để ghi công FSC,
  minh họa diễn biến tháng 7–8 và diễn giải cách chọn kỳ cần xem kỹ hơn.
  Codex cũng chỉnh định dạng nhãn trục FSC ở biểu đồ 1 và lưu ảnh chạy lại.
- **Kiểm chứng.** Codex đối chiếu sáu số tổng với PDF FSC và xác minh
  6/6 PDF khớp SHA-256. Notebook 02 chạy đủ 12 ô code trong kernel
  mới sau khi chỉnh. Kết quả kiểm tra sáu khóa ghép, chênh lệch UCI/FSC
  và cả hai biểu đồ đạt. Sáu kiểm thử dữ liệu đều đạt.
- **Trạng thái cập nhật ngày 29/11.** Bản chỉnh đã tích hợp vào
  `feature/dev` qua PR #10. Vỹ Triết đã đọc chéo Q4.

## 2026-11-25 — Soạn bản nháp kết quả Q1 và Q4 cho README

- **Công cụ.** Codex.
- Yêu cầu: soạn bản nháp phần kết quả Q1 và Q4 cho README dựa trên
  số liệu đã kiểm chứng. Bổ sung ví dụ cụ thể và trình bản nháp
  để duyệt trước khi chèn.
- **Cách sử dụng.** Codex đối chiếu số liệu với Notebook 02 ở commit
  `505f432`, đề xuất câu chữ và trình hai phiên bản. Quỳnh duyệt bản
  chi tiết. Codex chèn hai mục, làm rõ phép so sánh tháng 9 với tháng 4
  và cập nhật ghi chú cũ về trạng thái phân tích Q4 trong README.

## 2026-11-27 — Đồng bộ dự án sau khi tách notebook

- Công cụ: Codex.
- Yêu cầu: lấy phiên bản mới nhất từ `feature/dev` sau khi Triết tách
  notebook theo từng câu hỏi. Đối chiếu cấu trúc mới, đồng bộ README
  và kiểm tra Q1, Q4 có chạy độc lập được không.
- Cách dùng: Codex lấy các commit mới và cập nhật trên một nhánh riêng.
  Bản README đã duyệt được ghép với hướng dẫn chạy sáu notebook của
  nhóm. Codex cập nhật liên kết, ghi chú chạy lại và chạy Q1, Q4
  trong hai kernel riêng để đối chiếu kết quả.

## 2026-11-28 — Hoàn thiện tự chấm và nhận xét Q1/Q4

- Công cụ: Codex.
- Yêu cầu: cập nhật từ `feature/dev`, đọc cấu trúc notebook mới và
  hỗ trợ điền bảng R1–R10 cùng nhận xét ngắn cho Q1 và Q4.
- Cách dùng: Codex đối chiếu số liệu, biên tập các ô Markdown và
  dẫn bản đọc chéo của Vỹ Triết làm bằng chứng. Mục R10 ghi theo
  xác nhận của Quỳnh rằng có thể giải thích phương pháp và kết quả.
  Codex chạy lại Q1 và Q4 trong kernel riêng để kiểm tra phần chữ.

## 2026-11-29 — Hoàn thiện slide Q1 và Q4 cho bản nộp M3

- Công cụ: Codex.
- Yêu cầu: rà các slide Q1, Q4 và phần tổng kết liên quan. Sau khi
  duyệt kế hoạch, chỉnh sáu trang đã chốt, xuất PDF nháp và trình
  bản trước/sau để duyệt.
- Cách dùng: Quỳnh duyệt phạm vi và nội dung theo kế hoạch từng
  trang. Codex đối chiếu số liệu với notebook, chỉnh HTML trên
  nhánh cá nhân và dùng Chrome qua Playwright để xuất PDF nháp.
  Kết quả dùng các số liệu và biểu đồ đã có trong notebook.
- Kiểm chứng: Codex kiểm tra trực quan sáu trang đã chỉnh, đối chiếu
  nội dung PDF với notebook và so ảnh từng trang với bản gốc xuất
  cùng thiết lập. PDF có 26 trang, trong đó 20 trang giống bản gốc.
  Bản chỉnh và danh sách file được trình Quỳnh xem trước khi commit.

## 2026-11-29 — Kiểm tra độ vững Q4 và chỉnh diễn giải Q1 sau đọc chéo

- Công cụ: Codex.
- Yêu cầu: đối chiếu góp ý của Vỹ Triết về mã PAY = 1 tháng 9,
  thử hai ngưỡng đếm trễ hạn, đánh giá ảnh hưởng đến Q1/Q4 và
  đồng bộ notebook, README, slide theo kế hoạch đã duyệt.
- Cách dùng: Vỹ Triết phát hiện điểm bất thường trong Q4 và đề
  xuất phép thử. Codex đối chiếu sáu cột PAY theo ID với CSV UCI
  công bố, chạy phép thử và giải thích giới hạn của đối chiếu FSC.
  Quỳnh xem kết quả, chốt giữ nguyên bảng toàn mẫu và phân tích
  chính của Q1, rồi duyệt kế hoạch chỉnh. Codex thêm ô D6 vào Q4,
  chỉnh diễn giải Q1 và đồng bộ phần trình bày.
- Sau khi xem bản nháp, Quỳnh góp ý rằng ô số dùng hai ngưỡng
  trong khi biểu đồ chỉ vẽ ngưỡng chính. Codex rút gọn slide 14–15
  để chỉ trình bày PAY ≥ 1 và giữ phép thử D6 trong notebook Q4.
- Kiểm chứng: chạy riêng Notebook 01 (25 ô), Q1 (7 ô) và Q4 (7 ô)
  trong các kernel mới. Q1 giữ nguyên các kết quả chính. Q4 ghép
  đủ sáu tháng và tái lập cả hai ngưỡng cùng CI bootstrap. CSV
  giữ nguyên hàm băm và 6/6 PDF nguồn FSC đúng snapshot.
  PDF nháp có 26 trang. So ảnh và xem trực tiếp xác nhận thay đổi
  trình bày chỉ ở trang 14 và 15.
