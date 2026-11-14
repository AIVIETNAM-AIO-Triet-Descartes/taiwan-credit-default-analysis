# Sử dụng bộ xử lý dữ liệu chung (phần B, TV1)

## Chuẩn bị

- Môi trường: `credit-default`, tạo theo `environment.yml`.
- CSV: `data/raw/UCI_Credit_Card.csv`; tải theo README. Không commit dữ liệu.
- Chạy ví dụ từ thư mục gốc repo; trong notebook dùng phần Setup sẵn có để import `src`.

## Đọc dữ liệu

```python
from src import config, data, reshape

raw = data.load_raw()       # Bảng gốc, chưa đổi tên hoặc mã
clean = data.load_clean()   # Bảng mới theo quy ước nhóm
print(clean.shape)
```

`load_clean()` đọc CSV, đổi tên cột một lần, mã hóa lại nhóm, in số dòng
trước/sau mỗi bước và trả về DataFrame. Với CSV hiện tại: 30.000 dòng, 25 cột.
Các hàm không ghi đè CSV hoặc tự lưu bản processed.

## Quy ước đầu ra

- `PAY_0, PAY_2, ..., PAY_6` thành `PAY_9, PAY_8, ..., PAY_4`.
- `BILL_AMT1..6` thành `BILL_AMT_9..4`.
- `PAY_AMT1..6` thành `PAY_AMT_9..4`.
- `config.PAY_STATUS_COLS`, `BILL_COLS`, `PAY_AMT_COLS` đều theo tháng 4 đến 9.
- Nhãn giữ nguyên `default.payment.next.month`; ID, tiền và trạng thái giữ nguyên giá trị.
- `EDUCATION`: 0/5/6 thành 0 (không rõ); 1/2/3/4 giữ nguyên.
- `MARRIAGE`: 0 là không rõ; 1/2/3 giữ nguyên.
- Mã 0 sau xử lý là nhãn phân loại, không phải thứ bậc. Nhóm "khác" vẫn riêng.
- Giữ toàn bộ dòng, gồm các hồ sơ giống nhau nhưng khác ID; không xóa ngoại lệ.
- Không biến đổi mã PAY -2/-1/0. Diễn giải các mã này cần được trình bày và kiểm chứng riêng.

Chỉ gọi `rename_columns()` trên bảng gốc. Chạy lại trên bảng đã đổi tên sẽ
báo thiếu cột gốc, tránh đổi nhầm tháng. Mã học vấn/hôn nhân ngoài quy tắc sẽ
báo lỗi; giá trị thiếu có sẵn được giữ nguyên, không tự điền.

## Chuyển một nhóm cột sang bảng dài

```python
status_long = reshape.to_long(clean, config.PAY_STATUS_COLS, "status")
data.log_step(clean, status_long, "Đổi dạng trạng thái: khách -> khách-tháng")
status_long = reshape.add_month_order(status_long)

bill_long = reshape.add_month_order(
    reshape.to_long(clean, config.BILL_COLS, "bill_amt")
)
payment_long = reshape.add_month_order(
    reshape.to_long(clean, config.PAY_AMT_COLS, "payment_amt")
)
```

- `to_long(df, value_cols, value_name)` nhận đủ sáu cột của đúng một nhóm đã đổi tên.
- Đầu vào có một ID duy nhất, không thiếu, cho mỗi khách.
- Đầu ra: `ID`, `month` (số nguyên 4..9), cột giá trị đặt tên bởi `value_name`.
- `add_month_order()` sắp ID/tháng, đặt lại index và thêm `month_order = month - 3`.
- Mỗi nhóm trên CSV thật có 180.000 dòng, khóa `(ID, month)` duy nhất.
- Đây vẫn là 30.000 khách quan sát qua sáu tháng, không phải 180.000 khách độc lập.
- Hàm chuyển dạng không tự in log; người gọi ghi số dòng bằng `data.log_step()` khi trình bày phân tích.

Nếu cần nhãn, ghép riêng theo ID và kiểm tra quan hệ nhiều-một:

```python
status_with_target = status_long.merge(
    clean[[config.ID_COL, config.TARGET]],
    on=config.ID_COL,
    how="left",
    validate="many_to_one",
)
data.log_step(status_long, status_with_target, "Ghép nhãn theo ID")
```

Nhãn là kết quả tháng kế tiếp của giai đoạn quan sát; việc ghép không tạo
ra sáu nhãn default lịch sử. Không dùng bảng này để chia train/test theo dòng
mà bỏ qua việc cùng một khách xuất hiện nhiều lần.

## Kiểm tra lại

Từ thư mục gốc repo, trong môi trường `credit-default`:

```text
python -m unittest discover -s tests -v
```

Sáu bài kiểm tra gồm bảng nhỏ và CSV thật: bảo toàn đầu vào, mã hóa, phát hiện
đổi tên hai lần, lỗi file/cột/mã, log số dòng, khóa/tháng, chuyển dạng rồi khôi
phục cho cả ba nhóm, bảo toàn nhãn và SHA-256 của CSV. Kiểm tra CSV thật được
bỏ qua nếu người chạy chưa tải file; cần có dòng `test_real_data_invariants ... ok`
để xác nhận đã kiểm tra dữ liệu thật.

Ngày 2026-11-13: chạy trong `credit-default`, 6/6 đạt (có CSV thật).
Đây là kiểm tra kỹ thuật phần B, chưa phải kết quả phân tích Q1/Q4.

## Bàn giao

TV2/TV3 dùng `load_clean()` và danh sách cột từ `config`; không tự đổi tên lần nữa.
Nếu đổi quy tắc hoặc giao diện hàm, cần báo nhóm trước khi tích hợp.
Tác giả cần đọc, kiểm tra và giải thích code được AI hỗ trợ trước khi tự commit;
đưa thay đổi qua PR vào `feature/dev` theo quy ước nhóm.
