# -*- coding: utf-8 -*-
"""Notebook THU THACH CAP DOI Bai 29 (moi, 27/09/2026) — Mang no-ron: scikit-learn, PyTorch, TensorFlow. 15 phut.

  CO BAN:  1. scikit-learn MLPClassifier: doi so no-ron an (1, 8, 128), so voi logistic — cap tu viet vong lap
           2. PyTorch: vong huan luyen 4 dong (cap tu viet loss.backward()), thu 4 learning rate
  NANG CAO: cung mang bang Keras (TensorFlow) · trang khuyet: 4 va 32 no-ron an
Chay thu bang kernel py_dl (scikit-learn + PyTorch + TensorFlow — giong Colab). Moi so trong dap an doc tu so_lieu.json.
"""
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
from lib_notebook import SoTay, tao_hai_ban, chay_thu
from lib_slide import doc_so_lieu, vn

S = doc_so_lieu(HERE)
csv = open(os.path.join(BAI, "Colab", "khoi10_hocky2.csv"), encoding="utf-8").read()
P = lambda x: vn(x) + "%"
AN = {x["an"]: x for x in S["mlp_an"]}
LR = {x["lr"]: x for x in S["lr"]}
MO0, MO4, MO32 = [m["acc"] for m in S["moons"]]

nb = SoTay(29, "Thử thách cặp đôi — Mạng nơ-ron: scikit-learn, PyTorch, TensorFlow",
           "Mạng nơ-ron là gì — và vì sao cả thế giới AI dùng nó?",
           du_lieu={"khoi10_hocky2.csv": csv}, loai="khong", cap=True)


