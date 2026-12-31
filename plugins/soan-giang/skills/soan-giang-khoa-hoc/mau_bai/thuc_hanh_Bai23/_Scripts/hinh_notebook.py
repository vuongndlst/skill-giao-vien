# -*- coding: utf-8 -*-
"""Bài 23 — Nuoc co uong duoc khong? Chay code THAM KHAO tren water_potability.csv (Kaggle, CC0),
ghi so_lieu.json, ve hinh ket qua tham khao."""
import io
import json
import os
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
sys.path.insert(0, HERE)
from lib_hinh import luu, XANH_DAM, TEAL, XAM, DO, XANH_MO, plt
import ma_tham_khao as M

plt.show = lambda *a, **k: plt.close("all")
g = {}
buf = io.StringIO()
duong = os.path.join(BAI, "Colab", "water_potability.csv").replace("\\", "/")
with redirect_stdout(buf):
    for khoi in [M.DOC.replace(M.URL, duong), M.LAM_SACH, M.EDA, M.MODEL, M.DANH_GIA, M.MO_RONG]:
        exec(khoi, g)
df, cm = g["df"], g["cm"]
vn = lambda x, d=1: (("%." + str(d) + "f") % x).replace(".", ",")
S = {"n": len(df), "cot": df.shape[1], "trong": {k: int(v) for k, v in df.isnull().sum().items() if v},
     "n_uong": int((df.Potability == 1).sum()), "n_khong": int((df.Potability == 0).sum()),
     "n_test": len(g["y_test"]), "moc": round(float(g["moc"]), 1),
     "cay5": round(100 * g["cay"].score(g["X_test"], g["y_test"]), 1),
     "rung_tr": round(100 * g["rung"].score(g["X_train"], g["y_train"]), 1),
     "rung": round(100 * g["rung"].score(g["X_test"], g["y_test"]), 1),
     "cm": {"dung_uong": int(cm[0, 0]), "bo_sot": int(cm[0, 1]), "nguy_hiem": int(cm[1, 0]),
            "dung_khong": int(cm[1, 1])},
     "he_so": {k: float(v) for k, v in g["he_so"].items()},
     "he_so_max": round(float(g["he_so"].abs().max()), 3),
     "ngoai_ph": round(float(g["ngoai"]), 1),
     "tv": {str(k): {c: round(float(v), 1) for c, v in r.items()}
            for k, r in df.groupby("Potability")[["ph", "Sulfate", "Solids", "Hardness"]].median().iterrows()},
     "n_dropna": len(g["d2"]), "rung_dropna": round(100 * g["r2"].score(g["Xb"], g["yb"]), 1),
     "moc_dropna": round(100 * float((g["yb"] == 0).mean()), 1)}
json.dump(S, open(os.path.join(HERE, "so_lieu.json"), "w", encoding="utf-8"), ensure_ascii=False,
          indent=1)

# ---- hinh 1: hai nhom gan nhu trung khit
fig, axs = plt.subplots(1, 2, figsize=(10.4, 4.0))
for ax, c, nh in [(axs[0], "ph", "pH"), (axs[1], "Sulfate", "Sulfate (mg/L)")]:
    a = [df[df.Potability == 0][c].dropna(), df[df.Potability == 1][c].dropna()]
    bp = ax.boxplot(a, labels=["Không uống được\n(n = %d)" % S["n_khong"],
                               "Uống được\n(n = %d)" % S["n_uong"]], patch_artist=True, widths=.5)
    for b_, m in zip(bp["boxes"], [DO, TEAL]):
        b_.set_facecolor(m); b_.set_alpha(.35)
    ax.set_ylabel(nh)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
axs[0].axhspan(6.5, 8.5, color=XANH_MO, alpha=.25)
axs[0].text(2.45, 7.5, "chuẩn\nWHO", fontsize=9.5, color=XANH_DAM, va="center")
fig.suptitle("Hai nhóm gần như trùng khít — dữ liệu khó tách", fontsize=13.5, fontweight="bold",
             color=XANH_DAM)
fig.tight_layout(rect=[0, 0, 1, 0.93])
luu(fig, BAI, "Hai nhom gan nhu trung khit")

# ---- hinh 2: model so voi moc + bang nham lan
fig, axs = plt.subplots(1, 2, figsize=(10.8, 4.0), gridspec_kw={"width_ratios": [1.1, 1]})
ten = ["Mốc luôn đoán\n“không uống được”", "Cây sâu 5", "Rừng 200 cây"]
v = [S["moc"], S["cay5"], S["rung"]]
axs[0].bar(ten, v, color=[XAM, XANH_MO, XANH_DAM], width=.55)
for i, x in enumerate(v):
    axs[0].text(i, x + 1, vn(x) + "%", ha="center", fontsize=12, fontweight="bold", color=XANH_DAM)
axs[0].set_ylim(0, 100)
axs[0].set_ylabel("Độ chính xác trên %d mẫu kiểm tra (%%)" % S["n_test"])
for s in ["top", "right"]:
    axs[0].spines[s].set_visible(False)
ax = axs[1]
o = [[S["cm"]["dung_uong"], S["cm"]["bo_sot"]], [S["cm"]["nguy_hiem"], S["cm"]["dung_khong"]]]
for i in range(2):
    for j in range(2):
        ax.add_patch(plt.Rectangle((j, 1 - i), 1, 1, color="#DBEAFE" if i == j else "#FEE2E2",
                                   ec="white", lw=3))
        ax.text(j + .5, 1.5 - i, str(o[i][j]), ha="center", va="center", fontsize=24,
                fontweight="bold", color=XANH_DAM if i == j else DO)
ax.text(.5, .18, "nguy hiểm", ha="center", color=DO, fontsize=11)
ax.set_xlim(0, 2); ax.set_ylim(0, 2)
ax.set_xticks([.5, 1.5]); ax.set_xticklabels(["Đoán: uống được", "Đoán: không"], fontsize=10.5)
ax.set_yticks([.5, 1.5]); ax.set_yticklabels(["Thật: không", "Thật: uống được"], fontsize=10.5)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("Bảng nhầm lẫn của rừng", fontsize=12, color=XANH_DAM, fontweight="bold")
fig.suptitle("Rừng chỉ hơn mốc %s điểm" % vn(S["rung"] - S["moc"]), fontsize=13.5,
             fontweight="bold", color=XANH_DAM)
fig.tight_layout(rect=[0, 0, 1, 0.93])
luu(fig, BAI, "Model so voi moc")
print(buf.getvalue()[-900:])
print(json.dumps({k: S[k] for k in ["moc", "cay5", "rung_tr", "rung", "cm", "he_so_max", "ngoai_ph",
                                    "n_dropna", "rung_dropna", "moc_dropna", "trong"]},
                 ensure_ascii=False))
