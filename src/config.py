"""Hằng số dùng chung: đường dẫn, tên cột, quy ước mã hóa.

Phụ trách: Phạm Trường Quỳnh (milestone 1).
Không viết cứng các giá trị này trong notebook; luôn import từ đây.
"""

from pathlib import Path

# --- Đường dẫn -------------------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"
RAW_FILE = RAW_DIR / "UCI_Credit_Card.csv"

# --- Tái lập kết quả ---------------------------------------------------------
RANDOM_STATE = 42

# --- Tên cột trong file gốc --------------------------------------------------
ID_COL = "ID"
RAW_TARGET = "default.payment.next.month"
DEMOGRAPHIC_COLS = ["SEX", "EDUCATION", "MARRIAGE", "AGE"]
LIMIT_COL = "LIMIT_BAL"
RAW_PAY_STATUS_COLS = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
RAW_BILL_COLS = [f"BILL_AMT{i}" for i in range(1, 7)]
RAW_PAY_AMT_COLS = [f"PAY_AMT{i}" for i in range(1, 7)]

# Chỉ số cột 1..6 ứng với tháng nào năm 2005 (cột 1 là tháng gần nhất).
MONTH_OF_INDEX = {1: 9, 2: 8, 3: 7, 4: 6, 5: 5, 6: 4}

# --- Quy ước sau khi làm sạch (đã chốt ở buổi họp milestone 1, xem docs/milestones/MILESTONE1.md) ---
# Đổi tên: bỏ số thứ tự cũ, thay bằng số tháng thật, dạng <tên>_<tháng>.
#   PAY_0, PAY_2..PAY_6        -> PAY_9, PAY_8..PAY_4
#   BILL_AMT1..BILL_AMT6       -> BILL_AMT_9..BILL_AMT_4
#   PAY_AMT1..PAY_AMT6         -> PAY_AMT_9..PAY_AMT_4
RENAME_MAP = {
    **{col: f"PAY_{MONTH_OF_INDEX[i]}"
       for i, col in enumerate(RAW_PAY_STATUS_COLS, start=1)},
    **{col: f"BILL_AMT_{MONTH_OF_INDEX[i]}"
       for i, col in enumerate(RAW_BILL_COLS, start=1)},
    **{col: f"PAY_AMT_{MONTH_OF_INDEX[i]}"
       for i, col in enumerate(RAW_PAY_AMT_COLS, start=1)},
}

# Thứ tự thời gian tăng dần (tháng 4 -> 9).
PAY_STATUS_COLS = [f"PAY_{month}" for month in range(4, 10)]
BILL_COLS = [f"BILL_AMT_{month}" for month in range(4, 10)]
PAY_AMT_COLS = [f"PAY_AMT_{month}" for month in range(4, 10)]

# Nhãn giữ nguyên tên gốc.
TARGET = RAW_TARGET

# Mã lạ (EDUCATION 0, 5, 6; MARRIAGE 0) tách thành nhóm riêng "không rõ", KHÔNG gộp vào "khác".
# Mã 0 sau xử lý = "không rõ", là nhãn phân loại, không phải thứ bậc.
EDUCATION_MAP = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 0, 6: 0}
MARRIAGE_MAP = {0: 0, 1: 1, 2: 2, 3: 3}

# Ý nghĩa mã trạng thái PAY_*. Mã 0 và -2 không có trong mô tả chính thức:
# đây là diễn giải của nhóm, phải ghi rõ trong báo cáo (3.1.4, 3.2.3).
PAY_STATUS_MEANING = {
    -2: "Không phát sinh giao dịch (diễn giải của nhóm)",
    -1: "Trả đúng hạn",
    0: "Dư nợ xoay vòng, trả khoản tối thiểu (diễn giải của nhóm)",
    **{k: f"Trễ hạn {k} tháng" for k in range(1, 9)},
    9: "Trễ hạn từ 9 tháng trở lên",
}
