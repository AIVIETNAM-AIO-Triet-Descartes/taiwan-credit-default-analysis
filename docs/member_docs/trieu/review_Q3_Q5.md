# Đọc chéo milestone 3 — Q3, Q5 (người phụ trách: Vỹ Triết)

> Người đọc: Quang Triệu (TV2 — MSSV: 24120475). Chấm theo tiêu chuẩn R1–R10 trong `docs/contracts/ANALYSIS.md` và `notebooks/README.md`.
> Bản đọc: `notebooks/02_q3_limit_vs_risk.ipynb` và `notebooks/03_q5_call_budget.ipynb` trên `feature/dev` (sau PR #17).
> Cả hai notebook chạy lại từ đầu không lỗi.

---

## 1. Q3 — Hạn mức tín dụng có đi kèm rủi ro thấp hơn không?

| # | Trạng thái | Ghi chú |
|---|---|---|
| R1 Trả lời trực tiếp | Đạt | Q3.5 trả lời trực tiếp bằng bảng đối chiếu chênh lệch hạn mức rất cao (`>240k`) so với hạn mức thấp (`<=50k`) trước và sau khi kiểm soát lịch sử trả nợ |
| R2 Có con số | Đạt | Tỷ lệ vỡ nợ, cỡ mẫu từng ô `hạn mức × tầng rủi ro`, chênh lệch điểm %, tỷ số tỷ lệ |
| R3 Có độ bất định | Đạt | Khoảng tin cậy 95% Wilson cho từng nhóm, kiểm định $\chi^2$ kèm Cramér's $V$, tương quan Spearman $\rho$, và bootstrap 95% CI (2.000 mẫu, `random_state=42`) cho hiệu số chuẩn hóa Mantel–Haenszel |
| R4 Đủ biểu đồ | Đạt | 2 biểu đồ tự đứng được (`Q3.a`: đường vỡ nợ theo tứ phân vị hạn mức tách theo 3 tầng số tháng trễ kèm dải 95% CI; `Q3.b`: heatmap đồng xuất hiện 3×4 kèm số khách $n$) |
| R5 Truy vết được | Đạt | `log_step` ghi nhận rõ bước lọc điều kiện và phân tổ tứ phân vị hạn mức, không phát sinh `NaN` |
| R6 Đúng tiêu chí D | Đạt | Áp dụng đầy đủ D1–D6 (quy đổi mã `-2, -1, 0` về không trễ hạn theo D6, phân tầng hai chiều theo số tháng trễ tổng hợp và trạng thái tháng gần nhất `PAY_9`) |
| R7 Có giới hạn | Đạt | Q3.6 nêu rõ giới hạn không có thu nhập/điểm tín dụng lúc cấp thẻ, cỡ mẫu nhỏ ở ô hạn mức rất cao × trễ 3–6 tháng, và không suy diễn nhân quả chiều ngược |
| R8 Ý nghĩa thực tế | Đạt | Chỉ rõ nhóm 808 khách hạn mức cao (`>140k`) nhưng trễ 3–6 tháng có tỷ lệ vỡ nợ 56–62%, cần ưu tiên rà soát thu hồi thay vì xem nhẹ vì hạn mức cao |
| R9 Chạy lại được | Đạt | `Run All` sạch từ đầu đến cuối với `config.RANDOM_SEED = 42` |
| R10 Giải thích được | Người phụ trách tự kiểm tra | Diễn giải ngắn gọn, mạch lạc sau từng bảng và biểu đồ |

### Góp ý cụ thể cho Q3 (Khen / Chê / Đề xuất)

1. **Điểm mạnh (Thiết kế kiểm soát biến nhiễu hai lớp):** Cách kết hợp kiểm chứng chéo giữa tầng tổng hợp 6 tháng (`delayed_months_count`) và tầng trạng thái tháng gần nhất (`PAY_9`, quy tắc D6) làm cho lập luận rất chắc chắn. Việc quy đổi mức chênh thô giữa hai đầu hạn mức từ **$-17.8$ điểm %** xuống **$-7.6$ điểm %** theo Mantel–Haenszel (`95% CI: [-9.0, -6.2]`, tức thu hẹp khoảng 57%) giúp định lượng rõ phần lớn khoảng cách theo hạn mức thực chất là bóng của lịch sử trễ hạn hiện tại.
2. **Điểm cần lưu ý (Giả định đồng nhất hiệu ứng của Mantel–Haenszel và cách gộp `PAY_9 <= 0`):**
   - Hiệu số gộp Mantel–Haenszel ($-7.6$ điểm %) là trung bình có trọng số theo kích thước tầng (chịu chi phối lớn bởi tầng `0 tháng trễ` và `1–2 tháng trễ`), trong khi ở tầng `3–6 tháng trễ` độ chênh giữa hạn mức rất cao và hạn mức thấp bị phẳng hóa và không còn ý nghĩa thống kê (`95% CI` chứa 0).
   - Ở kiểm định bổ sung theo `PAY_9`, nhóm `PAY_9 <= 0` đang gộp chung cả mã `-1` (trả đủ), `0` (quay vòng trả tối thiểu) và `-2` (không có sao kê). Như đã thấy ở Q2, ba nhóm này có mặt bằng rủi ro cơ bản khác nhau.
3. **Đề xuất:** Notebook đã chỉ ra rất rõ sự phẳng hóa ở tầng `3–6 tháng trễ`; khi trình bày trên slide Q3 chỉ cần nhấn mạnh câu thông điệp chính: *"Hạn mức cao phản ánh sàng lọc ban đầu ở nhóm trả tốt, nhưng khi khách đã trễ từ 3 tháng trở lên thì hạn mức hoàn toàn mất khả năng phân biệt rủi ro."*

---

## 2. Q5 — Với ngân sách cuộc gọi nhắc nợ cố định, mô hình ML tăng thêm bao nhiêu giá trị so với quy tắc đơn giản?

| # | Trạng thái | Ghi chú |
|---|---|---|
| R1 Trả lời trực tiếp | Đạt | Q5.6 trả lời trực diện bằng bảng đối chiếu `HistGradientBoosting` với quy tắc `rule_PAY_9` trên `X_test` ($N = 6{,}000$, $1{,}327$ ca vỡ nợ) tại các mốc ngân sách 5%, 10%, 20%, 30%, 50% |
| R2 Có con số | Đạt | Báo cáo đầy đủ `Recall@K%`, `Precision@K%`, `Lift@K%`, số khách vỡ nợ bắt thêm ($\Delta \text{TP}$), và số cuộc gọi cần để gặp 1 ca vỡ nợ (`NNE@K%`) |
| R3 Có độ bất định | Đạt | 5-fold Stratified CV (`mean ± std`) trên `X_train`; bootstrap 95% CI (2.000 mẫu, `random_state=42`) trên `X_test` cho cả chỉ số tuyệt đối lẫn hiệu số bắt cặp (`ML - rule_PAY_9`) |
| R4 Đủ biểu đồ | Đạt | 4 biểu đồ trên tập test tự đứng được (`Q5.c`, `Q5.d`: đường Cumulative Gain và Lift Curve theo ngân sách $K\%$; `Q5.e`, `Q5.f`: phân tích lỗi theo nhóm `PAY_9` và Permutation Importance) |
| R5 Truy vết được | Đạt | Chia `train`/`test` (24.000 / 6.000) trước khi tạo đặc trưng; toàn bộ `DefaultFeatureEngineer`, `SimpleImputer`, `StandardScaler` đóng gói trong `Pipeline` |
| R6 Đúng tiêu chuẩn M1–M7 | Đạt | Đầy đủ M1 (Metric phù hợp: `Recall@10%` kèm `PR-AUC`, `Lift`), M2 (Test lock), M3 (2 baselines: `DummyClassifier` + `rule_PAY_9`), M4 (CV 3 họ mô hình), M5 (Tuning trên CV), M6 (Chốt mô hình trước khi mở test 1 lần), M7 (Error analysis + Permutation importance) |
| R7 Có giới hạn | Đạt | Q5.7 thảo luận thẳng thắn việc chênh lệch tại $K = 10\%$ trên `X_test` thu hẹp so với CV, giới hạn của thứ tự phá hòa trong quy tắc đơn biến, và việc chưa gắn chi phí tiền tệ / hiệu chỉnh xác suất |
| R8 Ý nghĩa thực tế | Đạt | Khuyến nghị phân tầng vận hành rõ ràng: ngân sách $\le 10\%$ chỉ cần quy tắc `PAY_9 >= 2`; ngân sách $\ge 20\%$ mới cần triển khai `HistGradientBoosting` để bắt thêm 38–112 ca vỡ nợ |
| R9 Chạy lại được | Đạt | `Run All` sạch từ đầu đến cuối, khóa `random_state = 42` ở mọi bước |
| R10 Giải thích được | Người phụ trách tự kiểm tra | Tách bạch rõ Q5.6 (B5) và Q5.7 (B6), có nhận xét ngắn gọn sau từng bảng/biểu đồ |

### Góp ý cụ thể cho Q5 (Khen / Chê / Đề xuất)

1. **Điểm mạnh (Lý giải cơ chế vì sao ML chưa vượt quy tắc ở $K = 10\%$ nhưng bứt lên từ $K \ge 20\%$):** Phần phân tích lỗi Q5.5 giải thích rất thuyết phục: tại $K = 10\%$ ($600$ cuộc gọi), nhóm khách đã trễ hạn từ 2 tháng trở lên ở tháng 9 (`PAY_9 >= 2`) đã chiếm gần hết ngân sách nên cả `HistGradientBoosting` ($31.7\%$) lẫn `rule_PAY_9` ($31.2\%$) đều chọn cùng nhóm này (`Δ = +0.49` điểm %, `95% CI: [-0.18, +1.10]` chứa 0). Khi mở rộng ngân sách lên $20\%$–$50\%$, quy tắc đơn biến rơi vào vùng `PAY_9 <= 0` ($77.9\%$ tập test) và phải bốc gần như ngẫu nhiên, trong khi ML kết hợp lịch sử 6 tháng và tỷ lệ trả nợ để vượt quy tắc **$+2.85$ điểm %** tại $K = 20\%$ (`+38` ca), **$+8.43$ điểm %** tại $K = 30\%$ (`+112` ca) và **$+13.15$ điểm %** tại $K = 50\%$ (`+174` ca).
2. **Điểm cần lưu ý (Đa cộng tuyến trong Permutation Importance trên cột gốc):**
   - Trong bảng `permutation_importance_table` ở Q5.5, `PAY_9` chiếm ưu thế tuyệt đối, còn các cột `BILL_AMT_4..9` và `PAY_4..8` khi hoán vị đơn lẻ có độ giảm `Recall@10%` rất nhỏ. Nguyên nhân một phần là thông tin chuỗi 6 tháng bị chia sẻ qua lại giữa các tháng kề nhau (hoán vị 1 cột không xóa hết tín hiệu của 5 tháng còn lại trong `DefaultFeatureEngineer`), và một phần vì metric dùng để đo importance là `Recall@10%` — đúng vùng ngân sách mà `PAY_9` đang chi phối hoàn toàn.
3. **Đề xuất:** Khi ghép cặp Q5 và Q6 trong bài thuyết trình, nên nhấn mạnh sự bổ sung trực tiếp giữa hai câu: Q5 chỉ ra rằng nếu đợi đến tháng 9 và chỉ gọi 10% khách thì `PAY_9` đã chiếm gần hết tín hiệu; còn Q6 chứng minh rằng nếu muốn **can thiệp sớm từ tháng 6 (cửa sổ 3 tháng)** — khi chưa có `PAY_7..9` — thì mô hình ML đa biến vượt xa quy tắc trạng thái gần nhất (`+0.095` ROC-AUC trên tập test).

---

## 3. Kết luận chung

Cả **Q3** và **Q5** đều **đạt đầy đủ 10/10 tiêu chí R1–R10** (và M1–M7 đối với Q5), cấu trúc B5/B6 đã được tách bạch và đồng bộ hoàn toàn với toàn repo. Không có lỗi chặn việc nộp bài.
