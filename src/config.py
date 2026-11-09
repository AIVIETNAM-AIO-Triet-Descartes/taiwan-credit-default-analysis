"""Hằng số dùng chung: đường dẫn, tên cột, quy ước mã hóa.

Phụ trách: TV1 (milestone 1).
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
BILL_COLS = [f"BILL_AMT{i}" for i in range(1, 7)]
PAY_AMT_COLS = [f"PAY_AMT{i}" for i in range(1, 7)]

# Chỉ số cột 1..6 ứng với tháng nào năm 2005 (cột 1 là tháng gần nhất).
MONTH_OF_INDEX = {1: 9, 2: 8, 3: 7, 4: 6, 5: 5, 6: 4}

# --- Quy ước sau khi làm sạch (nhóm chốt ở buổi họp milestone 1) -------------
# TODO: chốt tên nhãn sau khi đổi tên (ví dụ "default").
TARGET = None

# TODO: chốt tên các cột trạng thái trả nợ sau khi đổi tên (ví dụ PAY_1..PAY_6).
PAY_STATUS_COLS = None

# TODO: chốt cách gộp mã EDUCATION ngoài mô tả (0, 5, 6). Dạng {mã cũ: mã mới}.
EDUCATION_MAP = None

# TODO: chốt cách xử lý MARRIAGE = 0. Dạng {mã cũ: mã mới}.
MARRIAGE_MAP = None
