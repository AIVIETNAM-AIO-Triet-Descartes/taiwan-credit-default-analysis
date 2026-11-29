# Báo cáo rà soát Milestone 3 cho Q1 và Q4

**Trịnh Vỹ Triết · Gửi Phạm Trường Quỳnh · 29/11/2026**

Quỳnh ơi, mình rà lại Q1/Q4 cùng các phần bạn phụ trách ở notebook 01, slide và README để chốt bản nộp. Q1 đã có câu trả lời bằng số, khoảng tin cậy và phép thử độ vững rõ ràng. Phần cần ưu tiên nhất là **Q4: mức tăng tỷ lệ trễ hạn tháng 4 → 9 gần như toàn bộ đến từ mã `PAY = 1` chỉ xuất hiện ở tháng 9**. Sau đó là **bổ sung các góp ý đọc chéo lần trước còn chưa vào notebook**, rồi **đồng bộ README, slide và mục 3.2.6**. Báo cáo này nối tiếp bản đọc chéo trước của mình. [Bản đọc chéo trước][prev]

**Bản được rà.** Nhánh tích hợp `feature/dev` tại `10f5409`, sau PR #18 (tự chấm Q1/Q4), #19, #20 (tổng kết 3.2.6) và #23 (slide Q1/Q4). [feature/dev][dev]

**Phạm vi kiểm tra.** Lượt rà này chạy lại toàn bộ **7 ô code của Q1**, **6 ô code của Q4** và **25 ô code của notebook 01** trong môi trường `credit-default` trên CSV thật, không có ô nào lỗi. Mình tính thêm một phép thử ngoài notebook cho Q4 (đổi ngưỡng trễ từ `PAY > 0` sang `PAY ≥ 2`). Tiêu chí đối chiếu là yêu cầu non-ML trong đề bài, quy trình B0–B6 và bảng R1–R10 của nhóm. [Đề bài][assignment] · [Quy trình phân tích][analysis] · [Checklist M3][m3]

## Q4 · Diễn biến trễ hạn và dư nợ theo tháng

### 1. Mức tăng tỷ lệ trễ hạn phụ thuộc mã `PAY = 1` ở tháng 9

Q4 định nghĩa khách trễ hạn là `PAY > 0`. Ở mục 3.2.3 của notebook 01, bảng tần suất mã cho thấy **mã 1 gần như chỉ có ở tháng 9**: 0 khách ở tháng 4–5, 2–28 khách ở tháng 6–8, nhưng **3.688 khách** ở tháng 9. Khi đổi ngưỡng sang `PAY ≥ 2` (bỏ riêng mã 1), chuỗi tỷ lệ trễ thay đổi như sau. [Q4 · cách tính trễ hạn][q4-late] · [Notebook 01 · phân bố mã][nb01-code1]

| Tháng | `PAY > 0` (Q4 đang dùng) | Số khách `PAY = 1` | `PAY ≥ 2` |
| --- | ---: | ---: | ---: |
| 4 | 10,26% | 0 | 10,26% |
| 5 | 9,89% | 0 | 9,89% |
| 6 | 11,70% | 2 | 11,69% |
| 7 | 14,04% | 4 | 14,03% |
| 8 | 14,79% | 28 | 14,70% |
| 9 | **22,73%** | **3.688** | **10,43%** |

- **Thay đổi tháng 4 → 9 theo `PAY ≥ 2`:** **+0,17 điểm phần trăm**, CI bootstrap ghép cặp 95% từ **−0,22 đến +0,58**. Con số **+12,46** ở Q4.5 vì vậy gần như toàn bộ đến từ việc mã 1 xuất hiện ở tháng 9.
- **Bước 8 → 9 đổi hướng:** theo `PAY ≥ 2`, tỷ lệ **giảm** từ 14,70% xuống 10,43%, trong khi bảng hiện tại ghi tăng 7,93 điểm phần trăm.
- **Phát hiện tháng 7 → 8 vẫn giữ:** theo `PAY ≥ 2`, tỷ lệ vẫn tăng từ 14,03% lên 14,70%. Điểm khác hướng với FSC ở cặp tháng này không phụ thuộc mã 1.
- **Đề xuất:**
  - Thêm phép thử `PAY ≥ 2` vào Q4.4 như một kiểm tra D6, kèm bảng trên.
  - Sửa câu trả lời ở Q4.5, README và slide 14 từ "cả ba chỉ tiêu đều tăng" thành câu có điều kiện, ví dụ **"Tỷ lệ `PAY > 0` tăng 12,46 điểm phần trăm, nhưng gần như toàn bộ mức tăng đến từ mã 1 chỉ xuất hiện ở tháng 9; theo `PAY ≥ 2`, thay đổi tháng 4–9 không khác 0."**
  - Ghi vào Q4.6 rằng cách mã hóa trạng thái có thể khác giữa các tháng, nên chuỗi `PAY > 0` không so trực tiếp được giữa tháng 9 và các tháng trước.
  - Hai chỉ tiêu tiền (sao kê trung bình UCI và dư nợ FSC) không bị ảnh hưởng bởi vấn đề mã này.

