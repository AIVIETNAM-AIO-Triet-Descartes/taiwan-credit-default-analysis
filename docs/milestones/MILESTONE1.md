# Milestone 1 — Nền tảng code chung, mô tả & khám phá dữ liệu (phần 3.1, 3.2)

> Hạn: **cuối tuần 1**. Quy trình phân tích và tiêu chuẩn đánh giá: xem [../ANALYSIS.md](../ANALYSIS.md).
> Đã xong trước milestone này: cấu trúc repo, `environment.yml`, chốt 6 câu hỏi ([BLUEPRINT.md](../BLUEPRINT.md) mục 4.1).

## Phân công câu hỏi (dùng cho cả 3 milestone)

| Thành viên | Họ tên | Câu phụ trách | Mảng `src/` phụ trách |
| ---------- | ------ | ------------- | --------------------- |
| **TV1** | Trường Quỳnh | Q1 (A1 – quỹ đạo trả nợ) · Q4 (D-2 – bối cảnh vĩ mô) | `config.py`, `data.py`, `reshape.py` |
| **TV2** | Quang Triệu | Q2 (B2 – mức trả nợ) · Q6 (M2 – cảnh báo sớm, ML) | `features.py`, `modeling.py` |
| **TV3** | Vỹ Triết | Q3 (C4 – hạn mức vs rủi ro) · Q5 (M1 – ngân sách nhắc nợ, ML) | `stats.py`, `plotting.py`, `evaluation.py` |

Mỗi người có **1 câu nặng + 1 câu nhẹ hơn**: hai câu ML chia cho TV2 và TV3; TV1 nhận hai câu non-ML nhưng Q4 có rủi ro dữ liệu ngoài nên cần bắt đầu tìm nguồn ngay từ milestone này.

---

## Mục tiêu milestone 1

1. Các module trong `src/` cần cho phần khám phá và tiền xử lý **chạy được** (không còn `NotImplementedError`).
2. Phần **3.1 Data collection** trong `notebooks/01_collection_exploration.ipynb` hoàn chỉnh.
3. Phần **3.2 Data exploration** trong cùng notebook hoàn chỉnh, có tóm tắt cuối.
4. Danh sách notebook Kaggle liên quan đã có trong README (cần cho tiêu chuẩn F8).

`modeling.py` và `evaluation.py` **chưa cần làm** ở milestone này (làm ở milestone 2).

## Lịch trong tuần

| Thời điểm | Việc |
| --------- | ---- |
| Ngày 1 | Họp chốt quy ước dữ liệu (mục dưới); TV1 bắt đầu `data.py` |
| Ngày 1–3 | Cài các module `src/` (TV1 xong `data.py` sớm nhất để mọi người dùng) |
| Ngày 3–4 | 3.1 Data collection |
| Ngày 4–6 | 3.2 Data exploration (chia theo nhóm cột) |
| Ngày 7 | **Họp viết tóm tắt cuối 3.2**; TV1 báo kết quả tìm nguồn dữ liệu cho Q4 |

---

## Việc chung của cả nhóm (họp đầu tuần, ~30 phút)

Các quyết định này ảnh hưởng mọi câu hỏi, nên phải thống nhất **trước khi TV1 viết `data.py`**. Ghi kết quả vào notebook 01 (phần 3.2 sẽ giải thích chi tiết).

**Đã chốt:**

- [x] **Đổi tên cột theo tháng thật năm 2005**: bỏ số thứ tự cũ, thay bằng số tháng mà cột đại diện, dạng `<tên>_<tháng>`.

  | Cột gốc | Tên mới |
  | ------- | ------- |
  | `PAY_0`, `PAY_2`, …, `PAY_6` | `PAY_9`, `PAY_8`, …, `PAY_4` |
  | `BILL_AMT1`, …, `BILL_AMT6` | `BILL_AMT_9`, …, `BILL_AMT_4` |
  | `PAY_AMT1`, …, `PAY_AMT6` | `PAY_AMT_9`, …, `PAY_AMT_4` |

- [x] **Mã lạ** `EDUCATION` ∈ {0, 5, 6} và `MARRIAGE` = 0: tách thành nhóm riêng **"không rõ"** (không gộp vào "khác").
- [x] **Ý nghĩa mã trạng thái `PAY_*`**:

  | Mã | Ý nghĩa | Nguồn |
  | -- | ------- | ----- |
  | −1 | Trả đúng hạn (đủ) | Mô tả chính thức |
  | 1–8 | Trễ hạn 1–8 tháng | Mô tả chính thức |
  | 9 | Trễ hạn từ 9 tháng trở lên | Mô tả chính thức |
  | 0 | Dùng thẻ theo kiểu dư nợ xoay vòng (chỉ trả khoản tối thiểu, không trễ hạn) | **Diễn giải của nhóm**, theo cách hiểu phổ biến trong cộng đồng |
  | −2 | Không phát sinh giao dịch trong tháng | **Diễn giải của nhóm**, theo cách hiểu phổ biến trong cộng đồng |

  Mã 0 và −2 không có trong mô tả chính thức: báo cáo (3.1.4 và 3.2.3) phải ghi rõ đây là cách diễn giải của nhóm.
