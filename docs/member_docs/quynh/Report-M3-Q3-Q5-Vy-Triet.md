# Báo cáo rà soát Milestone 3 cho Q3 và Q5

**Phạm Trường Quỳnh · Gửi Trịnh Vỹ Triết · 29/11/2026**

Triết ơi, mình rà thêm Q3/Q5 để chốt notebook, slide và mục 3.5. Hai câu đều đã có câu trả lời bằng số, khoảng tin cậy và biểu đồ phù hợp. Phần cần ưu tiên là **sửa các kết luận mạnh hơn số liệu**, **đồng bộ mô tả với code**, rồi **chốt mục 3.5 và xuất PDF từ bản đã ghép**. Báo cáo này bổ sung cho lượt đọc chéo Q3/Q5 của Triệu. [Bản đọc chéo của Triệu][peer]

**Bản được rà.** Nhánh `feature/milestone_3/VyTriet` tại `a9233c55612a9a4580a21a7418f4feaaaa322ad1`. Nhánh tích hợp `feature/dev` ở `10f5409`. GitHub chưa có PR mở cho head này. Phần thay đổi của nhánh Triết từ điểm tách `c66b031` gồm hai notebook, HTML slide và PDF. [Nhánh Triết][branch] · [Đối chiếu với feature/dev][compare]

**Phạm vi kiểm tra.** Lượt rà này chạy lại **9 ô Python của Q3** trong môi trường dự án trên CSV thật, gồm phần phân nhóm, bootstrap và vẽ hình. Với Q5, mình dựa trên code, bảng CV và output test đã lưu. Lượt rà giữ nguyên bước đánh giá test đã thực hiện của bạn. PDF trên nhánh có 26 trang. Mình đã xem trực tiếp các trang Q3/Q5 và đối chiếu **5 PNG** với output notebook. Tiêu chí đối chiếu là yêu cầu non-ML/ML và trình bày kết quả trong mục 3.3–3.4 của đề bài, cùng bảng R1–R10 và checklist M3 của nhóm. [Đề bài][assignment] · [Quy trình phân tích][analysis] · [Checklist M3][m3]

## Q3 · Hạn mức tín dụng và tỷ lệ vỡ nợ

### 1. Kết quả có thể giữ

Cho cùng 30.000 khách trong mẫu, Q3 đếm số tháng trễ từ **tháng 4 đến tháng 9/2005**, chia thành ba tầng **0**, **1–2** và **3–6** tháng. Trong mỗi tầng, so tỷ lệ vỡ nợ **tháng 10/2005** theo bốn nhóm hạn mức. Cả **12 ô** đều đạt ngưỡng cỡ mẫu nhóm đặt. Ô nhỏ nhất có **266 khách và 149 ca vỡ nợ**. Bốn nhóm hạn mức có **7.676, 7.614, 7.643 và 7.067 khách**. Khi thuyết trình có thể gọi đây là bốn nhóm theo các ngưỡng tứ phân vị. Số khách từng nhóm có thể khác nhau khi nhiều khách có cùng hạn mức ở điểm cắt. [Notebook Q3][q3]

| Phạm vi so sánh               | Tỷ lệ vỡ nợ ở hạn mức ≤ 50.000 NT$ | Tỷ lệ vỡ nợ ở hạn mức > 240.000 NT$ | Chênh lệch cao trừ thấp, điểm phần trăm | CI 95% của chênh lệch |                     |
| ------------------------------- | ----------------------------------------------------------------------------------------: | ----------------------------------------------: | -----------------------: | ------------------: |
| Toàn mẫu, chưa chia tầng    |                                                                                     31,8% |                                           14,0% |                   −17,8 | −19,1 đến −16,5 |
| 0 tháng trễ                   |                                                                                     16,7% |                                            9,3% |                    −7,3 |   −8,7 đến −6,0 |
| 1–2 tháng trễ                |                                                                                     36,7% |                                           27,1% |                    −9,6 |  −13,0 đến −6,2 |
| 3–6 tháng trễ                |                                                                                     60,7% |                                           56,0% |                    −4,7 |   −11,0 đến +1,3 |
| Gộp ba chênh lệch theo tầng |                                                                                        — |                                              — |                    −7,6 |   −9,0 đến −6,4 |

