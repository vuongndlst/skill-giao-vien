# -*- coding: utf-8 -*-
"""Mau va font bieu do — giao dien DATA LAB (bang_mau.py). Notebook hinh (chay_hinh.py) chep dung cac gia tri nay."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

import bang_mau as BM

XANH = BM.XANH
XANH_DAM = BM.XANH_DAM
NAVY = BM.NAVY
XANH_NHAT = BM.XANH_NHAT
XANH_MO = BM.XANH_MO
DO = BM.DO
DO_NHAT = BM.DO_NHAT
XAM = BM.XAM
VANG = BM.AMBER
TEAL = BM.TEAL
VIEN = BM.VIEN
CHAM = {"Fail": BM.AMBER, "Pass": BM.XANH}      # xanh duong / amber: nguoi mu mau do-xanh la van phan biet

CHUNG = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(CHUNG), "fonts")


def dat_kieu():
    """Font Be Vietnam Pro (neu co file), truc gon, luoi nhat, chu navy."""
    ten = "DejaVu Sans"
    for f in ("BeVietnamPro-Regular.ttf", "BeVietnamPro-SemiBold.ttf", "BeVietnamPro-Bold.ttf"):
        p = os.path.join(FONTS, f)
        if os.path.exists(p):
            font_manager.fontManager.addfont(p)
            ten = "Be Vietnam Pro"
    plt.rcParams.update({
        # Be Vietnam Pro khong co mui ten (→) -> du phong DejaVu Sans; Consolas co du dau tieng Viet cho chu code
        "font.family": [ten, "DejaVu Sans"], "font.monospace": ["Consolas", "DejaVu Sans Mono"],
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#CBD5E1", "axes.labelcolor": BM.NAVY, "text.color": BM.NAVY,
        "xtick.color": "#475569", "ytick.color": "#475569", "axes.titleweight": "bold",
        "axes.prop_cycle": matplotlib.cycler(color=[BM.XANH, BM.AMBER, BM.TEAL, BM.DO, "#7C3AED", BM.XAM]),
        "axes.grid": False, "grid.color": "#E2E8F0", "legend.frameon": False})


dat_kieu()


def luu(fig, thu_muc_bai, ten):
    p = os.path.join(thu_muc_bai, "Assets", ten + ".png")
    fig.savefig(p, dpi=150, facecolor="white", bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print("   hinh:", ten)


def tieu_de(ax, text):
    ax.set_title(text, fontsize=12.5, fontweight="bold", color=NAVY, pad=10)
