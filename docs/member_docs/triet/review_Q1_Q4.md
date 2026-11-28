# Đọc chéo milestone 3 — Q1, Q4 (người phụ trách: Trường Quỳnh)

> Người đọc: Vỹ Triết (TV3). Chấm theo tiêu chuẩn R1–R10 trong `docs/contracts/ANALYSIS.md`, mục 4.
> Bản đọc: `notebooks/02_q1_repayment_trajectory.ipynb` và `notebooks/02_q4_macro_context.ipynb` trên `feature/dev` (sau PR #13).
> Cả hai notebook chạy lại từ đầu không lỗi.

## Q1 — Quỹ đạo trả nợ 6 tháng

| # | Trạng thái | Ghi chú |
|---|---|---|
| R1 Trả lời trực tiếp | Đạt | Q1.5 trả lời bằng bảng chênh lệch theo mã tháng 9 |
| R2 Có con số | Đạt | Tỷ lệ, số ca, chênh lệch điểm % |
| R3 Có độ bất định | Đạt | Wilson cho từng nhóm, bootstrap cho chênh lệch, có `random_state` |
| R4 Đủ biểu đồ | Đạt | 2 biểu đồ có error bar |
| R5 Truy vết được | Đạt | `log_step` sau chuyển dạng và tạo nhãn |
| R6 Đúng tiêu chí D | Đạt | D2, D3, D4, D5, D6 đều thấy được trong notebook |
| R7 Có giới hạn | Đạt | Q1.6 nêu phạm vi, vai trò tháng 9, không kết luận nhân quả |
| R8 Ý nghĩa thực tế | Đạt, có thể rõ hơn | Xem góp ý 3 |
| R9 Chạy lại được | Đạt | |
| R10 Giải thích được | Người phụ trách tự kiểm tra | |

**Góp ý:**

1. **Giả thuyết ghi sau khi chạy.** Q1.0 ghi *"Kỳ vọng này được ghi sau khi notebook đã chạy phần tính toán sơ bộ"*. Ghi trung thực là tốt, nhưng B0 trong `ANALYSIS.md` yêu cầu giả thuyết viết trước. Nên viết lại kỳ vọng dựa trên những gì đã biết từ 3.2 (trước khi chạy Q1), hoặc giải thích ngắn vì sao không làm được.
2. **Nhiều phép so sánh cùng lúc.** Q1 so 6 cặp (3 nhóm × 2 mã tháng 9) mà không hiệu chỉnh so sánh bội. Các khoảng tin cậy chính đều xa 0 nên kết luận không đổi, nhưng nên ghi một câu vào Q1.6.
3. **Nhóm "cải thiện" chưa được bàn.** Q1.5 chỉ so *xấu đi* với *ổn định tốt*. Câu hỏi thú vị nhất của chủ đề A là khách **từng trễ rồi cải thiện** có còn rủi ro hơn khách chưa từng trễ không ("lỡ một lần để lại dấu vết bao lâu"). Bảng Q1.4 đã có số liệu này, chỉ cần thêm một câu trả lời. Điều này cũng làm phần ý nghĩa thực tế cụ thể hơn.
4. **Định dạng.** Q1 viết dạng đoạn văn, trong khi Q2, Q3, Q5 đã chuyển sang gạch đầu dòng lồng nhau. Không bắt buộc, nhưng đồng bộ sẽ dễ đọc hơn khi chấm.

## Q4 — Diễn biến trễ hạn và dư nợ theo tháng

| # | Trạng thái | Ghi chú |
|---|---|---|
| R1 Trả lời trực tiếp | Đạt | Q4.5 có bảng hướng thay đổi theo tháng và mức thay đổi tháng 4–9 |
| R2 Có con số | Đạt | |
| R3 Có độ bất định | Đạt | Wilson theo tháng, bootstrap ghép cặp theo khách; FSC là số tổng nên không có CI (đã giải thích) |
| R4 Đủ biểu đồ | Đạt | Biểu đồ giá trị thật và biểu đồ chỉ số tháng 4 = 100 |
| R5 Truy vết được | Đạt | Báo số dòng, số khóa lệch khi ghép |
| R6 Đúng tiêu chí D | Đạt (vừa đủ) | D1 và D2; chỉ có 2 tiêu chí nên cần giữ cả hai |
| R7 Có giới hạn | Đạt, nên bổ sung | Xem góp ý 2, 3 |
| R8 Ý nghĩa thực tế | Đạt | Đề xuất xem kỹ tháng 7–8 |
| R9 Chạy lại được | Đạt | |
| R10 Giải thích được | Người phụ trách tự kiểm tra | |

**Góp ý:**

1. **Giả thuyết ghi sau khi chạy** — giống góp ý 1 của Q1.
2. **`BILL_AMT` khác `Revolving balance`.** Sao kê của UCI gồm cả phần khách sẽ trả hết trong kỳ, còn chỉ tiêu FSC chỉ là phần dư nợ chịu lãi xoay vòng. `docs/member_docs/quynh/Q4_SOURCES.md` đã ghi điều này, nhưng Q4.6 trong notebook chưa nhắc. Nên thêm một câu để người chấm không hiểu nhầm là hai chuỗi đo cùng một thứ.
3. **Mẫu UCI là một nhóm khách cố định.** Cùng 30.000 khách được theo dõi suốt 6 tháng và đều còn hoạt động tới tháng 10, trong khi số liệu FSC gồm cả tài khoản mới mở và tài khoản đã đóng. Vì vậy tỷ lệ trễ hạn tăng trong mẫu có thể một phần do cách chọn mẫu, không hoàn toàn phản ánh xu hướng ngành. Nên ghi vào Q4.6.
4. **Đồng bộ với notebook 01.** Bảng "Bằng chứng và giới hạn nguồn" ở mục 3.1.4 vẫn có dòng *"Bối cảnh khủng hoảng… cần bổ sung khi diễn giải Q4"*. Q4 đã bỏ khung khủng hoảng (nhật ký Q4.6), nên nên cập nhật dòng đó cho khớp.
5. **Kết luận về cặp tháng 7 → 8** dựa trên một tháng đi ngược chiều trong 6 điểm thời gian. Phần ý nghĩa thực tế đã viết thận trọng; nên giữ nguyên cách viết này trên slide, tránh trình bày như một phát hiện chắc chắn.

## Kết luận

Q1 và Q4 đều **đạt R1–R10**. Các góp ý trên chủ yếu để phần giới hạn chặt hơn và trả lời trọn vẹn hơn, không có lỗi chặn việc nộp.