### 2. Góp ý đọc chéo lần trước: mới vào slide, chưa vào notebook

| Góp ý lần trước | Trạng thái ở `10f5409` |
| --- | --- |
| `BILL_AMT` khác `Revolving balance` | Đã có ở slide 15 (khung *Giới hạn*). Q4.6 trong notebook chưa nhắc. [Q4.6][q4-limits] |
| Mẫu UCI là một nhóm khách cố định, FSC gồm cả tài khoản mới mở và đã đóng | Đã có ở slide 15. Q4.6 chưa nhắc. |
| Giả thuyết ghi sau khi chạy | Q4.0 vẫn ghi "Kỳ vọng này được ghi sau khi notebook đã chạy phần tính toán sơ bộ". [Q4.0][q4-expect] |
| Dòng "Bối cảnh khủng hoảng… cần bổ sung khi diễn giải Q4" ở mục 3.1.4 notebook 01 | Vẫn còn, trong khi nhật ký Q4.6 đã bỏ khung khủng hoảng. Có thể đổi thành "Nhóm không dùng khung khủng hoảng vì chưa đối chiếu đủ nguồn; xem nhật ký Q4.6". [Notebook 01 · 3.1.4][nb01-crisis] |
| Thận trọng với cặp tháng 7 → 8 | Đã giữ cách viết thận trọng ở Q4.5 và slide 15. |

- **Đề xuất:** chép hai giới hạn đang có trên slide vào Q4.6 để notebook đứng độc lập khi chấm.
- Với giả thuyết, nếu không viết lại được thì giữ câu trung thực hiện tại nhưng thêm một ý ở Q4.6: kỳ vọng được ghi sau, nên phần "so với giả thuyết" chỉ mang tính đối chiếu.

### 3. Chi tiết nhỏ

- **Dòng mở đầu Q4** ghi "Mã gốc D-2 · D1 và D2 · Xem tài liệu nguồn FSC trong thư mục bàn giao Q4". Bảng tiêu đề lại ghi mã `D2`. Có thể sửa thành cùng mẫu với Q1–Q3: **"Mã gốc: D2 · Tiêu chí: D1, D2 (+ D6 nếu thêm phép thử `PAY ≥ 2`) · Quy trình: README.md"**, kèm link tới `Q4_SOURCES.md`. [Q4 · dòng mở đầu][q4-header]

## Q1 · Quỹ đạo trả nợ 6 tháng

### 1. Kết quả có thể giữ

Phép so chính gồm **20.423 khách** có mã tháng 9 là −1 hoặc 0; cả bốn quỹ đạo ở hai mã này đều đạt F3. Lượt chạy lại khớp toàn bộ số đã báo: nhóm *xấu đi* cao hơn *ổn định tốt* **+20,08** (CI 15,94–24,04) ở mã −1 và **+12,51** (CI 8,59–16,51) ở mã 0. Phép thử D6 (chỉ dùng tháng 4–8) giữ cùng hướng ở cả bốn phép so đủ mẫu. Vì phép so chính chỉ dùng `PAY_9 ∈ {−1, 0}`, vấn đề mã 1 ở tháng 9 của Q4 **không ảnh hưởng** đến kết luận chính của Q1. [Notebook Q1][q1]

### 2. Trả lời trọn vẹn hơn ở Q1.5

- **Nhóm *cải thiện* vẫn chưa được bàn** (góp ý 3 lần trước). Số liệu đã có sẵn trong bảng bootstrap Q1.4:

  | Mã tháng 9 | *Cải thiện* | *Ổn định tốt* | Chênh lệch, CI 95% |
  | --- | ---: | ---: | --- |
  | −1 | 90/305 = 29,51% | 653/4.746 = 13,76% | +15,75 (10,68 đến 20,97) |
  | 0 | 392/1.581 = 24,79% | 1.334/12.504 = 10,67% | +14,13 (11,95 đến 16,32) |

  Một câu như **"Khách từng trễ rồi đã cải thiện vẫn có tỷ lệ vỡ nợ cao hơn khách chưa từng trễ khoảng 14–16 điểm phần trăm"** trả lời đúng ý thú vị nhất của chủ đề A ("lỡ trễ để lại dấu vết bao lâu") và làm phần ý nghĩa thực tế cụ thể hơn.
