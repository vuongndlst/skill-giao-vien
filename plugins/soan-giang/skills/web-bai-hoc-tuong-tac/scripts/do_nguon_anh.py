# -*- coding: utf-8 -*-
"""Do trang GfG goc cho moi hinh trong Assets/ khi CHUA biet hinh nao thuoc trang nao.

Tai moi anh tren tat ca trang ung vien, so "dau van tay" voi tung hinh PNG, ghi:
  - Assets/URL_GOC.json (giong tim_url_goc.py)
  - in bang "ten hinh -> trang" de dua vao build_readme (viet_nguon them=...).

Chay: python do_nguon_anh.py "<thu muc bai>" url_trang_1 url_trang_2 ...
Hinh lech > 12 thi bo qua (khong nhung len web cong khai).
"""
import io
import json
import os
import sys

import numpy as np
import requests
from PIL import Image

from tim_url_goc import UA, NGUONG, anh_trong_trang, van_tay


def chay(thu_muc, trang):
    assets = os.path.join(thu_muc, "Assets")
    kho = []
    for t in trang:
        try:
            urls = anh_trong_trang(t)
        except Exception as e:
            print("  khong mo duoc", t, e)
            continue
        n = 0
        for u in urls:
            try:
                r = requests.get(u, headers=UA, timeout=30)
                kho.append((u, t, van_tay(Image.open(io.BytesIO(r.content)))))
                n += 1
            except Exception:
                pass
        print("%-90s %d anh" % (t[-90:], n))
    ket = {}
    p_cu = os.path.join(assets, "URL_GOC.json")
    if os.path.exists(p_cu):
        ket = json.load(open(p_cu, encoding="utf-8"))
    for f in sorted(os.listdir(assets)):
        if not f.endswith(".png") or not f.startswith("Minh hoa"):
            continue
        ten = f[:-4]
        a = van_tay(Image.open(os.path.join(assets, f)))
        tot = sorted(((float(np.abs(a - v).mean()), u, t) for u, t, v in kho))
        if tot and tot[0][0] <= NGUONG:
            ket[ten] = {"url": tot[0][1], "trang": tot[0][2], "lech": round(tot[0][0], 1)}
            print("  OK %5.1f  %-60s %s" % (tot[0][0], ten[:60], tot[0][2]))
        elif ten not in ket:
            print("  ?? %5s  %s" % (round(tot[0][0], 1) if tot else "-", ten))
    json.dump(ket, open(p_cu, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("URL_GOC.json: %d hinh" % len(ket))


if __name__ == "__main__":
    chay(os.path.abspath(sys.argv[1]), sys.argv[2:])