- [x] **Quy tắc nhánh và commit**:

  | Nhánh | Vai trò | Ai được merge vào |
  | ----- | ------- | ----------------- |
  | `main` | Bản nộp cuối cùng | Chỉ merge từ `feature/dev`, **một lần** ở milestone 3 khi đã kiểm tra xong và chuẩn bị nộp |
  | `feature/dev` | Nhánh tích hợp ("pre-main"): gom việc của cả nhóm | Nhận PR từ các nhánh cá nhân, sau khi một người khác review |
  | `feature/milestone_<1\|2\|3>/<TênThànhViên>` | Nhánh làm việc của từng người trong từng milestone | Mỗi người chỉ commit lên nhánh của mình |

  - Tên nhánh cá nhân: `feature/milestone_1/VyTriet`, `feature/milestone_1/QuangTrieu`, `feature/milestone_1/TruongQuynh` (milestone 2, 3 tương tự).
  - Bắt đầu milestone mới: tạo nhánh cá nhân mới **từ `feature/dev` mới nhất**.
  - Trước khi mở PR: cập nhật nhánh của mình với `feature/dev` mới nhất và chạy lại notebook liên quan.
  - Không commit thẳng lên `feature/dev` hay `main`.
  - Không tạo nhánh tên đúng `feature/milestone_1` (Git không cho nhánh này tồn tại cùng các nhánh con `feature/milestone_1/...`).
  - Mỗi người tự commit phần việc của mình, để lịch sử Git thể hiện đúng đóng góp (đề dùng lịch sử Git để chấm điểm cá nhân).
- [x] **Cột nhãn giữ nguyên tên gốc** `default.payment.next.month` (không đổi tên).
- [x] **Giữ lại 35 dòng trùng** (các dòng giống hệt nhau khi bỏ cột `ID`). Lý do:
  - **Không giống lỗi nhập liệu:** có đúng 35 cặp, mỗi cặp 2 dòng, nhưng `ID` trong cặp cách xa nhau (ví dụ 1760 và 10251, 6786 và 28984). Bản ghi bị chép hai lần thường có `ID` liền nhau.
  - **Trùng do hồ sơ quá "trống":** 60/70 dòng có mọi `BILL_AMT` bằng 0, tức tài khoản gần như không hoạt động. Khi các cột tiền đều bằng 0, chỉ còn vài cột nhân khẩu học phân biệt khách với nhau. Cả tập có 795 khách có mọi dư nợ và mọi khoản trả đều bằng 0, nên hai khách khác nhau trùng hồ sơ là chuyện dễ xảy ra.
  - **Bỏ đi có thể gây lệch:** 795 khách "không hoạt động" nói trên có tỉ lệ default 37,6%, cao hơn hẳn mức chung 22,1%. Xoá dòng trùng sẽ cắt bớt đúng nhóm này mà không có căn cứ.
  - **Ảnh hưởng không đáng kể và không xác minh được:** chỉ 0,12% dữ liệu, và dữ liệu không có thông tin nào giúp xác nhận đó là bản ghi lặp.
  - **Cần làm tiếp:** trình bày lý do này ở notebook 01 mục 3.2.1 (TV1). Khuyến khích chạy lại một kết quả chính sau khi bỏ 35 dòng này, làm kiểm tra độ vững (D6).

---

## TV1 — `config.py`, `data.py`, `reshape.py` · 3.1 Collection method · nguồn dữ liệu Q4

**Ưu tiên cao nhất:** `data.py` là nền cho mọi người, cần xong trong **2–3 ngày đầu**.

- [ ] `src/config.py`: hoàn thiện `PAY_STATUS_COLS` (sau khi đổi tên), `EDUCATION_MAP`, `MARRIAGE_MAP` theo quyết định của nhóm
- [ ] `src/data.py`:
  - [ ] `load_raw()` → trả về DataFrame 30.000 × 25
  - [ ] `rename_columns()` → đúng quy ước đã chốt
  - [ ] `recode_categories()` → không còn mã ngoài mô tả
  - [ ] `log_step()` → in "tên bước: trước → sau (chênh lệch)" và trả lại số dòng
  - [ ] `load_clean()` → gọi lần lượt các hàm trên, có log số dòng
