# Quy trình phân tích câu hỏi

> Áp dụng cho cả 6 câu (Q1–Q6) trong [BLUEPRINT.md](BLUEPRINT.md) mục 4.1.
> Mục tiêu: mọi câu đều đi qua **cùng một quy trình**, có **cùng tiêu chuẩn đánh giá**, để kết quả của các thành viên ghép lại được thành một câu chuyện chung.

---

## 0. Tổng quan quy trình

```
[B0] Phát biểu & định nghĩa ─► [B1] Cổng khả thi ─┬─► Đạt ─► [B2] Tiền xử lý ─► [B3] Phân tích ─► [B4] Độ bất định & độ vững ─► [B5] Kết quả ─► [B6] Tự kiểm tra
                                                  │                                                                                              │
                                                  └─► Chưa đạt ─► sửa câu hỏi (mục 3) ◄──────────────── chưa rõ ràng ───────────────────────────┘
```

- **B0–B1 làm trước khi viết code phân tích.** Chỉ cần đọc dữ liệu và đếm số dòng.
- **B6 là cổng ra.** Câu nào chưa qua B6 thì quay lại vòng lặp theo mục 3.
- Mỗi bước có **đầu ra bắt buộc** ghi trong notebook (markdown), không chỉ nằm trong code.

---

## 1. Các bước chi tiết

### B0. Phát biểu và định nghĩa vận hành

Viết câu hỏi lại bằng lời của mình, sau đó **biến mọi khái niệm thành thứ đo được bằng cột dữ liệu**.

**Đầu ra bắt buộc:**

| Mục                     | Nội dung cần viết                                                                                                                                                         |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Câu hỏi                | Một câu, đủ cụ thể để trả lời bằng con số                                                                                                                        |
| Động lực              | Ai quan tâm (bộ phận rủi ro, ban điều hành…), câu trả lời phục vụ quyết định gì                                                                             |
| Định nghĩa vận hành | Mỗi khái niệm → cột nào, công thức nào, ngưỡng nào. Ví dụ: "trả một phần" = `PAY_AMT` tháng t+1 nằm trong khoảng (x%, 100%) của `BILL_AMT` tháng t |
| Giả thuyết             | Kỳ vọng kết quả trước khi phân tích (để sau này so sánh, không phải để "chứng minh")                                                                        |
| Tiêu chí D             | Liệt kê tiêu chí D1–D6 sẽ dùng, và **dùng ở bước nào** (không chỉ đánh dấu ✓)                                                                       |
| Đầu ra dự kiến       | Bảng/biểu đồ nào sẽ trả lời trực tiếp câu hỏi                                                                                                                    |

### B1. Cổng khả thi (feasibility gate)

Chấm câu hỏi theo bảng tiêu chuẩn ở **mục 2**. Ghi kết quả từng tiêu chuẩn (Đạt / Chưa đạt + lý do) vào notebook.

- Mọi tiêu chuẩn **bắt buộc** đều đạt → sang B2.
- Có tiêu chuẩn bắt buộc chưa đạt → xử lý theo **mục 3**, rồi chấm lại.

### B2. Tiền xử lý

- Bắt đầu từ dữ liệu đã làm sạch chung (`src.data`), **không tự làm sạch lại theo cách riêng**. Nếu câu của mình cần quy tắc khác, ghi rõ và giải thích.
- Mỗi bước làm thay đổi dữ liệu (lọc, ghép, bỏ dòng/cột) đều phải **báo số dòng trước và sau** (dùng `src.data.log_step`) và giải thích thay đổi.
- Biến dẫn xuất lấy từ `src.features`. Biến mới chỉ dùng cho câu của mình thì có thể viết trong notebook, nhưng phải giải thích công thức và lý do.
- Mô tả các bước bằng markdown **trước** khi viết code, để người đọc hiểu quy trình mà không cần đọc code.

### B3. Phân tích

- Ghi rõ **phương pháp** và **vì sao phương pháp đó hợp với câu hỏi** (ví dụ: so sánh tỉ lệ default giữa các nhóm → bảng tỉ lệ + CI; kiểm soát nhiễu → so sánh trong từng tầng).
- Ưu tiên **tỉ lệ default theo nhóm kèm số lượng mẫu** thay vì chỉ trung bình.
- Không dừng ở một `groupby` + một biểu đồ (đề gọi đây là *not substantial*).

