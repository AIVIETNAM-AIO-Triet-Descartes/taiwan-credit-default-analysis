"""Chuyển dữ liệu 6 tháng từ dạng wide sang long để phân tích theo thời gian (tiêu chí D2).

Phụ trách: TV1 (milestone 1). Dùng ở: Q1 (A1), Q2 (B2), Q4 (D-2).
Đầu vào là dữ liệu đã đổi tên (data.load_clean), nên hậu tố của tên cột chính là tháng thật.
"""

import pandas as pd

from src import config


def to_long(df, value_cols, value_name):
    """Chuyển một nhóm 6 cột theo tháng sang dạng long.

    Ví dụ: value_cols = config.BILL_COLS, value_name = "bill_amt"
    -> các cột: ID, month (4..9), bill_amt.
    Kết quả có len(df) × 6 dòng.
    """
    # TODO: dùng pd.melt; tách tháng từ hậu tố tên cột (BILL_AMT_9 -> 9).
    raise NotImplementedError


def add_month_order(long_df):
    """Sắp xếp dữ liệu long theo ID và tháng tăng dần (tháng 4 trước, tháng 9 sau).

    Thêm cột month_order (1..6, 1 = tháng 4) nếu cần tính xu hướng hoặc độ trễ.
    """
    # TODO
    raise NotImplementedError