- [ ] `src/reshape.py`: `to_long()` và `add_month_order()`; kiểm tra bản long có 30.000 × 6 dòng cho mỗi nhóm cột
- [ ] Notebook 01, mục **3.1.4 Collection method**: cách thu thập, tổng thể, thời gian, giới hạn/thiên lệch đã biết
- [ ] **Q4:** tìm nguồn dữ liệu vĩ mô Đài Loan theo tháng (4–9/2005) và chấm sơ bộ tiêu chuẩn E1–E2 trong ANALYSIS.md. Báo nhóm cuối tuần: **có nguồn / không có nguồn** (nếu không, nhóm chọn câu thay thế ngay đầu milestone 2)

## TV2 — `features.py` · 3.1 Subject & Source

- [ ] `src/features.py` (dùng dữ liệu từ `load_clean()`; nếu TV1 chưa xong, tạm đọc CSV trực tiếp để thử):
  - [ ] `utilization_ratio()`
  - [ ] `payment_ratio()` — ghi rõ trong docstring: `PAY_AMT` tháng nào ghép với `BILL_AMT` tháng nào, và xử lý dư nợ ≤ 0 ra sao
  - [ ] `payment_behavior_group()` — ngưỡng chỉ để tham số, **chưa cần chốt** (chốt ở B0 của Q2)
  - [ ] `repayment_trajectory()` — chỉ dựng khung tham số, TV1 sẽ chốt định nghĩa ở B0 của Q1
- [ ] Notebook 01, mục **3.1.1 Subject** và **3.1.2 Source** (nền tảng, URL đầy đủ, tác giả/tổ chức, ngày công bố, phiên bản Kaggle vs UCI)

## TV3 — `stats.py`, `plotting.py` · 3.1 License & Motivation · README

- [ ] `src/stats.py`:
  - [ ] `default_rate_by_group()` → bảng: nhóm, số khách, số default, tỉ lệ
  - [ ] `bootstrap_ci()` → có tham số `random_state`
  - [ ] `proportion_ci()` → CI cho tỉ lệ (Wilson)
  - [ ] `stratified_rate_table()` → tỉ lệ theo nhóm trong từng tầng (cho D4)
- [ ] `src/plotting.py`: `set_style()`, `plot_rate_by_group()` (có error bar từ CI)
- [ ] Notebook 01, mục **3.1.3 License** và **3.1.5 Motivation** (motivation: cả nhóm góp ý, TV3 viết)
- [ ] README, mục *Các phân tích công khai đã có*: 3–5 notebook Kaggle nổi bật, mỗi notebook một dòng tóm tắt hướng tiếp cận

---

## Việc chung: 3.2 Data exploration (ngày 4–6)

Đi sâu vào cột liên quan đến câu hỏi của mình, các cột khác tóm tắt ngắn. Dùng `src.data.load_clean()` và các hàm trong `src.stats`, `src.plotting`.

| Thành viên | Phần phụ trách trong 3.2 |
| ---------- | ------------------------ |
| **TV1** | **3.2.1 Overview** (số dòng/cột, một dòng là gì, kiểu dữ liệu, trùng lặp) · nhóm cột trạng thái `PAY_*` trong **3.2.3** (ý nghĩa mã −2/−1/0, phân bố theo tháng) |
| **TV2** | **3.2.2 Numerical columns** `BILL_AMT*`, `PAY_AMT*` (phân bố, giá trị âm, ngoại lai IQR/z-score, thật hay lỗi) · **3.2.4 Missing data** (không có NaN, nhưng kiểm tra missing ẩn) |
| **TV3** | Cột phân loại `SEX`, `EDUCATION`, `MARRIAGE` và nhãn `default` trong **3.2.3** · `LIMIT_BAL`, `AGE` · **3.2.5 Relationships** (tương quan, bảng chéo quan trọng) |
| Cả nhóm | **3.2.6 Summary**: 3–5 nhận xét chính, vấn đề chất lượng dữ liệu, kế hoạch tiền xử lý, pattern dẫn tới câu hỏi |

Nếu khám phá dữ liệu cho thấy cần đổi quy tắc làm sạch chung, TV1 cập nhật `data.py` và báo cả nhóm.

---

## Tiêu chí hoàn thành milestone 1

- [ ] `from src import data, reshape, features, stats, plotting` chạy không lỗi; các hàm của milestone 1 không còn `NotImplementedError`
- [ ] Mỗi hàm có docstring và đã được thử trong một ô kiểm tra nhanh (shape, giá trị nằm trong khoảng hợp lý)
- [ ] Mục 3.1 trong notebook 01 trả lời đủ 5 ý: Subject, Source, License, Collection method, Motivation
- [ ] Mục 3.2 hoàn chỉnh, có tóm tắt cuối và kế hoạch tiền xử lý
- [ ] README có danh sách notebook Kaggle liên quan
- [ ] Đã biết Q4 có nguồn dữ liệu ngoài hay không
- [ ] Mọi code đã merge vào nhánh chính qua PR có review; `LLM_USAGE.md` đã cập nhật
