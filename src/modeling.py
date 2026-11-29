"""Chia dữ liệu, dựng Pipeline và tuning bằng cross-validation cho các câu ML.

Phụ trách: Thân Nguyễn Quang Triệu (milestone 2). Dùng chung cho Q5 và Q6.

Mỗi mô hình là MỘT sklearn.pipeline.Pipeline gồm 3 bước:

    ("features", FunctionTransformer)  -> thêm biến dẫn xuất (src.features)
    ("prep",     ColumnTransformer)    -> scale cột số, one-hot cột phân loại
    ("model",    estimator)            -> mô hình

Mọi bước có học tham số từ dữ liệu (scale, one-hot, impute…) phải nằm trong Pipeline,
để khi chạy CV chúng chỉ học từ phần train của từng fold (tránh rò rỉ dữ liệu).
Các bước làm sạch không học gì (đổi tên cột, gộp mã) đã làm trước trong data.load_clean().
"""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

from src import config, features

# Các cột nhân khẩu học phân loại (one-hot) và số (scale)
CATEGORICAL_DEMO_COLS = ["SEX", "EDUCATION", "MARRIAGE"]
NUMERIC_DEMO_COLS = ["AGE"]
DEFAULT_FULL_THRESHOLD = 1.0
DEFAULT_MINIMAL_THRESHOLD = 0.05


# --- Chia dữ liệu và chọn cột -------------------------------------------------

def split_train_test(df, test_size=0.2, random_state=config.RANDOM_STATE):
    """Chia train/test có stratify theo nhãn (mỗi khách một dòng).

    Trả về (X_train, X_test, y_train, y_test). Gọi MỘT lần cho cả Q5 và Q6 để dùng chung tập test.
    Tập test chỉ được dùng MỘT lần ở cuối, sau khi đã chọn xong mô hình bằng CV.
    """
    if config.TARGET not in df.columns:
        raise ValueError(f"Không tìm thấy cột nhãn '{config.TARGET}' trong DataFrame.")

    drop_cols = [col for col in (config.ID_COL, config.TARGET) if col in df.columns]
    X = df.drop(columns=drop_cols).copy()
    y = df[config.TARGET].astype(int).copy()

    return train_test_split(
        X,
        y,
        test_size=test_size,
        stratify=y,
        random_state=random_state,
    )


def feature_columns_for_months(n_months=6):
    """Danh sách cột đặc trưng khi chỉ quan sát n_months tháng ĐẦU TIÊN (tính từ tháng 4).

    Ví dụ n_months = 3 -> chỉ dùng dữ liệu tháng 4, 5, 6. Dùng ở Q6 (và n_months = 6 cho Q5).
    Trả về (numeric_cols, categorical_cols) gồm cả tên các biến dẫn xuất do
    add_derived_features() tạo ra để truyền thẳng vào build_pipeline().
    """
    if n_months not in range(1, 7):
        raise ValueError(f"n_months phải nằm trong khoảng 1..6, nhận được: {n_months}")

    months = list(range(4, 4 + n_months))
    last_month = months[-1]

    pay_status_cols = [f"PAY_{m}" for m in months]
    bill_cols = [f"BILL_AMT_{m}" for m in months]
    pay_amt_cols = [f"PAY_AMT_{m}" for m in months]

    util_cols = [f"utilization_ratio_{m}" for m in months]
    pay_ratio_cols = [f"payment_ratio_{m}" for m in months if m >= 5]
    pay_behavior_cols = [f"payment_behavior_{m}" for m in months if m >= 5]

    numeric_cols = [
        config.LIMIT_COL,
        *NUMERIC_DEMO_COLS,
        *pay_status_cols,
        *bill_cols,
        *pay_amt_cols,
        *util_cols,
        *pay_ratio_cols,
    ]

    categorical_cols = [
        *CATEGORICAL_DEMO_COLS,
        *pay_behavior_cols,
    ]
    if n_months >= 2:
        categorical_cols.append(f"repayment_trajectory_{last_month}")

    return numeric_cols, categorical_cols


# --- Các bước của Pipeline ----------------------------------------------------

