# Dàn ý Slide và Chuẩn bị Vấn đáp Q2 & Q6 (Milestone 3)

- **Phụ trách:** Thân Nguyễn Quang Triệu (TV2 — MSSV: 24120475)
- **Thời lượng trình bày dự kiến:** ~3 phút cho Q2 & Q6 (trong tổng 10 phút thuyết trình của cả nhóm) + 5 phút hỏi–đáp.

---

## 1. Slide Q2 — Hành vi thanh toán trên sao kê: Trả toàn bộ, trả một phần và gần như không trả

### 1.1. Câu hỏi & Thiết kế phân tích (Slide `#q2`)
- **Câu hỏi nghiên cứu (B2):** Khi phân loại khách hàng theo tỷ lệ thực trả trên dư nợ sao kê kỳ trước ($\text{payment\_ratio}_t = \text{PAY\_AMT}_t / \text{BILL\_AMT}_{t-1}$, $t \in \{5..9\}$) thành 3 nhóm:
  - **Trả toàn bộ (`full`):** $\ge 100\%$ sao kê ($n = 7{,}926$),
  - **Trả một phần (`partial`):** từ $5\%$ đến $< 100\%$ sao kê ($n = 9{,}739$),
  - **Gần như không trả (`minimal`):** $< 5\%$ sao kê ($n = 10{,}929$),
  - và tách riêng nhóm **Không phát sinh dư nợ dương (`no_bill`):** $\text{BILL\_AMT}_{t-1} \le 0$ ($n = 1{,}406$),
  thì tỷ lệ vỡ nợ tháng 10/2005 chênh lệch ra sao và hành vi này ổn định tới mức nào qua 5 tháng?
- **Vì sao câu hỏi này quan trọng:** Khác với Q1 (dùng mã trạng thái quá hạn `PAY_*` do ngân hàng gán), Q2 đo trực tiếp **dòng tiền thực trả so với quy mô sao kê**, giúp tách bạch hai nhóm cùng không bị đánh dấu trễ hạn (`PAY = 0` hoặc `-1`) nhưng có sức khỏe tài chính khác hẳn nhau: khách trả hết sao kê và khách chỉ trả mức tối thiểu để xoay vòng nợ.

### 1.2. Kết quả định lượng & Biểu đồ chính (Slide `#q2-answer`)
- **Biểu đồ:** `slides/figures/q2_payment_behavior.png` (Trái: Tỷ lệ vỡ nợ theo hành vi chủ đạo 5 kỳ kèm 95% Wilson CI; Phải: Xu hướng tỷ lệ vỡ nợ của từng nhóm hành vi qua 5 tháng T5–T9 trên 150.000 cặp khách-tháng).
- **3 con số thông điệp chính:**
  1. **Bậc thang rủi ro tách biệt hoàn toàn:**
     - `full`: **14,69%** (`95% CI: [13,92%, 15,48%]`).
     - `partial`: **20,53%** (`95% CI: [19,74%, 21,34%]`) $\rightarrow$ cao hơn `full` **+5,84 điểm %** (`Bootstrap 95% CI: [+4,69, +6,96]`, rủi ro gấp **1,40 lần**).
     - `minimal`: **27,77%** (`95% CI: [26,94%, 28,62%]`) $\rightarrow$ cao hơn `full` **+13,08 điểm %** (`Bootstrap 95% CI: [+11,93, +14,20]`, rủi ro gấp **1,89 lần**) và cao hơn `partial` **+7,24 điểm %** (`Bootstrap 95% CI: [+6,09, +8,39]`).
  2. **Độ ổn định theo thời gian:** Thứ tự `full < partial < minimal` giữ nguyên ở cả **5/5 tháng riêng lẻ** (T5 $\rightarrow$ T9); **92,83%** khách có $\ge 2$ kỳ dư nợ dương chỉ giữ cố định 1 nhóm hành vi (**37,74%**) hoặc dao động giữa 2 nhóm (**55,09%**).
  3. **Kiểm tra độ vững (D6) & Phát hiện bất ngờ:**
     - Khi siết ngưỡng `minimal < 3%` (dưới mức thanh toán tối thiểu thông thường), tỷ lệ vỡ nợ vọt lên **46,16%** (`1.341` khách, gấp **3,14 lần** nhóm `full`).
     - Nhóm **`no_bill`** (`1.406` khách) có tỷ lệ vỡ nợ **31,15%** (`95% CI: [28,79%, 33,62%]`, cao hơn `full` **+16,47 điểm %**), do chứa 795 tài khoản đóng băng/ngưng giao dịch suốt 6 tháng (vỡ nợ 37,61% đã phát hiện ở Milestone 1).

---

## 2. Slide Q6 — Cảnh báo sớm rủi ro vỡ nợ: Cần quan sát bao nhiêu tháng?

