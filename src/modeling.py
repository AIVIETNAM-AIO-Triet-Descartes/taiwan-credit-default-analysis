"""Chia dữ liệu, dựng Pipeline và danh sách mô hình cho các câu ML.

Phụ trách: TV2 (milestone 2). Dùng chung cho Q5 (M1) và Q6 (M2).
Mọi bước tiền xử lý phải nằm trong Pipeline để tránh rò rỉ dữ liệu.
"""

from sklearn.model_selection import train_test_split

from src import config


def split_train_test(df, test_size=0.2, random_state=config.RANDOM_STATE):
    """Chia train/test có stratify theo nhãn (mỗi khách một dòng).

    Trả về (X_train, X_test, y_train, y_test). Tập test chỉ được dùng MỘT lần ở cuối.
    """
    # TODO
    raise NotImplementedError


def feature_columns_for_months(n_months):
    """Danh sách cột đặc trưng khi chỉ quan sát n_months tháng ĐẦU TIÊN (tính từ tháng 4).

    Ví dụ n_months = 3 -> chỉ dùng dữ liệu tháng 4, 5, 6. Dùng ở Q6.
    """
    # TODO: dùng config.MONTH_OF_INDEX để chọn đúng cột.
    raise NotImplementedError


def build_preprocessor(numeric_cols, categorical_cols):
    """ColumnTransformer xử lý cột số và cột phân loại."""
    # TODO
    raise NotImplementedError


def build_models(preprocessor):
    """Trả về dict {tên: Pipeline} gồm baseline và >= 2 mô hình, cùng một preprocessor."""
    # TODO
    raise NotImplementedError