### B4. Độ bất định và độ vững

- **Độ bất định (D5):** mọi con số dùng để kết luận phải đi kèm khoảng tin cậy (bootstrap hoặc công thức), kiểm định hoặc effect size. Báo cả **mức chênh lệch thực tế** (ví dụ "+12 điểm %"), không chỉ p-value.
- **Độ vững (D6, khuyến khích):** đổi một lựa chọn hợp lý (ngưỡng, cách gộp mã `EDUCATION`, cách xử lý mã `PAY_*` −2/−1/0, cửa sổ thời gian) và xem kết luận có đổi không.

### B5. Kết quả

- **≥ 2 biểu đồ** có tiêu đề, nhãn trục, đơn vị, chú thích.
- **Trả lời trực tiếp câu hỏi ở B0 bằng con số cụ thể.**
- Bàn về: ý nghĩa thực tế (quyết định nào thay đổi), điều bất ngờ (so với giả thuyết ở B0), giới hạn.

### B6. Tự kiểm tra trước khi coi là xong

Chấm theo **mục 4**. Nhờ một thành viên khác đọc chéo và chấm độc lập.

---

## 2. Tiêu chuẩn đánh giá tính khả thi (dùng ở B1)

Các ngưỡng số dưới đây là **quy ước của nhóm** để mọi người đánh giá giống nhau; có thể điều chỉnh nếu có lý do và ghi lại.

### 2.1. Tiêu chuẩn chung

| #   | Tiêu chuẩn                              | Bắt buộc | Cách kiểm tra                                                        | Đạt khi                                                                                                                   |
| --- | ----------------------------------------- | ---------- | ---------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| F1  | **Đo được**                     | ✓         | Mọi khái niệm ở B0 đã có định nghĩa vận hành               | Không còn từ nào phải "hiểu ngầm" (*cao, tốt, tương xứng, cải thiện*… đều có ngưỡng)                   |
| F2  | **Đủ cột**                       | ✓         | Đối chiếu định nghĩa với danh sách cột                        | Mọi biến cần dùng có trong dữ liệu hoặc dẫn xuất được                                                          |
| F3  | **Đủ mẫu mỗi nhóm**            | ✓         | Đếm số khách và số khách default trong từng nhóm so sánh     | Mỗi nhóm có **≥ 100 khách và ≥ 30 ca default**. Nhóm nhỏ hơn: gộp, hoặc giữ lại nhưng ghi rõ CI rộng |
| F4  | **Chất lượng dữ liệu**         | ✓         | Xem các cột liên quan có mã lạ, giá trị âm, ngoại lai không | Đã có cách xử lý cho từng vấn đề và lý do                                                                       |
| F5  | **Trả lời được bằng con số** | ✓         | Viết thử câu trả lời dạng "X là … (CI …)"                     | Câu trả lời có dạng định lượng, không chỉ "có liên quan"                                                       |
| F6  | **Đủ độ sâu**                  | ✓         | Đối chiếu với tiêu chí D                                         | Có ≥ 2 tiêu chí D, và chỉ ra được **bước cụ thể** dùng mỗi tiêu chí                                  |
| F7  | **Không hiển nhiên**             | ✓         | Hỏi: người ngoài có đoán đúng đáp án không?               | Câu trả lời chưa biết trước, hoặc có phần "sau khi kiểm soát… thì…"                                          |
| F8  | **Khác công trình có sẵn**     | ✓         | So với các notebook Kaggle đã liệt kê trong README               | Viết được 1–2 câu nêu điểm khác biệt                                                                             |
| F9  | **Kịp thời gian**                 |            | Ước lượng khối lượng việc theo milestone                       | Làm xong phân tích chính trước cuối tuần 2                                                                          |
| F10 | **Diễn giải đúng**              |            | Dữ liệu quan sát, 1 ngân hàng, 6 tháng năm 2005                 | Câu hỏi không đòi hỏi kết luận **nhân quả** hoặc khái quát ra ngoài phạm vi dữ liệu                  |