Mức **−7,6 điểm phần trăm** là trung bình có trọng số của ba hiệu trong tầng. Hai tầng đầu chiếm khoảng **93%** tổng trọng số do có nhiều khách hơn ở hai đầu hạn mức. Độ lớn của hiệu gộp còn khoảng **43%** so với hiệu chưa chia tầng. Đây là cách đơn giản để trình bày vì sao khoảng cách thu hẹp sau khi xét lịch sử trả nợ. Hạn mức trung vị **160.000 → 120.000 → 60.000 NT$** theo ba tầng cũng cho thấy hạn mức và lịch sử khác nhau cùng xuất hiện trong mẫu. [Notebook Q3][q3] · [Slide 11][slide11]

### 2. Chỉnh phạm vi kết luận ở Q3.5, README và slide 11–12, 23

- **Slide 11 và Q3.5.** Dùng “so khách trong **cùng tầng số tháng trễ**” vì tầng 1–2 và 3–6 gồm nhiều số tháng khác nhau. Sau khi gộp các hiệu theo tầng, nhóm hạn mức cao có tỷ lệ vỡ nợ thấp hơn **7,6 điểm phần trăm**, CI 95% từ **6,4 đến 9,0 điểm phần trăm thấp hơn**. Mức giảm từ 17,8 còn 7,6 mô tả kết quả sau phân tầng. Nó chưa định lượng tác động của hạn mức hay lịch sử trễ lên vỡ nợ. Trong README, cụm “hạn mức có tương xứng” có thể đổi thành **“Hạn mức trung vị thấp hơn ở các tầng có nhiều tháng trễ hơn.”** [Kết luận Q3.5][q3-answer] · [README][readme] · [Slide 11][slide11]
- **Slide 12 và trang tổng kết 23.** Câu “hạn mức không còn phân biệt rủi ro” mạnh hơn kết quả của phép so hai đầu hạn mức. Ở tầng 3–6 tháng, có **1.066/1.755** ca vỡ nợ trong nhóm ≤ 50.000 NT$ và **149/266** trong nhóm > 240.000 NT$. Hiệu **−4,7 điểm phần trăm** có CI **−11,0 đến +1,3**, nên dữ liệu vẫn tương thích với một mức chênh đáng kể theo hướng âm. Đề xuất tiêu đề **“Trễ 3–6 tháng, chênh lệch giữa hai đầu hạn mức còn bất định”**. Dấu tam giác trên heatmap so từng ô với mức chung **22,1%**. Chênh lệch giữa hai nhóm hạn mức được đọc từ bảng bootstrap. [Kết luận Q3.5][q3-answer] · [Slide 12][slide12] · [Slide 23][slide23]
- **Giữ phát hiện 808 khách và ghi đúng mẫu số.** Trong tầng trễ 3–6 tháng, hai nhóm trên 140.000 NT$ gồm **542 + 266 = 808 khách**. Lần lượt có **336/542 (62,0%)** và **149/266 (56,0%)** vỡ nợ tháng 10. Hai tỷ lệ này đều cao so với toàn mẫu **22,1%**. Có thể nói đây là **nhóm hồ sơ đáng rà kỹ**, kể cả khi chưa biết chênh lệch chính xác giữa hai đầu hạn mức ở tầng này. Phân tích hiện tại giúp khoanh nhóm, còn việc đổi hạn mức và tác động của thay đổi đó nằm ngoài kết quả quan sát. [Kết luận Q3.5][q3-answer] · [Slide 12][slide12]

