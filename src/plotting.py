"""Style và hàm vẽ dùng chung, để biểu đồ của các câu đồng bộ với nhau và với slides.

Phụ trách: TV3 (milestone 1).
"""

import matplotlib.pyplot as plt


def set_style():
    """Đặt style chung (cỡ chữ, kích thước hình, lưới) cho mọi notebook.

    Gọi một lần ở ô setup đầu notebook.
    """
    # TODO
    raise NotImplementedError


def plot_rate_by_group(rate_table, group_col, title, xlabel, ax=None):
    """Vẽ tỉ lệ default theo nhóm, có error bar từ cột ci_lower / ci_upper.

    rate_table: kết quả của stats.default_rate_by_group (đã thêm CI).
    Trục y luôn là "Tỉ lệ default (%)". Trả về ax.
    """
    # TODO
    raise NotImplementedError
