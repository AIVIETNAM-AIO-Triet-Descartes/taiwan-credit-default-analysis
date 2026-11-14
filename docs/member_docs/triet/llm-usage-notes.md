# Nguyên liệu cho LLM_USAGE.md

> File nháp để ghi lại các lần hỏi LLM đáng kể. Khi viết `LLM_USAGE.md`, mỗi mục cần đủ 3 ý theo đề: **công cụ**, **đã hỏi gì**, **đã dùng hoặc sửa câu trả lời thế nào**.
> Cột *Cách nhóm đã dùng / chỉnh sửa* do người hỏi tự điền.

---

## 1. Phần nào làm trong notebook, phần nào module hóa vào `src/`

- **Ngày:** 2026-11-09
- **Công cụ:** Claude Code (Claude Opus 5.5)
- **Câu hỏi:** Tất cả các phần phân tích trong 3.1 và 3.2 của đề bài đều làm trên notebook sao? Vậy ở đồ án này, những phần cần module hóa để đặt trong folder `src` có những gì?
- **Tóm tắt câu trả lời:**
  - 3.1 và 3.2 viết trong `01_collection_exploration.ipynb`, vì đề yêu cầu *"Answer the following in your notebook"* và phần này chủ yếu là giải thích, quyết định.
  - Đưa vào `src/` những code dùng ở ≥ 2 notebook hoặc ≥ 2 người, hoặc là quy tắc cả nhóm phải thống nhất (đọc và làm sạch dữ liệu, reshape, biến dẫn xuất, hàm thống kê, style biểu đồ, pipeline và đánh giá ML). Lời giải thích, số dòng, biểu đồ và kết luận giữ trong notebook.
- **Cách nhóm đã dùng / chỉnh sửa:** *(điền)*

## 2. Khi nào sửa câu hỏi, khi nào thay câu khác

- **Ngày:** 2026-11-09
- **Công cụ:** Claude Code (Claude Opus 5.5)
- **Câu hỏi:** Với mỗi câu hỏi, khi phân tích dần dần thì phải đánh giá tính khả thi (dữ liệu có đủ để trả lời chưa, giới hạn của phương pháp…), và sau khi phân tích xong mà câu hỏi vẫn mập mờ, chưa đạt các tiêu chí về tính tường minh, thì ta quay lại vòng lặp và phải chọn một câu khác thay thế sao?
- **Tóm tắt câu trả lời:**
  - Đánh giá khả thi nên làm **sớm**, trước khi phân tích sâu, không đợi phân tích xong.
  - Vòng lặp chủ yếu để **sửa** câu hỏi, theo thứ tự: làm rõ định nghĩa → thu hẹp phạm vi → đổi góc nhìn → thay câu khác (phương án cuối).
  - Kết quả không như giả thuyết, khác biệt nhỏ, CI rộng **không phải** lý do để đổi câu.
  - Nên chốt mọi thay đổi câu hỏi trước cuối milestone 2 và ghi lại quá trình sửa trong notebook.
- **Cách nhóm đã dùng / chỉnh sửa:** *(điền — ví dụ: nội dung này được đưa vào `docs/ANALYSIS.md` mục 3)*

## 3. "Pipeline" trong đề nghĩa là gì

- **Ngày:** 2026-11-09
- **Công cụ:** Claude Code (Claude Opus 5.5)
- **Câu hỏi:** Đề kêu chuẩn bị tất cả preprocessing trong một scikit-learn Pipeline, không phải là chuẩn bị một class Pipeline chứa đủ tất cả các hàm preprocessing sao? Nhưng cách trình bày có vẻ giống như đang phân rã các hàm ra nhiều file?
- **Tóm tắt câu trả lời:**
  - "Pipeline" là lớp có sẵn `sklearn.pipeline.Pipeline`, nối các bước tiền xử lý với mô hình để khi làm cross-validation, mọi bước chỉ học từ phần train của từng fold (tránh rò rỉ dữ liệu). Không phải tự viết một class mới.
  - Các file trong `src/` chỉ chứa mảnh ghép; `build_models()` lắp chúng thành **một `Pipeline` cho mỗi mô hình**.
  - Bước có học tham số từ dữ liệu (scale, impute, one-hot, chọn đặc trưng) **bắt buộc** nằm trong Pipeline. Bước chỉ sửa lỗi dữ liệu (đổi tên cột, gộp mã) làm trước được. Biến dẫn xuất nên bọc bằng `FunctionTransformer` để đưa vào Pipeline.
- **Cách nhóm đã dùng / chỉnh sửa:** *(điền)*
