# Milestone 2 — Cổng khả thi & kết quả sơ bộ

> Hạn: **cuối tuần 2**. Quy trình: [../ANALYSIS.md](../ANALYSIS.md) (các bước B0–B4). Phân công: xem [MILESTONE1.md](MILESTONE1.md).

## Mục tiêu milestone 2

1. Mỗi câu hỏi **qua cổng khả thi** (B0–B1), dựa trên kết quả khám phá dữ liệu ở 3.2. Mọi thay đổi câu hỏi **phải chốt trong milestone này**.
2. Mỗi câu có **kết quả sơ bộ** (B2–B4): tiền xử lý có số dòng, phân tích chính, biểu đồ nháp, câu trả lời bằng số.
3. Hai câu ML có baseline + ≥ 2 mô hình trong `Pipeline`, đã tuning bằng CV. **Chưa đụng tập test.**

## Lịch trong tuần

| Thời điểm | Việc |
| --------- | ---- |
| Ngày 1 | B0–B1 cho từng câu (định nghĩa vận hành, chấm bảng F/E/M) |
| Ngày 2 | **Họp chấm cổng khả thi**: mỗi người trình bày bảng F/E/M của 2 câu mình; chốt câu nào cần sửa hoặc thay |
| Ngày 3–6 | B2–B4: tiền xử lý, phân tích chính, CI; hai câu ML dựng `Pipeline` và tuning bằng CV |
| Ngày 7 | **Họp xem kết quả sơ bộ**: câu nào cần sửa, cần thêm D6, hay cần quay lại tiền xử lý |

---

## TV1 — Q1 (A1) · Q4 (D-2)

**Q1 — Quỹ đạo trả nợ 6 tháng** (D2, D3, D4, D5)
- [x] B0: định nghĩa 4 nhóm quỹ đạo từ `PAY_4…PAY_9` (cải thiện / xấu đi / ổn định tốt / ổn định xấu); quyết định cách xử lý mã −2/−1/0
- [x] B1: chấm F1–F10; đặc biệt F3 (số khách và số default trong mỗi nhóm quỹ đạo)
- [x] B2: dùng `reshape.to_long()` (D2) và `features.repayment_trajectory()` (D3); báo số dòng
- [x] B3: tỉ lệ default theo quỹ đạo, rồi **so trong cùng trạng thái tháng gần nhất** bằng `stats.stratified_rate_table()` (D4)
- [x] B4: CI cho từng tỉ lệ (D5); *khuyến khích D6*: đổi cách xử lý mã −2/−1/0 xem kết luận có đổi không

**Q4 — Bối cảnh khủng hoảng thẻ 2005** (D1, D2)
- [ ] Đầu tuần: nếu milestone 1 kết luận **không có nguồn**, chọn câu thay thế cùng nhóm và cập nhật ma trận D trong BLUEPRINT
- [x] B1: chấm thêm E1–E4
- [x] B2: tải và lưu snapshot vào `data/raw/`; ghép theo tháng, báo số dòng trước/sau và khóa không khớp (D1)
- [x] B3: chuỗi tỉ lệ trễ hạn và dư nợ trung bình theo tháng (D2) đặt cạnh chỉ báo vĩ mô; chỉ **mô tả**, không kết luận nhân quả (chỉ có 6 điểm thời gian)

## TV2 — Q2 (B2) · Q6 (M2, ML) · `modeling.py`

**Q2 — Trả toàn bộ / một phần / gần như không trả** (D2, D3, D5)
- [x] B0: chốt cách ghép `PAY_AMT` với `BILL_AMT` của tháng trước, ngưỡng cho 3 nhóm, cách xử lý dư nợ ≤ 0
- [x] B1: chấm F1–F10
- [x] B2: `features.payment_ratio()`, `features.payment_behavior_group()` (D3); dữ liệu dạng long theo tháng (D2)
- [x] B3–B4: tỉ lệ default theo nhóm hành vi, kèm CI (D5); xem hành vi có ổn định qua các tháng không

**Q6 — Cảnh báo sớm theo số tháng quan sát** (ML)
- [x] `src/modeling.py` (TV3 dùng chung cho Q5):
  - [x] Chia dữ liệu: `split_train_test()`, `feature_columns_for_months()`
  - [x] Các bước Pipeline: `add_derived_features()`, `build_feature_step()`, `build_preprocessor()`, `build_pipeline()`
  - [x] Mô hình và tuning: `build_models()`, `recent_status_baseline()`, `param_grids()`, `tune_with_cv()`, `cv_results_table()`
- [x] B0–B1: chấm F và M1–M7; viết rõ danh sách cột dùng/loại cho từng cửa sổ tháng (M2)
- [x] B3: so sánh hiệu năng khi chỉ có 3, 4, 5, 6 tháng (CV trên train) cho baseline và ≥ 2 mô hình
- [x] Chưa dùng tập test

## TV3 — Q3 (C4) · Q5 (M1, ML) · `evaluation.py`

**Q3 — Hạn mức có tương xứng với rủi ro không** (D3, D4, D5)
- [x] B0: định nghĩa "tương xứng" bằng phép so sánh cụ thể (ví dụ: nhóm hạn mức × mức rủi ro quan sát được từ lịch sử trả nợ)
- [x] B1: chấm F1–F10; chú ý F7 (không hiển nhiên) và F10 (không kết luận nhân quả về chính sách ngân hàng)
- [x] B2–B3: chia nhóm hạn mức (D3), so tỉ lệ default trong từng tầng rủi ro (D4); tìm nhóm "hạn mức cao, rủi ro cao" và ngược lại
- [x] B4: CI cho các tỉ lệ (D5)

**Q5 — Ngân sách gọi nhắc nợ top X%** (ML)
- [x] `src/evaluation.py`: `recall_at_top_fraction()`, `precision_at_top_fraction()`, `budget_curve()`, `make_top_fraction_scorer()`, `error_rate_by_group()`, `permutation_importance_table()`
- [x] B0–B1: chấm F và M1–M7; giải thích vì sao accuracy sai cho bài toán này (M5)
- [x] B3: baseline + ≥ 2 mô hình (dùng chung `modeling.py` với TV2), tuning bằng CV, đánh giá bằng recall ở top X% trên tập validation
- [x] Chưa dùng tập test

---

## Tiêu chí hoàn thành milestone 2

- [x] Cả 6 câu có bảng đánh giá khả thi (F, và E/M nếu có) trong notebook, kết luận **Đạt**
- [ ] Ma trận D trong BLUEPRINT mục 4.1 cập nhật đúng với các câu cuối cùng; README có danh sách câu hỏi và người phụ trách
- [x] Mỗi câu non-ML có: tiền xử lý với số dòng, phân tích chính, ≥ 1 biểu đồ nháp, câu trả lời sơ bộ bằng số kèm CI
- [x] Hai câu ML có baseline + ≥ 2 mô hình trong `Pipeline`, kết quả CV; tập test **chưa** được dùng
- [x] `modeling.py`, `evaluation.py` chạy được; `LLM_USAGE.md` đã cập nhật