### 2.1. Bài toán quyết định & Thiết kế chống rò rỉ (Slide `#q6`)
- **Câu hỏi nghiên cứu (M2):** Nếu hệ thống cảnh báo sớm (*Early Warning System – EWS*) chỉ quan sát **$k$ tháng đầu tiên** ($k \in \{3, 4, 5\}$, kết thúc ở T6, T7, T8/2005) thay vì đợi đủ 6 tháng (đến hết T9/2005) để dự báo vỡ nợ tháng 10/2005, thì hiệu năng `ROC-AUC` và `PR-AUC` suy giảm bao nhiêu?
- **Chống rò rỉ theo thời gian (Temporal Leakage Control – M2):** Tại cửa sổ $k$ tháng (tháng cuối $M = 3 + k$), `modeling.feature_columns_for_months(k)` và `ColumnTransformer(remainder="drop")` chỉ giữ lại các biến tĩnh và lịch sử tháng $4..M$, loại bỏ tuyệt đối mọi cột gốc và biến dẫn xuất của các tháng $> M$ (kiểm tra `assert` 0 cột rò rỉ).
- **Chốt mô hình cuối từ 5-fold CV trên `X_train` (M6):** Chọn mô hình có `CV ROC-AUC` cao nhất trên `X_train` ($24{,}000$ khách) cho từng cửa sổ (`RandomForest` ở $k = 3, 4, 5$ tháng; `HistGradientBoosting` ở $k = 6$ tháng) trước khi mở tập `X_test` ($6{,}000$ khách, $1{,}327$ vỡ nợ) đúng **1 lần**.

### 2.2. Kết quả trên tập Test, Phân tích lỗi & Diễn giải (Slide `#q6-answer`)
- **Biểu đồ:** `slides/figures/q6_auc_by_months.png` (Đường cong hiệu năng theo số tháng quan sát $k \in \{3, 4, 5, 6\}$ và tỷ lệ % sức phân biệt giữ được).
- **Kết quả định lượng trên `X_test` ($6{,}000$ khách):**
  - **$k = 3$ tháng (T4–T6):** `Test ROC-AUC = 0.7114` (`95% CI: [0.6957, 0.7281]`), `PR-AUC = 0.4552` — giữ được **91,1% tổng ROC-AUC** và **75,3%** phần hiệu năng vượt ngẫu nhiên (`AUC - 0.5`) so với mô hình 6 tháng (`0.7807`). Đặc biệt, **ML chỉ dùng 3 tháng đầu đã vượt quy tắc đơn giản ở tháng thứ 6 (`PAY_9`, `ROC-AUC = 0.6762`) tới `+3,51` điểm %** (`Bootstrap 95% CI: [+1,62, +5,55]`).
  - **$k = 4$ tháng (T4–T7):** `Test ROC-AUC = 0.7284` (`95% CI: [0.7127, 0.7443]`), `PR-AUC = 0.4747` — giữ được **93,3% tổng AUC** và **81,4%** phần vượt ngẫu nhiên.
  - **$k = 5$ tháng (T4–T8):** `Test ROC-AUC = 0.7478` (`95% CI: [0.7324, 0.7633]`), `PR-AUC = 0.4998` — giữ được **95,8% tổng AUC** và **88,3%** (`95% CI: [85,3%, 91,2%]`, tiệm cận ngưỡng 90%) phần vượt ngẫu nhiên, chỉ kém mốc 6 tháng `-3,29` điểm % AUC.
  - **$k = 6$ tháng (T4–T9):** `Test ROC-AUC = 0.7807` (`95% CI: [0.7665, 0.7954]`), `PR-AUC = 0.5535` — vượt quy tắc `PAY_9` **+10,45 điểm %** (`95% CI: [+8,94, +12,02]`).
- **Phân tích lỗi (`error_rate_by_group` ở ngưỡng cảnh báo sớm Top 20% rủi ro):**
  - Với nhóm khách **đã trễ hạn cả ở T6 và T9** ($472$ khách, $307$ vỡ nợ), mô hình 3 tháng bắt được gần như toàn bộ (**`miss_rate = 0,0%`**, so với `1,3%` ở mô hình 6 tháng).
  - Điểm mù chính của cảnh báo sớm 3 tháng nằm ở nhóm **852 khách đến tháng 6 vẫn trả đúng hạn nhưng phát sinh trễ hạn muộn ở tháng 7–9** ($353$ ca vỡ nợ): mô hình 3 tháng bỏ sót **`miss_rate = 73,7%`**, trong khi khi quan sát đủ 6 tháng tỷ lệ bỏ sót giảm xuống chỉ còn **`19,5%`** (giảm `-54,1` điểm %).
- **Diễn giải mô hình (`permutation_importance_table` trên cột gốc):**
  - Ở mốc **6 tháng**, `PAY_9` thống trị tuyệt đối (`importance = 0.0824 ± 0.0045`), gấp 4 lần biến đứng thứ hai là `LIMIT_BAL` (`0.0203`).
  - Ở mốc **3 tháng** (khi chưa có dữ liệu T7–T9), mô hình tự động phân bổ trọng số sang **nền tảng tín dụng và dòng tiền sao kê**: `LIMIT_BAL` vươn lên số 1 (`0.0338 ± 0.0035`), theo sau là `PAY_6` (`0.0297`), `BILL_AMT_6` (`0.0195`), `PAY_5` (`0.0148`), `PAY_AMT_6` (`0.0140`).