### 3. Đồng bộ mô tả bootstrap và cách đọc kiểm tra D6

- **Q3.4.** Đoạn mô tả ghi lấy mẫu lại *trong từng nhóm* cho hiệu riêng từng tầng. Trong code `q3_gap_ci`, mỗi lượt lấy lại các cặp **(nhóm hạn mức, nhãn vỡ nợ)** từ bảng ghép của **hai nhóm** trong cùng tầng. Do đó số khách của mỗi nhóm có thể dao động giữa các lượt. Ô Mantel–Haenszel mới lấy mẫu riêng trong từng nhóm hạn mức ở mỗi tầng và giữ cỡ mẫu nhóm. Để giữ bộ số đã kiểm chứng, mình đề xuất sửa phần mô tả cho đúng hai cách lấy mẫu hiện tại. Nếu chủ câu chọn thay phương pháp, xuất lại toàn bộ CI liên quan và đồng bộ với README, slide. [Ô bootstrap Q3.4][q3-bootstrap] · [Ô gộp theo tầng][q3-pooled]
- **D6 là phép đổi cách chia tầng.** Khi chia theo `PAY_9`, hiệu cao trừ thấp là **−10,0 điểm phần trăm** ở nhóm `PAY_9 <= 0` (CI **−11,4 đến −8,6**) và **−17,4** ở nhóm `PAY_9 >= 1` (CI **−21,0 đến −13,8**). Nhóm đang trễ tháng 9 có thể gồm người mới trễ và người đã trễ nhiều tháng. Mức **−17,4** vì vậy trả lời một phép so khác với **−4,7** ở tầng trễ 3–6 tháng. Nêu rõ điểm này sẽ giúp phần hỏi đáp về độ vững sát với thiết kế. [Notebook Q3][q3]

## Q5 · Gọi nhắc nợ trong giới hạn ngân sách

### 1. Kết quả chính ở ngân sách 10%

Q5 đặt một quyết định rõ là chọn **600 trong 6.000 khách test** để gọi, với **1.327 ca vỡ nợ tháng 10/2005** làm mẫu số của recall. `HistGradientBoosting` được chọn từ **5-fold CV trên 24.000 khách train**, trước phần đánh giá test. Mô hình bắt **421 ca** trong 600 khách được chọn, tức **31,7%** trong số mọi ca vỡ nợ và **70,2%** trong số khách được gọi. Quy tắc `PAY_9` đạt recall **31,2%** theo cách tính kỳ vọng khi có điểm hòa ở ranh giới. Gọi ngẫu nhiên có recall kỳ vọng **10%**. [Notebook Q5][q5] · [Hàm đánh giá theo ngân sách][evaluation]

**Slide 17 và Q5.6.** Chênh lệch mô hình trừ quy tắc là **+0,49 điểm phần trăm**, CI 95% theo cặp **−0,18 đến +1,10**. Mình đề xuất tiêu đề **“Ở ngân sách 10%, chưa thấy mô hình vượt rõ quy tắc PAY_9”**. Nếu cần chốt một lựa chọn cho tình huống ngân sách nhỏ, có thể ưu tiên quy tắc vì đơn giản và dễ vận hành. Câu “hiệu quả tương đương” trong Q5.6 nên đổi thành **“chênh lệch ước lượng nhỏ và CI bao gồm 0”** vì bài chưa đặt biên tương đương. [Slide 17][slide17] · [Kết luận Q5][q5-answer]

### 2. Mốc 20% là mức có CI đã báo, cần tách khỏi ngưỡng vận hành

| Ngân sách gọi | Mô hình trừ quy tắc `PAY_9`, điểm phần trăm recall | CI 95% theo cặp          |
| ---------------- | -----------------------------------------------------------: | ------------------------- |
| 10%              |                                                        +0,49 | −0,18 đến +1,10        |
| 15%              |                                                        +3,18 | Chưa báo trong bảng CI |
| 20%              |                                                        +2,85 | +1,42 đến +4,38         |
| 30%              |                                                        +8,43 | +6,60 đến +10,23        |
| 50%              |                                                       +13,15 | +10,93 đến +15,40       |

