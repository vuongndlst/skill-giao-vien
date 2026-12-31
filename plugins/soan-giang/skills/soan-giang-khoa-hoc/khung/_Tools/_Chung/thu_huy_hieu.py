# -*- coding: utf-8 -*-
"""Ve huy hieu (hoac chung chi) mau vao Assets cua mot bai de chieu tren slide.

    python thu_huy_hieu.py <so bai> "<thu muc bai>"
"""
import base64
import os
import shutil
import sys
import tempfile

import matplotlib
matplotlib.use("Agg")
CHUNG = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHUNG)
import lib_huyhieu as H


def ve(bai, thu_muc):
    thu_muc = os.path.abspath(thu_muc)
    b64 = base64.b64encode(open(os.path.join(CHUNG, "assets", "logo_lsts.png"),
                                "rb").read()).decode()
    ten, lop = "Nguyễn Minh Anh", "10A1"
    cu = os.getcwd()
    tmp = tempfile.mkdtemp()
    os.chdir(tmp)
    H._DAT.add(bai)
    try:
        if bai in H.CHUNG_CHI:
            ma = {b: H.ma_huy_hieu(ten, lop, b) for b in H.CHUNG_CHI[bai][1]}
            f = H.tao_chung_chi(bai, ten, lop, ma, logo_base64=b64, tai_ve=False)
            dich = "Mau chung chi bai %d.png" % bai
        else:
            f = H.tao_huy_hieu(bai, ten, lop, logo_base64=b64, tai_ve=False)
            dich = "Mau huy hieu bai %d.png" % bai
        shutil.copy(f, os.path.join(thu_muc, "Assets", dich))
    finally:
        os.chdir(cu)
        shutil.rmtree(tmp, ignore_errors=True)
    print("Da luu:", dich)
    return dich[:-4]


if __name__ == "__main__":
    ve(int(sys.argv[1]), sys.argv[2])
