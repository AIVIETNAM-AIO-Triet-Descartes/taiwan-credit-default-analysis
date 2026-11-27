"""Tách notebooks/02_analysis.ipynb và 03_ml_question.ipynb thành mỗi câu hỏi một notebook.

Cách dùng (từ thư mục gốc repo):

    python scripts/split_analysis_notebooks.py            # tạo 6 notebook mới
    python scripts/split_analysis_notebooks.py --remove   # tạo xong thì xóa 2 notebook gộp

Mỗi notebook mới gồm: ô tiêu đề, ô Setup (chép nguyên từ notebook gộp), với câu ML thêm phần
chia train/test dùng chung (cùng random_state nên Q5 và Q6 vẫn dùng đúng một tập test),
rồi toàn bộ ô của câu hỏi đó, giữ nguyên id, nội dung và output.

Ranh giới câu hỏi là ô markdown có tiêu đề "## Qn." (do template đặt sẵn). Script báo lỗi nếu
một câu dùng biến do câu khác tạo ra, vì khi tách notebook biến đó sẽ không còn.
Có thể chạy lại sau khi các nhánh khác đã merge vào notebook gộp.
"""

import argparse
import ast
import builtins
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NB_DIR = ROOT / "notebooks"

# Tên file mới cho từng câu hỏi (giữ tiền tố 02/03 để README nêu được thứ tự chạy)
OUTPUTS = {
    "Q1": "02_q1_repayment_trajectory.ipynb",
    "Q2": "02_q2_payment_behavior.ipynb",
    "Q3": "02_q3_limit_vs_risk.ipynb",
    "Q4": "02_q4_macro_context.ipynb",
    "Q5": "03_q5_call_budget.ipynb",
    "Q6": "03_q6_early_warning.ipynb",
}
SOURCES = {"02_analysis.ipynb": "non-ML", "03_ml_question.ipynb": "ML"}


def _src(cell):
    s = cell["source"]
    return s if isinstance(s, str) else "".join(s)


def _names(code):
    """Tên biến được gán và được đọc trong một ô code (bỏ qua magic % và !)."""
    code = "\n".join(l for l in code.splitlines() if not l.lstrip().startswith(("%", "!")))
    stored, loaded = set(), set()
    for n in ast.walk(ast.parse(code)):
        if isinstance(n, ast.Name):
            (stored if isinstance(n.ctx, ast.Store) else loaded).add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            stored.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            stored.update((a.asname or a.name).split(".")[0] for a in n.names)
        elif isinstance(n, ast.arg):
            stored.add(n.arg)
    return stored, loaded


def _sections(nb):
    """Chia các ô thành: preamble (tiêu đề + setup), shared (phần dùng chung), Q1..Q6."""
    sections, current = {"preamble": []}, "preamble"
    for cell in nb["cells"]:
        text = _src(cell)
        if cell["cell_type"] == "markdown":
            m = re.search(r"^##\s+(Q\d)\.", text, re.M)
            if m:
                current = m.group(1)
            elif re.match(r"##\s+1\.", text.strip()):
                current = "shared"
        sections.setdefault(current, []).append(cell)
    return sections


def _check_independent(sections):
    defined = {k: set().union(*[_names(_src(c))[0] for c in v if c["cell_type"] == "code"])
               for k, v in sections.items()}
    common = defined["preamble"] | defined.get("shared", set()) | set(dir(builtins)) | {"display", "get_ipython"}
    for q, cells in sections.items():
        if not q.startswith("Q"):
            continue
        used = set().union(*[_names(_src(c))[1] for c in cells if c["cell_type"] == "code"])
        foreign = {n for n in used - defined[q] - common
                   if any(n in defined[o] for o in defined if o != q)}
        if foreign:
            raise ValueError(f"{q} dùng biến do câu khác tạo: {sorted(foreign)}")


def _title_cell(q, header_cell, kind, filename):
    header = next(l for l in _src(header_cell).splitlines() if l.startswith("## "))
    title = header.removeprefix("## ").strip()
    text = (
        f"# {filename.removesuffix('.ipynb')}\n\n"
        f"**{title}**\n\n"
        f"Notebook này chứa toàn bộ phần phân tích của **{q}** ({kind}), theo khung B0–B6 trong `docs/ANALYSIS.md`.\n\n"
        "- Chạy sau `01_collection_exploration.ipynb`; các notebook câu hỏi độc lập với nhau.\n"
        "- Dữ liệu đọc qua `data.load_clean()`; code dùng chung nằm trong `src/`."
    )
    if kind == "ML":
        text += ("\n- Tập train/test chia bằng `modeling.split_train_test()` với cùng `random_state`, "
                 "nên Q5 và Q6 dùng đúng một tập test. Tập test chỉ được dùng một lần.")
    return {"cell_type": "markdown", "id": f"{q.lower()}-title", "metadata": {}, "source": text}


def split(remove=False):
    written = []
    for source_name, kind in SOURCES.items():
        path = NB_DIR / source_name
        nb = json.loads(path.read_text(encoding="utf-8"))
        sections = _sections(nb)
        _check_independent(sections)
        setup = [c for c in sections["preamble"] if c["cell_type"] == "code"]
        for q, cells in sections.items():
            if not q.startswith("Q"):
                continue
            filename = OUTPUTS[q]
            out = {k: v for k, v in nb.items() if k != "cells"}
            out["cells"] = ([_title_cell(q, cells[0], kind, filename),
                             {"cell_type": "markdown", "id": f"{q.lower()}-setup-title", "metadata": {}, "source": "## 0. Setup"}]
                            + setup + sections.get("shared", []) + cells)
            (NB_DIR / filename).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                                           encoding="utf-8", newline="\n")
            written.append((filename, len(out["cells"])))
        if remove:
            path.unlink()
    for name, n in written:
        print(f"{name}: {n} ô")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--remove", action="store_true", help="xóa 2 notebook gộp sau khi tách")
    split(parser.parse_args().remove)
