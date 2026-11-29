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
- **Cách nhóm đã dùng / chỉnh sửa:** Dùng để chia việc: đọc/làm sạch, reshape, biến dẫn xuất, thống kê, biểu đồ, pipeline và đánh giá ML đặt trong `src/`; lời giải thích, số dòng, biểu đồ và kết luận giữ trong notebook. Cấu trúc này được ghi vào `docs/contracts/BLUEPRINT.md` và các file milestone.

## 2. Khi nào sửa câu hỏi, khi nào thay câu khác

- **Ngày:** 2026-11-09
- **Công cụ:** Claude Code (Claude Opus 5.5)
- **Câu hỏi:** Với mỗi câu hỏi, khi phân tích dần dần thì phải đánh giá tính khả thi (dữ liệu có đủ để trả lời chưa, giới hạn của phương pháp…), và sau khi phân tích xong mà câu hỏi vẫn mập mờ, chưa đạt các tiêu chí về tính tường minh, thì ta quay lại vòng lặp và phải chọn một câu khác thay thế sao?
- **Tóm tắt câu trả lời:**
  - Đánh giá khả thi nên làm **sớm**, trước khi phân tích sâu, không đợi phân tích xong.
  - Vòng lặp chủ yếu để **sửa** câu hỏi, theo thứ tự: làm rõ định nghĩa → thu hẹp phạm vi → đổi góc nhìn → thay câu khác (phương án cuối).
  - Kết quả không như giả thuyết, khác biệt nhỏ, CI rộng **không phải** lý do để đổi câu.
  - Nên chốt mọi thay đổi câu hỏi trước cuối milestone 2 và ghi lại quá trình sửa trong notebook.
- **Cách nhóm đã dùng / chỉnh sửa:** Nội dung được đưa vào `docs/contracts/ANALYSIS.md` (vòng lặp sửa câu hỏi: làm rõ định nghĩa → thu hẹp → đổi góc nhìn → thay câu) và áp dụng khi chốt câu hỏi ở milestone 2.

## 3. "Pipeline" trong đề nghĩa là gì

- **Ngày:** 2026-11-09
- **Công cụ:** Claude Code (Claude Opus 5.5)
- **Câu hỏi:** Đề kêu chuẩn bị tất cả preprocessing trong một scikit-learn Pipeline, không phải là chuẩn bị một class Pipeline chứa đủ tất cả các hàm preprocessing sao? Nhưng cách trình bày có vẻ giống như đang phân rã các hàm ra nhiều file?
- **Tóm tắt câu trả lời:**
  - "Pipeline" là lớp có sẵn `sklearn.pipeline.Pipeline`, nối các bước tiền xử lý với mô hình để khi làm cross-validation, mọi bước chỉ học từ phần train của từng fold (tránh rò rỉ dữ liệu). Không phải tự viết một class mới.
  - Các file trong `src/` chỉ chứa mảnh ghép; `build_models()` lắp chúng thành **một `Pipeline` cho mỗi mô hình**.
  - Bước có học tham số từ dữ liệu (scale, impute, one-hot, chọn đặc trưng) **bắt buộc** nằm trong Pipeline. Bước chỉ sửa lỗi dữ liệu (đổi tên cột, gộp mã) làm trước được. Biến dẫn xuất nên bọc bằng `FunctionTransformer` để đưa vào Pipeline.
- **Cách nhóm đã dùng / chỉnh sửa:** Dùng khi thiết kế `src/modeling.py` và Q5: mọi bước có học tham số nằm trong `Pipeline`, biến dẫn xuất bọc bằng `FunctionTransformer`, đổi tên cột và gộp mã làm trước trong `data.load_clean()`.

## 4. Phân tích hành vi khách hàng (`ID == 2`) và bản chất biến động dư nợ

- **Ngày:** 2026-11-27
- **Công cụ:** Antigravity IDE (Gemini 3.8 Flash)
- **Câu hỏi:**
  - Thử phân tích vị khách ở dòng thứ 2 trong dataset (ID == 2), các giá trị ở cột có đánh số thứ tự 6, tương đương với tháng 4 của vị khách đó nói lên điều gì?
  - Dư nợ là số tiền còn lại mà khách phải trả sao? Vậy thì dư nợ từ tháng 4 đến tháng 9 phải càng giảm nhưng mình đọc thì lại thấy nó tăng nhỉ?
- **Tóm tắt câu trả lời:**
  - Phân tích khách `ID == 2` tại tháng 4 (`PAY_6 = 2`, `BILL_AMT6 = 3261`, `PAY_AMT6 = 2000` trên hạn mức 120.000): Nợ rất nhỏ (~2,7% hạn mức) nhưng đã trễ hạn 2 tháng. Khoản trả 2.000 NT$ giúp đưa trạng thái nợ tháng 5 về bình thường (`PAY_5 = 0`). Tuy nhiên, lịch sử trễ hạn sớm cho thấy thói quen thanh toán xấu/dòng tiền thất thường, là tín hiệu cảnh báo sớm dẫn đến vỡ nợ ở tháng 10 (`default = 1`).
  - Thẻ tín dụng là **tín dụng xoay vòng (revolving credit)**, không phải vay trả góp. Hằng tháng khách vừa trả nợ cũ vừa tiếp tục quẹt thẻ chi tiêu mới, nên dư nợ sao kê (`BILL_AMT`) giữa các tháng hoàn toàn có thể tăng lên nếu chi tiêu mới nhiều hơn số tiền trả.
  - Lưu ý thêm về thứ tự cột: tên cột gốc trong file CSV đi ngược thời gian (`BILL_AMT1` là tháng 9, `BILL_AMT6` là tháng 4).
