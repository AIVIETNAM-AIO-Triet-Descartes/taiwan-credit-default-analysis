"""Đọc và làm sạch dữ liệu gốc theo quy tắc chung của nhóm.

Phụ trách: Phạm Trường Quỳnh (milestone 1, ưu tiên cao nhất vì mọi notebook đều dùng).
"""

from pathlib import Path

import pandas as pd

from src import config


def _require_columns(df, columns):
    """Báo lỗi sớm nếu tên cột thiếu hoặc trùng, tránh xử lý sai bảng."""
    if not df.columns.is_unique:
        raise ValueError("Bảng có tên cột trùng nhau.")
    missing = [col for col in columns if col not in df.columns]
    if missing:
        raise ValueError(f"Thiếu cột: {missing}")


def load_raw(path=config.RAW_FILE):
    """Đọc file CSV gốc, không chỉnh sửa gì.

    Trả về DataFrame 30.000 dòng × 25 cột.
    Dùng ở: notebook 01 (3.1, 3.2).
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy CSV: {path.resolve()}")
    df = pd.read_csv(path, encoding="utf-8-sig")
    _require_columns(df, [config.ID_COL, config.LIMIT_COL,
                         *config.DEMOGRAPHIC_COLS, *config.RENAME_MAP,
                         config.RAW_TARGET])
    return df


def rename_columns(df):
    """Đổi tên cột theo tháng thật năm 2005: PAY_0 -> PAY_9, BILL_AMT1 -> BILL_AMT_9, PAY_AMT1 -> PAY_AMT_9, …

    Trả về DataFrame mới, không sửa df gốc.
    """
    # PAY_0 là dấu hiệu bảng gốc; bảng đã sạch sẽ thiếu cột này.
    # Không áp dụng hai lần vì PAY_4/PAY_6 đổi nghĩa sau lần đầu.
    _require_columns(df, config.RENAME_MAP)
    result = df.rename(columns=config.RENAME_MAP).copy()
    _require_columns(result, [])
    return result


def recode_categories(df):
    """Chuyển các mã không có trong mô tả gốc (EDUCATION 0, 5, 6; MARRIAGE 0) thành nhóm riêng "không rõ".

    Trả về DataFrame mới. Sau bước này mọi mã đều có ý nghĩa đã ghi trong tài liệu.
    """
    _require_columns(df, ["EDUCATION", "MARRIAGE"])
    result = df.copy()
    for col, mapping in [("EDUCATION", config.EDUCATION_MAP),
                         ("MARRIAGE", config.MARRIAGE_MAP)]:
        unknown = result[col].notna() & ~result[col].isin(mapping)
        if unknown.any():
            raise ValueError(f"Mã chưa có quy tắc ở {col}: "
                             f"{result.loc[unknown, col].unique().tolist()}")
        # replace giữ mã hợp lệ và giá trị thiếu sẵn có; không âm thầm tạo NaN.
        result[col] = result[col].replace(mapping)
    return result


def log_step(df_before, df_after, step_name):
    """In số dòng trước và sau một bước tiền xử lý.

    Ví dụ in ra: "drop duplicates: 30000 -> 29965 (-35)".
    Trả về số dòng sau bước đó. Dùng sau MỌI bước làm thay đổi dữ liệu.
    """
    before, after = len(df_before), len(df_after)
    print(f"{step_name}: {before} -> {after} ({after - before:+d})")
    return after


def load_clean(path=config.RAW_FILE):
    """Đọc dữ liệu và áp dụng toàn bộ quy tắc làm sạch chung, có log số dòng.

    Đây là điểm vào duy nhất cho mọi phân tích ở notebook 02 và 03.
    """
    raw = load_raw(path)
    renamed = rename_columns(raw)
    log_step(raw, renamed, "Đổi tên cột")
    clean = recode_categories(renamed)
    log_step(renamed, clean, "Mã hóa lại nhóm")
    # Không xóa dòng trùng, ngoại lệ, hay sửa mã PAY_*.
    return clean
