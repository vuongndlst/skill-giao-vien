# -*- coding: utf-8 -*-
"""Them / cap nhat mot dong trong bang tien do cua TIEN_DO.md (bang xep theo so bai).
Chay: python ghi_tien_do.py <so bai> "<ten>" "<trang thai>"
Loai (Ly thuyet / Thuc hanh / Du an) va thu muc suy tu ten thu muc 'Lesson NN…'."""
import glob
import os
import re
import sys

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOC = os.path.dirname(V2)
P = os.path.join(GOC, "TIEN_DO.md")
so, ten, tt = int(sys.argv[1]), sys.argv[2], sys.argv[3]
thu = [os.path.basename(d) for d in glob.glob(os.path.join(GOC, "[0-9][0-9]. *", "Lesson *"))
       if re.match(r"Lesson %02d[._]" % so, os.path.basename(d))
       or (32 <= so <= 34 and os.path.basename(d).startswith("Lesson 32-34"))]
thu = thu[0] if thu else "?"
loai = "Thực hành" if "_Thực hành" in thu else "Dự án" if "_Dự án" in thu else "Lý thuyết"
dong = open(P, encoding="utf-8").read().split("\n")
moi = "| %d | %s | %s | `%s` | %s |" % (so, loai, ten, thu, tt)
dau = next(i for i, d in enumerate(dong) if d.startswith("| Bài | Loại |"))
hang = []
i = dau + 2
while i < len(dong) and dong[i].startswith("| "):
    hang.append(dong[i])
    i += 1
hang = [h for h in hang if not h.startswith("| %d |" % so)] + [moi]
hang.sort(key=lambda h: int(h.split("|")[1]))
dong[dau + 2:i] = hang
open(P, "w", encoding="utf-8").write("\n".join(dong))
print(moi)