### 2.2. Tiêu chuẩn thêm cho câu dùng dữ liệu ngoài (D1, ví dụ Q4)

| #  | Tiêu chuẩn                         | Bắt buộc | Đạt khi                                                                                                                |
| -- | ------------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------ |
| E1 | **Có nguồn**                 | ✓         | Có URL, tổ chức công bố, giấy phép cho phép dùng học tập                                                      |
| E2 | **Khớp độ phân giải**     | ✓         | Cùng đơn vị thời gian (theo tháng, 4–9/2005) hoặc cùng đơn vị nhóm (tuổi, học vấn) với dữ liệu chính |
| E3 | **Ghép kiểm chứng được** | ✓         | Có khóa ghép rõ ràng; báo số dòng trước/sau và số khóa không khớp                                         |
| E4 | **Tải lại được**          |            | Có code hoặc hướng dẫn tải; lưu snapshot vào `data/raw/`                                                       |

### 2.3. Tiêu chuẩn thêm cho câu ML (Q5, Q6)

| #  | Tiêu chuẩn                                | Bắt buộc | Đạt khi                                                                                                                                                                |
| -- | ------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| M1 | **Người dùng & quyết định rõ** | ✓         | Nêu ai dùng dự đoán, dùng để làm gì (ví dụ: chọn top X% khách để gọi nhắc nợ)                                                                         |
| M2 | **Không rò rỉ (leakage)**          | ✓         | Liệt kê cột được dùng và cột bị loại, giải thích vì sao các cột dùng được **có sẵn tại thời điểm dự đoán**                            |
| M3 | **Cách chia dữ liệu hợp lý**     | ✓         | Giải thích vì sao chọn stratified random split (mỗi khách một dòng, dữ liệu là ảnh chụp một thời điểm)                                                  |
| M4 | **Có baseline + ≥ 2 mô hình**     | ✓         | Baseline tầm thường (lớp đa số, hoặc quy tắc đơn giản như "trễ hạn tháng gần nhất") và ≥ 2 mô hình, toàn bộ tiền xử lý nằm trong `Pipeline` |
| M5 | **Metric có lý do**                 | ✓         | Giải thích vì sao chọn metric (nhãn lệch ~22% nên accuracy gây hiểu nhầm); metric gắn với quyết định ở M1                                                |
| M6 | **Test một lần**                    | ✓         | Tuning bằng CV trên tập train; tập test chỉ dùng **một lần** ở cuối                                                                                      |
| M7 | **Phân tích lỗi & diễn giải**    | ✓         | Chỉ ra mô hình sai ở nhóm nào; dùng permutation importance (hoặc tương đương) để trả lời câu hỏi gốc                                                 |

### 2.4. Kết luận của cổng khả thi

| Kết quả chấm                                                | Hành động                                                                |
| -------------------------------------------------------------- | --------------------------------------------------------------------------- |
| Mọi tiêu chuẩn bắt buộc đạt                             | **Đạt** → sang B2                                                  |
| Chưa đạt F1, F3, F5, F7                                     | **Sửa câu hỏi** theo mục 3 (mức 1–3)                            |
| Chưa đạt F2, E1, E2, E3, hoặc sửa 2 lần vẫn chưa đạt | **Thay câu** (mức 4), báo cả nhóm để kiểm tra lại ma trận D |

---

## 3. Khi câu hỏi chưa đạt: thứ tự xử lý

Luôn thử từ mức thấp đến mức cao. **Đổi câu hỏi là phương án cuối cùng.**

| Mức                      | Khi nào                                          | Cách làm                                                                           |
| ------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 1. Làm rõ định nghĩa | Khái niệm chưa đo được (F1, F5)            | Định nghĩa bằng cột và ngưỡng; ghi lý do chọn ngưỡng                     |
| 2. Thu hẹp phạm vi      | Dữ liệu chỉ trả lời được một phần (F3)  | Gộp nhóm, giới hạn tập khách, giảm số biến                                  |
| 3. Đổi góc nhìn       | Phương pháp ban đầu không áp dụng được | Giữ chủ đề, đổi cách hỏi hoặc cách đo                                     |
| 4. Thay câu              | Dữ liệu không thể trả lời (F2, E1–E3)      | Chọn câu khác từ BLUEPRINT mục 3; kiểm tra lại ma trận D1–D6 với cả nhóm |