def add_derived_features(X):
    """Thêm biến dẫn xuất vào X (gọi các hàm trong src.features). Trả về DataFrame mới.

    Chỉ được dùng thông tin trong chính dòng đó (không tính thống kê trên cả tập),
    vì hàm này chạy bên trong Pipeline cho cả train lẫn test.
    Chỉ tạo biến từ các tháng có trong X, để dùng được cho mọi cửa sổ tháng của Q6.
    """
    if not isinstance(X, pd.DataFrame):
        X = pd.DataFrame(X)
    out = X.copy()

    available_months = [
        m for m in range(4, 10)
        if f"BILL_AMT_{m}" in out.columns and f"PAY_AMT_{m}" in out.columns
    ]

    # 1. Tỉ lệ sử dụng hạn mức cho từng tháng hiện có
    if config.LIMIT_COL in out.columns:
        for m in available_months:
            out[f"utilization_ratio_{m}"] = features.utilization_ratio(out, month=m)

    # 2. Tỉ lệ trả nợ và nhóm hành vi trả nợ (cần tháng m và tháng m-1)
    for m in available_months:
        if m >= 5 and (m - 1) in available_months:
            ratio_m = features.payment_ratio(out, month=m)
            # Cắt ngưỡng trên hợp lý (tránh chia cho dư nợ 1..10 NT$ tạo số hàng trăm nghìn)
            out[f"payment_ratio_{m}"] = ratio_m.clip(lower=0.0, upper=10.0)
            beh_m = features.payment_behavior_group(
                ratio_m,
                full_threshold=DEFAULT_FULL_THRESHOLD,
                minimal_threshold=DEFAULT_MINIMAL_THRESHOLD,
            )
            out[f"payment_behavior_{m}"] = beh_m.fillna("no_bill")

    # 3. Quỹ đạo trả nợ tính đến từng mốc tháng kết thúc cửa sổ (chỉ dùng các tháng <= end_m)
    available_pay_months = [m for m in range(4, 10) if f"PAY_{m}" in out.columns]
    for end_m in available_pay_months:
        window_cols = [f"PAY_{m}" for m in available_pay_months if m <= end_m]
        if len(window_cols) >= 2:
            split_idx = len(window_cols) // 2
            out[f"repayment_trajectory_{end_m}"] = features.repayment_trajectory(
                out,
                status_cols=window_cols,
                delinquent_threshold=1,
                split_idx=split_idx,
            )

    return out


def build_feature_step():
    """Bước "features" của Pipeline: FunctionTransformer bọc add_derived_features."""
    return FunctionTransformer(add_derived_features, validate=False)


def build_preprocessor(numeric_cols, categorical_cols):
    """Bước "prep" của Pipeline: ColumnTransformer cho cột số và cột phân loại.

    numeric_cols đã gồm cả tên các biến dẫn xuất do add_derived_features tạo ra.
    Cột phân loại dùng OneHotEncoder(handle_unknown="ignore") để không lỗi khi test có hạng mục lạ.
    """
    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])

    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipe, list(numeric_cols)),
            ("cat", categorical_pipe, list(categorical_cols)),
        ],
        remainder="drop",
    )


def build_pipeline(estimator, numeric_cols, categorical_cols):
    """Lắp một Pipeline hoàn chỉnh: features -> prep -> model."""
    return Pipeline([
        ("features", build_feature_step()),
        ("prep", build_preprocessor(numeric_cols, categorical_cols)),
        ("model", estimator),
    ])


# --- Mô hình, baseline và tuning ------------------------------------------------