Con số **+3,18** ở 15% có sẵn trong bảng điểm của đường cong. Mức **20%** là mốc nhỏ nhất có **CI đã báo nằm hoàn toàn trên 0**. Đề xuất sửa câu “mô hình chỉ hơn quy tắc khi ngân sách ≥ 20%” thành **“Ở mức 20%, 30% và 50%, mô hình có recall cao hơn quy tắc, với CI của chênh lệch đều nằm trên 0.”** Khi trình bày, tại 20% có **1.200 chỗ gọi**, hiệu +2,85 điểm phần trăm recall tương đương **khoảng 38 ca vỡ nợ được chọn thêm** trên tập test. Đây là số ca nhận diện thêm theo cách tính kỳ vọng. Lợi ích thực tế của cuộc gọi cần được đo riêng, như hướng phát triển đã nêu. [Kết quả theo ngân sách][q5-test] · [Slide 19][slide19] · [Slide 23][slide23]

### 3. Giữ ba mẫu số riêng khi trình bày phân tích lỗi

| Con số                     | Đọc đúng ý nghĩa ở danh sách cảnh báo 10%                                                                             |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **906/1.327 = 68,3%** | Tỷ lệ ca vỡ nợ bị mô hình bỏ sót trên toàn tập test.                                                                |
| **667/906 = 73,6%**   | Tỷ trọng ca bỏ sót thuộc khách có `PAY_9 <= 0`. Nhóm này có 4.676 khách và không ai được chọn.               |
| **504/906 = 55,6%**   | Tỷ trọng ca bỏ sót thuộc khách có **0 tháng trễ** trong sáu tháng quan sát.                                   |
| **504/1.327 = 38,0%** | Tỷ trọng **tất cả ca vỡ nợ test** thuộc khách có 0 tháng trễ. Đây là mẫu số dùng ở trang tổng kết 23. |

**Slide 18, Q5.6 và README.** Đổi “đang trả đúng hạn” thành **“không ghi nhận trễ ở tháng 9 (`PAY_9 <= 0`)”** khi nói về 667 ca. Nhóm này được định nghĩa theo ngưỡng mã và có thể gồm cả khách từng trễ ở tháng trước. Dùng **“0 tháng trễ trong sáu tháng”** khi nói về 504 ca. Các mẫu số trên đều khớp bảng đã lưu. Biểu đồ đang dùng nhãn lấy từ chính bảng và khớp thứ tự nhóm. [Ô phân tích lỗi][q5-errors] · [Slide 18][slide18] · [README][readme]

**Slide 19 và README.** Đổi “PAY_9 quyết định gần như toàn bộ thứ hạng” thành **“PAY_9 là tín hiệu mạnh nhất đối với Recall@10%”**. Khi hoán vị cột này, recall giảm **15,6 điểm phần trăm**, trong khi các cột còn lại giảm dưới **0,5 điểm phần trăm** trong phép kiểm đã lưu. Con số đo mức phụ thuộc của mô hình ở ngân sách 10%. Các biến theo tháng có thể chia sẻ thông tin, nên ảnh hưởng riêng khi hoán vị từng cột chưa bao quát vai trò của cả nhóm biến. [Notebook Q5][q5] · [Slide 19][slide19] · [README][readme]

### 4. Khớp quy tắc chọn mô hình và cách xử lý điểm hòa

