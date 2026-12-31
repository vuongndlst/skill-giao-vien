# -*- coding: utf-8 -*-
"""README + NGUON_ANH Bai 29 (moi, 27/09/2026) — Mang no-ron: tu scikit-learn den PyTorch va TensorFlow."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
from lib_readme import viet_readme
from lib_nguon import viet_nguon
from lib_slide import doc_so_lieu, vn

S = doc_so_lieu(HERE)
P = lambda x: vn(x) + "%"
B3, TH, CS, PB = S["ba_thu_vien"], S["torch"], S["chu_so"], S["phien_ban"]
MO0, MO4, MO32 = [m["acc"] for m in S["moons"]]
LR = {x["lr"]: x for x in S["lr"]}

viet_nguon(BAI, "Bài 29 — Mạng nơ-ron: từ scikit-learn đến PyTorch và TensorFlow", tu_ve={
    "Mot no ron": "Sơ đồ một nơ-ron, trọng số thật của LogisticRegression trên bảng khối 10 (mô phỏng)",
    "Mang nhieu lop": "Sơ đồ mạng 2 – 8 – 1 và số tham số (%d)" % S["tham_so"],
    "Ranh gioi theo so no ron": "make_moons 400 điểm (số liệu minh hoạ): logistic %s · 4 nơ-ron %s · 32 nơ-ron %s"
                                % (P(MO0), P(MO4), P(MO32)),
    "Duong loss khi huan luyen": "PyTorch %s, mạng 2 – 8 – 1, Adam 0,01, %d epoch — loss train / test" % (PB["torch"],
                                                                                                   TH["ep"][-1]),
    "Ba thu vien cung mot model": "scikit-learn · PyTorch · TensorFlow %s (Keras %s) cùng mạng 2 – 8 – 1, so logistic "
                                  "và mốc" % (PB["tensorflow"], PB["keras"]),
    "Chu so viet tay": "load_digits của scikit-learn (1 797 ảnh 8 × 8, UCI Optical Recognition of Handwritten Digits)",
    "Mang de ve": "Mạng 3 – 2 – 1 chưa nối — ClassPoint 3 (vẽ trên slide)"},
    them={"Kahoot minh hoa": "Ảnh thầy chèn khi sửa tay slide Kahoot Bài 5 — ghi chú gốc: “This Photo by Unknown Author "
                             "is licensed under CC BY-SA”"})
viet_readme(
    BAI, "BÀI 29 — MẠNG NƠ-RON: TỪ SCIKIT-LEARN ĐẾN PYTORCH VÀ TENSORFLOW",
    "Module 14 · Deep Learning and Deployment · 80 phút (hoạt động ≈ 60 phút) · Khối 10",
    ["**Bài mới (thầy duyệt 27/09/2026):** giới thiệu mạng nơ-ron và hai thư viện Deep Learning PyTorch, TensorFlow "
     "bên cạnh scikit-learn. Mọi con số chạy thật trong môi trường giống Colab (scikit-learn, PyTorch %s, TensorFlow %s)."
     % (PB["torch"], PB["tensorflow"]), "",
     "**Câu hỏi cả buổi:** mạng nơ-ron là gì — và vì sao cả thế giới AI dùng nó?  ",
     "**Câu chốt:** Deep Learning mạnh khi dữ liệu lớn và phức tạp — không phải lúc nào cũng cần.", "",
     "**Tự thử trên web:** một nơ-ron — kéo w₁, w₂, b và thấy đường ranh giới, số bạn đoán đúng; loss qua từng epoch "
     "(PyTorch chạy thật).", "",
     "**Điều trung thực của bài:** trên bảng khối 10 (2 cột), mạng nơ-ron đúng %s — chỉ hơn logistic (%s) một bạn; "
     "ảnh chữ số 8 × 8 thì logistic cũng đạt %s. Web nói rõ: lợi thế của Deep Learning lộ ra khi dữ liệu lớn, phức tạp "
     "(ảnh thật, âm thanh, văn bản)." % (P(B3["PyTorch"]), P(S["acc_lg"]), P(CS["logistic"])), "",
     "**Gemini trong Colab:** quy tắc ở đầu notebook, khối “Hỏi Gemini” và “Vì sao bước này?”, Nhật ký AI ở cuối."],
    [("0 – 5", "**Hook: máy đọc chữ số viết tay**", "1 – 3", "Quan sát. ClassPoint 1 (trắc nghiệm, đoán trước)"),
     ("5 – 7", "Mục tiêu · tiến trình", "4 – 5", "Mở Canvas → Bài 29"),
     ("7 – 29", "**Tự học trên web**", "6", "5 chặng + checkpoint cuối, tải chứng chỉ"),
     ("29 – 44", "**Thử thách cặp đôi (Colab)**", "7", "MLPClassifier: số nơ-ron ẩn; PyTorch: vòng huấn luyện, "
                                                       "learning rate"),
     ("44 – 48", "Chia sẻ của 2–3 cặp", "8", "Thêm nơ-ron có luôn tốt hơn? lr nào học chậm?"),
     ("48 – 51", "**Kết quả tham khảo**", "9 – 10", "Ba thư viện; đường loss"),
     ("51 – 58", "Chốt · ClassPoint ôn · ghi bài", "11 – 18", "ClassPoint 2 – 6 (Điền chỗ trống, Vẽ trên slide, "
                                                               "trắc nghiệm đọc hình, Trả lời ngắn, trắc nghiệm)"),
     ("58 – 64", "Kahoot · dặn dò", "19 – 20", "15 câu")],
    so_lieu=[("Bảng khối 10 (mô phỏng)", "%d bạn; huấn luyện %d, kiểm tra %d" % (S["n"], S["n_train"], S["n_test"])),
             ("Một nơ-ron (logistic)", "w₁ = %s, w₂ = %s, b = %s; đúng %s" % (vn(S["w1"], 2), vn(S["w2"], 2),
                                                                              vn(S["b"], 2), P(S["acc_lg"]))),
             ("Mạng 2 – 8 – 1", "%d tham số; scikit-learn %s · PyTorch %s · TensorFlow %s; mốc %s"
              % (S["tham_so"], P(B3["scikit-learn"]), P(B3["PyTorch"]), P(B3["TensorFlow"]), P(S["luoi"]))),
             ("Learning rate (PyTorch, 300 epoch)", " · ".join("%s → %s" % (vn(k, 3).rstrip("0").rstrip(","), P(v["acc"]))
                                                              for k, v in LR.items())),
             ("Trăng khuyết (minh hoạ)", "logistic %s · 4 nơ-ron %s · 32 nơ-ron %s" % (P(MO0), P(MO4), P(MO32))),
             ("Chữ số 8 × 8", "mạng nơ-ron %s · logistic %s trên %d ảnh" % (P(CS["mlp"]), P(CS["logistic"]),
                                                                           CS["n_test"]))],
    chuan_bi=["**Trước giờ:** đưa link `_Web/bai29/` và link notebook `Bai29_ThuThachCap_HocSinh` lên Canvas (mục Bài 29). "
              "Import quiz và Kahoot.", "",
              "**Colab:** scikit-learn, PyTorch, TensorFlow đều có sẵn — không cần cài. Lần đầu `import tensorflow` mất "
              "khoảng 10 – 20 giây.", "",
              "**Máy thầy (chạy lại số liệu):** kernel `py_dl` là môi trường riêng Python 3.12 (`%TEMP%\\venv_dl`: "
              "scikit-learn, PyTorch CPU, TensorFlow) — không đụng Python chính. `chay_hinh.py` và `chay_thu` tự chọn "
              "kernel này khi thấy `import tensorflow` / `import keras`.", "",
              "**ClassPoint:** câu 2 Fill in the blank (đáp án: 1), câu 3 Slide Drawing (nối mạng 3 – 2 – 1, 11 tham "
              "số), câu 5 Short Answer (ảnh khuôn mặt: lý do + điều cần cân nhắc); câu 1, 4, 6 trắc nghiệm."])
