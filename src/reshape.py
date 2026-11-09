"""Chuyển dữ liệu 6 tháng từ dạng wide sang long để phân tích theo thời gian (tiêu chí D2).

Phụ trách: TV1 (milestone 1). Dùng ở: Q1 (A1), Q2 (B2), Q4 (D-2).
"""

import pandas as pd

from src import config


def to_long(df, value_cols, value_name):
    """Chuyển một nhóm 6 cột theo tháng sang dạng long.

    Ví dụ: value_cols = config.BILL_COLS, value_name = "bill_amt"
    -> các cột: ID, month_index (1..6), bill_amt.
    Kết quả có len(df) × 6 dòng.
    """
    # TODO: dùng pd.melt; tách số thứ tự tháng từ tên cột.
    raise NotImplementedError


def add_month_order(long_df):
    """Thêm cột tháng thật (4..9/2005) từ month_index, theo config.MONTH_OF_INDEX.

    Sắp xếp lại theo ID và thứ tự thời gian tăng dần (tháng 4 trước, tháng 9 sau).
    """
    # TODO
    raise NotImplementedError
