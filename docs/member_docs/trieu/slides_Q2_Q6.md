# Dàn ý slide và vấn đáp Q2, Q6 cho Milestone 3

**Người phụ trách Q2 và Q6.** Thân Nguyễn Quang Triệu (24120475)

## Q2 · Hành vi thanh toán và vỡ nợ tháng 10/2005

- Với năm kỳ thanh toán tháng 5–9/2005, chia khoản thực trả của tháng hiện tại cho sao kê dương của tháng trước. Ghép theo tháng là quy ước phân tích, vì dữ liệu không cho biết ngày từng khoản thanh toán. Dùng trung vị các kỳ hợp lệ để phân nhóm ở cấp khách.
- Vỡ nợ tháng 10 là **1.164/7.926 (14,69%)** ở nhóm trả đủ, **1.999/9.739 (20,53%)** ở nhóm trả một phần và **3.035/10.929 (27,77%)** ở nhóm gần như không trả.
- Các CI bootstrap 95% cùng lần chạy gồm **+4,70 đến +6,94** cho một phần trừ trả đủ (**+5,84**), **+11,98 đến +14,25** cho gần như không trả trừ trả đủ (**+13,08**), **+6,07 đến +8,39** cho gần như không trả trừ một phần (**+7,24**) và **+13,88 đến +19,00** cho `no_bill` trừ trả đủ (**+16,47**). Tất cả theo điểm phần trăm.
- Thứ tự ba nhóm chính giữ ở cả năm kỳ. Tỷ lệ nhóm gần như không trả dao động giữa các kỳ, từ 26,13% ở tháng 5 đến 27,90% ở tháng 9.
- Trong 1.406 khách `no_bill`, có **299/795 (37,61%)** ca ở những khách có cả sáu sao kê và sáu khoản trả bằng 0, so với **139/611 (22,75%)** ở phần còn lại. Các ngưỡng 3%, 5% và 10% dùng để thử cách phân nhóm.

## Q6 · Hai tiêu chí chọn số tháng

- Bốn cửa sổ kết thúc ở tháng 6, 7, 8 và 9/2005. Các mô hình được chốt qua 5-fold CV trên 24.000 khách train. Trên 6.000 khách test, ROC-AUC theo cửa sổ là **0,7114 / 0,7284 / 0,7478 / 0,7807**. Average Precision lần lượt là **0,4552 / 0,4747 / 0,4998 / 0,5535**.
- **3 tháng** là mốc sớm nhất đã thử vượt quy tắc `PAY_9` (**0,7114 so với 0,6762**, hơn **3,51 điểm phần trăm AUC**, CI 95% **+1,62 đến +5,55**).
- **6 tháng** là mốc đầu tiên đạt 90% phần AUC vượt 0,5 theo ước lượng điểm. Mốc 5 tháng đạt **88,29% trên test** (CI 95% **85,27–91,18%**). Đây là tỷ lệ trên phần vượt mức ngẫu nhiên. Mức **95,79%** dùng tổng AUC.
- Ngưỡng cảnh báo xấp xỉ 20% chọn **1.200** và **1.203** khách ở mốc 3 và 6 tháng. Với nhóm tháng 6 không ghi nhận trễ, tháng 9 có trễ, tỷ lệ bỏ sót lần lượt là **260/353 (73,65%)** và **69/353 (19,55%)**. Khi trình bày, nêu rõ hai tháng dùng để xếp nhóm và mẫu số là số ca vỡ nợ.
- Hoán vị `PAY_9` ở mốc 6 tháng làm giảm ROC-AUC **0,0824**. Ở mốc 3 tháng, hoán vị `LIMIT_BAL` làm giảm **0,0338**. Mô hình giả định hạn mức đã có ở thời điểm dự báo. Kết quả hoán vị mô tả mức phụ thuộc theo biến trên mẫu.

## Vấn đáp nhanh

1. **Vì sao Q2 ghép với sao kê kỳ trước?** Tỷ lệ thanh toán cần một mẫu số đại diện cho nghĩa vụ đã hình thành trước khoản trả. Dữ liệu thiếu ngày và không có sao kê tháng 3, nên quy ước này chỉ dùng được cho năm kỳ 5–9.
2. **Vì sao giữ riêng no_bill?** Các khách này không có kỳ sao kê dương dùng được cho tỷ lệ đang xét. Hai phân nhóm theo giá trị quan sát có tỷ lệ vỡ nợ khác nhau.
3. **Vì sao mốc 5 tháng chưa đạt 90%?** Điểm ước lượng là 88,29%. Khoảng tin cậy chứa 90%, nên chưa xác nhận đạt tiêu chí. Mốc vượt quy tắc `PAY_9` là một câu hỏi khác và đạt ở 3 tháng.
4. **Thông tin nào có thể dùng tại lúc dự báo?** Danh sách đặc trưng giữ cột theo cửa sổ và loại tháng tương lai. Các bước chuẩn hóa, điền thiếu và mã hóa học trong từng fold train. Thời điểm ghi nhận `LIMIT_BAL` chưa được tài liệu xác định, nên cần báo rõ giả định.
5. **Nếu giữ một họ mô hình ở mọi cửa sổ thì sao?** Có thể so độ nhạy trên cùng các fold train. Kết quả đang trình bày dùng mô hình đã chọn trước theo CV cho từng cửa sổ.
