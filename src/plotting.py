"""Style và hàm vẽ dùng chung, để biểu đồ của các câu đồng bộ với nhau và với slides.

Phụ trách: Trịnh Vỹ Triết (milestone 1).
"""

import matplotlib.pyplot as plt

# Màu dùng chung: một màu chính cho cột/đường, một màu nhấn cho đường tham chiếu.
MAIN_COLOR = "#4C72B0"
ACCENT_COLOR = "#C44E52"


def set_style():
    """Đặt style chung (cỡ chữ, kích thước hình, lưới) cho mọi notebook.

    Gọi một lần ở ô setup đầu notebook.
    """
    plt.rcParams.update({
        "figure.figsize": (8, 4.5),
        "figure.dpi": 100,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "axes.axisbelow": True,          # lưới nằm sau cột
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def plot_rate_by_group(rate_table, group_col, title, xlabel, ax=None, overall_rate=None):
    """Vẽ tỉ lệ default theo nhóm, có error bar từ cột ci_lower / ci_upper.

    rate_table: kết quả của stats.default_rate_by_group (đã có sẵn CI).
    overall_rate: nếu truyền (dạng 0..1), vẽ thêm đường ngang tỉ lệ default chung để so sánh.
    Trục y luôn là "Tỉ lệ default (%)". Trả về ax.
    """
    if ax is None:
        _, ax = plt.subplots()
    x = rate_table[group_col].astype(str)
    rate = rate_table["rate"] * 100
    # yerr của matplotlib là khoảng cách từ đỉnh cột tới hai cận, không phải giá trị cận.
    yerr = [rate - rate_table["ci_lower"] * 100, rate_table["ci_upper"] * 100 - rate]
    ax.bar(x, rate, yerr=yerr, capsize=4, color=MAIN_COLOR, label="Tỉ lệ default (CI 95%)")
    if overall_rate is not None:
        ax.axhline(overall_rate * 100, color=ACCENT_COLOR, linestyle="--",
                   label=f"Toàn bộ dữ liệu: {overall_rate * 100:.1f}%")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Tỉ lệ default (%)")
    ax.set_ylim(bottom=0)
    ax.legend()
    return ax


def plot_rate_bars(rate_table, group_col, title, xlabel, ax=None, overall_rate=None,
                   color=MAIN_COLOR, show_n=True, legend_loc="upper left"):
    """Như plot_rate_by_group nhưng ghi số trên mỗi cột: tỉ lệ (%) và số khách n.

    Dùng cho các biểu đồ ở phần phân tích mở rộng, để người đọc thấy ngay cả
    mức rủi ro lẫn quy mô nhóm (nhóm nhỏ thì CI rộng). Trả về ax.
    """
    if ax is None:
        _, ax = plt.subplots()
    x = rate_table[group_col].astype(str).tolist()
    rate = (rate_table["rate"] * 100).to_numpy()
    lower = (rate_table["ci_lower"] * 100).to_numpy()
    upper = (rate_table["ci_upper"] * 100).to_numpy()
    ax.bar(x, rate, yerr=[rate - lower, upper - rate], capsize=4, color=color,
           label="Tỉ lệ default (CI 95%)")
    for i, (r, hi, n) in enumerate(zip(rate, upper, rate_table["n"])):
        text = f"{r:.1f}%" + (f"\nn={int(n):,}".replace(",", ".") if show_n else "")
        ax.annotate(text, (i, hi), textcoords="offset points", xytext=(0, 4),
                    ha="center", va="bottom", fontsize=9)
    if overall_rate is not None:
        ax.axhline(overall_rate * 100, color=ACCENT_COLOR, linestyle="--",
                   label=f"Toàn bộ dữ liệu: {overall_rate * 100:.1f}%")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Tỉ lệ default (%)")
    ax.set_ylim(0, max(upper.max() * 1.22, 10))
    ax.legend(loc=legend_loc)
    return ax
