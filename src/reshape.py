"""Chuyển dữ liệu 6 tháng từ dạng wide sang long để phân tích theo thời gian (tiêu chí D2).

Phụ trách: TV1 (milestone 1). Dùng ở: Q1 (A1), Q2 (B2), Q4 (D-2).
Đầu vào là dữ liệu đã đổi tên (data.load_clean), nên hậu tố của tên cột chính là tháng thật.
"""

import pandas as pd

from src import config
from src.data import _require_columns


def to_long(df, value_cols, value_name):
    """Chuyển một nhóm 6 cột theo tháng sang dạng long.

    Ví dụ: value_cols = config.BILL_COLS, value_name = "bill_amt"
    -> các cột: ID, month (4..9), bill_amt.
    Kết quả có len(df) × 6 dòng.
    """
    value_cols = list(value_cols)
    groups = [config.PAY_STATUS_COLS, config.BILL_COLS, config.PAY_AMT_COLS]
    if len(value_cols) != 6 or not any(set(value_cols) == set(g) for g in groups):
        raise ValueError("value_cols phải là đủ 6 cột của một nhóm đã đổi tên.")
    if not isinstance(value_name, str) or not value_name or value_name in {
        config.ID_COL, "month", "month_order", "_source_column", *value_cols
    }:
        raise ValueError("value_name phải là tên mới, không trùng cột khóa/tháng.")
    _require_columns(df, [config.ID_COL, *value_cols])
    if df[config.ID_COL].isna().any() or df[config.ID_COL].duplicated().any():
        raise ValueError("Bảng đầu vào phải có ID không thiếu và duy nhất.")
    result = df.melt(id_vars=[config.ID_COL], value_vars=value_cols,
                     var_name="_source_column", value_name=value_name)
    result["month"] = result.pop("_source_column").str.rsplit("_", n=1).str[-1].astype(int)
    return result[[config.ID_COL, "month", value_name]]


def add_month_order(long_df):
    """Sắp xếp dữ liệu long theo ID và tháng tăng dần (tháng 4 trước, tháng 9 sau).

    Thêm cột month_order (1..6, 1 = tháng 4) nếu cần tính xu hướng hoặc độ trễ.
    """
    _require_columns(long_df, [config.ID_COL, "month"])
    if long_df[config.ID_COL].isna().any() or not long_df["month"].isin(range(4, 10)).all():
        raise ValueError("ID không được thiếu; month phải là tháng 4..9.")
    if long_df.duplicated([config.ID_COL, "month"]).any():
        raise ValueError("Trùng khóa (ID, month).")
    result = long_df.sort_values([config.ID_COL, "month"]).reset_index(drop=True).copy()
    result["month_order"] = result["month"].astype(int) - 3
    return result
