"""Hàm thống kê: tỉ lệ default theo nhóm, khoảng tin cậy (D5), so sánh trong từng tầng (D4).

Phụ trách: Trịnh Vỹ Triết (milestone 1). Dùng ở: mọi câu phân tích (Q1–Q4) và phần 3.2 của notebook 01.
"""

import numpy as np
import pandas as pd
from scipy.stats import norm

from src import config


def proportion_ci(n_success, n_total, level=0.95):
    """Khoảng tin cậy cho một tỉ lệ (phương pháp Wilson).

    Nhận số hoặc mảng (tính cho nhiều nhóm cùng lúc). Trả về (lower, upper).
    Wilson được chọn thay cho công thức p ± z*sqrt(p(1-p)/n) vì vẫn hợp lý
    khi nhóm nhỏ hoặc tỉ lệ gần 0/1 (không cho ra cận âm hay vượt quá 1).
    """
    n_success = np.asarray(n_success, dtype=float)
    n_total = np.asarray(n_total, dtype=float)
    z = norm.ppf(1 - (1 - level) / 2)          # 1.96 khi level = 0.95
    p = n_success / n_total
    denom = 1 + z**2 / n_total
    centre = (p + z**2 / (2 * n_total)) / denom
    half = z * np.sqrt(p * (1 - p) / n_total + z**2 / (4 * n_total**2)) / denom
    # Khi p = 0 hoặc 1, sai số làm tròn có thể đẩy cận lệch qua chính p cỡ 1e-17
    # (ví dụ 0 ca default trên 14 khách cho cận dưới 1.4e-17 > 0). Ép lower <= p <= upper.
    return np.minimum(centre - half, p), np.maximum(centre + half, p)


def default_rate_by_group(df, group_col, target=None, level=0.95):
    """Bảng tỉ lệ default theo nhóm, kèm khoảng tin cậy Wilson.

    group_col: tên một cột, hoặc danh sách tên cột.
    Các cột trả về: group_col, n (số khách), n_default, rate, ci_lower, ci_upper.
    """
    if target is None:
        target = config.TARGET
    table = (
        df.groupby(group_col, observed=True)[target]
        .agg(n="count", n_default="sum")
        .reset_index()
    )
    table["rate"] = table["n_default"] / table["n"]
    table["ci_lower"], table["ci_upper"] = proportion_ci(table["n_default"], table["n"], level)
    return table


def bootstrap_ci(values, statistic=np.mean, n_boot=2000, level=0.95, random_state=config.RANDOM_STATE):
    """Khoảng tin cậy bootstrap (phương pháp percentile) cho một thống kê bất kỳ.

    values: mảng 1 chiều, hoặc 2 chiều (mỗi dòng là một quan sát, lấy mẫu lại theo dòng).
    statistic: hàm nhận mảng đã lấy mẫu lại và trả về một số.
    Trả về (lower, upper). Luôn truyền random_state để kết quả tái lập được.
    """
    values = np.asarray(values)
    rng = np.random.default_rng(random_state)
    n = len(values)
    boot_stats = np.empty(n_boot)
    for i in range(n_boot):
        sample = values[rng.integers(0, n, size=n)]   # lấy mẫu có hoàn lại, cùng cỡ mẫu
        boot_stats[i] = statistic(sample)
    alpha = 1 - level
    lower, upper = np.percentile(boot_stats, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return lower, upper


def stratified_rate_table(df, group_col, strata_col, target=None, level=0.95):
    """Tỉ lệ default theo group_col bên trong từng tầng strata_col (kiểm soát biến gây nhiễu, D4).

    Trả về bảng dài: strata_col, group_col, n, n_default, rate, ci_lower, ci_upper.
    """
    return default_rate_by_group(df, [strata_col, group_col], target=target, level=level)
