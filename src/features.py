"""Biến dẫn xuất từ các cột gốc (tiêu chí D3).

Phụ trách: TV2 (milestone 1). Dùng ở: Q1 (A1), Q2 (B2), Q3 (C4), và làm đặc trưng cho Q5, Q6.
Mỗi hàm trả về Series/DataFrame mới, không sửa df đầu vào.
"""

import numpy as np
import pandas as pd

from src import config


def utilization_ratio(df, month=9):
    """Tỉ lệ sử dụng hạn mức = BILL_AMT_<month> / LIMIT_BAL (month là tháng thật, 4..9).

    Ghi trong docstring cách xử lý dư nợ âm (khách trả dư).
    """
    # TODO
    raise NotImplementedError


def payment_ratio(df, month):
    """Tỉ lệ trả nợ: PAY_AMT_<month> so với dư nợ sao kê tháng trước đó (month là tháng thật, 5..9).

    TODO (ghi rõ khi cài đặt): kiểm tra lại PAY_AMT tháng nào ghép với BILL_AMT tháng nào,
    và giá trị trả về khi dư nợ <= 0.
    """
    # TODO
    raise NotImplementedError


def payment_behavior_group(ratio, full_threshold, minimal_threshold):
    """Phân nhóm hành vi trả nợ từ payment_ratio: "full" / "partial" / "minimal".

    Ngưỡng là tham số; người phụ trách Q2 chốt giá trị ở bước B0.
    """
    # TODO
    raise NotImplementedError


def repayment_trajectory(df, status_cols=None):
    """Phân loại quỹ đạo trả nợ qua 6 tháng từ các cột trạng thái PAY_*.

    Nhãn dự kiến: "improving" / "worsening" / "stable_good" / "stable_bad".
    Người phụ trách Q1 chốt định nghĩa (và cách xử lý mã -2/-1/0) ở bước B0.
    """
    # TODO: mặc định status_cols = config.PAY_STATUS_COLS.
    raise NotImplementedError