- **"Nhóm cao nhất ở mã 0 là *ổn định xấu* (28,64%)".** CI của nhóm này (22,81–35,28; 57/199) chồng lên *cải thiện* (22,73–26,98) và *xấu đi* (19,53–27,28). Đề xuất thêm vế **"nhưng CI của ba nhóm có trễ hạn chồng nhau, nên chưa xếp hạng được giữa ba nhóm này"**, để người đọc không hiểu là ổn định xấu chắc chắn cao nhất. [Q1.5][q1-answer]

### 3. Bổ sung giới hạn ở Q1.6

- **Nhiều phép so sánh cùng lúc** (góp ý 2 lần trước): Q1 so 6 cặp mà không hiệu chỉnh. Cận dưới nhỏ nhất vẫn là 7,51 điểm phần trăm nên kết luận không đổi, chỉ cần thêm một câu. [Q1.6][q1-limits]
- **Bảng toàn mẫu chứa khách có mã 1 ở tháng 9.** Nhóm *xấu đi* trên toàn mẫu có 6.020 khách, trong đó **3.124** khách có `PAY_9 = 1`. Như mục Q4 ở trên, mã 1 gần như chỉ xuất hiện ở tháng 9, nên tỷ lệ của bảng toàn mẫu nên đọc kèm lưu ý này. Phép so chính theo mã −1 và 0 không bị ảnh hưởng.
- **Giả thuyết ghi sau khi chạy:** như Q4, Q1.0 vẫn ghi kỳ vọng được viết sau. [Q1.0][q1-expect]

### 4. Chi tiết nhỏ

- Dòng mở đầu Q1 ghi "Tiêu chí dự kiến: D2, D3, D4, D5", trong khi Q1.0 và bảng tự chấm dùng thêm **D6**. Có thể sửa thành "Tiêu chí: D2–D6". [Q1 · dòng mở đầu][q1-header]

## Notebook 01, README, slide và nhật ký LLM

- **Mục 3.2.6, ý 5 "Tín hiệu theo tháng"** dùng chuỗi `PAY > 0` 10,26% → 22,73%. Mục 3.2.3 của chính notebook đã ghi "Mã 1 không xuất hiện trong tháng 4–5 nhưng chiếm 12,29% ở tháng 9". Đề xuất thêm vế **"phần lớn mức tăng ở tháng 9 đến từ mã 1, vốn gần như không xuất hiện ở các tháng trước"**, để tổng kết khớp với Q4 sau khi sửa. [Notebook 01 · 3.2.6][nb01-summary]
- **README, phần Q4** đang nêu "cả ba chỉ tiêu đều cao hơn" và "+12,46 điểm phần trăm". Cần đồng bộ theo mục Q4.1 ở trên. Phần Q1 của README khớp số với notebook. [README · Q1][readme-q1] · [README · Q4][readme-q4]
- **Slide 14 (`q4-chart`)** có tiêu đề "Từ tháng 4 đến tháng 9, cả ba chỉ tiêu đều tăng" và thẻ "+12,46 điểm %". Đề xuất tiêu đề **"Sao kê và dư nợ ngành tăng; tỷ lệ trễ tăng chủ yếu do mã 1 ở tháng 9"**, thêm một thẻ nhỏ cho phép thử `PAY ≥ 2`. Slide 15 (`q4-answer`) giữ được vì phát hiện tháng 7–8 vẫn đứng. [Slide 14][slide-q4chart] · [Slide 15][slide-q4answer]
- **Slide 6 (`q1-answer`)** có thể thêm một dòng cho nhóm *cải thiện* (+15,75 và +14,13 điểm phần trăm) nếu còn chỗ. [Slide 6][slide-q1answer]
- **`LLM_USAGE.md`**:
  - Hai mục ngày 25/11 vẫn ghi trạng thái "Bản chỉnh ở nhánh M3 cá nhân tại local, chờ Quỳnh xem", trong khi nội dung đã vào `feature/dev`. Nên cập nhật trạng thái cuối cùng. [LLM_USAGE · mục 25/11][llm-stale]
  - Một số mục còn dùng mã `TV1`/`TV2`, trong khi notebook và `src/` đã chuyển sang tên thành viên. [LLM_USAGE · mã TV][llm-tv]
- **Reflection ở slide 25** đã có hàng của Quỳnh, đúng yêu cầu tự viết. Không có góp ý về nội dung. [Slide reflection][slide-reflection]

## Đối chiếu tiêu chí R1–R10

