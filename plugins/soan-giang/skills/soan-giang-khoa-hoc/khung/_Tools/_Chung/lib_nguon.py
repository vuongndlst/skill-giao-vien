# -*- coding: utf-8 -*-
"""Tu viet Assets/NGUON_ANH.md cho mot bai v2.

Hinh GfG: tra dong nguon trong NGUON_ANH.md cua cac bai cu (_Backup/Lesson v1 (bản cũ)/).
Hinh tu ve: lay mo ta tu dict tu_ve. Hinh nao khong co nguon -> dung lai (assert).
"""
import glob
import os
import re

from khoa_hoc import K as KHOA

GOC = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), "_Backup", "Lesson v1 (bản cũ)")      # bai cu (v1), da chuyen vao _Backup


def _bang_nguon_cu():
    bang = {}
    for f in glob.glob(os.path.join(GOC, "*", "Assets", "NGUON_ANH.md")):
        for dong in open(f, encoding="utf-8"):
            m = re.match(r"\|\s*`?([^|`]+?)(?:\.png)?`?\s*\|\s*(.+?)\s*\|\s*$", dong)
            if m and not m.group(1).startswith(("Tên", "File", "---")):
                bang.setdefault(m.group(1).strip(), m.group(2).strip())
    return bang


def viet_nguon(thu_muc, ten_bai, tu_ve=None, them=None):
    """them: {ten_hinh: 'nguon'} cho hinh khong nam trong bai cu (vd Science Buddies)."""
    tu_ve = tu_ve or {}
    them = them or {}
    cu = _bang_nguon_cu()
    assets = os.path.join(thu_muc, "Assets")
    hinh = sorted(f[:-4] for f in os.listdir(assets)
                  if f.endswith(".png") and not f.startswith(("logo_", "_")))
    gfg, tv, thieu = [], [], []
    for h in hinh:
        if h in tu_ve:
            tv.append((h, tu_ve[h]))
        elif h in them:
            gfg.append((h, them[h]))
        elif h in cu:
            gfg.append((h, cu[h]))
        else:
            thieu.append(h)
    assert not thieu, "Hinh chua co nguon: %s" % thieu
    d = ["# NGUỒN HÌNH ẢNH — %s" % ten_bai, ""]
    if gfg:
        d += ["## Hình lấy từ nguồn ngoài", "",
              "Tải trực tiếp, đã mở kiểm tra bằng mắt từng hình. Chỉ dùng cho giảng dạy nội "
              "bộ tại " + KHOA["truong"] + ".", "",
              "| Tên file (.png) | Nguồn |", "|---|---|"]
        d += ["| %s | %s |" % (h, n) for h, n in gfg]
        d.append("")
    if tv:
        d += ["## Hình tự vẽ", "",
              "Chụp từ đầu ra của notebook `Colab/Bai*_HinhVaSoLieu.ipynb` chạy thật trên dữ liệu "
              "trong `Colab/`. Mọi con số trên hình là kết quả chạy, không gõ tay.", "",
              "| Tên file (.png) | Nội dung |", "|---|---|"]
        d += ["| %s | %s |" % (h, n) for h, n in tv]
        d.append("")
    open(os.path.join(assets, "NGUON_ANH.md"), "w", encoding="utf-8").write("\n".join(d))
    print("NGUON_ANH.md: %d hinh ngoai + %d hinh tu ve, 0 hinh thieu nguon" % (len(gfg), len(tv)))
