"""Đánh giá mô hình theo bài toán ra quyết định và phân tích lỗi.

Phụ trách: TV3 (milestone 2). Dùng chung cho Q5 (M1) và Q6 (M2).
"""

import numpy as np
import pandas as pd


def recall_at_top_fraction(y_true, y_score, fraction):
    """Tỉ lệ ca default bắt được khi chỉ chọn top `fraction` khách có điểm rủi ro cao nhất."""
    # TODO
    raise NotImplementedError


def precision_at_top_fraction(y_true, y_score, fraction):
    """Tỉ lệ khách thật sự default trong top `fraction` khách được chọn."""
    # TODO
    raise NotImplementedError


def budget_curve(y_true, y_score, fractions):
    """Bảng recall và precision theo nhiều mức ngân sách (fraction) để vẽ đường cong."""
    # TODO
    raise NotImplementedError


def error_rate_by_group(df, y_true, y_pred, group_col):
    """Tỉ lệ dự đoán sai (và tỉ lệ bỏ sót ca default) theo từng nhóm khách."""
    # TODO
    raise NotImplementedError
