# Notebooks — cách đọc

## Thứ tự chạy

1. `01_collection_exploration.ipynb` — mô tả nguồn dữ liệu (3.1) và khám phá dữ liệu (3.2).
2. Mỗi câu hỏi có một notebook riêng, chạy độc lập với nhau:

| Notebook | Câu hỏi | Loại |
| --- | --- | --- |
| `02_q1_repayment_trajectory.ipynb` | Q1 — quỹ đạo trả nợ 6 tháng | Phân tích |
| `02_q2_payment_behavior.ipynb` | Q2 — trả toàn bộ / một phần / gần như không trả | Phân tích |
| `02_q3_limit_vs_risk.ipynb` | Q3 — hạn mức và rủi ro | Phân tích |
| `02_q4_macro_context.ipynb` | Q4 — đặt mẫu cạnh số liệu toàn ngành thẻ | Phân tích |
| `03_q5_call_budget.ipynb` | Q5 — ngân sách gọi nhắc nợ | Học máy |
| `03_q6_early_warning.ipynb` | Q6 — cảnh báo sớm theo số tháng quan sát | Học máy |

## Quy trình phân tích mỗi câu hỏi

Mọi notebook câu phân tích (Q1–Q4) chia thành 7 mục giống nhau, đánh số `Qx.0` … `Qx.6`. Mã **B0–B6** trong tiêu đề mục là tên bước. Hai câu học máy (Q5, Q6) có thêm các mục cho tiêu chuẩn M (đặc trưng, mô hình, tập test, phân tích lỗi), nên B5 nằm ở `Qx.6` và B6 nằm ở `Qx.7`.

| Mục | Bước | Làm gì |
| --- | --- | --- |
| Qx.0 | **B0** — Định nghĩa | Câu hỏi, ai cần câu trả lời, định nghĩa mọi khái niệm bằng cột cụ thể, giả thuyết, tiêu chí độ sâu D dùng ở đâu |
| Qx.1 | **B1** — Kiểm tra khả thi | Chấm câu hỏi theo các tiêu chuẩn F (và E hoặc M nếu cần); chưa đạt thì sửa câu hỏi trước khi phân tích |
| Qx.2 | **B2** — Tiền xử lý | Mô tả bằng lời rồi mới làm; báo số dòng trước và sau mỗi bước làm thay đổi dữ liệu |
| Qx.3 | **B3** — Phân tích | Phương pháp và vì sao nó hợp với câu hỏi |
| Qx.4 | **B4** — Độ bất định & độ vững | Khoảng tin cậy cho các con số dùng để kết luận; thử đổi một lựa chọn xem kết luận có đổi không |
| Qx.5 | **B5** — Kết quả | Biểu đồ, trả lời trực tiếp bằng con số, ý nghĩa thực tế |
| Qx.6 | **B6** — Tự kiểm tra | Luôn theo thứ tự: **Giới hạn** → **Nhật ký thay đổi** (ghi lại nếu câu hỏi đã được sửa) → **Tự chấm R1–R10** |

## Ý nghĩa các mã trong notebook

### D1–D6 — Tiêu chí độ sâu (từ đề bài)

Mỗi câu phân tích phải dùng ít nhất 2 tiêu chí; cả bộ câu hỏi phủ ít nhất 4.

| Mã | Tiêu chí |
| --- | --- |
| D1 | Ghép thêm dữ liệu khác (kiểm tra số dòng và khóa không khớp) |
| D2 | Đổi dạng bảng hoặc phân tích theo thời gian (ví dụ 6 cột tháng → dạng dài) |
| D3 | Tạo biến mới có lý do (ví dụ tỉ lệ trả nợ, tầng rủi ro) |
| D4 | Kiểm soát biến gây nhiễu (so trong cùng nhóm, cùng tầng) |
| D5 | Định lượng độ bất định (khoảng tin cậy, kiểm định, mức chênh lệch) |
| D6 | Kiểm tra độ vững (đổi ngưỡng, định nghĩa hoặc cửa sổ thời gian) |

### F1–F10 — Kiểm tra khả thi (mục Qx.1, mọi câu)

