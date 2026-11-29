# Milestone 3 — Hoàn thiện, tổng kết & sẵn sàng thuyết trình

> Hạn: **cuối tuần 3**, giữ **2–3 ngày cuối làm vùng đệm**. Quy trình: [../ANALYSIS.md](../ANALYSIS.md) (B4–B6, mục 4). Phân công: xem [MILESTONE1.md](MILESTONE1.md).

## Mục tiêu milestone 3

1. Cả 6 câu **qua B6**: đạt đủ tiêu chuẩn R1–R10 trong ANALYSIS.md mục 4.
2. Hai câu ML đánh giá trên tập test **một lần**, có phân tích lỗi và diễn giải mô hình.
3. Phần **3.5 Summary and reflection**, README, `LLM_USAGE.md`, `slides.pdf` hoàn chỉnh.
4. Mọi notebook *Restart & Run All* không lỗi; cả nhóm đã tập dượt và đọc chéo.

## Lịch trong tuần

| Thời điểm | Việc |
| --------- | ---- |
| Ngày 1–3 | Hoàn thiện từng câu (B4–B5); ML: test một lần, phân tích lỗi, diễn giải |
| Ngày 4 | **Đọc chéo**: mỗi người chấm R1–R10 cho 2 câu của người khác (xem bảng đọc chéo) |
| Ngày 4–5 | Sửa theo góp ý; viết 3.5, README, slides |
| Ngày 6–7 | Vùng đệm; *Restart & Run All*; tập dượt 15 phút; luyện Q&A |

---

## TV1 — Q1 (A1) · Q4 (D-2)

- [x] Q1: hoàn thiện CI (D5); nếu chưa có thì thêm kiểm tra độ vững D6; ≥ 2 biểu đồ hoàn chỉnh (ví dụ: tỉ lệ default theo quỹ đạo có error bar; tỉ lệ theo quỹ đạo trong từng trạng thái tháng gần nhất)
- [x] Q4: biểu đồ chuỗi theo tháng đặt cạnh chỉ báo vĩ mô; mục giới hạn nêu rõ chỉ có 6 điểm thời gian và chỉ mang tính mô tả
- [x] Viết mục Qx.5 (trả lời bằng số) và Qx.6 (giới hạn, nhật ký thay đổi) cho cả hai câu
- [x] Slides: phần Q1, Q4

## TV2 — Q2 (B2) · Q6 (M2, ML)

- [x] Q2: hoàn thiện CI; khuyến khích D6 (đổi ngưỡng "trả một phần"); ≥ 2 biểu đồ hoàn chỉnh
- [ ] Q6: chọn mô hình cuối bằng kết quả CV, **đánh giá trên test một lần**; đường hiệu năng theo số tháng quan sát; trả lời "cần ít nhất bao nhiêu tháng" bằng số
- [ ] Q6: phân tích lỗi theo nhóm (dùng `evaluation.error_rate_by_group()`), permutation importance
- [ ] Slides: phần Q2, Q6

## TV3 — Q3 (C4) · Q5 (M1, ML)

- [x] Q3: hoàn thiện CI; ≥ 2 biểu đồ hoàn chỉnh (ví dụ: tỉ lệ default theo nhóm hạn mức trong từng tầng rủi ro)
- [x] Q5: chọn mô hình cuối bằng CV, **đánh giá trên test một lần**; đường recall theo ngân sách X%; so với baseline; trả lời "với ngân sách X% thì bắt được bao nhiêu % ca default"
- [x] Q5: phân tích lỗi (mô hình bỏ sót nhóm khách nào), permutation importance
- [x] Slides: phần Q3, Q5

---

## Việc chung

**Đọc chéo (ngày 4)** — mỗi người chấm R1–R10 và ghi góp ý (issue trên GitHub hoặc comment trong PR):

| Người đọc | Đọc câu của |
| --------- | ----------- |
| TV1 | Q2, Q6 (TV2) |
| TV2 | Q3, Q5 (TV3) |
| TV3 | Q1, Q4 (TV1) |

**Phần 3.5 Summary and reflection** (cuối notebook 02 hoặc file riêng, cả nhóm thống nhất)
- [ ] 3–5 phát hiện chính, nêu rõ phát hiện bất ngờ nhất (cả nhóm họp chọn)
- [x] Giới hạn của dữ liệu, phương pháp, phạm vi
- [x] Hướng phát triển
- [ ] **Reflection cá nhân**: mỗi người **tự viết** phần của mình (khó khăn, cách vượt qua, điều học được, cách đã dùng LLM)

**README** — một người ghép, mỗi người viết phần câu hỏi của mình
- [x] Thành viên & MSSV, phân công câu hỏi và công việc
- [x] Dataset, nguồn, giấy phép, các notebook công khai và điểm khác biệt
- [ ] Danh sách câu hỏi, các phát hiện chính
- [x] Cách chạy: tạo môi trường, tải dữ liệu (kể cả dữ liệu ngoài của Q4), thứ tự chạy notebook

**Bàn giao**
- [ ] `LLM_USAGE.md` đầy đủ (công cụ, đã hỏi gì, đã dùng/sửa câu trả lời thế nào)
- [ ] *Restart & Run All* cả 3 notebook trên **máy sạch** (tạo lại môi trường từ `environment.yml`)
- [x] `slides.pdf` ở thư mục gốc repo
- [ ] Tập dượt 15 phút; mỗi người trình bày câu của mình, kể câu chuyện dữ liệu, không đọc code
- [ ] Luyện Q&A: mỗi người giải thích được code chung trong `src/` và tóm tắt được câu trả lời của 4 câu không phải của mình

---

## Tiêu chí hoàn thành milestone 3 (= sẵn sàng nộp)

- [ ] 6/6 câu đạt R1–R10
- [ ] Tập test chỉ được dùng một lần cho mỗi câu ML
- [ ] Repo đúng cấu trúc đề; dữ liệu thô không bị commit; README đủ mọi mục đề yêu cầu
- [ ] `slides.pdf`, `LLM_USAGE.md` hoàn chỉnh
- [ ] Lịch sử Git thể hiện đóng góp của từng người