| Tiêu chí | Q1 | Q4 |
| --- | --- | --- |
| R1 · Trả lời trực tiếp | Trả lời bằng chênh lệch theo mã tháng 9. Thêm một câu cho nhóm *cải thiện*. | Trả lời được, nhưng câu "tỷ lệ trễ tăng 12,46 điểm" cần điều kiện theo mục Q4.1. |
| R2 · Có con số | Đủ n, số ca, tỷ lệ, chênh lệch. | Đủ cho ba chỉ tiêu. |
| R3 · Độ bất định | Wilson và bootstrap có seed. | Wilson theo tháng, bootstrap ghép cặp. FSC là số tổng. |
| R4 · Biểu đồ | Hai biểu đồ có error bar, nhãn, đơn vị. | Hai biểu đồ đủ nhãn. Biểu đồ chỉ số cần chú thích về mã 1 ở tháng 9. |
| R5 · Truy vết | 30.000 → 180.000 → 30.000 dòng, bảng F3 giải thích 20.423 khách. | 30.000 → 180.000 → 6 dòng, 0 khóa lệch. |
| R6 · Tiêu chí D | D2–D6 đều thấy trong notebook. Sửa dòng mở đầu cho khớp. | D1, D2. Phép thử `PAY ≥ 2` sẽ thêm D6. |
| R7 · Giới hạn | Thêm so sánh bội và lưu ý bảng toàn mẫu. | Chép hai giới hạn từ slide vào Q4.6, thêm giới hạn về mã hóa theo tháng. |
| R8 · Ý nghĩa thực tế | Rõ ở mã −1. Nhóm *cải thiện* làm ý này mạnh hơn. | Cặp tháng 7–8 vẫn là điểm đáng xem kỹ sau phép thử. |
| R9 · Chạy lại | Đã chạy lại 7 ô, khớp toàn bộ số. | Đã chạy lại 6 ô, khớp toàn bộ số. |
| R10 · Giải thích | Chuẩn bị giải thích vì sao chọn mã −1 và 0, và đọc CI chồng nhau ở mã 0. | Chuẩn bị giải thích vì sao mã 1 chỉ có ở tháng 9 làm chuỗi `PAY > 0` nhảy vọt. |

## Các việc nên chốt trước khi xuất PDF

- [ ] Q4: thêm phép thử `PAY ≥ 2` vào Q4.4, sửa Q4.5, Q4.6, README và slide 14 theo kết quả.
- [ ] Q4.6: thêm hai giới hạn `BILL_AMT` ≠ `Revolving balance` và mẫu UCI cố định (đang có trên slide).
- [ ] Q1.5: thêm câu cho nhóm *cải thiện* và vế CI chồng nhau ở mã 0. Q1.6: thêm so sánh bội và lưu ý bảng toàn mẫu.
- [ ] Notebook 01: cập nhật dòng "Bối cảnh khủng hoảng" ở 3.1.4 và ý 5 ở 3.2.6.
- [ ] Sửa dòng mở đầu Q1 (D2–D6) và Q4 (mã D2, link nguồn).
- [ ] `LLM_USAGE.md`: cập nhật trạng thái hai mục ngày 25/11 và thay mã TV bằng tên.
- [ ] Sau khi ghép vào `feature/dev`, chạy lại Q1, Q4, notebook 01 và xuất **một PDF chung** từ HTML đã chốt.

*Có dùng trợ lý AI để chạy lại notebook, tính phép thử `PAY ≥ 2` và đối chiếu số liệu; Triết duyệt toàn bộ nội dung trước khi gửi.*

[prev]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/docs/member_docs/triet/review_Q1_Q4.md
[dev]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/tree/10f5409
[assignment]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/docs/CSC17104_2026_Final_Project.pdf
[analysis]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/docs/contracts/ANALYSIS.md
[m3]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/docs/milestones/MILESTONE3.md
[q1]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q1_repayment_trajectory.ipynb
[q1-header]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q1_repayment_trajectory.ipynb?plain=1#L105
[q1-expect]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q1_repayment_trajectory.ipynb?plain=1#L121
[q1-answer]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q1_repayment_trajectory.ipynb?plain=1#L2089
[q1-limits]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q1_repayment_trajectory.ipynb?plain=1#L2113
[q4-header]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q4_macro_context.ipynb?plain=1#L105
[q4-expect]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q4_macro_context.ipynb?plain=1#L127
[q4-late]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q4_macro_context.ipynb?plain=1#L583
[q4-limits]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/02_q4_macro_context.ipynb?plain=1#L1150
[nb01-crisis]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/01_collection_exploration.ipynb?plain=1#L249
[nb01-code1]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/01_collection_exploration.ipynb?plain=1#L3672
[nb01-summary]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/notebooks/01_collection_exploration.ipynb?plain=1#L4930
[readme-q1]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/README.md?plain=1#L184
[readme-q4]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/README.md?plain=1#L194
[slide-q1answer]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/slides/slides.html#L184
[slide-q4chart]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/slides/slides.html#L301
[slide-q4answer]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/slides/slides.html#L316
[slide-reflection]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/slides/slides.html#L445
[llm-stale]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/LLM_USAGE.md?plain=1#L150
[llm-tv]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/10f5409/LLM_USAGE.md?plain=1#L35