def noi_dung(nb):
    nb.mo_dau(["Lý thuyết con đã đọc trên web. Giờ **hai bạn một máy** tự huấn luyện mạng nơ-ron trên bảng khối 10 "
               "(%d học sinh, dữ liệu mô phỏng) bằng **scikit-learn** và **PyTorch** — rồi, nếu xong sớm, bằng "
               "**TensorFlow / Keras**. Colab có sẵn cả ba thư viện, không cần cài." % S["n"],
               "",
               "**Cách làm cặp:** một bạn gõ, một bạn đọc thẻ nhiệm vụ. Sang thử thách 2 thì đổi vai. **Hai tầng:** mọi "
               "cặp làm Cơ bản; cặp xong sớm làm Nâng cao."],
              [("0", "Điền tên, lớp của cả hai bạn; nạp bảng, chia, đưa về 0 – 1"),
               ("1", "Cơ bản — scikit-learn: bao nhiêu nơ-ron ẩn là đủ?"),
               ("2", "Cơ bản — PyTorch: vòng huấn luyện và learning rate"),
               ("3", "Nâng cao — Keras (TensorFlow) · hai nhóm trăng khuyết"),
               ("Cuối", "Ba câu chia sẻ · Nhật ký AI")])
    nb.quy_tac_gemini()
    nb.phan0(['# O 4 - nap du lieu, chia train / test, dua ve 0 - 1 (giong Bai 13, 16)',
              'import numpy as np',
              'import pandas as pd',
              'from sklearn.model_selection import train_test_split',
              'from sklearn.preprocessing import MinMaxScaler',
              'from sklearn.linear_model import LogisticRegression',
              'df = pd.read_csv("khoi10_hocky2.csv")',
              'X = df[["StudyHours", "PhutMangXH"]].values.astype("float32")',
              'y = (df["Result"] == "Pass").astype(int).values      # Dat = 1, Chua dat = 0',
              'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)',
              'sc = MinMaxScaler().fit(X_train)',
              'X_train_s = sc.transform(X_train).astype("float32")',
              'X_test_s = sc.transform(X_test).astype("float32")',
              'lg = LogisticRegression().fit(X_train_s, y_train)',
              'print("Logistic (Bai 16): %.1f%%" % (lg.score(X_test_s, y_test) * 100))'])
    nb.vi_sao("Mạng nơ-ron cũng nhạy với **thang đo** như KNN (Bài 13): cột phút mạng (hàng trăm) sẽ lấn át cột giờ học "
              "nếu không đưa về 0 – 1. Chuẩn bị dữ liệu vẫn là bước bắt buộc, dù model hiện đại tới đâu.")

    # ------------------------------------------------------------ 1
    nb.phan("1", "Cơ bản — scikit-learn: bao nhiêu nơ-ron ẩn là đủ?", 6,
            "Mạng càng nhiều nơ-ron ẩn thì càng đúng? Cặp tự kiểm tra trên bảng khối 10.")
    nb.the_nhiem_vu(
        "huấn luyện mạng nơ-ron bằng scikit-learn và so sánh với model cổ điển.",
        ["Ở ô 5, **tự viết** vòng lặp thử số nơ-ron ẩn 1, 8, 128 (gợi ý lệnh bên dưới).",
         "Với mỗi mạng, in độ chính xác trên tập huấn luyện và tập kiểm tra.",
         "So với logistic ở ô 4, trả lời câu a, b."],
        goi_y_lenh=[("MLPClassifier(hidden_layer_sizes=(8,), learning_rate_init=0.01, max_iter=500, random_state=0)",
                     "mạng 1 lớp ẩn 8 nơ-ron"),
                    ("mang.fit(X_train_s, y_train)", "huấn luyện"),
                    ("mang.score(X_test_s, y_test)", "độ chính xác trên tập kiểm tra")],
        dat_khi="in được 3 dòng (1, 8, 128 nơ-ron) và so được với logistic.")
    if nb.dap_an:
        nb.code('# O 5 - CAP TU VIET (ban giao vien)',
                'from sklearn.neural_network import MLPClassifier',
                'for an in [1, 8, 128]:',
                '    mang = MLPClassifier(hidden_layer_sizes=(an,), learning_rate_init=0.01, max_iter=500, random_state=0)',
                '    mang.fit(X_train_s, y_train)',
                '    print("%3d no-ron an: train %.1f%%, test %.1f%%" % (an, mang.score(X_train_s, y_train) * 100,',
                '                                                         mang.score(X_test_s, y_test) * 100))')
    else:
        nb.code('# O 5 - CAP TU VIET: vong lap thu so no-ron an',
                'from sklearn.neural_network import MLPClassifier',
                'for an in [1, 8, 128]:',
                '    mang = ...',
                '    ...',
                '    print("%3d no-ron an: train %.1f%%, test %.1f%%" % (an, ..., ...))')
    nb.vi_sao("Thử nhiều kích cỡ model rồi chọn bằng **dữ liệu chưa thấy** là bước **chỉnh model**. Model to hơn không "
              "tự động tốt hơn — nó chỉ có thêm khả năng, và cần dữ liệu đủ phức tạp để dùng khả năng đó.")
    nb.hoi_gemini("MLPClassifier(hidden_layer_sizes=(8,)) nghĩa là mạng có mấy lớp ẩn, mỗi lớp mấy nơ-ron?",
                  "Vì sao mạng nơ-ron trên bảng 2 cột này không hơn hồi quy logistic?")
    nb.tra_loi("1",
               "Thêm nơ-ron ẩn từ 1 lên 128 thì độ chính xác trên tập kiểm tra đổi thế nào? So với logistic?",
               "Vì sao với bảng này, mạng lớn không giúp gì thêm? (Gợi ý: nhìn lại biểu đồ phân tán Bài 12 — hai nhóm "
               "tách được bằng một đường gần như thẳng.)")
    nb.chi_dap_an("a) 1 nơ-ron: %s · 8 nơ-ron: %s · 128 nơ-ron: %s trên tập kiểm tra — logistic %s. Gần như bằng nhau. "
                  "b) Hai nhóm Đạt / Chưa đạt tách được bằng một đường gần thẳng, nên model đơn giản đã đủ; mạng lớn "
                  "không có gì thêm để học."
                  % (P(AN[1]["te"]), P(AN[8]["te"]), P(AN[128]["te"]), P(S["acc_lg"])))

    # ------------------------------------------------------------ 2
    nb.phan("2", "Cơ bản — PyTorch: vòng huấn luyện và learning rate", 7,
            "PyTorch để con tự viết vòng huấn luyện — thấy rõ máy học từng bước như Bài 6.")
    nb.the_nhiem_vu(
        "đọc và chạy một vòng huấn luyện PyTorch, thấy vai trò của learning rate.",
        ["Ô 6 đã dựng sẵn mạng 2 – 8 – 1. Ở ô 7, vòng huấn luyện còn thiếu **một dòng**: dòng lan truyền ngược. "
         "Cặp tự điền.",
         "Chạy với learning rate 0.01, xem hình loss.",
         "Đổi lr lần lượt 0.001, 0.1, 1.0 (sửa ở dòng đầu ô 7), ghi kết quả vào bảng bên dưới."],
        goi_y_lenh=[("loss.backward()", "lan truyền ngược: tính độ dốc cho mọi trọng số"),
                    ("lr = 0.001", "đổi learning rate")],
        dat_khi="vòng huấn luyện chạy được, bảng 4 learning rate có đủ số.")
    nb.code('# O 6 - mang 2 - 8 - 1 bang PyTorch (da viet san)',
            'import torch',
            'from torch import nn',
            'import matplotlib.pyplot as plt',
            'Xt, yt = torch.tensor(X_train_s), torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)',
            'Xv, yv = torch.tensor(X_test_s), torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)',
            'ham_loss = nn.BCEWithLogitsLoss()')
    vong = ['lr = 0.01                                   # CAP DOI O DAY: 0.001, 0.01, 0.1, 1.0',
            'torch.manual_seed(0)',
            'mang = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))',
            'toi_uu = torch.optim.Adam(mang.parameters(), lr=lr)',
            'cac_loss = []',
            'for epoch in range(300):',
            '    toi_uu.zero_grad()                      # 1. xoa do doc cu',
            '    loss = ham_loss(mang(Xt), yt)           # 2. doan va tinh loss']
    sau = ['    toi_uu.step()                           # 4. buoc xuong doc',
           '    cac_loss.append(loss.item())',
           'with torch.no_grad():',
           '    dung = ((mang(Xv) > 0).float() == yv).float().mean().item() * 100',
           'print("lr = %g | loss cuoi %.3f | dung %.1f%% tren tap kiem tra" % (lr, cac_loss[-1], dung))',
           'plt.plot(cac_loss)',
           'plt.xlabel("Epoch"); plt.ylabel("Loss"); plt.title("Loss khi huan luyen, lr = %g" % lr)',
           'plt.show()']
    if nb.dap_an:
        nb.code('# O 7 - CAP TU VIET (ban giao vien)', *vong,
                '    loss.backward()                         # 3. lan truyen nguoc', *sau)
    else:
        nb.code('# O 7 - CAP TU VIET dong so 3', *vong,
                '    ...                                     # 3. CAP TU VIET: lan truyen nguoc', *sau)
    nb.md("### Bảng của cặp — nhấn đúp để điền", "",
          "| learning rate | Loss cuối | Đúng trên tập kiểm tra | Nhận xét |", "|---|---|---|---|",
          "| 0.001 | | | |", "| 0.01 | | | |", "| 0.1 | | | |", "| 1.0 | | | |")
    nb.vi_sao("Đây là **huấn luyện** đúng nghĩa: đoán → tính loss → lan truyền ngược → bước xuống dốc, lặp 300 epoch. "
              "Learning rate là **siêu tham số** con người chọn (như bước nhảy η ở Bài 6): quá nhỏ thì học quá chậm.")
    nb.hoi_gemini("Giải thích từng dòng trong vòng for của ô 7: zero_grad, loss, backward, step.",
                  "Vì sao phải gọi toi_uu.zero_grad() ở đầu mỗi epoch?")
    nb.tra_loi("2",
               "Learning rate nào học quá chậm trong 300 epoch? Con thấy điều đó trên hình loss thế nào?",
               "Bài 6 con chỉ có một hệ số a. Mạng này có bao nhiêu tham số mà máy phải chỉnh cùng lúc?")
    nb.chi_dap_an("a) lr 0.001: loss cuối %s, đúng %s — loss mới giảm được một chút, 300 epoch chưa đủ. 0.01: %s · 0.1: "
                  "%s · 1.0: %s. Với Adam, lr lớn trên bài nhỏ này vẫn hội tụ. b) %d tham số (2×8 + 8 + 8×1 + 1)."
                  % (vn(LR[0.001]["loss_cuoi"], 3), P(LR[0.001]["acc"]), P(LR[0.01]["acc"]), P(LR[0.1]["acc"]),
                     P(LR[1.0]["acc"]), S["tham_so"]))

    # ------------------------------------------------------------ 3 nang cao
    nb.phan("3", "Nâng cao — dành cho cặp xong sớm", 5,
            "Không bắt buộc. Viết cùng mạng bằng thư viện thứ ba, và xem khi nào lớp ẩn thật sự giúp.")
    nb.the_nhiem_vu(
        "đọc cùng một mạng viết bằng TensorFlow / Keras và so kết quả với PyTorch.",
        ["Chạy ô 8: mạng 2 – 8 – 1 bằng Keras, 300 epoch.",
         "So độ chính xác với PyTorch ở ô 7 (lr = 0.01). Dòng Keras nào ứng với dòng PyTorch nào?"],
        goi_y_lenh=[("keras.layers.Dense(8, activation=\"relu\")", "lớp ẩn 8 nơ-ron ReLU")],
        dat_khi="chỉ ra được dòng tương ứng trong hai thư viện.")
    nb.code('# O 8 - NANG CAO 1: cung mang bang Keras (TensorFlow)',
            'import keras',
            'keras.utils.set_random_seed(0)',
            'km = keras.Sequential([keras.Input(shape=(2,)),',
            '                       keras.layers.Dense(8, activation="relu"),',
            '                       keras.layers.Dense(1, activation="sigmoid")])',
            'km.compile(optimizer=keras.optimizers.Adam(0.01), loss="binary_crossentropy", metrics=["accuracy"])',
            'km.fit(X_train_s, y_train, epochs=300, batch_size=len(X_train_s), verbose=0)',
            'print("Keras: dung %.1f%%" % (km.evaluate(X_test_s, y_test, verbose=0)[1] * 100))')
    nb.the_nhiem_vu(
        "thấy khi nào lớp ẩn thật sự giúp: dữ liệu có ranh giới cong.",
        ["Chạy ô 9: hai nhóm trăng khuyết (số liệu minh hoạ), logistic và mạng 4, 32 nơ-ron ẩn.",
         "Mạng nào hơn logistic rõ rệt? Vì sao ở bảng khối 10 lại không thấy điều đó?"],
        dat_khi="giải thích được bằng hình dạng ranh giới.")
    nb.code('# O 9 - NANG CAO 2: hai nhom trang khuyet',
            'from sklearn.datasets import make_moons',
            'from sklearn.neural_network import MLPClassifier',
            'Xm, ym = make_moons(n_samples=400, noise=0.2, random_state=0)',
            'a, b, c, d = train_test_split(Xm, ym, test_size=0.3, random_state=0)',
            'print("Logistic      : %.1f%%" % (LogisticRegression().fit(a, c).score(b, d) * 100))',
            'for an in [4, 32]:',
            '    m = MLPClassifier((an,), max_iter=5000, random_state=0).fit(a, c)',
            '    print("%2d no-ron an  : %.1f%%" % (an, m.score(b, d) * 100))')
    nb.chi_dap_an("Keras đúng %s — bằng PyTorch (%s): cùng mạng, cùng thuật toán Adam. Dense(8, relu) ứng với "
                  "nn.Linear(2, 8) + nn.ReLU(). Trăng khuyết: logistic %s, 4 nơ-ron %s, 32 nơ-ron %s — lớp ẩn đủ lớn "
                  "mới vẽ được ranh giới cong; bảng khối 10 thì ranh giới gần thẳng nên không cần."
                  % (P(S["ba_thu_vien"]["TensorFlow"]), P(S["ba_thu_vien"]["PyTorch"]), P(MO0), P(MO4), P(MO32)))

    nb.md("---", "## Ba câu để chia sẻ trước lớp", "",
          "1. **Một con số:** mạng nơ-ron của cặp đúng …, logistic đúng …",
          "2. **Một so sánh:** learning rate … học chậm nhất vì …",
          "3. **Một lời khuyên:** trước khi dùng mạng nơ-ron cho một bài toán, nên hỏi…")
    nb.nhat_ky_ai()
    nb.ket({}, ["No-ron: nhan trong so, cong b, qua ham kich hoat; mang = nhieu lop no-ron.",
                "Huan luyen: doan -> loss -> backward -> step, lap nhieu epoch.",
                "scikit-learn, PyTorch, TensorFlow: cung y tuong, khac cach viet.",
                "Bang nho, ranh gioi gan thang: model co dien du; anh, am thanh, du lieu lon: mang no-ron."],
           "Bài 30 — Dự báo theo thời gian (LSTM viết bằng PyTorch).")


for f in glob.glob(os.path.join(BAI, "Colab", "*.ipynb")):
    if "HinhVaSoLieu" not in f:
        os.remove(f)
ban = tao_hai_ban(nb, noi_dung, BAI, "Bai29_ThuThachCap")
chay_thu(ban["DapAn"], phai_mo_khoa=False)
