# -*- coding: utf-8 -*-
"""Xoa hinh trong Assets/ cua mot bai v2 ma KHONG script nao (web, slide, quiz, notebook) goi toi.
Hinh chep tu bai cu van con ban goc trong Lesson/. Xoa ca muc thua trong URL_GOC.json.
Chay: python don_anh.py "<thu muc bai>"   (them --thu de chi in, khong xoa)
"""
import glob
import json
import os
import sys

bai = sys.argv[1]
thu = "--thu" in sys.argv
ma = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(bai, "_Scripts", "build_*.py"))
             if not f.endswith("build_hinh.py"))
assets = os.path.join(bai, "Assets")
bo = []
for f in sorted(glob.glob(os.path.join(assets, "*.png"))):
    ten = os.path.basename(f)[:-4]
    if ten.startswith("logo_") or ten == "Kahoot minh hoa":
        continue
    if ('"%s"' % ten) not in ma:
        bo.append(ten)
        if not thu:
            os.remove(f)
p = os.path.join(assets, "URL_GOC.json")
if os.path.exists(p) and not thu:
    g = json.load(open(p, encoding="utf-8"))
    g = {k: v for k, v in g.items() if k not in bo}
    json.dump(g, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("%s %d hinh khong dung%s" % ("Se xoa" if thu else "Da xoa", len(bo), (": " + ", ".join(bo)) if bo else ""))
