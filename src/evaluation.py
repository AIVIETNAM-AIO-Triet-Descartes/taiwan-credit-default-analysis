"""Đánh giá mô hình theo bài toán ra quyết định và phân tích lỗi.

Phụ trách: Trịnh Vỹ Triết (milestone 2). Dùng chung cho Q5 và Q6.

Bài toán ra quyết định của Q5: ngân hàng chỉ đủ nguồn lực gọi nhắc nợ cho top X% khách
có điểm rủi ro cao nhất. Vì vậy các hàm ở đây đo hiệu năng **trong phần top X%** đó,
thay vì accuracy trên toàn bộ khách.
"""

import math

import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance

from src import config


def _top_fraction_counts(y_true, y_score, fraction):
    """Số khách được chọn (k) và số ca default kỳ vọng trong top `fraction` khách.

    Khi nhiều khách có cùng điểm ở ranh giới top-k (thường gặp với baseline quy tắc
    như "trạng thái tháng 9" hay DummyClassifier), ta không chọn tùy ý theo thứ tự dòng.
    Thay vào đó, các khách cùng điểm ở ranh giới được chọn một phần như nhau, tức là
    tính **giá trị kỳ vọng khi phá hòa ngẫu nhiên**. Nhờ vậy kết quả không phụ thuộc
    vào thứ tự dòng dữ liệu.
    """
    y_true = np.asarray(y_true, dtype=float)
    y_score = np.asarray(y_score, dtype=float)
    if y_true.shape != y_score.shape or y_true.ndim != 1:
        raise ValueError("y_true và y_score phải là mảng 1 chiều cùng độ dài.")
    if not 0 < fraction <= 1:
        raise ValueError("fraction phải nằm trong (0, 1].")
    if np.isnan(y_score).any():
        raise ValueError("y_score không được chứa NaN.")

    n = len(y_true)
    k = max(1, math.ceil(fraction * n))
    threshold = np.sort(y_score)[::-1][k - 1]      # điểm của khách thứ k

    above = y_score > threshold
    tied = y_score == threshold
    n_tied_needed = k - above.sum()                 # số chỗ còn lại dành cho nhóm cùng điểm
    expected_pos = y_true[above].sum() + y_true[tied].sum() * n_tied_needed / tied.sum()
    return k, expected_pos


def recall_at_top_fraction(y_true, y_score, fraction):
    """Tỉ lệ ca default bắt được khi chỉ chọn top `fraction` khách có điểm rủi ro cao nhất.

    recall = (số ca default trong top-k) / (tổng số ca default).
    """
    n_pos = float(np.sum(y_true))
    if n_pos == 0:
        raise ValueError("Không có ca default nào trong y_true.")
    _, expected_pos = _top_fraction_counts(y_true, y_score, fraction)
    return expected_pos / n_pos


def precision_at_top_fraction(y_true, y_score, fraction):
    """Tỉ lệ khách thật sự default trong top `fraction` khách được chọn.

    precision = (số ca default trong top-k) / k.
    """
    k, expected_pos = _top_fraction_counts(y_true, y_score, fraction)
    return expected_pos / k


def budget_curve(y_true, y_score, fractions):
    """Bảng recall và precision theo nhiều mức ngân sách (fraction) để vẽ đường cong.

    Cột trả về: fraction, n_called (số khách được gọi), recall, precision,
    lift (= precision / tỉ lệ default chung; lift 2 nghĩa là gọi trúng gấp đôi gọi ngẫu nhiên).
    """
    base_rate = float(np.mean(y_true))
    rows = []
    for f in fractions:
        k, expected_pos = _top_fraction_counts(y_true, y_score, f)
        precision = expected_pos / k
        rows.append({
            "fraction": f,
            "n_called": k,
            "recall": expected_pos / float(np.sum(y_true)),
            "precision": precision,
            "lift": precision / base_rate,
        })
    return pd.DataFrame(rows)


class TopFractionScorer:
    """Scorer cho GridSearchCV: recall ở top `fraction` khách, tính từ predict_proba.

    Viết thành class có __call__(estimator, X, y) thay vì dùng make_scorer, vì tham số
    của make_scorer (needs_proba / response_method) đổi qua các bản scikit-learn.
    GridSearchCV chấp nhận mọi callable có chữ ký này, ở mọi phiên bản.
    """

    def __init__(self, fraction):
        if not 0 < fraction <= 1:
            raise ValueError("fraction phải nằm trong (0, 1].")
        self.fraction = fraction

    def __call__(self, estimator, X, y):
        score = estimator.predict_proba(X)[:, 1]     # xác suất default, không dùng nhãn 0/1
        return recall_at_top_fraction(y, score, self.fraction)

    def __repr__(self):
        return f"TopFractionScorer(fraction={self.fraction})"


def make_top_fraction_scorer(fraction):
    """Scorer dùng được trong GridSearchCV: recall ở top `fraction` khách (bọc recall_at_top_fraction)."""
    return TopFractionScorer(fraction)


def error_rate_by_group(df, y_true, y_pred, group_col):
    """Tỉ lệ dự đoán sai và tỉ lệ bỏ sót ca default theo từng nhóm khách.

    y_pred là quyết định 0/1, ví dụ 1 = "được gọi nhắc nợ" (nằm trong top X%).
    Cột trả về: group_col, n, n_default, error_rate (tỉ lệ dự đoán sai),
    miss_rate (tỉ lệ ca default KHÔNG được chọn = 1 - recall trong nhóm),
    selected_rate (tỉ lệ khách của nhóm được chọn).
    """
    frame = pd.DataFrame({
        group_col: np.asarray(df[group_col]),
        "y_true": np.asarray(y_true, dtype=int),
        "y_pred": np.asarray(y_pred, dtype=int),
    })
    frame["wrong"] = frame["y_true"] != frame["y_pred"]
    frame["missed"] = (frame["y_true"] == 1) & (frame["y_pred"] == 0)

    table = frame.groupby(group_col, observed=True).agg(
        n=("y_true", "size"),
        n_default=("y_true", "sum"),
        error_rate=("wrong", "mean"),
        n_missed=("missed", "sum"),
        selected_rate=("y_pred", "mean"),
    ).reset_index()
    table["miss_rate"] = np.where(table["n_default"] > 0,
                                  table["n_missed"] / table["n_default"].where(table["n_default"] > 0),
                                  np.nan)
    return table.drop(columns="n_missed")


def permutation_importance_table(fitted_pipeline, X, y, scoring, n_repeats=10,
                                 random_state=config.RANDOM_STATE):
    """Permutation importance trên CÁC CỘT GỐC của X (trước bước features/prep của Pipeline).

    Vì xáo trộn cột đầu vào của cả Pipeline, kết quả diễn giải được theo tên cột gốc.
    Lưu ý: các cột tương quan cao (ví dụ BILL_AMT các tháng) chia nhau độ quan trọng,
    nên từng cột có thể trông kém quan trọng dù cả nhóm cột thì quan trọng.
    Trả về bảng: feature, importance_mean, importance_std, sắp xếp giảm dần.
    """
    result = permutation_importance(
        fitted_pipeline, X, y,
        scoring=scoring,
        n_repeats=n_repeats,
        random_state=random_state,
    )
    return (
        pd.DataFrame({
            "feature": list(X.columns),
            "importance_mean": result.importances_mean,
            "importance_std": result.importances_std,
        })
        .sort_values("importance_mean", ascending=False)
        .reset_index(drop=True)
    )