| Mã | Câu hỏi kiểm tra |
| --- | --- |
| F1 | Mọi khái niệm đã đo được bằng cột và ngưỡng cụ thể chưa? |
| F2 | Dữ liệu có đủ cột cần dùng không? |
| F3 | Mỗi nhóm so sánh có đủ mẫu không? (quy ước nhóm: **≥ 100 khách và ≥ 30 ca vỡ nợ**) |
| F4 | Các vấn đề chất lượng dữ liệu liên quan đã có cách xử lý chưa? |
| F5 | Câu trả lời có dạng con số không? |
| F6 | Có đủ ít nhất 2 tiêu chí D không? |
| F7 | Đáp án có phải điều ai cũng đoán được không? |
| F8 | Câu hỏi có khác các notebook công khai trên Kaggle không? |
| F9 | Có kịp làm trong thời gian của đồ án không? |
| F10 | Câu hỏi có tránh kết luận nhân quả và khái quát quá phạm vi dữ liệu không? |

### E1–E4 — Thêm cho câu dùng dữ liệu ngoài (Q4)

| Mã | Câu hỏi kiểm tra |
| --- | --- |
| E1 | Nguồn có rõ tổ chức công bố, đường dẫn và giấy phép không? |
| E2 | Dữ liệu ngoài có cùng đơn vị thời gian hoặc nhóm với dữ liệu chính không? |
| E3 | Phép ghép có khóa rõ ràng, báo được số dòng và khóa không khớp không? |
| E4 | Có tải lại được dữ liệu ngoài không? |

### M1–M7 — Thêm cho câu học máy (Q5, Q6)

| Mã | Câu hỏi kiểm tra |
| --- | --- |
| M1 | Ai dùng dự đoán, và dùng để quyết định gì? |
| M2 | Các cột đầu vào có sẵn tại thời điểm dự đoán không (không rò rỉ dữ liệu)? |
| M3 | Cách chia train/test có hợp với dữ liệu không? |
| M4 | Có baseline đơn giản và ít nhất 2 mô hình, tiền xử lý nằm trong `Pipeline` không? |
| M5 | Thước đo có được giải thích và gắn với quyết định không? |
| M6 | Tập test có chỉ được dùng một lần, sau khi đã chọn mô hình bằng kiểm định chéo không? |
| M7 | Có phân tích mô hình sai ở đâu và cột nào quyết định dự đoán không? |

### R1–R10 — Tự kiểm tra câu trả lời (mục B6, cuối mỗi notebook câu hỏi)

| Mã | Câu hỏi kiểm tra |
| --- | --- |
| R1 | Đọc riêng phần kết luận, người ngoài có biết câu trả lời không? |
| R2 | Kết luận có con số cụ thể không? |
| R3 | Các con số chính có khoảng tin cậy hoặc kiểm định không? |
| R4 | Có ít nhất 2 biểu đồ đủ tiêu đề, nhãn trục, đơn vị, chú thích không? |
| R5 | Có báo số dòng sau mỗi bước và lý do của mọi quyết định không? |
| R6 | Mỗi tiêu chí D đã nêu có thấy được trong phân tích không? |
| R7 | Đã nêu giới hạn và không kết luận nhân quả chưa? |
| R8 | Có nêu được quyết định thực tế nào thay đổi nhờ câu trả lời không? |
| R9 | Notebook chạy lại từ đầu không lỗi và cho cùng kết quả không? |
| R10 | Người phụ trách giải thích được mọi dòng code không? |

## Quy ước chung

- Dữ liệu luôn đọc qua `data.load_clean()` trong `src/`; file gốc trong `data/raw/` không bị sửa.
- Mã trạng thái trả nợ: −1 là trả đúng hạn, 1–9 là số tháng trễ; −2 và 0 không có trong mô tả gốc, nhóm diễn giải là "không phát sinh giao dịch" và "dư nợ xoay vòng".
- Tên cột theo tháng thật năm 2005: `PAY_9`, `BILL_AMT_9`, `PAY_AMT_9` là tháng 9; `…_4` là tháng 4.
- Các phép lấy mẫu ngẫu nhiên dùng `random_state` cố định để chạy lại cho cùng kết quả.

Chi tiết đầy đủ (ngưỡng, cách xử lý khi câu hỏi chưa đạt): `docs/contracts/ANALYSIS.md`.