---

## 3. Chuẩn bị câu hỏi Vấn đáp (Q&A Prep cho TV2)

1. **Hỏi (Q2):** *Tại sao `payment_ratio` ở tháng $t$ lại chia cho `BILL_AMT` của tháng $t-1$ chứ không phải tháng $t$? Và tại sao chỉ có 5 kỳ từ tháng 5 đến tháng 9?*
   - **Trả lời:** Theo nghiệp vụ thẻ tín dụng và mô tả bộ dữ liệu UCI, `BILL_AMT_{t-1}` là số dư sao kê chốt vào cuối tháng $t-1$, còn `PAY_AMT_t` là số tiền khách thực nộp trong tháng $t$ để thanh toán cho chính tờ sao kê đó. Vì bộ dữ liệu chỉ bắt đầu từ tháng 4/2005 (không có cột `BILL_AMT_3` của tháng 3/2005), nên tỷ lệ trả nợ hợp lệ về mặt nhân quả chỉ xác định được cho 5 kỳ thanh toán từ tháng 5 đến tháng 9.

2. **Hỏi (Q2):** *Vì sao nhóm không có dư nợ sao kê (`no_bill`, $\text{BILL\_AMT}_{t-1} \le 0$) lại có tỷ lệ vỡ nợ cao tới 31,15%, cao hơn cả nhóm trả tối thiểu (`minimal`, 27,77%)?*
   - **Trả lời:** Nhóm `no_bill` chủ đạo qua 5 kỳ ($1{,}406$ khách) không phải là những người tiêu dùng tích cực trả hết nợ hàng tháng (nhóm đó có `BILL_AMT > 0` và `PAY_AMT >= BILL_AMT`, thuộc nhóm `full` với rủi ro chỉ 14,69%). Ngược lại, phần lớn nhóm `no_bill` chủ đạo chính là **795 tài khoản có `BILL_AMT = 0` và `PAY_AMT = 0` suốt cả 6 tháng** (tỷ lệ vỡ nợ 37,61% như đã khám phá ở mục 3.2.4 của Notebook 01) — tức các thẻ đã bị khóa/đóng băng hoặc ngưng giao dịch trước khi chuyển sang trạng thái vỡ nợ ở tháng 10.

3. **Hỏi (Q6):** *Làm sao đảm bảo thí nghiệm cắt cửa sổ $k = 3, 4, 5$ tháng không bị rò rỉ thông tin từ các tháng tương lai (ví dụ tháng 8, tháng 9) trong bước tạo biến dẫn xuất hay chuẩn hóa?*
   - **Trả lời:** Chúng tôi kiểm soát ở 3 lớp trong `src/modeling.py`:
     1. Hàm `add_derived_features(X)` tính `repayment_trajectory_M` chỉ dựa trên các cột `PAY_4..PAY_M` (`m <= end_m`), tuyệt đối không chạm vào các tháng sau $M$.
     2. Hàm `feature_columns_for_months(k)` chỉ liệt kê các cột gốc và biến dẫn xuất có hậu tố tháng $\le 3 + k$, và truyền vào `ColumnTransformer(..., remainder="drop")` để cắt bỏ hoàn toàn các cột tháng $> 3 + k$. Trong mục Q6.2, chúng tôi có câu lệnh `assert` kiểm tra tự động xác nhận `0 cột rò rỉ`.
     3. Toàn bộ `SimpleImputer`, `StandardScaler`, `OneHotEncoder` nằm trong `Pipeline`, chỉ `fit` trên phần `train` của từng fold CV.

4. **Hỏi (Q6):** *Tại sao ở Q6 tại $k = 3, 4, 5$ tháng mô hình chọn `RandomForest` còn ở $k = 6$ tháng lại chọn `HistGradientBoosting`? Nếu cố định một họ mô hình duy nhất qua cả 4 mốc thì kết luận có đổi không?*
   - **Trả lời:** Quy tắc chọn mô hình của nhóm ở mục Q6.3 (tuân thủ M6) là tại mỗi cửa sổ $k$, chọn mô hình có `5-fold CV ROC-AUC` trên `X_train` cao nhất. Thực tế trên cả `X_train` và `X_test`, hai mô hình cây phi tuyến (`RandomForest` và `HistGradientBoosting`) có hiệu năng sát nút nhau ở mọi cửa sổ (chênh lệch chỉ `0.0003` đến `0.0040` AUC: trên `X_test`, `RF` đạt `0.7114 -> 0.7284 -> 0.7478 -> 0.7767`, còn `HGB` đạt `0.7111 -> 0.7317 -> 0.7503 -> 0.7807`). Dù dùng mô hình tốt nhất từng cửa sổ hay cố định `RandomForest` / `HistGradientBoosting` xuyên suốt 4 cửa sổ thì toàn bộ kết luận về tốc độ suy giảm hiệu năng và việc mốc 3 tháng vượt quy tắc `PAY_9` 6 tháng đều giữ nguyên 100%.
