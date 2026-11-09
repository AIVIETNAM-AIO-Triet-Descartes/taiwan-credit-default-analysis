"""Đọc và làm sạch dữ liệu gốc theo quy tắc chung của nhóm.

Phụ trách: TV1 (milestone 1, ưu tiên cao nhất vì mọi notebook đều dùng).
"""

import pandas as pd

from src import config


def load_raw(path=config.RAW_FILE):
    """Đọc file CSV gốc, không chỉnh sửa gì.

    Trả về DataFrame 30.000 dòng × 25 cột.
    Dùng ở: notebook 01 (3.1, 3.2).
    """
    # TODO: đọc CSV; báo lỗi rõ ràng nếu chưa có file trong data/raw/.
    raise NotImplementedError


def rename_columns(df):
    """Đổi tên cột theo tháng thật năm 2005: PAY_0 -> PAY_9, BILL_AMT1 -> BILL_AMT_9, PAY_AMT1 -> PAY_AMT_9, …

    Trả về DataFrame mới, không sửa df gốc.
    """
    # TODO: đổi tên theo config.RENAME_MAP. Cột nhãn giữ nguyên tên gốc.
    raise NotImplementedError


def recode_categories(df):
    """Chuyển các mã không có trong mô tả gốc (EDUCATION 0, 5, 6; MARRIAGE 0) thành nhóm riêng "không rõ".

    Trả về DataFrame mới. Sau bước này mọi mã đều có ý nghĩa đã ghi trong tài liệu.
    """
    # TODO: áp dụng config.EDUCATION_MAP, config.MARRIAGE_MAP.
    raise NotImplementedError


def log_step(df_before, df_after, step_name):
    """In số dòng trước và sau một bước tiền xử lý.

    Ví dụ in ra: "drop duplicates: 30000 -> 29965 (-35)".
    Trả về số dòng sau bước đó. Dùng sau MỌI bước làm thay đổi dữ liệu.
    """
    # TODO
    raise NotImplementedError


def load_clean(path=config.RAW_FILE):
    """Đọc dữ liệu và áp dụng toàn bộ quy tắc làm sạch chung, có log số dòng.

    Đây là điểm vào duy nhất cho mọi phân tích ở notebook 02 và 03.
    """
    # TODO: load_raw -> rename_columns -> recode_categories, gọi log_step sau mỗi bước.
    #       KHÔNG bỏ 35 dòng trùng (nhóm đã chốt giữ lại, lý do ở docs/milestones/MILESTONE1.md).
    raise NotImplementedError