**Không phải lý do để đổi câu:** kết quả không như giả thuyết, khác biệt nhỏ, CI rộng, nhiều giới hạn. Đó vẫn là câu trả lời hợp lệ; hãy báo đúng như vậy.

**Hạn chót:** mọi thay đổi câu hỏi phải chốt trước **cuối milestone 2**. Mỗi lần sửa, ghi vào mục *Nhật ký thay đổi* của câu đó trong notebook: câu cũ → câu mới → lý do.

---

## 4. Tiêu chuẩn đánh giá câu trả lời (dùng ở B6)

Câu được coi là **xong** khi đạt hết các mục sau:

| #   | Tiêu chuẩn                      | Câu hỏi tự kiểm tra                                                                                                  |
| --- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| R1  | **Trả lời trực tiếp**   | Đọc riêng đoạn kết luận, người ngoài có biết câu trả lời cho câu hỏi ở B0 không?                      |
| R2  | **Có con số**             | Kết luận có số cụ thể (tỉ lệ, chênh lệch, khoảng tin cậy) không?                                            |
| R3  | **Có độ bất định**    | Mỗi con số chính có CI, kiểm định hoặc effect size không?                                                       |
| R4  | **Đủ biểu đồ**         | ≥ 2 biểu đồ, đủ tiêu đề, nhãn trục, đơn vị, chú thích?                                                   |
| R5  | **Truy vết được**       | Có báo số dòng sau mỗi bước tiền xử lý? Mọi quyết định đều có lý do?                                   |
| R6  | **Đúng tiêu chí D**     | Mỗi tiêu chí D đã đánh dấu đều thấy được trong phân tích?                                                |
| R7  | **Có giới hạn**          | Đã nêu giới hạn của dữ liệu và phương pháp, không kết luận nhân quả?                                    |
| R8  | **Có ý nghĩa thực tế** | Nêu được quyết định nào thay đổi nhờ câu trả lời này?                                                     |
| R9  | **Chạy lại được**      | *Restart & Run All* không lỗi, kết quả không đổi (đã cố định `random_state`)?                            |
| R10 | **Giải thích được**    | Người phụ trách giải thích được mọi dòng code; một thành viên khác tóm tắt lại được câu trả lời? |

Câu nào chưa đạt R1–R3 thì quay lại B0 (làm rõ câu hỏi). Chưa đạt R4–R10 thì sửa tại chỗ.

---

## 5. Khung trình bày mỗi câu trong notebook

Mỗi câu dùng cùng một khung heading để người đọc và người chấm dễ theo dõi:

```
## Qx. <Câu hỏi> — người phụ trách: <tên>
### Qx.0 Câu hỏi, động lực, định nghĩa, giả thuyết, tiêu chí D      (B0)
### Qx.1 Đánh giá khả thi                                         (B1, bảng F/E/M)
### Qx.2 Tiền xử lý                                               (B2, có số dòng)
### Qx.3 Phân tích                                                (B3)
### Qx.4 Độ bất định và độ vững                                   (B4)
### Qx.5 Kết quả và trả lời                                        (B5)
### Qx.6 Giới hạn và nhật ký thay đổi                              (B6, mục 3)
```

## 6. Quy ước chung

- Dữ liệu luôn đọc qua `src.data`; không sửa file trong `data/raw/`.
- Hằng số dùng chung (đường dẫn, tên cột, `RANDOM_STATE`) lấy từ `src.config`, không viết cứng trong notebook.
- Hàm mới dùng cho **≥ 2 câu** thì đưa vào `src/`, có docstring, và báo nhóm trước khi đổi chữ ký hàm đã có.
- Biểu đồ dùng `src.plotting.set_style()` để đồng bộ giữa các câu và slides.
- Ghi mọi lần dùng LLM đáng kể vào `LLM_USAGE.md`.
