# Nhật ký sử dụng LLM

## 2026-11-13 — Hỗ trợ phần B, TV1 (Trường Quỳnh)

- Công cụ: Codex.
- Yêu cầu: cài đặt `config.py`, `data.py`, `reshape.py` theo kế hoạch chi tiết đã được lên ý tưởng và thảo luận chuẩn theo khung của leader.
- Cách dùng: AI sinh mã triển khai, bộ kiểm tra `tests/test_data_workflow.py` và
  hướng dẫn `docs/DATA_WORKFLOW.md`; không chỉ giải thích khái niệm.
- Quyết định triển khai: dùng mã 0 cho nhóm "không rõ", giữ nhóm "khác" riêng;
  giữ dòng và giá trị gốc ngoài các mã được quy định; phát hiện đổi tên hai lần,
  mã ngoài quy tắc và khóa khách-tháng không hợp lệ.
- Kiểm chứng do công cụ thực hiện: chạy 6 bài unittest, gồm CSV thật; đều đạt;
  kiểm tra giá trị/tháng khi chuyển dạng rồi khôi phục và SHA-256 CSV gốc.
- Trạng thái: chưa commit/push. Thành viên chưa được ghi nhận là đã tự đọc và
  xác nhận hiểu toàn bộ mã. Cần tự kiểm tra, sửa theo hiểu biết của mình và
  đối chiếu quy định dùng LLM của môn học trước khi đưa vào bài nộp.

## 2026-11-14 — Giải thích và gửi phần B để review

- Công cụ: Codex.
- Yêu cầu: phân tích luồng hoạt động các file/hàm phần B, sau đó commit và push nhánh cá nhân,
  tạo PR vào `feature/dev` theo quy trình leader.
- Cách dùng: AI giải thích luồng cấu hình, đọc/làm sạch, chuyển dạng; người dùng
  đã yêu cầu tiếp tục gửi phần B. Không ghi nhận việc này là review độc lập của nhóm.
- Kiểm tra trước khi gửi: cập nhật remote, xác nhận nhánh dựa trên `feature/dev`
  mới nhất; chạy lại 6 unittest (có CSV thật) và kiểm tra notebook 01 bằng kernel mới.
- Commit/push được thực hiện bởi Codex theo yêu cầu người dùng, dùng danh tính
  Git đã cấu hình trên máy. PR cần thành viên khác review trước khi merge;
  không tự ghi nhận bài làm đã đáp ứng quy định học thuật chỉ vì kiểm tra kỹ thuật đạt.

## 2026-11-14 — Task C: khám phá dữ liệu và mô tả nguồn, TV1

- Công cụ: Codex.
- Yêu cầu: hỗ trợ triển khai phần khám phá và mô tả dữ liệu thuộc phạm vi TV1
  trong notebook 01, bám sát yêu cầu môn học và kế hoạch của nhóm.
  Chuẩn bị code kiểm tra, bảng thống kê, biểu đồ và đối chiếu nguồn;
  giải thích phương pháp, đề xuất bản nháp nhận xét để người dùng
  xem xét và chỉnh sửa trước khi tích hợp vào notebook.
- Cách dùng: AI sinh code kiểm tra, bảng, hai biểu đồ và bảng bằng chứng nguồn.
  Sau đó AI viết bản nháp các đoạn nhận xét và mô tả; người dùng đã xem và
  đồng ý từng đoạn trước khi chèn vào notebook. Summary mới là đóng góp TV1,
  chưa thay thế tổng kết chung. Không ghi nhận các đoạn này là do người dùng tự viết.
- Giới hạn nguồn: đã đối chiếu UCI; công cụ không đọc được nội dung trang Kaggle
  hoặc toàn văn bài báo gốc. Chi tiết chưa xác minh được ghi rõ trong notebook.
- Kiểm chứng: notebook chạy lại bằng kernel credit-default mới; các kiểm tra
  số dòng, hồ sơ trùng, tỷ lệ theo tháng và SHA-256 CSV đạt; phần TV2/TV3 và
  thông tin thành viên được giữ nguyên. Hai biểu đồ đã được xem trực quan;
  sáu kiểm tra phần B đều đạt.
- Trạng thái tại thời điểm cập nhật nhật ký: chưa commit/push task C.

## 2026-11-14 — Tìm và bàn giao nguồn dữ liệu ngoài cho Q4

- Công cụ: Codex.
- Yêu cầu: phối hợp khảo sát và đánh giá nguồn dữ liệu bổ sung cho Q4,
  bám sát câu hỏi nghiên cứu và tiêu chí đã xác định trong kế hoạch nhóm.
  Hỗ trợ tìm kiếm nguồn chính thức, kiểm tra độ bao phủ thời gian,
  định nghĩa chỉ tiêu và điều kiện sử dụng; tổng hợp bằng chứng để nhóm
  thảo luận, lựa chọn nguồn và phương án khai thác phù hợp.
  Chuẩn bị hướng dẫn tải và kiểm tra dữ liệu nhằm bảo đảm khả năng tái lập.
- Cách dùng: AI tìm và tải sáu báo cáo FSC, trích dòng Total phục vụ kiểm tra nguồn,
  đọc chú thích và tuyên bố sử dụng dữ liệu; sinh bản nháp tài liệu nguồn,
  manifest URL/SHA-256 và script tải/kiểm tra. Chưa thực hiện phân tích Q4.
- Kiểm chứng: mỗi PDF được kiểm tra tháng, định dạng và hash, đã render/xem bảng;
  kiểm tra tải lại sáu file và xác nhận dữ liệu raw được gitignore.
- Bàn giao: đề xuất Revolving balance làm chỉ báo chính, tỷ lệ quá hạn 3–6 tháng
  làm chỉ báo bổ sung. E3 vẫn chờ chạy phép ghép và kiểm tra trong milestone 2;
  việc chọn nguồn/chỉ báo cuối cùng chờ nhóm review.
- Trạng thái tại thời điểm cập nhật nhật ký: chưa commit/push phần bàn giao nguồn Q4.