- **Q5.3, đoạn chốt mô hình.** Phần chữ ghi rằng nếu hai mô hình chênh dưới một độ lệch chuẩn thì ưu tiên độ lệch chuẩn nhỏ hơn. Code thực tế sắp theo **recall trung bình giảm dần**, rồi theo **độ lệch chuẩn tăng dần khi mean bằng nhau**. Theo CV đã lưu, `HistGradientBoosting` đạt **0,322 ± 0,004**, còn `RandomForest` đạt **0,314 ± 0,007**. Mô hình đã chốt phù hợp với thứ tự thực thi. Đề xuất đồng bộ Markdown với code dùng để chốt và giữ nguyên kết quả test đã lưu. [Ô chốt mô hình][q5-choice]
- **Q5.4 và Q5.5 dùng hai cách biểu diễn top 10%.** Hàm metric luôn giữ **k = 600** và tính kỳ vọng khi có điểm hòa. Phần phân tích lỗi dùng `score >= điểm của khách thứ 600` để tạo danh sách 0/1. Output hiện tại xác nhận đúng **600 khách**, nên các số của lượt này vẫn khớp. Khi tái lập, một lần chạy có nhiều khách đồng điểm ở điểm cắt có thể chọn hơn 600. Có thể thêm kiểm tra số khách thực chọn, rồi ghi rõ cách phá hòa đã chốt nếu gặp trường hợp đó. [Hàm đánh giá][evaluation] · [Ô phân tích lỗi][q5-errors]

## Đối chiếu tiêu chí R1–R10

| Tiêu chí                     | Q3                                                                                                                   | Q5                                                                                                                                              |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| R1 · Trả lời trực tiếp    | Trả lời được so sánh trong tầng và nhóm hồ sơ cần xem. Thu hẹp kết luận tầng 3–6 tháng.            | Trả lời trực tiếp ở 10%. Tách 20% là mốc có CI đã báo khỏi khuyến nghị vận hành.                                               |
| R2 · Có con số              | Có n, số ca, tỷ lệ và hiệu theo điểm phần trăm.                                                            | Có recall, precision, lift, số ca bỏ sót và hiệu theo ngân sách.                                                                        |
| R3 · Độ bất định         | Có CI Wilson và bootstrap. Đồng bộ mô tả cách lấy mẫu lại với code.                                      | Có CI theo cặp cho so sánh chính. Giữ rõ điểm nào trên đường cong chưa có CI.                                                    |
| R4 · Biểu đồ               | Hai hình có nhãn, đơn vị và chú thích. Giải thích tam giác so với mức nền 22,1%.                      | Đường recall, hình lỗi và hoán vị khớp output đã lưu. Sửa tiêu đề và mẫu số khi diễn giải.                                 |
| R5 · Truy vết                | Thấy 30.000 khách trước và sau phân nhóm. Mỗi phép thử chỉ rõ cách chia tầng.                          | Có 24.000 train, 6.000 test và danh sách cột dùng/loại. Ghi đúng quy tắc chọn mô hình và cách xử lý hòa.                       |
| R6 · Độ sâu và quy trình | D3/D4/D5/D6 thể hiện trong notebook.                                                                               | Có baseline, ba họ mô hình, Pipeline, CV và đánh giá cuối theo M1–M7.                                                                 |
| R7 · Giới hạn               | Có giới hạn thời điểm cấp hạn mức, quan sát và so sánh nhiều ô. Diễn giải theo phạm vi của CI.     | Có giới hạn ngân sách giả định và độ bất định. Giới hạn kết luận importance ở Recall@10%.                                    |
| R8 · Ý nghĩa thực tế      | **808 hồ sơ** hạn mức cao và trễ nhiều tháng là nhóm đáng xem thêm.                               | Quy tắc đơn giản là lựa chọn thực dụng ở 10%. Hiệu nhận diện ca vỡ nợ ở các ngân sách lớn hơn đã được định lượng. |
| R9 · Chạy lại               | Đã chạy **9 ô Python** trên bản rà, kết quả chênh lệch chính khớp.                                | Lượt rà này đọc kết quả CV/test đã lưu. Xác nhận chạy sạch khi chốt bản tích hợp theo quy trình nhóm.                      |
| R10 · Giải thích            | Chuẩn bị giải thích **−17,8 → −7,6** và vì sao CI **−11,0 đến +1,3** cần nói thận trọng. | Chuẩn bị giải thích **421/1.327** và **421/600**, cùng khác biệt giữa **504/906** và **504/1.327**.           |

