# Dàn ý slide — Q3 và Q5 (Vỹ Triết)

> Bản nháp để ghép vào `slides.pdf` chung. Mỗi câu khoảng **2,5 phút** (nhóm có 15 phút cho 6 câu).
> Đề bài yêu cầu kể câu chuyện dữ liệu, không đọc code. Mỗi slide một thông điệp chính, số liệu lấy đúng từ notebook.
> Hình: chạy notebook rồi lưu hình từ các ô được ghi bên dưới.

---

## Slide Q3-1 — Câu hỏi

- **Tiêu đề:** Hạn mức tín dụng có tương xứng với rủi ro không?
- **Nội dung:**
  - 4 nhóm hạn mức (tứ phân vị) × 3 tầng rủi ro theo số tháng trễ hạn (0 / 1–2 / 3–6 tháng).
  - Câu hỏi: trong **cùng tầng rủi ro**, hạn mức cao hơn có đi với vỡ nợ thấp hơn không?
- **Hình:** không cần, hoặc sơ đồ 4 × 3 ô.

## Slide Q3-2 — Phát hiện chính

- **Thông điệp:** Phần lớn khoảng cách theo hạn mức đến từ lịch sử trả nợ.
- **Số liệu:**
  - Không chia tầng: nhóm > 240k vỡ nợ ít hơn nhóm ≤ 50k **17,8 điểm %**.
  - Trong cùng tầng (gộp Mantel–Haenszel): chỉ còn **7,6 điểm %** (CI 95%: 6,4–9,0).
- **Hình:** biểu đồ đường "Tỉ lệ default theo nhóm hạn mức, trong từng tầng rủi ro lịch sử" (ô `q3-rates`).

## Slide Q3-3 — Điểm bất ngờ và ý nghĩa

- **Thông điệp:** Với khách trễ hạn 3–6 tháng, hạn mức không còn phân biệt rủi ro.
- **Số liệu:**
  - Tỉ lệ vỡ nợ phẳng 56–62% ở cả 4 nhóm hạn mức.
  - **808 khách** hạn mức > 140k trong nhóm này: vỡ nợ gấp 2,5–2,8 lần mức chung → ưu tiên rà soát hạn mức.
- **Hình:** bản đồ nhiệt có đánh dấu ▲/▼ (ô `q3-heatmap`).
- **Lưu ý khi nói:** chỉ mô tả mức độ khớp, không biết thời điểm cấp hạn mức nên không kết luận nhân quả.

---

## Slide Q5-1 — Bài toán

- **Tiêu đề:** Chỉ gọi được 10% khách — gọi ai?
- **Nội dung:**
  - Thước đo: **recall@10%** = tỉ lệ ca vỡ nợ nằm trong 10% khách có điểm rủi ro cao nhất.
  - Vì sao không dùng accuracy: đoán "không ai vỡ nợ" đã đạt **77,9%** mà không bắt được ca nào.
  - So 2 baseline (gọi ngẫu nhiên, quy tắc "gọi khách đang trễ lâu nhất" theo `PAY_9`) với 3 mô hình; chọn mô hình bằng CV, test một lần.

## Slide Q5-2 — Kết quả trên tập test

- **Thông điệp:** Ở ngân sách 10%, mô hình không hơn quy tắc đơn giản; chỉ hơn khi ngân sách lớn hơn.
- **Số liệu:**
  - HistGradientBoosting: **31,7%** ca vỡ nợ (CI 30,0–33,5%), 7/10 cuộc gọi trúng.
  - Quy tắc `PAY_9`: **31,2%** → chênh **+0,5 điểm %**, chưa có ý nghĩa thống kê.
  - Ngân sách 20%: +2,9 điểm %; 50%: +13,2 điểm %.
- **Hình:** đường cong ngân sách trên tập test (ô `q5m3-test`).

## Slide Q5-3 — Mô hình bỏ sót ai, và vì sao

- **Thông điệp:** Ở 10%, mô hình chỉ gọi khách đang trễ; khách vỡ nợ "bất ngờ" bị bỏ sót hoàn toàn.
- **Số liệu:**
  - Bỏ sót 906 / 1.327 ca; **667 ca** (73,6% số ca bị bỏ sót) là khách đang trả đúng hạn ở tháng 9.
  - Permutation importance: xáo trộn `PAY_9` làm recall giảm **15,6 điểm %**; mọi cột khác dưới 0,5.
- **Hình:** biểu đồ bỏ sót theo trạng thái tháng 9 (ô `q5m3-errors`) hoặc permutation importance (ô `q5m3-importance`).
- **Kết luận cho người dùng:** ngân sách ~10% → dùng quy tắc đơn giản; mô hình chỉ đáng triển khai từ ~20%.

---

## Câu hỏi Q&A nên chuẩn bị

- Vì sao chia tầng rủi ro theo số tháng trễ mà không theo `PAY_9`? (D6 đã thử `PAY_9`: hạn mức vẫn tách được rủi ro.)
- Mantel–Haenszel là gì, trọng số tính thế nào?
- Vì sao xử lý khách cùng điểm bằng giá trị kỳ vọng trong `evaluation.py`?
- Vì sao chọn HistGradientBoosting dù trên test không hơn quy tắc ở 10%? (Quy tắc chọn đặt trước khi mở test; ở ngân sách lớn hơn mô hình hơn rõ.)
- Tập test có bị dùng hơn một lần không? (Không: chỉ mô hình đã chốt và hai baseline không học được chấm trên test.)
