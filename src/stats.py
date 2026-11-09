"""Hàm thống kê: tỉ lệ default theo nhóm, khoảng tin cậy (D5), so sánh trong từng tầng (D4).

Phụ trách: TV3 (milestone 1). Dùng ở: mọi câu non-ML và phần 3.2.
"""

import numpy as np
import pandas as pd

from src import config


def default_rate_by_group(df, group_col, target=None):
    """Bảng tỉ lệ default theo nhóm.

    Các cột trả về: group_col, n (số khách), n_default, rate.
    """
    # TODO: mặc định target = config.TARGET.
    raise NotImplementedError


def proportion_ci(n_success, n_total, level=0.95):
    """Khoảng tin cậy cho một tỉ lệ (phương pháp Wilson).

    Trả về (lower, upper).
    """
    # TODO
    raise NotImplementedError


def bootstrap_ci(values, statistic=np.mean, n_boot=2000, level=0.95, random_state=config.RANDOM_STATE):
    """Khoảng tin cậy bootstrap cho một thống kê bất kỳ.

    Trả về (lower, upper). Luôn truyền random_state để kết quả tái lập được.
    """
    # TODO
    raise NotImplementedError


def stratified_rate_table(df, group_col, strata_col, target=None):
    """Tỉ lệ default theo group_col bên trong từng tầng strata_col (kiểm soát biến gây nhiễu, D4).

    Trả về bảng dài: strata_col, group_col, n, n_default, rate, ci_lower, ci_upper.
    """
    # TODO
    raise NotImplementedError
