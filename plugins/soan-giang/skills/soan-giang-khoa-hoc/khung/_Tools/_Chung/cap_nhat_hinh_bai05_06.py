"""Vẽ lại hình 5–6 và cập nhật ảnh nhúng trong slide mà không đổi bố cục slide."""

import hashlib
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "05. Math for Machine Learning"
LESSONS = [
    ROOT / "Lesson 05. Statistics and Probability",
    ROOT / "Lesson 06. Vectors and Gradient Descent",
]


for lesson in LESSONS:
    assets = lesson / "Assets"
    before = {p.name: p.read_bytes() for p in assets.glob("*.png")}
    deps = str(Path(tempfile.gettempdir()) / "ml-mpl")
    env = dict(os.environ, PYTHONIOENCODING="utf-8",
               PYTHONPATH=deps + os.pathsep + os.environ.get("PYTHONPATH", ""))
    run = subprocess.run([sys.executable, str(lesson / "_Scripts" / "hinh_notebook.py")],
                         capture_output=True, env=env)
    if run.returncode:
        raise RuntimeError(run.stderr.decode("utf-8", errors="replace")[-3000:])
    replacements = {}
    for name, old in before.items():
        new = (assets / name).read_bytes()
        if new != old:
            replacements[hashlib.sha256(old).digest()] = new
    changed = []
    for deck in lesson.glob("Slide_*.pptx"):
        with zipfile.ZipFile(deck) as zin:
            entries = [(info, zin.read(info.filename)) for info in zin.infolist()]
        count = 0
        updated = []
        for info, raw in entries:
            if info.filename.startswith("ppt/media/"):
                new = replacements.get(hashlib.sha256(raw).digest())
                if new is not None:
                    raw = new
                    count += 1
            updated.append((info, raw))
        if count:
            tmp = deck.with_suffix(".images.pptx")
            with zipfile.ZipFile(tmp, "w") as zout:
                for info, raw in updated:
                    zout.writestr(info, raw)
            with zipfile.ZipFile(tmp) as check:
                assert check.testzip() is None, deck
            tmp.replace(deck)
            changed.append((deck.name, count))
    print(lesson.name.encode("ascii", errors="replace").decode(),
          "new images:", len(replacements), "decks:", changed)
