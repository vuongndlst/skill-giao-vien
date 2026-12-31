"""Đồng bộ cách viết số trong phần hướng dẫn của notebook học sinh Bài 5–6."""

import json
from pathlib import Path

from chuan_hoa_ky_hieu import ROOT, chuan_hoa

for number, lesson in [(5, "05. Statistics and Probability"),
                       (6, "06. Vectors and Gradient Descent")]:
    folder = ROOT / "05. Math for Machine Learning" / f"Lesson {lesson}" / "Colab"
    for path in sorted(folder.glob("*ThuThachCap*.ipynb")):
        nb = json.loads(path.read_text(encoding="utf-8"))
        changed = 0
        for cell in nb["cells"]:
            if cell["cell_type"] != "markdown":
                continue
            source = "".join(cell["source"])
            source = source.replace(
                "⚠️ Trong Python, số thập phân viết bằng **dấu chấm**: `2.6`, không viết `2,6`.",
                "Trong Python, số thập phân viết bằng **dấu chấm** như `2.6`; "
                "dấu phẩy tách các phần tử, ví dụ `(2.6, 86)`."
            )
            updated = chuan_hoa(source)
            if updated != "".join(cell["source"]):
                cell["source"] = updated.splitlines(keepends=True)
                changed += 1
        if changed:
            path.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(path.name, "markdown cells updated", changed)
