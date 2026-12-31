# -*- coding: utf-8 -*-
"""Hinh rieng cho quiz Canvas (chuan 3) — du lieu MOI, khong lay so lieu cua bai; ve bang code chay that.

Moi bai: _Scripts/hinh_quiz.py goi cac ham duoi day, anh luu o Assets/Quiz/<ten>.png; build_quiz.py dung
img="Quiz/<ten>". Ten hinh theo quy uoc khoa: "Bảng …", "Biểu đồ cột/thanh/phân tán/đường …", "Sơ đồ …".
Tieu de chi gioi thieu noi dung (khong ket luan, khong lo dap an).
"""
import os

import lib_hinh as LH
from lib_hinh import plt, NAVY, XANH, XANH_NHAT, VIEN, VANG, TEAL, DO, XAM   # noqa: F401  (dung lai mau)

BAI = None      # thu muc bai — hinh_quiz.py gan truoc khi ve


def _duong(ten):
    d = os.path.join(BAI, "Assets", "Quiz")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, ten + ".png")


def luu(fig, ten):
    fig.savefig(_duong(ten), dpi=150, facecolor="white", bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    print("   hinh quiz:", ten)


def bang(ten, cot, hang, tieu_de, rong=None, can=None, to_dong=None):
    """Bang so lieu dang anh. cot: tieu de cot; hang: list cac dong (gia tri in nguyen van).
    to_dong: chi so dong to nen vang nhat (vd dong can chu y — KHONG dung de lo dap an)."""
    n = len(hang)
    do_dai = [max([len(str(cot[j]))] + [len(str(h[j])) for h in hang]) + 3 for j in range(len(cot))]
    rong = rong or min(11.5, max(4.8, 0.112 * sum(do_dai) + 0.4))
    fig, ax = plt.subplots(figsize=(rong, 0.42 * (n + 1)))
    ax.axis("off")
    t = ax.table(cellText=[[str(v) for v in h] for h in hang], colLabels=cot, bbox=[0, 0, 1, 1],
                 cellLoc=can or "center", colLoc="center", colWidths=[d / sum(do_dai) for d in do_dai])
    t.auto_set_font_size(False)
    t.set_fontsize(11.5)
    for (r, c), o in t.get_celld().items():
        o.set_edgecolor("#CBD5E1")
        o.PAD = 0.04
        if r == 0:
            o.set_facecolor(NAVY)
            o.get_text().set_color("white")
            o.get_text().set_fontweight("bold")
        else:
            o.set_facecolor("#FEF3C7" if to_dong and (r - 1) in to_dong else ("#F8FAFC" if r % 2 else "white"))
    ax.set_title(tieu_de, fontsize=13, fontweight="bold", color=NAVY, pad=6)
    luu(fig, ten)


def thanh(ten, nhan, gt, tieu_de, truc, don_vi="", mau=None, so=True, rong=7.2):
    """Bieu do thanh ngang (nhan tren truc dung, gia tri tren truc ngang), ghi so cuoi thanh."""
    fig, ax = plt.subplots(figsize=(rong, 0.62 * len(nhan) + 1.3))
    y = list(range(len(nhan)))[::-1]
    ax.barh(y, gt, color=mau or XANH, height=0.62)
    ax.set_yticks(y)
    ax.set_yticklabels(nhan, fontsize=11)
    ax.set_xlabel(truc, fontsize=11)
    ax.set_xlim(0, max(gt) * 1.18)
    if so:
        for yy, v in zip(y, gt):
            ax.text(v + max(gt) * 0.015, yy, ("%g" % v).replace(".", ",") + don_vi, va="center", fontsize=10.5, color=NAVY)
    LH.tieu_de(ax, tieu_de)
    luu(fig, ten)


def cot(ten, nhan, gt, tieu_de, truc_ngang, truc_dung, don_vi="", mau=None, so=True, rong=7.2, cao=4.0):
    """Bieu do cot dung, ghi so tren dinh cot."""
    fig, ax = plt.subplots(figsize=(rong, cao))
    x = list(range(len(nhan)))
    ax.bar(x, gt, color=mau or XANH, width=0.62)
    ax.set_xticks(x)
    ax.set_xticklabels(nhan, fontsize=10.5)
    ax.set_xlabel(truc_ngang, fontsize=11)
    ax.set_ylabel(truc_dung, fontsize=11)
    ax.set_ylim(0, max(gt) * 1.18)
    if so:
        for xx, v in zip(x, gt):
            ax.text(xx, v + max(gt) * 0.02, ("%g" % v).replace(".", ",") + don_vi, ha="center", fontsize=10.5, color=NAVY)
    LH.tieu_de(ax, tieu_de)
    luu(fig, ten)


def moi_hinh(rong=7.0, cao=4.2, n=1, m=1):
    return plt.subplots(n, m, figsize=(rong, cao))


tieu_de = LH.tieu_de
