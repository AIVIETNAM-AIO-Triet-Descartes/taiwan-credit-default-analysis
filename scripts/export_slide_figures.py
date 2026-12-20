"""Xuất các biểu đồ dùng trong slide từ output đã lưu của notebook ra slides/figures/.

Cách dùng (từ thư mục gốc repo, sau khi đã chạy lại các notebook):

    python scripts/export_slide_figures.py

Hình được lấy theo id của ô code, nên khi notebook được chạy lại thì chỉ cần chạy lại script này
để slide dùng biểu đồ mới nhất. Ô nào có nhiều hình thì tên file có thêm hậu tố _1, _2, …
"""

import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "slides" / "figures"

# (notebook, id ô code, tên file xuất ra)
FIGURES = [
    ("01_collection_exploration.ipynb", "tv1-status-positive-chart", "eda_late_share_by_month"),
    ("02_q1_repayment_trajectory.ipynb", "q1-bootstrap-plots", "q1_trajectory"),
    ("02_q2_payment_behavior.ipynb", "q2_b5_plot_code", "q2_payment_behavior"),
    ("02_q3_limit_vs_risk.ipynb", "q3-rates", "q3_rate_by_limit_and_tier"),
    ("02_q3_limit_vs_risk.ipynb", "q3-heatmap", "q3_heatmap"),
    ("02_q4_macro_context.ipynb", "q4-series", "q4_series"),
    ("03_q5_call_budget.ipynb", "q5m3-test", "q5_budget_curve_test"),
    ("03_q5_call_budget.ipynb", "q5m3-errors", "q5_errors"),
    ("03_q5_call_budget.ipynb", "q5m3-importance", "q5_importance"),
    ("03_q6_early_warning.ipynb", "q6_b3_plot_code", "q6_auc_by_months"),
    # Phân tích mở rộng (Qx.E) dùng cho các slide "→ Hành động"
    ("02_q1_repayment_trajectory.ipynb", "q1-ext-e1", "q1_ext_recency"),
    ("02_q1_repayment_trajectory.ipynb", "q1-ext-e3", "q1_ext_transition"),
    ("02_q2_payment_behavior.ipynb", "q2-ext-e1", "q2_ext_ratio"),
    ("02_q2_payment_behavior.ipynb", "q2-ext-e2", "q2_ext_regularity"),
    ("02_q3_limit_vs_risk.ipynb", "q3-ext-e2", "q3_ext_util"),
    ("02_q3_limit_vs_risk.ipynb", "q3-ext-e3", "q3_ext_exposure"),
    ("02_q4_macro_context.ipynb", "q4-ext-e1", "q4_ext_flow"),
    ("02_q4_macro_context.ipynb", "q4-ext-e2", "q4_ext_code1"),
    ("03_q5_call_budget.ipynb", "q5-ext-e2", "q5_ext_breakeven"),
    ("03_q5_call_budget.ipynb", "q5-ext-e3", "q5_ext_calibration"),
    ("03_q5_call_budget.ipynb", "q5-ext-e4", "q5_ext_overlap"),
    ("03_q6_early_warning.ipynb", "q6-ext-e1", "q6_ext_recall"),
    ("03_q6_early_warning.ipynb", "q6-ext-e3", "q6_ext_leadtime"),
]


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for notebook, cell_id, name in FIGURES:
        nb = json.loads((ROOT / "notebooks" / notebook).read_text(encoding="utf-8"))
        cell = next((c for c in nb["cells"] if c.get("id") == cell_id), None)
        if cell is None:
            print(f"BỎ QUA {notebook}: không có ô {cell_id}")
            continue
        images = [o["data"]["image/png"] for o in cell.get("outputs", []) if "image/png" in o.get("data", {})]
        if not images:
            print(f"BỎ QUA {notebook}: ô {cell_id} chưa có hình (cần chạy notebook)")
            continue
        for k, img in enumerate(images, start=1):
            suffix = "" if len(images) == 1 else f"_{k}"
            path = OUT_DIR / f"{name}{suffix}.png"
            path.write_bytes(base64.b64decode(img if isinstance(img, str) else "".join(img)))
            print(f"{path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
