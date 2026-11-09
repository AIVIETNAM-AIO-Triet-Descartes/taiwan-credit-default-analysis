"""Chia dữ liệu, dựng Pipeline và tuning bằng cross-validation cho các câu ML.

Phụ trách: TV2 (milestone 2). Dùng chung cho Q5 (M1) và Q6 (M2).

Mỗi mô hình là MỘT sklearn.pipeline.Pipeline gồm 3 bước:

    ("features", FunctionTransformer)  -> thêm biến dẫn xuất (src.features)
    ("prep",     ColumnTransformer)    -> scale cột số, one-hot cột phân loại
    ("model",    estimator)            -> mô hình

Mọi bước có học tham số từ dữ liệu (scale, one-hot, impute…) phải nằm trong Pipeline,
để khi chạy CV chúng chỉ học từ phần train của từng fold (tránh rò rỉ dữ liệu).
Các bước làm sạch không học gì (đổi tên cột, gộp mã) đã làm trước trong data.load_clean().
"""

from sklearn.model_selection import train_test_split

from src import config


# --- Chia dữ liệu và chọn cột -------------------------------------------------

def split_train_test(df, test_size=0.2, random_state=config.RANDOM_STATE):
    """Chia train/test có stratify theo nhãn (mỗi khách một dòng).

    Trả về (X_train, X_test, y_train, y_test). Gọi MỘT lần cho cả Q5 và Q6 để dùng chung tập test.
    Tập test chỉ được dùng MỘT lần ở cuối, sau khi đã chọn xong mô hình bằng CV.
    """
    # TODO
    raise NotImplementedError


def feature_columns_for_months(n_months):
    """Danh sách cột đặc trưng khi chỉ quan sát n_months tháng ĐẦU TIÊN (tính từ tháng 4).

    Ví dụ n_months = 3 -> chỉ dùng dữ liệu tháng 4, 5, 6. Dùng ở Q6.
    Trả về (numeric_cols, categorical_cols) để truyền thẳng vào build_pipeline().
    """
    # TODO: chọn theo hậu tố tháng của tên cột đã đổi (PAY_4..PAY_6, BILL_AMT_4..BILL_AMT_6, …).
    raise NotImplementedError


# --- Các bước của Pipeline ----------------------------------------------------

def add_derived_features(X):
    """Thêm biến dẫn xuất vào X (gọi các hàm trong src.features). Trả về DataFrame mới.

    Chỉ được dùng thông tin trong chính dòng đó (không tính thống kê trên cả tập),
    vì hàm này chạy bên trong Pipeline cho cả train lẫn test.
    Chỉ tạo biến từ các tháng có trong X, để dùng được cho mọi cửa sổ tháng của Q6.
    """
    # TODO
    raise NotImplementedError


def build_feature_step():
    """Bước "features" của Pipeline: FunctionTransformer bọc add_derived_features."""
    # TODO: FunctionTransformer(add_derived_features), giữ đầu ra là DataFrame để bước sau chọn cột theo tên.
    raise NotImplementedError


def build_preprocessor(numeric_cols, categorical_cols):
    """Bước "prep" của Pipeline: ColumnTransformer cho cột số và cột phân loại.

    numeric_cols đã gồm cả tên các biến dẫn xuất do add_derived_features tạo ra.
    Cột phân loại dùng OneHotEncoder(handle_unknown="ignore") để không lỗi khi test có hạng mục lạ.
    """
    # TODO
    raise NotImplementedError


def build_pipeline(estimator, numeric_cols, categorical_cols):
    """Lắp một Pipeline hoàn chỉnh: features -> prep -> model."""
    # TODO
    raise NotImplementedError


# --- Mô hình, baseline và tuning ------------------------------------------------

def build_models(numeric_cols, categorical_cols):
    """Trả về dict {tên: Pipeline} gồm baseline tầm thường và >= 2 mô hình.

    - "baseline": DummyClassifier (dự đoán theo tỉ lệ lớp đa số / tỉ lệ nền).
    - >= 2 mô hình thật, ví dụ LogisticRegression và một mô hình cây (RandomForest / HistGradientBoosting).
    Nhãn lệch (~22% default): cân nhắc class_weight="balanced" và ghi lý do.
    """
    # TODO: mỗi mô hình gọi build_pipeline(...) với cùng numeric_cols, categorical_cols.
    raise NotImplementedError


def recent_status_baseline(X, status_col=None):
    """Baseline theo quy tắc: điểm rủi ro = trạng thái trả nợ tháng gần nhất có trong X.

    Không cần huấn luyện. Dùng để trả lời "mô hình có hơn một quy tắc đơn giản ngân hàng đã biết không?".
    Trả về mảng điểm rủi ro (càng cao càng rủi ro) để so bằng evaluation.budget_curve.
    """
    # TODO: mặc định status_col = cột trạng thái của tháng muộn nhất có trong X.
    raise NotImplementedError


def param_grids():
    """Lưới tham số cho từng mô hình, dạng {tên mô hình: {"model__<tham số>": [...]}}.

    Tiền tố "model__" trỏ tới bước "model" trong Pipeline. Baseline không cần lưới.
    """
    # TODO
    raise NotImplementedError


def tune_with_cv(pipeline, param_grid, X_train, y_train, scoring, cv=5,
                 random_state=config.RANDOM_STATE):
    """Tuning bằng GridSearchCV (hoặc RandomizedSearchCV) CHỈ trên tập train.

    Dùng StratifiedKFold(shuffle=True, random_state=random_state).
    scoring: metric đã giải thích ở bước B0, ví dụ evaluation.make_top_fraction_scorer(0.1) cho Q5.
    Trả về đối tượng search đã fit.
    """
    # TODO
    raise NotImplementedError


def cv_results_table(search):
    """Bảng gọn từ search.cv_results_: tham số, điểm CV trung bình, độ lệch chuẩn, thứ hạng.

    Dùng để báo "trung bình ± độ lệch chuẩn" qua các fold (độ bất định của câu ML).
    """
    # TODO
    raise NotImplementedError