## Các việc nên chốt trước khi xuất PDF

- [ ] Đồng bộ câu chữ Q3 trong notebook, README, slide 11–12 và tổng kết. Ưu tiên làm rõ phép gộp, tầng 3–6 tháng và hai cách bootstrap.
- [ ] Đồng bộ Q5 ở notebook, README và slide 17–19. Giữ mốc chính 10%, ghi đúng phạm vi của kết quả 20% và sửa đoạn chốt mô hình cho khớp code.
- [ ] Chốt 3–5 phát hiện ở mục 3.5. Nếu chọn phát hiện khách vỡ nợ dù chưa từng trễ, ghi **504/1.327 ≈ 38,0%** và dùng cùng mẫu số ở trang 23. Điền reflection của Triết ở trang 25. Các mục nhật ký LLM đã dùng đáng kể cần ghi cách dùng hoặc chỉnh sửa thực tế trong `LLM_USAGE.md`. Ghi chú riêng của Triết hiện còn các chỗ “điền”. [Slide tổng kết và reflection][slide23] · [Ghi chú LLM của Triết][llm] · [Đề bài][assignment]
- [ ] Ghép thay đổi Q3/Q5 lên `feature/dev` mới nhất rồi xuất **một PDF chung** từ HTML đã chốt. PDF trên nhánh Triết được xuất trước khi [PR ][pr23] của Quỳnh vào `feature/dev`. Khi kiểm bản cuối, đối chiếu đủ 26 trang, các slide có thay đổi và cả ba hàng reflection. [Checklist M3][m3]

*Codex hỗ trợ Quỳnh đối chiếu đề bài, rà code và kiểm tra số liệu được nêu trong báo cáo.*

[branch]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/tree/a9233c55612a9a4580a21a7418f4feaaaa322ad1
[compare]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/compare/10f5409...a9233c55612a9a4580a21a7418f4feaaaa322ad1
[peer]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/f6ac1c5682015a448b7dbf0744ee3d5ba4f80bcb/docs/member_docs/trieu/review_Q3_Q5.md
[assignment]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/docs/CSC17104_2026_Final_Project.pdf
[analysis]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/docs/contracts/ANALYSIS.md
[m3]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/docs/milestones/MILESTONE3.md
[q3]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/02_q3_limit_vs_risk.ipynb
[q3-answer]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/02_q3_limit_vs_risk.ipynb?plain=1#L1509
[q3-bootstrap]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/02_q3_limit_vs_risk.ipynb?plain=1#L1336
[q3-pooled]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/02_q3_limit_vs_risk.ipynb?plain=1#L1404
[q5]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/03_q5_call_budget.ipynb
[q5-answer]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/03_q5_call_budget.ipynb?plain=1#L1746
[q5-test]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/03_q5_call_budget.ipynb?plain=1#L1180
[q5-errors]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/03_q5_call_budget.ipynb?plain=1#L1492
[q5-choice]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/notebooks/03_q5_call_budget.ipynb?plain=1#L839
[evaluation]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/src/evaluation.py#L18
[slide11]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/slides/slides.html#L254
[slide12]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/slides/slides.html#L266
[slide17]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/slides/slides.html#L333
[slide18]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/slides/slides.html#L345
[slide19]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/slides/slides.html#L355
[slide23]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/slides/slides.html#L403
[readme]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/README.md
[llm]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/blob/a9233c55612a9a4580a21a7418f4feaaaa322ad1/docs/member_docs/triet/llm-usage-notes.md
[pr23]: https://github.com/AIVIETNAM-AIO-Triet-Descartes/taiwan-credit-default-analysis/pull/23
