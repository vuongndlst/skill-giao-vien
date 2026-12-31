# -*- coding: utf-8 -*-
"""Tim duong dan anh GOC tren GfG cho tung hinh trong Assets/ cua mot bai v2.

Web cua khoa hoc nhung thang anh tu may chu GfG (khong chep anh len repo). Script nay:
  1. doc bang nguon trong Assets/NGUON_ANH.md (hinh -> trang GfG),
  2. tai HTML tung trang, lay moi anh media.geeksforgeeks.org (bo ban thu nho -100, -200...),
  3. tai tung anh, so voi hinh PNG dang co bang "dau van tay" 16x16 xam,
  4. ghi Assets/URL_GOC.json: {ten_hinh: {"url": ..., "trang": ..., "lech": ...}}.

Chay: python tim_url_goc.py "<thu muc bai>"
Hinh nao lech > 12 (thang 0-255) thi KHONG ghi va in canh bao — phai xem lai bang mat.
"""
import io
import json
import os
import re
import sys

import numpy as np
import requests
from PIL import Image

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
NGUONG = 12.0


def van_tay(img):
    g = img.convert("L").resize((16, 16), Image.BILINEAR)
    return np.asarray(g, dtype=float)


def anh_trong_trang(url):
    html = requests.get(url, headers=UA, timeout=30).text
    ds = re.findall(r'https://media\.geeksforgeeks\.org/wp-content/uploads/[^"\'\s)]+?'
                    r'\.(?:webp|png|jpe?g|gif)', html)
    goc = []
    for u in ds:
        if re.search(r"-\d{2,4}(x\d+)?\.(webp|png|jpe?g|gif)$", u) or "gfg_200X200" in u:
            continue
        if u not in goc:
            goc.append(u)
    return goc


def chay(thu_muc):
    assets = os.path.join(thu_muc, "Assets")
    bang = {}
    for dong in open(os.path.join(assets, "NGUON_ANH.md"), encoding="utf-8"):
        m = re.match(r"\|\s*([^|]+?)\s*\|[^|]*?\[[^\]]*\]\((https://www\.geeksforgeeks\.org[^)]+)\)",
                     dong)
        if m:
            bang[m.group(1)] = m.group(2)
    ket, bo_nho = {}, {}
    for trang in sorted(set(bang.values())):
        urls = anh_trong_trang(trang)
        vt = []
        for u in urls:
            try:
                r = requests.get(u, headers=UA, timeout=30)
                vt.append((u, van_tay(Image.open(io.BytesIO(r.content)))))
            except Exception:
                pass
        bo_nho[trang] = vt
        print("%-70s %d anh" % (trang[-70:], len(vt)))
    for ten, trang in sorted(bang.items()):
        p = os.path.join(assets, ten + ".png")
        if not os.path.exists(p):
            continue
        a = van_tay(Image.open(p))
        tot = sorted(((float(np.abs(a - v).mean()), u) for u, v in bo_nho[trang]))
        if tot and tot[0][0] <= NGUONG:
            ket[ten] = {"url": tot[0][1], "trang": trang, "lech": round(tot[0][0], 1)}
            print("  OK  %5.1f  %s" % (tot[0][0], ten))
        else:
            print("  ??  %5s  %s  -> KHONG tim thay" % (round(tot[0][0], 1) if tot else "-", ten))
    json.dump(ket, open(os.path.join(assets, "URL_GOC.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("URL_GOC.json: %d / %d hinh" % (len(ket), len(bang)))
    return ket


if __name__ == "__main__":
    chay(os.path.abspath(sys.argv[1]))