def build_models(numeric_cols, categorical_cols):
    """Trả về dict {tên: Pipeline} gồm baseline tầm thường và >= 2 mô hình.

    - "baseline": DummyClassifier (dự đoán theo tỉ lệ lớp đa số / tỉ lệ nền).
    - >= 2 mô hình thật: LogisticRegression, RandomForestClassifier, HistGradientBoostingClassifier.
    Nhãn lệch (~22% default): dùng class_weight="balanced" để cân bằng trọng số lớp.
    """
    estimators = {
        "baseline": DummyClassifier(strategy="prior", random_state=config.RANDOM_STATE),
        "logistic_regression": LogisticRegression(
            class_weight="balanced",
            max_iter=1000,
            random_state=config.RANDOM_STATE,
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            min_samples_leaf=10,
            class_weight="balanced_subsample",
            random_state=config.RANDOM_STATE,
            n_jobs=-1,
        ),
        "hist_gradient_boosting": HistGradientBoostingClassifier(
            max_iter=150,
            learning_rate=0.05,
            max_leaf_nodes=31,
            min_samples_leaf=20,
            class_weight="balanced",
            random_state=config.RANDOM_STATE,
        ),
    }
    return {
        name: build_pipeline(est, numeric_cols, categorical_cols)
        for name, est in estimators.items()
    }


def recent_status_baseline(X, status_col=None):
    """Baseline theo quy tắc: điểm rủi ro = trạng thái trả nợ tháng gần nhất có trong X.

    Không cần huấn luyện. Dùng để trả lời "mô hình có hơn một quy tắc đơn giản ngân hàng đã biết không?".
    Trả về mảng điểm rủi ro (càng cao càng rủi ro) để so bằng evaluation.budget_curve.
    """
    if status_col is None:
        present_pay_cols = [c for c in config.PAY_STATUS_COLS if c in X.columns]
        if not present_pay_cols:
            raise ValueError("Không tìm thấy cột trạng thái PAY_* nào trong X.")
        status_col = present_pay_cols[-1]
    elif status_col not in X.columns:
        raise ValueError(f"Cột '{status_col}' không tồn tại trong X.")

    return np.asarray(X[status_col], dtype=float)


def param_grids():
    """Lưới tham số cho từng mô hình, dạng {tên mô hình: {"model__<tham số>": [...]}}.

    Tiền tố "model__" trỏ tới bước "model" trong Pipeline. Baseline không cần lưới.
    """
    return {
        "baseline": {},
        "logistic_regression": {
            "model__C": [0.01, 0.1, 1.0, 10.0],
        },
        "random_forest": {
            "model__n_estimators": [200],
            "model__max_depth": [8, 12],
            "model__min_samples_leaf": [10, 25],
        },
        "hist_gradient_boosting": {
            "model__learning_rate": [0.05, 0.1],
            "model__max_leaf_nodes": [15, 31],
            "model__min_samples_leaf": [30],
        },
    }


def tune_with_cv(pipeline, param_grid, X_train, y_train, scoring, cv=5,
                 random_state=config.RANDOM_STATE):
    """Tuning bằng GridSearchCV CHỈ trên tập train.

    Dùng StratifiedKFold(shuffle=True, random_state=random_state).
    scoring: metric đã giải thích ở bước B0, ví dụ evaluation.make_top_fraction_scorer(0.1) cho Q5.
    Trả về đối tượng search đã fit.
    """
    if isinstance(cv, int):
        cv_splitter = StratifiedKFold(n_splits=cv, shuffle=True, random_state=random_state)
    else:
        cv_splitter = cv

    search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid if param_grid is not None else {},
        scoring=scoring,
        cv=cv_splitter,
        refit=True,
        n_jobs=-1,
        return_train_score=False,
    )
    search.fit(X_train, y_train)
    return search


def cv_results_table(search):
    """Bảng gọn từ search.cv_results_: tham số, điểm CV trung bình, độ lệch chuẩn, thứ hạng.

    Dùng để báo "trung bình ± độ lệch chuẩn" qua các fold (độ bất định của câu ML).
    """
    if not hasattr(search, "cv_results_"):
        raise ValueError("Đối tượng search chưa được fit (không có cv_results_).")

    res = pd.DataFrame(search.cv_results_)
    param_cols = [c for c in res.columns if c.startswith("param_")]
    base_cols = ["rank_test_score", "mean_test_score", "std_test_score", *param_cols, "params"]
    selected_cols = [c for c in base_cols if c in res.columns]
    return res[selected_cols].sort_values("rank_test_score").reset_index(drop=True)
