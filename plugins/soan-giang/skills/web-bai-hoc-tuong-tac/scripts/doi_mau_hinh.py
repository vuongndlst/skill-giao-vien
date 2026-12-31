# -*- coding: utf-8 -*-
"""Doi script hinh (hinh_notebook.py) tu mau xanh la cu sang giao dien DATA LAB.
Chi dung cho cac bai tu khai bao mau/font (khong import lib_hinh):
  - moi ma mau hex trong bang bang_mau.DOI (+ vai mau le) -> mau Data Lab
  - bo dong ep font DejaVu (font Be Vietnam Pro do chay_hinh.py dat san)
Chay: python doi_mau_hinh.py "<thu muc bai>" [...]   -> in so cho da doi
"""
import io
import os
import re
import sys

import bang_mau as BM

THEM = {"#2B3A42": "#1E293B", "#CBD5DB": "#CBD5E1", "#F2F5F7": "#F1F5F9", "#5E8C74": BM.XAM}
BANG = {k.upper(): v for k, v in list(BM.DOI.items()) + list(THEM.items())}


def doi(thu_muc):
    p = os.path.join(thu_muc, "_Scripts", "hinh_notebook.py")
    t = io.open(p, encoding="utf-8").read()
    dem = [0]

    def f(m):
        moi = BANG.get(m.group(0).upper())
        if moi:
            dem[0] += 1
            return moi
        return m.group(0)
    t = re.sub(r"#[0-9A-Fa-f]{6}\b", f, t)
    t, n = re.subn(r'^plt\.rcParams\["font\.family"\] = "DejaVu Sans"\s*$',
                   "# font: Be Vietnam Pro do chay_hinh.py dat (giao dien Data Lab)", t, flags=re.M)
    io.open(p, "w", encoding="utf-8").write(t)
    print("%-45s doi %d mau, bo %d dong font" % (os.path.basename(thu_muc)[:45], dem[0], n))


if __name__ == "__main__":
    for d in sys.argv[1:]:
        doi(d)