- **Cách nhóm đã dùng / chỉnh sửa:** Giúp đọc đúng thứ tự cột gốc (cột số 6 là tháng 4) và hiểu dư nợ thẻ là tín dụng xoay vòng; mình tự đối chiếu lại các giá trị của khách `ID == 2` trên CSV.

## 5. Giới hạn về mốc thời gian và độ lệch pha chu kỳ thanh toán

- **Ngày:** 2026-11-27
- **Công cụ:** Antigravity IDE (Gemini 3.8 Flash)
- **Câu hỏi:**
  - Trong dataset này mình có được biết là thời gian được ghi là vào đầu hay cuối tháng không? Kiểu dư nợ vào tháng 4 và số tiền đã trả vào tháng 4 là đầu tháng hay cuối tháng?
  - Vậy là khi nói tới cột `PAY_6` / `PAY_AMT6` thì cũng không chắc được là đó là đơn trả cho dư nợ vào trong tháng 4 đó luôn hay là trả cho dư nợ vào trong tháng 3 trước đó sao? Và ta cũng không được biết là mức tín dụng được cấp ban đầu là cấp vào thời điểm nào sao?
- **Tóm tắt câu trả lời:**
  - Dataset hoàn toàn không có trường ngày (day) hay timestamp; toàn bộ dữ liệu là ảnh chụp tổng hợp theo tháng (*monthly snapshot*). Ngày chốt sao kê (*statement date*) và ngày đến hạn (*due date*) thực tế phụ thuộc từng ngân hàng/khách hàng.
  - Về độ lệch pha: theo nghiệp vụ chuẩn, khoản tiền trả ở tháng 4 (`PAY_AMT6`) thực chất là để trả cho hóa đơn sao kê của tháng 3 trước đó (vốn không có trong dataset). Đây là sự mập mờ kinh điển về mặt tài liệu (*documentation ambiguity*) của UCI.
  - Hạn mức `LIMIT_BAL` chỉ là một con số tĩnh: ta không biết thời điểm mở thẻ (tuổi thọ tài khoản / *account tenure*), và không biết hạn mức này có từng được nâng/hạ trong quá khứ hay không.
- **Cách nhóm đã dùng / chỉnh sửa:** Đưa vào giới hạn của Q3 (không biết thời điểm cấp hạn mức, không có thâm niên tài khoản) và mục "Giới hạn về cấu trúc dữ liệu" ở 3.1.4 của notebook 01.

## 6. Phân biệt "chưa trả hết dư nợ" và "nhãn vỡ nợ (default)"

- **Ngày:** 2026-11-27
- **Công cụ:** Antigravity IDE (Gemini 3.8 Flash)
- **Câu hỏi:** Nhãn vỡ nợ có liên quan gì tới PAY của tháng cuối trừ cho BILL_AMT của tháng cuối không? Nếu PAY - BILL_AMT của tháng cuối ra âm thì mình thử kết luận là tới tháng 10 họ vẫn chưa trả hết dư nợ, nhưng quan sát trên dataset thì thấy có vẻ chưa trả hết dư nợ không đồng nghĩa với việc vỡ nợ thì phải?
- **Tóm tắt câu trả lời:**
  - Nhận định chính xác: **Chưa trả hết dư nợ không đồng nghĩa với vỡ nợ**. Ngân hàng chỉ yêu cầu khách trả khoản thanh toán tối thiểu (*minimum payment*, thường từ 5%–10% dư nợ) để duy trì tài khoản ở trạng thái hợp lệ (`PAY = 0`).
  - Số liệu thực nghiệm trên dataset: có tới 78,4% khách hàng (23.531 người) chưa trả hết nợ ở tháng 9 (`PAY_AMT1 < BILL_AMT1`), nhưng trong số đó có đến 77,1% người hoàn toàn không vỡ nợ ở tháng 10.
  - Vỡ nợ (`default = 1`) xảy ra khi khách hàng không trả nổi ngay cả khoản tối thiểu đến hạn. Hiệu số hoặc tỷ lệ `PAY_AMT / BILL_AMT` là đặc trưng dự báo rủi ro tốt, nhưng không phải là công thức quy định trực tiếp nhãn.
- **Cách nhóm đã dùng / chỉnh sửa:** Giúp đọc đúng nhãn vỡ nợ khi viết định nghĩa của Q3, Q5; con số 78,4% và 77,1% không đưa vào bài vì chưa tự kiểm lại bằng code trong notebook.
