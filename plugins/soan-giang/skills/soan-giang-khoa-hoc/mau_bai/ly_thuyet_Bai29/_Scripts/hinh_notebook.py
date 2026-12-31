# -*- coding: utf-8 -*-
"""Bai 29 (moi, 27/09/2026) — Mang no-ron: tu scikit-learn den PyTorch va TensorFlow.
Du lieu: khoi10_hocky2.csv (MO PHONG, 240 hoc sinh, 2 cot nhu Bai 12 - 22) + make_moons, digits (scikit-learn).
Chay bang kernel py_dl (venv rieng: scikit-learn + PyTorch + TensorFlow — giong Colab).

  1. Mot no-ron                  -> so do: 2 dau vao, trong so, tong, sigmoid (so that tu LogisticRegression)
  2. Mang nhieu lop              -> so do 2 - 8 - 1 va so tham so
  3. Ranh gioi theo so no-ron    -> make_moons (MINH HOA, 400 diem, nhieu 0,2): 0, 4, 32 no-ron lop an
  4. Duong loss khi huan luyen   -> PyTorch, 2 - 8 - 1, Adam 0,01, 300 epoch — loss train / test
  5. Ba thu vien cung mot model  -> scikit-learn MLPClassifier · PyTorch · TensorFlow/Keras vs logistic, moc luoi
  6. Chu so viet tay             -> digits 8 x 8: mang no-ron doan 16 anh kiem tra
Moi con so tinh trong script, ghi so_lieu.json. Ket qua PyTorch / TensorFlow co the lech rat it giua cac may.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
from lib_hinh import *   # noqa
import numpy as np
import pandas as pd
from matplotlib.patches import Circle, FancyArrowPatch
from sklearn.datasets import load_digits, make_moons
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import MinMaxScaler

vn = lambda x, d=1: (("%." + str(d) + "f") % x).replace(".", ",")
df = pd.read_csv(os.path.join(BAI, "Colab", "khoi10_hocky2.csv"))
COT = ["StudyHours", "PhutMangXH"]
X, y = df[COT].values.astype("float32"), (df["Result"] == "Pass").astype(int).values
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
sc = MinMaxScaler().fit(Xtr)
Xtr_s, Xte_s = sc.transform(Xtr).astype("float32"), sc.transform(Xte).astype("float32")
SO = {"n": len(df), "n_train": len(Xtr), "n_test": len(Xte),
      "luoi": round(100 * float(max(yte.mean(), 1 - yte.mean())), 1)}

# ==================================================================== 1 mot no-ron = hoi quy logistic (Bai 16)
lg = LogisticRegression().fit(Xtr_s, ytr)
w1, w2, b0 = float(lg.coef_[0, 0]), float(lg.coef_[0, 1]), float(lg.intercept_[0])
SO.update(w1=round(w1, 2), w2=round(w2, 2), b=round(b0, 2), acc_lg=round(100 * lg.score(Xte_s, yte), 1))
vd = sc.transform(np.array([[4.0, 120.0]]))[0]
z = w1 * vd[0] + w2 * vd[1] + b0
SO["vd"] = {"gio": 4.0, "phut": 120, "x1": round(float(vd[0]), 2), "x2": round(float(vd[1]), 2),
            "z": round(float(z), 2), "p": round(float(1 / (1 + np.exp(-z))), 3)}

fig, ax = plt.subplots(figsize=(10.4, 4.2))
ax.axis("off"); ax.set_xlim(0, 10.4); ax.set_ylim(0, 4.2)
for yy, ten, gt in [(3.0, "x₁ = giờ tự học\n(đã đưa về 0 – 1)", SO["vd"]["x1"]),
                    (1.2, "x₂ = phút mạng XH\n(đã đưa về 0 – 1)", SO["vd"]["x2"])]:
    ax.add_patch(Circle((1.4, yy), 0.42, color=XANH_NHAT, ec=XANH, lw=2))
    ax.text(1.4, yy, vn(gt, 2), ha="center", va="center", fontsize=13, fontweight="bold", color=NAVY)
    ax.text(0.3, yy - 0.78, ten, fontsize=10, color=XAM)
for yy, w in [(3.0, w1), (1.2, w2)]:
    ax.add_patch(FancyArrowPatch((1.85, yy), (4.3, 2.1), arrowstyle="-|>", mutation_scale=16, color=XAM, lw=1.8))
    ax.text(3.0, (yy + 2.1) / 2 + (0.28 if yy > 2 else -0.38), "× " + vn(w, 2), fontsize=12, color=DO, fontweight="bold")
ax.add_patch(Circle((4.9, 2.1), 0.6, color=XANH, ec=NAVY, lw=2))
ax.text(4.9, 2.1, "Σ + b", ha="center", va="center", fontsize=13, color="white", fontweight="bold")
ax.text(4.9, 1.1, "b = " + vn(b0, 2), ha="center", fontsize=11.5, color=DO)
ax.add_patch(FancyArrowPatch((5.55, 2.1), (6.7, 2.1), arrowstyle="-|>", mutation_scale=16, color=XAM, lw=1.8))
ax.text(6.1, 2.35, "z = " + vn(z, 2), ha="center", fontsize=11, color=NAVY)
ax.add_patch(plt.Rectangle((6.75, 1.6), 1.5, 1.0, color=TEAL))
ax.text(7.5, 2.1, "sigmoid", ha="center", va="center", fontsize=12.5, color="white", fontweight="bold")
ax.add_patch(FancyArrowPatch((8.3, 2.1), (9.1, 2.1), arrowstyle="-|>", mutation_scale=16, color=XAM, lw=1.8))
ax.text(9.7, 2.1, vn(100 * SO["vd"]["p"], 0) + "%\nĐạt", ha="center", va="center", fontsize=14, fontweight="bold",
        color=NAVY)
tieu_de(ax, "Một nơ-ron: nhân trọng số, cộng, rồi qua sigmoid — bạn học 4 giờ, dùng mạng 120 phút")
luu(fig, BAI, "Mot no ron")

# ==================================================================== 2 mang nhieu lop 2 - 8 - 1
fig, ax = plt.subplots(figsize=(10.4, 4.6))
ax.axis("off"); ax.set_xlim(0, 10.4); ax.set_ylim(-1.0, 4.6)
vao = [(1.5, 3.1), (1.5, 1.3)]
an = [(5.0, 4.1 - i * 0.55) for i in range(8)]
ra = [(8.5, 2.2)]
for a in vao:
    for h in an:
        ax.plot([a[0], h[0]], [a[1], h[1]], color=VIEN, lw=1, zorder=1)
for h in an:
    ax.plot([h[0], ra[0][0]], [h[1], ra[0][1]], color=VIEN, lw=1, zorder=1)
for (x_, y_), m, r in [(p, XANH_NHAT, .32) for p in vao] + [(p, XANH_MO, .22) for p in an] + [(p, TEAL, .36) for p in ra]:
    ax.add_patch(Circle((x_, y_), r, color=m, ec=NAVY, lw=1.4, zorder=3))
ax.text(1.5, -0.9, "Lớp vào\n2 cột", ha="center", fontsize=11.5, color=NAVY, fontweight="bold")
ax.text(5.0, -0.9, "Lớp ẩn\n8 nơ-ron (ReLU)", ha="center", fontsize=11.5, color=NAVY, fontweight="bold")
ax.text(8.5, -0.9, "Lớp ra\n1 nơ-ron (sigmoid)", ha="center", fontsize=11.5, color=NAVY, fontweight="bold")
SO["tham_so"] = 2 * 8 + 8 + 8 * 1 + 1
ax.text(9.7, 3.9, "%d tham số\n= 2×8 + 8\n+ 8×1 + 1" % SO["tham_so"], fontsize=10.5, color=XAM, ha="center")
tieu_de(ax, "Mạng nơ-ron nhiều lớp: mỗi đường nối là một trọng số máy phải học")
luu(fig, BAI, "Mang nhieu lop")

# ==================================================================== 3 ranh gioi theo so no-ron (make_moons, minh hoa)
Xm, ym = make_moons(n_samples=400, noise=0.2, random_state=0)
Xm_tr, Xm_te, ym_tr, ym_te = train_test_split(Xm, ym, test_size=0.3, random_state=0)
MO = [("Logistic — 0 lớp ẩn", LogisticRegression()),
      ("Mạng 4 nơ-ron ẩn", MLPClassifier((4,), max_iter=5000, random_state=0)),
      ("Mạng 32 nơ-ron ẩn", MLPClassifier((32,), max_iter=5000, random_state=0))]
gx, gy = np.meshgrid(np.linspace(-1.6, 2.6, 220), np.linspace(-1.2, 1.7, 160))
fig, axs = plt.subplots(1, 3, figsize=(13, 3.9), sharey=True)
SO["moons"] = []
for ax, (ten, m) in zip(axs, MO):
    m.fit(Xm_tr, ym_tr)
    zz = m.predict_proba(np.c_[gx.ravel(), gy.ravel()])[:, 1].reshape(gx.shape)
    ax.contourf(gx, gy, zz, levels=[0, .5, 1], colors=["#FEF3C7", "#DBEAFE"], alpha=.9)
    ax.contour(gx, gy, zz, levels=[.5], colors=[NAVY], linewidths=2)
    ax.scatter(Xm_te[:, 0], Xm_te[:, 1], c=[XANH if v else VANG for v in ym_te], s=16, edgecolor="white", lw=.4)
    acc_ = 100 * m.score(Xm_te, ym_te)
    SO["moons"].append({"ten": ten, "acc": round(float(acc_), 1)})
    ax.set_title("%s\nđúng %s trên dữ liệu thử" % (ten, vn(acc_) + "%"), fontsize=11.5, color=NAVY, fontweight="bold")
    ax.set_xticks([]); ax.set_yticks([])
fig.suptitle("Hai nhóm hình trăng khuyết (số liệu minh hoạ) — đủ nơ-ron ẩn thì ranh giới mới cong theo dữ liệu", fontsize=12.5,
             fontweight="bold", color=NAVY)
fig.tight_layout()
luu(fig, BAI, "Ranh gioi theo so no ron")

# ==================================================================== 4 PyTorch: duong loss khi huan luyen
import torch
from torch import nn
torch.manual_seed(0)
mang = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))
ham_loss = nn.BCEWithLogitsLoss()
toi_uu = torch.optim.Adam(mang.parameters(), lr=0.01)
Xt, yt = torch.tensor(Xtr_s), torch.tensor(ytr, dtype=torch.float32).unsqueeze(1)
Xv, yv = torch.tensor(Xte_s), torch.tensor(yte, dtype=torch.float32).unsqueeze(1)
EP = 300
loss_tr, loss_te = [], []
for ep in range(EP):
    toi_uu.zero_grad()                       # 1. xoa do doc cu
    loss = ham_loss(mang(Xt), yt)            # 2. doan va tinh sai so (loss)
    loss.backward()                          # 3. lan truyen nguoc: tinh do doc cho moi trong so
    toi_uu.step()                            # 4. buoc xuong doc (gradient descent — Bai 6)
    with torch.no_grad():
        loss_tr.append(float(loss))
        loss_te.append(float(ham_loss(mang(Xv), yv)))
with torch.no_grad():
    acc_torch = 100 * float(((mang(Xv) > 0).float() == yv).float().mean())
MOC_EP = [0, 5, 10, 20, 40, 80, 150, 299]
SO["torch"] = {"acc": round(acc_torch, 1), "ep": [e + 1 for e in MOC_EP],
               "loss_tr": [round(loss_tr[e], 3) for e in MOC_EP], "loss_te": [round(loss_te[e], 3) for e in MOC_EP]}
fig, ax = plt.subplots(figsize=(9.6, 4.2))
ax.plot(range(1, EP + 1), loss_tr, color=XANH, lw=2.4, label="Dữ liệu đã học (train)")
ax.plot(range(1, EP + 1), loss_te, color=VANG, lw=2.4, ls="--", label="Dữ liệu chưa thấy (test)")
ax.set_xlabel("Epoch (số lần máy xem hết tập huấn luyện)")
ax.set_ylabel("Loss (sai số)")
ax.legend()
tieu_de(ax, "PyTorch huấn luyện mạng 2 – 8 – 1: loss giảm dần qua từng epoch")
luu(fig, BAI, "Duong loss khi huan luyen")

# ==================================================================== 4b bon learning rate (giong thu thach 2 cua cap)
def hoc_torch(lr_, ep_=300):
    torch.manual_seed(0)
    m_ = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))
    op_ = torch.optim.Adam(m_.parameters(), lr=lr_)
    ls_ = []
    for _ in range(ep_):
        op_.zero_grad()
        l_ = ham_loss(m_(Xt), yt)
        l_.backward()
        op_.step()
        ls_.append(float(l_))
    with torch.no_grad():
        a_ = 100 * float(((m_(Xv) > 0).float() == yv).float().mean())
    return ls_, a_


SO["lr"] = []
for lr_ in [0.001, 0.01, 0.1, 1.0]:
    ls_, a_ = hoc_torch(lr_)
    SO["lr"].append({"lr": lr_, "loss_cuoi": round(ls_[-1], 3), "loss_max_sau_10": round(max(ls_[10:]), 3),
                     "acc": round(a_, 1)})
print("learning rate:", SO["lr"])

# ==================================================================== 5 ba thu vien, cung mot model 2 - 8 - 1
mlp = MLPClassifier((8,), activation="relu", solver="adam", learning_rate_init=0.01, max_iter=300,
                    random_state=0).fit(Xtr_s, ytr)
acc_sk = 100 * mlp.score(Xte_s, yte)
import tensorflow as tf
import keras
keras.utils.set_random_seed(0)
km = keras.Sequential([keras.Input(shape=(2,)), keras.layers.Dense(8, activation="relu"),
                       keras.layers.Dense(1, activation="sigmoid")])
km.compile(optimizer=keras.optimizers.Adam(0.01), loss="binary_crossentropy", metrics=["accuracy"])
km.fit(Xtr_s, ytr, epochs=300, batch_size=len(Xtr_s), verbose=0)
acc_tf = 100 * float(km.evaluate(Xte_s, yte, verbose=0)[1])
SO["ba_thu_vien"] = {"scikit-learn": round(float(acc_sk), 1), "PyTorch": round(acc_torch, 1),
                     "TensorFlow": round(acc_tf, 1)}
SO["phien_ban"] = {"torch": torch.__version__.split("+")[0], "tensorflow": tf.__version__, "keras": keras.__version__}
ten5 = ["Luôn đoán nhãn\nnhiều nhất", "Logistic\n(Bài 16)", "Mạng nơ-ron\nscikit-learn", "Mạng nơ-ron\nPyTorch",
        "Mạng nơ-ron\nTensorFlow"]
gt5 = [SO["luoi"], SO["acc_lg"], acc_sk, acc_torch, acc_tf]
fig, ax = plt.subplots(figsize=(10.4, 4.3))
bars = ax.bar(ten5, gt5, color=[XAM, XANH_MO, XANH, XANH, XANH], width=.6)
for bb, v in zip(bars, gt5):
    ax.text(bb.get_x() + bb.get_width() / 2, v + 1, vn(v) + "%", ha="center", fontsize=12, fontweight="bold",
            color=NAVY)
ax.set_ylim(0, 105)
ax.set_ylabel("Đúng trên %d bạn kiểm tra (%%)" % len(yte))
tieu_de(ax, "Cùng một mạng 2 – 8 – 1, ba thư viện — trên bảng nhỏ, không hơn logistic bao nhiêu")
luu(fig, BAI, "Ba thu vien cung mot model")

# ==================================================================== 5b so no-ron an (giong thu thach 1 cua cap)
SO["mlp_an"] = []
for h_ in [1, 2, 8, 32, 128]:
    m_ = MLPClassifier((h_,), learning_rate_init=0.01, max_iter=500, random_state=0).fit(Xtr_s, ytr)
    SO["mlp_an"].append({"an": h_, "tr": round(100 * m_.score(Xtr_s, ytr), 1), "te": round(100 * m_.score(Xte_s, yte), 1)})
print("so no-ron an:", SO["mlp_an"])

# ==================================================================== 6 chu so viet tay 8 x 8 (digits)
dg = load_digits()
Xd_tr, Xd_te, yd_tr, yd_te = train_test_split(dg.data / 16.0, dg.target, test_size=0.25, random_state=0,
                                              stratify=dg.target)
mlp_d = MLPClassifier((64,), max_iter=500, random_state=0).fit(Xd_tr, yd_tr)
lg_d = LogisticRegression(max_iter=2000).fit(Xd_tr, yd_tr)
SO["chu_so"] = {"n": len(dg.data), "n_test": len(yd_te), "mlp": round(100 * mlp_d.score(Xd_te, yd_te), 1),
                "logistic": round(100 * lg_d.score(Xd_te, yd_te), 1), "diem_anh": 64}
du_d = mlp_d.predict(Xd_te)
sai_d = np.flatnonzero(du_d != yd_te)
chon = list(range(14)) + list(sai_d[:2])
fig, axs = plt.subplots(2, 8, figsize=(11, 3.4))
for ax, i in zip(axs.ravel(), chon):
    ax.imshow(Xd_te[i].reshape(8, 8), cmap="Greys")
    ax.set_xticks([]); ax.set_yticks([])
    dung = du_d[i] == yd_te[i]
    ax.set_title("đoán %d%s" % (du_d[i], "" if dung else " (thật %d)" % yd_te[i]), fontsize=10,
                 color=NAVY if dung else DO, fontweight="bold")
fig.suptitle("Ảnh chữ số 8 × 8 điểm ảnh: mạng nơ-ron đúng %s trên %d ảnh kiểm tra (hai ảnh cuối là ảnh đoán sai)"
             % (vn(SO["chu_so"]["mlp"]) + "%", len(yd_te)), fontsize=12, fontweight="bold", color=NAVY)
fig.tight_layout()
luu(fig, BAI, "Chu so viet tay")

# ==================================================================== 7 mang 3 - 2 - 1 chua noi (ClassPoint VE TREN SLIDE)
fig, ax = plt.subplots(figsize=(9.6, 4.4))
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(-0.9, 4.4)
for x_, ys_, m_, ten_ in [(1.6, [3.4, 2.0, 0.6], XANH_NHAT, "Lớp vào (3)"), (5.0, [2.7, 1.3], XANH_MO, "Lớp ẩn (2)"),
                          (8.4, [2.0], TEAL, "Lớp ra (1)")]:
    for y_ in ys_:
        ax.add_patch(Circle((x_, y_), 0.38, color=m_, ec=NAVY, lw=1.6))
    ax.text(x_, -0.75, ten_, ha="center", fontsize=12.5, fontweight="bold", color=NAVY)
tieu_de(ax, "Mạng 3 – 2 – 1")
luu(fig, BAI, "Mang de ve")

# ==================================================================== (web) khoi no-ron: du lieu da dua ve 0 - 1
SO["no_ron"] = {"x": Xtr_s[:, 0].round(3).tolist(), "y": Xtr_s[:, 1].round(3).tolist(), "nhan": ytr.tolist()}
json.dump(SO, open(os.path.join(HERE, "so_lieu.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("SO LIEU BAI 29:", {k: v for k, v in SO.items() if k not in ("no_ron",)})
