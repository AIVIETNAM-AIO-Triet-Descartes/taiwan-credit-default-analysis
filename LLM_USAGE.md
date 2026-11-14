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
