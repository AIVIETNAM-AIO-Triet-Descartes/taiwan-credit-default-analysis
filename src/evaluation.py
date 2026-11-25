"""Đánh giá mô hình theo bài toán ra quyết định và phân tích lỗi.

Phụ trách: TV3 (milestone 2). Dùng chung cho Q5 (M1) và Q6 (M2).
"""

import numpy as np
import pandas as pd

from src import config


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


def make_top_fraction_scorer(fraction):
    """Scorer dùng được trong GridSearchCV: recall ở top `fraction` khách (bọc recall_at_top_fraction).

    Scorer phải dùng xác suất dự đoán (predict_proba), không dùng nhãn 0/1.
    Cú pháp make_scorer khác nhau giữa các bản scikit-learn (needs_proba / response_method): kiểm tra bản đang dùng.
    """
    # TODO
    raise NotImplementedError


def error_rate_by_group(df, y_true, y_pred, group_col):
    """Tỉ lệ dự đoán sai (và tỉ lệ bỏ sót ca default) theo từng nhóm khách."""
    # TODO
    raise NotImplementedError


def permutation_importance_table(fitted_pipeline, X, y, scoring, n_repeats=10,
                                 random_state=config.RANDOM_STATE):
    """Permutation importance trên CÁC CỘT GỐC của X (trước bước features/prep của Pipeline).

    Vì xáo trộn cột đầu vào của cả Pipeline, kết quả diễn giải được theo tên cột gốc.
    Trả về bảng: feature, importance_mean, importance_std, sắp xếp giảm dần.
    """
    # TODO: sklearn.inspection.permutation_importance; truyền random_state để tái lập được.
    raise NotImplementedError
