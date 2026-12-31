# -*- coding: utf-8 -*-
"""Trang web bai hoc Bai 29 (moi, 27/09/2026) — Mang no-ron: tu scikit-learn den PyTorch va TensorFlow.
Khung su pham Bai 5. Moi con so doc tu so_lieu.json (hinh_notebook.py chay that, kernel py_dl).
Nguon doi chieu: Google ML Crash Course (Neural networks), tai lieu chinh thuc scikit-learn (MLPClassifier),
PyTorch (Learn the Basics), TensorFlow / Keras (Sequential model), 3Blue1Brown (Neural networks).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
from lib_web import BaiWeb
from lib_slide import doc_so_lieu, vn

S = doc_so_lieu(HERE)
P = lambda x: vn(x) + "%"
v2 = lambda x: vn(x, 2)
VD, TH, B3, CS = S["vd"], S["torch"], S["ba_thu_vien"], S["chu_so"]
MO = {m["ten"]: m["acc"] for m in S["moons"]}
MO0, MO4, MO32 = [m["acc"] for m in S["moons"]]

W = BaiWeb(29, "Mạng nơ-ron: từ scikit-learn đến PyTorch và TensorFlow", "Module 14",
           "Mạng nơ-ron là gì — và vì sao cả thế giới AI dùng nó?",
           ["Các model đã học (KNN, hồi quy, cây, SVM…) làm rất tốt với <b>bảng số nhỏ</b>. Nhưng ảnh, giọng nói, văn "
            "bản — thứ mà chatbot hay app nhận diện khuôn mặt xử lý — cần một loại model khác: <b>mạng nơ-ron</b> "
            "(Deep Learning).",
            "Năm chặng: một nơ-ron, mạng nhiều lớp, máy huấn luyện mạng thế nào, cùng một mạng viết bằng ba thư viện "
            "(scikit-learn, PyTorch, TensorFlow), và khi nào thật sự cần Deep Learning. Bảng khối 10 là bảng mô "
            "phỏng.",
            "Con dùng lại: hồi quy logistic và sigmoid (Bài 16), gradient descent (Bài 6), học vẹt và tập kiểm tra "
            "(Bài 12), nhận diện chữ số (Bài 2)."],
           BAI,
           muc_tieu=["Mô tả được một nơ-ron: nhân trọng số, cộng hệ số chặn, qua hàm kích hoạt.",
                     "Nhận ra cấu trúc lớp vào – lớp ẩn – lớp ra và đếm được số tham số của một mạng nhỏ.",
                     "Giải thích được huấn luyện là gradient descent lặp qua nhiều epoch, theo dõi bằng loss.",
                     "Đọc được cùng một mạng viết bằng scikit-learn, PyTorch và TensorFlow / Keras.",
                     "Biết khi nào nên dùng mạng nơ-ron và khi nào model cổ điển là đủ."])

# ============================================================== CHANG 1
c = W.chang("Một nơ-ron nhân tạo", "Một nơ-ron", 4,
            "mô tả được một nơ-ron: nhân trọng số, cộng hệ số chặn, qua hàm kích hoạt.",
            khoi_dong="Ở Bài 16, hồi quy logistic tính z = a·x + b rồi đưa qua sigmoid. Nếu có hai cột đầu vào thì "
                      "sao?")
c.dinh_nghia("Nơ-ron nhân tạo",
             "Nhận vài con số đầu vào, <b>nhân</b> mỗi số với một <b>trọng số</b> (w), <b>cộng</b> lại cùng "
             "<b>hệ số chặn</b> (b), rồi đưa tổng z qua một <b>hàm kích hoạt</b> để cho ra kết quả.",
             "z = w<sub>1</sub>·x<sub>1</sub> + w<sub>2</sub>·x<sub>2</sub> + b &nbsp;→&nbsp; đầu ra = sigmoid(z)")
c.anh("Mot no ron", "Một nơ-ron với trọng số máy đã học trên bảng khối 10")
c.vi_du("tính tay cho một bạn", "Bạn học %s giờ, dùng mạng %d phút. Đưa về 0 – 1: x<sub>1</sub> = %s, x<sub>2</sub> "
        "= %s." % (vn(VD["gio"], 0), VD["phut"], v2(VD["x1"]), v2(VD["x2"])),
        ["Bước", "Tính", "Kết quả"],
        [["1", "w<sub>1</sub>·x<sub>1</sub> + w<sub>2</sub>·x<sub>2</sub> + b = %s × %s + (%s) × %s + (%s)"
          % (v2(S["w1"]), v2(VD["x1"]), v2(S["w2"]), v2(VD["x2"]), v2(S["b"])), "z ≈ <b>%s</b>" % v2(VD["z"])],
         ["2", "sigmoid(z) — đưa z về khoảng 0 – 1", "<b>%s</b>" % P(100 * VD["p"])]],
        ket_luan="Một nơ-ron với hàm sigmoid chính là hồi quy logistic của Bài 16. Mạng nơ-ron ghép rất nhiều nơ-ron "
                 "như vậy lại.", nhan_manh=[1])
NR = S["no_ron"]
c.tuong_tac("no_ron", "tự chỉnh một nơ-ron",
            "Kéo ba thanh trượt. Nơ-ron đoán Đạt khi z &gt; 0 — tức là phía bên kia đường thẳng đậm. Chấm viền đỏ là "
            "bạn bị đoán sai. <b>Thử thách:</b> đạt trên 85% đoán đúng, rồi bấm “Dùng trọng số máy tìm được”.",
            x=NR["x"], y=NR["y"], nhan=NR["nhan"], w0=[1, 1, -1], w_may=[S["w1"], S["w2"], S["b"]],
            vd={"ten": "Bạn học %s giờ, mạng %d phút" % (vn(VD["gio"], 0), VD["phut"]), "x1": VD["x1"], "x2": VD["x2"]},
            nhan_x="Giờ tự học (đã đưa về 0 – 1)", nhan_y="Phút mạng XH (đã đưa về 0 – 1)",
            ghi="%d bạn tập huấn luyện (mô phỏng) — xanh: Đạt, cam: Chưa đạt. Trọng số máy tìm được do "
                "LogisticRegression học trên đúng dữ liệu này." % S["n_train"])
c.loi_hay_gap("Nghĩ trọng số do con người đặt tay — máy tự học trọng số từ dữ liệu.",
              "Nghĩ nơ-ron nhân tạo giống hệt tế bào não — nó chỉ mượn ý tưởng, thực chất là phép nhân và cộng.")
c.tom_tat("Một nơ-ron: nhân trọng số, cộng b, qua hàm kích hoạt. Một nơ-ron sigmoid chính là hồi quy logistic.")
c.doc_them(("Google Machine Learning Crash Course — Neural networks: nodes and hidden layers",
            "https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers",
            "tiếng Anh, có hình tương tác"))
c.cau(
    W.mc("Một nơ-ron có w<sub>1</sub> = 2, w<sub>2</sub> = −1, b = 0,5. Đầu vào x<sub>1</sub> = 1, x<sub>2</sub> = 3. "
         "Tổng z bằng bao nhiêu?", "−0,5", ["5,5", "1,5", "−2,5"],
         "2 × 1 + (−1) × 3 + 0,5 = 2 − 3 + 0,5 = −0,5.",
         goi_y="Nhân từng cặp w với x, cộng lại, rồi cộng thêm b."),
    W.ds("Một nơ-ron dùng hàm sigmoid làm việc giống hồi quy logistic của Bài 16.", True,
         "Cùng công thức: tổng có trọng số rồi qua sigmoid, ra xác suất.",
         goi_y="Nhớ lại Bài 16: z = a·x + b rồi làm gì?"))

# ============================================================== CHANG 2
c = W.chang("Mạng nhiều lớp", "Nhiều lớp", 5,
            "nhận ra lớp vào – lớp ẩn – lớp ra và đếm được số tham số của một mạng nhỏ.",
            khoi_dong="Một đường thẳng không tách được hai nhóm hình trăng khuyết. Ghép nhiều nơ-ron lại thì sao?")
c.dinh_nghia("Mạng nơ-ron nhiều lớp",
             "Các nơ-ron xếp thành <b>lớp</b>: lớp vào nhận dữ liệu, một hay nhiều <b>lớp ẩn</b> biến đổi dữ liệu, "
             "lớp ra cho kết quả. Mỗi nơ-ron nhận đầu ra của lớp trước. Nhiều lớp ẩn gọi là <b>Deep Learning</b> "
             "(học sâu).",
             "Lớp ẩn thường dùng hàm kích hoạt <b>ReLU</b>: giữ số dương, đổi số âm thành 0.")
c.anh("Mang nhieu lop", "Mạng 2 – 8 – 1 của bài: %d tham số (trọng số và hệ số chặn)" % S["tham_so"])
c.vi_du("đếm tham số của mạng 2 – 8 – 1", None, ["Chỗ nối", "Trọng số", "Hệ số chặn"],
        [["Lớp vào (2) → lớp ẩn (8)", "2 × 8 = 16", "8"], ["Lớp ẩn (8) → lớp ra (1)", "8 × 1 = 8", "1"],
         ["Cộng", "24", "9"]],
        ket_luan="Tổng <b>%d</b> tham số máy phải học. Mạng nhận diện ảnh thật có hàng triệu tới hàng tỉ tham số."
                 % S["tham_so"], nhan_manh=[2])
c.anh("Ranh gioi theo so no ron", "Logistic %s · 4 nơ-ron ẩn %s · 32 nơ-ron ẩn %s (số liệu minh hoạ)"
      % (P(MO0), P(MO4), P(MO32)))
c.hop("ml", "Vì sao lớp ẩn giúp ích?",
      "Mỗi nơ-ron ẩn (ReLU) tạo một “đường gấp” nhỏ. Ghép đủ nhiều đường gấp, mạng vẽ được <b>ranh giới cong</b> — "
      "điều hồi quy logistic không làm được. Hình trên: 4 nơ-ron chưa đủ (%s, bằng logistic), 32 nơ-ron thì được %s. "
      "Nhưng nhiều nơ-ron quá mà ít dữ liệu thì dễ <b>học vẹt</b> (Bài 12)." % (P(MO4), P(MO32)))
c.loi_hay_gap("Nghĩ càng nhiều lớp, nhiều nơ-ron càng tốt — thêm nơ-ron cần thêm dữ liệu và dễ học vẹt.",
              "Quên đếm hệ số chặn khi đếm tham số.")
c.video("aircAruvnKk", "3Blue1Brown — But what is a neural network?",
        "tiếng Anh, có phụ đề; không bắt buộc — 10 phút đầu", ket_thuc=600)
c.tom_tat("Lớp vào → lớp ẩn → lớp ra. Lớp ẩn (ReLU) cho ranh giới cong; số tham số = trọng số + hệ số chặn.")
c.cau(
    W.mc("Mạng 3 – 4 – 1 (3 đầu vào, 4 nơ-ron ẩn, 1 đầu ra) có bao nhiêu tham số?", "21", ["16", "12", "8"],
         "Trọng số: 3 × 4 + 4 × 1 = 16. Hệ số chặn: 4 + 1 = 5. Tổng 21.",
         goi_y="Đếm trọng số của từng chỗ nối, rồi cộng thêm một hệ số chặn cho mỗi nơ-ron ẩn và nơ-ron ra."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "Lớp nằm giữa lớp vào và lớp ra gọi là {0}; hàm kích hoạt hay dùng ở đó "
         "là {1}.", [("lớp ẩn", ["lớp phụ", "lớp kiểm tra", "lớp nhãn"]), ("ReLU", ["MSE", "MAE", "Gini"])],
         "Lớp ẩn biến đổi dữ liệu; ReLU giữ số dương, đổi số âm thành 0.",
         goi_y="Nhìn lại hình mạng 2 – 8 – 1 và dòng ghi dưới định nghĩa."))

# ============================================================== CHANG 3
c = W.chang("Máy huấn luyện mạng thế nào?", "Huấn luyện", 5,
            "giải thích được huấn luyện là gradient descent lặp qua nhiều epoch, theo dõi bằng loss.",
            khoi_dong="%d tham số — máy tìm giá trị tốt cho từng cái bằng cách nào?" % S["tham_so"])
c.dinh_nghia("Một vòng huấn luyện",
             "(1) <b>Lan truyền xuôi</b>: mạng đoán cho các bạn trong tập huấn luyện. (2) Tính <b>loss</b> — con số đo "
             "mạng sai bao nhiêu. (3) <b>Lan truyền ngược</b> (backpropagation): tính độ dốc của loss theo từng tham số. "
             "(4) Mỗi tham số bước một bước nhỏ <b>ngược chiều dốc</b> — đúng gradient descent của Bài 6.",
             "Máy xem hết tập huấn luyện một lần gọi là một <b>epoch</b>. Mạng thường học hàng trăm epoch.")
c.bang(["Bước", "Dòng PyTorch"],
       [["Xoá độ dốc cũ", "<code>toi_uu.zero_grad()</code>"],
        ["Đoán và tính loss", "<code>loss = ham_loss(mang(X), y)</code>"],
        ["Lan truyền ngược", "<code>loss.backward()</code>"],
        ["Bước xuống dốc", "<code>toi_uu.step()</code>"]])
c.anh("Duong loss khi huan luyen", "Loss trên tập huấn luyện và tập kiểm tra qua %d epoch" % TH["ep"][-1])
c.tuong_tac("tra_bang", "loss sau từng epoch",
            "Kéo thanh trượt qua các epoch. Loss giảm nhanh lúc đầu rồi chậm dần. Hai đường có tách xa nhau không?",
            nhan_truot="Epoch", khoa=[str(e) for e in TH["ep"]], so=TH["loss_tr"], so2=TH["loss_te"],
            ten_so="Loss train", ten_so2="Loss test", ten_chenh="train − test:", so_le=3, kieu="duong", ymin=0,
            ymax=round(max(TH["loss_tr"] + TH["loss_te"]) * 1.1, 1), truc_x="Epoch", truc_y="Loss",
            ghi=["Epoch %d: loss train %s, loss test %s." % (e, vn(a, 3), vn(b, 3))
                 for e, a, b in zip(TH["ep"], TH["loss_tr"], TH["loss_te"])])
c.hop("chu-y", "Loss và độ chính xác khác nhau",
      "Loss đo mạng <b>tự tin sai</b> tới đâu, dùng để huấn luyện. Độ chính xác đếm số lần đoán đúng, dùng để báo "
      "cáo. Sau %d epoch, mạng này đoán đúng %s trên %d bạn kiểm tra." % (TH["ep"][-1], P(TH["acc"]), S["n_test"]))
c.loi_hay_gap("Nghĩ một epoch là một bạn — một epoch là xem HẾT tập huấn luyện một lần.",
              "Chỉ nhìn loss trên tập huấn luyện: loss train giảm mãi chưa chắc mạng đoán tốt bạn mới.")
c.tom_tat("Huấn luyện = đoán → tính loss → lan truyền ngược → bước xuống dốc, lặp nhiều epoch.")
c.doc_them(("PyTorch — Learn the Basics: Optimizing model parameters",
            "https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html", "tài liệu chính thức"),
           ("Google Machine Learning Crash Course — Neural networks: training using backpropagation",
            "https://developers.google.com/machine-learning/crash-course/neural-networks/backpropagation", "tiếng Anh"))
c.cau(
    W.sx("Sắp xếp một vòng huấn luyện mạng nơ-ron theo đúng thứ tự.",
         ["Mạng đoán cho dữ liệu huấn luyện", "Tính loss", "Lan truyền ngược để tính độ dốc",
          "Cập nhật tham số ngược chiều dốc"],
         "Đoán → loss → lan truyền ngược → cập nhật.",
         goi_y="Phải có loss thì mới tính được độ dốc của loss."),
    W.mc("Tập huấn luyện có 168 bạn. Huấn luyện 300 epoch nghĩa là gì?",
         "Máy xem hết 168 bạn, lặp lại 300 lần", ["Máy chỉ học 300 bạn đầu tiên", "Máy chia bảng thành 300 phần",
                                                  "Mạng có đúng 300 nơ-ron ẩn"],
         "Một epoch là một lần xem hết tập huấn luyện.",
         goi_y="Đọc lại dòng ghi dưới định nghĩa về epoch."))

# ============================================================== CHANG 4
c = W.chang("Một mạng, ba thư viện", "Ba thư viện", 4,
            "đọc được cùng một mạng viết bằng scikit-learn, PyTorch và TensorFlow / Keras.",
            khoi_dong="Bài 4 con đã nghe tên PyTorch và TensorFlow. Chúng khác scikit-learn ở đâu?")
c.bang(["Thư viện", "Ai phát triển", "Viết mạng 2 – 8 – 1", "Hợp với"],
       [["scikit-learn", "Cộng đồng mã nguồn mở", "<code>MLPClassifier(hidden_layer_sizes=(8,))</code>",
         "Mạng nhỏ trên bảng số; học nhanh cú pháp"],
        ["PyTorch", "Meta tạo ra; nay thuộc PyTorch Foundation", "<code>nn.Sequential(nn.Linear(2, 8), nn.ReLU(), "
                                                                  "nn.Linear(8, 1))</code>",
         "Nghiên cứu, mạng lớn; tự viết vòng huấn luyện"],
        ["TensorFlow + Keras", "Google", "<code>keras.Sequential([Dense(8, activation=\"relu\"), Dense(1, "
                                         "activation=\"sigmoid\")])</code>", "Sản phẩm, điện thoại, web"]])
c.anh("Ba thu vien cung mot model", "Cùng mạng 2 – 8 – 1 trên %d bạn kiểm tra" % S["n_test"])
c.vi_du("kết quả chạy thật", None, ["Model", "Đúng trên tập kiểm tra"],
        [["Luôn đoán nhãn nhiều nhất (mốc)", P(S["luoi"])], ["Logistic — Bài 16", P(S["acc_lg"])],
         ["Mạng nơ-ron — scikit-learn", P(B3["scikit-learn"])], ["Mạng nơ-ron — PyTorch", P(B3["PyTorch"])],
         ["Mạng nơ-ron — TensorFlow", P(B3["TensorFlow"])]],
        ket_luan="Ba thư viện cho kết quả gần như nhau — khác nhau ở cách viết, không ở ý tưởng. Và trên bảng 2 cột "
                 "này, mạng nơ-ron không hơn logistic bao nhiêu.", nhan_manh=[2, 3, 4])
c.hop("chu-y", "Colab có sẵn cả ba",
      "Trên Google Colab, <code>import sklearn</code>, <code>import torch</code>, <code>import tensorflow</code> đều "
      "chạy được ngay, không cần cài. Phiên bản bài dùng khi chạy thử: PyTorch %s, TensorFlow %s, Keras %s — kết quả "
      "trên máy khác có thể lệch rất ít." % (S["phien_ban"]["torch"], S["phien_ban"]["tensorflow"],
                                             S["phien_ban"]["keras"]))
c.loi_hay_gap("Nghĩ PyTorch hay TensorFlow cho kết quả “thông minh hơn” scikit-learn với cùng một mạng.",
              "Quên đưa dữ liệu về 0 – 1 trước khi cho mạng nơ-ron học — mạng cũng nhạy với thang đo như KNN.")
c.tom_tat("Cùng một ý tưởng, ba cách viết: scikit-learn gọn nhất, PyTorch linh hoạt, TensorFlow / Keras mạnh cho "
          "sản phẩm.")
c.doc_them(("scikit-learn — Neural network models (MLPClassifier)",
            "https://scikit-learn.org/stable/modules/neural_networks_supervised.html", "tài liệu chính thức"),
           ("PyTorch — Learn the Basics", "https://docs.pytorch.org/tutorials/beginner/basics/intro.html",
            "tài liệu chính thức"),
           ("TensorFlow — Keras: The Sequential model", "https://www.tensorflow.org/guide/keras/sequential_model",
            "tài liệu chính thức"))
c.cau(
    W.mc("Thư viện nào do Google phát triển?", "TensorFlow", ["PyTorch", "scikit-learn", "pandas"],
         "TensorFlow do Google phát triển; PyTorch do Meta tạo ra, nay thuộc PyTorch Foundation.",
         goi_y="Xem cột “Ai phát triển” trong bảng."),
    W.ds("Cùng một mạng 2 – 8 – 1, viết bằng PyTorch luôn đúng hơn hẳn viết bằng scikit-learn.", False,
         "Kết quả chạy thật gần như bằng nhau: %s và %s." % (P(B3["PyTorch"]), P(B3["scikit-learn"])),
         goi_y="Đọc lại bảng kết quả chạy thật."))

# ============================================================== CHANG 5
c = W.chang("Khi nào cần Deep Learning?", "Khi nào dùng", 4,
            "biết khi nào nên dùng mạng nơ-ron và khi nào model cổ điển là đủ.",
            khoi_dong="Bài 2 con đã thấy máy nhận ra chữ số viết tay. Model nào làm việc đó?")
c.anh("Chu so viet tay", "Mạng nơ-ron 64 nơ-ron ẩn trên ảnh chữ số 8 × 8: đúng %s trên %d ảnh kiểm tra"
      % (P(CS["mlp"]), CS["n_test"]))
c.hop("chu-y", "Ảnh 8 × 8 còn quá nhỏ",
      "Mỗi ảnh ở đây chỉ có %d điểm ảnh — logistic cũng đúng tới %s, gần bằng mạng nơ-ron (%s). Ảnh chụp thật có hàng "
      "trăm nghìn điểm ảnh; khi đó các model cổ điển tụt hẳn, còn mạng nơ-ron (loại <b>tích chập</b>, học ở Level 2) "
      "mới làm tốt. Lợi thế của Deep Learning lộ rõ khi dữ liệu lớn và phức tạp." % (CS["diem_anh"], P(CS["logistic"]),
                                                                                    P(CS["mlp"])))
c.bang(["Dữ liệu", "Nên thử trước", "Vì sao"],
       [["Bảng vài trăm dòng, vài cột", "Logistic, cây, rừng", "Nhanh, dễ giải thích, ít dữ liệu vẫn tốt"],
        ["Ảnh, âm thanh, văn bản", "Mạng nơ-ron", "Tự tìm đặc trưng từ hàng nghìn điểm ảnh, âm, chữ"],
        ["Dữ liệu rất lớn", "Mạng nơ-ron", "Càng nhiều dữ liệu, mạng càng mạnh"],
        ["Cần giải thích từng quyết định", "Cây nông, logistic", "Mạng nơ-ron khó đọc lý do"]])
c.hop("ml", "Deep Learning ở quanh con",
      "Chatbot, dịch máy, nhận diện khuôn mặt, gợi ý video, xe tự lái đều dùng mạng nơ-ron rất lớn, học trên dữ liệu "
      "khổng lồ bằng GPU. Cái giá: cần nhiều dữ liệu, nhiều điện năng, và khó giải thích — vẫn phải kiểm tra như mọi "
      "model khác.")
c.loi_hay_gap("Dùng mạng nơ-ron cho mọi bài toán chỉ vì nghe hiện đại.",
              "Nghĩ mạng nơ-ron không bao giờ sai hay không thể học vẹt.")
c.tom_tat("Deep Learning mạnh với ảnh, âm thanh, văn bản và dữ liệu lớn; với bảng nhỏ, model cổ điển thường đủ.")
c.doc_them(("Google Machine Learning Crash Course — Neural networks",
            "https://developers.google.com/machine-learning/crash-course/neural-networks", "tiếng Anh"),
           ("Experience AI (Raspberry Pi Foundation + Google DeepMind)", "https://experience-ai.org/",
            "bài học AI cho học sinh"))
c.cau(
    W.mc("Nhóm muốn phân loại 50 000 ảnh lá cây khoẻ / bệnh. Model nào hợp nhất để thử?", "Mạng nơ-ron",
         ["Cây quyết định sâu 2", "Luôn đoán lá khoẻ", "Hồi quy tuyến tính"],
         "Ảnh nhiều điểm ảnh, dữ liệu lớn — việc mạng nơ-ron làm tốt nhất.",
         goi_y="Xem dòng “Ảnh, âm thanh, văn bản” trong bảng."),
    W.ma_("Hai điều nào là cái giá của mạng nơ-ron lớn?",
          ["Cần rất nhiều dữ liệu", "Khó giải thích lý do"], ["Không học được ảnh", "Không cần máy tính"],
          "Mạng lớn cần nhiều dữ liệu, máy mạnh, và khó đọc lý do.",
          goi_y="Đọc khung “Deep Learning ở quanh con”."))

# ============================================================== NGAN HANG CUOI BAI
W.cuoi(
    W.mc("Một nơ-ron làm những phép tính nào?", "Nhân trọng số, cộng b, qua kích hoạt",
         ["Chỉ cộng các đầu vào lại", "Chỉ đếm số dòng dữ liệu", "Sắp xếp các đầu vào tăng dần"],
         "z = w·x + b rồi qua hàm kích hoạt."),
    W.mc("Nơ-ron có w<sub>1</sub> = 1, w<sub>2</sub> = 2, b = −4; x<sub>1</sub> = 2, x<sub>2</sub> = 1. z bằng bao "
         "nhiêu?", "0", ["4", "−4", "8"], "1 × 2 + 2 × 1 − 4 = 0."),
    W.mc("Hàm ReLU biến số −3 thành bao nhiêu?", "0", ["−3", "3", "1"], "ReLU giữ số dương, đổi số âm thành 0."),
    W.mc("Mạng 2 – 8 – 1 của bài có bao nhiêu tham số?", str(S["tham_so"]), ["16", "24", "11"],
         "2 × 8 + 8 + 8 × 1 + 1 = %d." % S["tham_so"]),
    W.mc("“Epoch” nghĩa là gì?", "Một lần xem hết tập huấn luyện", ["Một nơ-ron của lớp ẩn",
                                                                   "Một dòng của tập kiểm tra", "Một lần đổi thư viện"],
         "Huấn luyện thường gồm nhiều epoch."),
    W.mc("Lệnh nào trong PyTorch thực hiện lan truyền ngược?", "loss.backward()",
         ["toi_uu.zero_grad()", "mang.eval()", "print(loss)"], "backward tính độ dốc cho mọi tham số."),
    W.mc("Nhìn hình ba ranh giới. Vì sao mạng 32 nơ-ron ẩn tách hai nhóm trăng khuyết tốt hơn logistic?",
         "Lớp ẩn cho ranh giới cong", ["Mạng dùng nhiều màu hơn", "Logistic không có dữ liệu",
                                       "Mạng được xem tập kiểm tra"],
         "Logistic chỉ kẻ được đường thẳng.", img="Ranh gioi theo so no ron"),
    W.mc("Nhìn hình đường loss. Điều gì xảy ra khi số epoch tăng?", "Loss giảm dần rồi chậm lại",
         ["Loss tăng đều liên tục", "Loss luôn bằng 0", "Loss nhảy ngẫu nhiên"],
         "Học nhanh lúc đầu, chậm dần khi gần đáy.", img="Duong loss khi huan luyen"),
    W.mc("Trên bảng khối 10 hai cột, mạng nơ-ron so với logistic thế nào?", "Gần như bằng nhau",
         ["Hơn hẳn 30 điểm", "Kém hẳn 30 điểm", "Không so được với nhau"],
         "%s so với %s." % (P(B3["scikit-learn"]), P(S["acc_lg"]))),
    W.mc("Thư viện nào gọn nhất để thử một mạng nhỏ trên bảng số?", "scikit-learn",
         ["pandas", "matplotlib", "Gradio"], "MLPClassifier chỉ một dòng."),
    W.ma_("Hai thư viện nào chuyên dùng cho mạng nơ-ron lớn?", ["PyTorch", "TensorFlow"], ["pandas", "matplotlib"],
          "PyTorch và TensorFlow / Keras."),
    W.ma_("Hai bước nào nằm trong một vòng huấn luyện?", ["Tính loss", "Lan truyền ngược"],
          ["Vẽ biểu đồ hộp", "Xoá tập kiểm tra"], "Đoán → loss → lan truyền ngược → cập nhật."),
    W.ma_("Hai loại dữ liệu nào mạng nơ-ron đặc biệt mạnh?", ["Ảnh", "Âm thanh"],
          ["Bảng 50 dòng", "Bảng 2 cột nhỏ"], "Dữ liệu nhiều điểm, nhiều chi tiết."),
    W.ma_("Hai điều nào đúng về trọng số?", ["Máy tự học từ dữ liệu", "Mỗi đường nối có một trọng số"],
          ["Con người đặt tay từng cái", "Luôn bằng 1"], "Trọng số là tham số được học."),
    W.sx("Sắp xếp các lớp của một mạng theo chiều dữ liệu đi qua.", ["Lớp vào", "Lớp ẩn", "Lớp ra"],
         "Vào → ẩn → ra."),
    W.sx("Sắp xếp các bước một nơ-ron tính đầu ra.", ["Nhân đầu vào với trọng số", "Cộng lại và cộng b",
                                                     "Đưa tổng qua hàm kích hoạt"], "Nhân → cộng → kích hoạt."),
    W.sx("Sắp xếp các dòng của một vòng huấn luyện PyTorch.",
         ["toi_uu.zero_grad()", "loss = ham_loss(mang(X), y)", "loss.backward()", "toi_uu.step()"],
         "Xoá độ dốc cũ → tính loss → lan truyền ngược → bước."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "Nhiều lớp ẩn gọi là {0}; mỗi lần xem hết tập huấn luyện gọi là {1}.",
         [("Deep Learning", ["Naïve Bayes", "K-Means", "kiểm định chéo"]), ("một epoch", ["một nơ-ron", "một lớp",
                                                                                     "một nhãn"])],
         "Học sâu; epoch."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "Hàm {0} đưa z về khoảng 0 – 1; hàm {1} đổi số âm thành 0.",
         [("sigmoid", ["ReLU", "MSE", "Gini"]), ("ReLU", ["sigmoid", "MAE", "mean"])], "Sigmoid; ReLU."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "PyTorch do {0} tạo ra; TensorFlow do {1} phát triển.",
         [("Meta", ["Google", "Microsoft", "Apple"]), ("Google", ["Meta", "Microsoft", "Samsung"])],
         "PyTorch nay thuộc PyTorch Foundation."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "Huấn luyện mạng là {0} lặp lại; loss trên tập {1} cho biết mạng có đoán "
         "tốt bạn mới không.", [("gradient descent", ["K-Means", "chia nhóm", "vẽ biểu đồ"]),
                                ("kiểm tra", ["huấn luyện", "ẩn", "vào"])], "Bài 6; Bài 12."),
    W.ds("Mạng nơ-ron càng nhiều nơ-ron thì càng không thể học vẹt.", False,
         "Nhiều tham số càng dễ học vẹt nếu thiếu dữ liệu."),
    W.ds("Trên Google Colab có thể import PyTorch và TensorFlow mà không cần cài thêm.", True, "Colab cài sẵn."),
    W.ds("Mạng nơ-ron luôn dễ giải thích hơn cây quyết định nông.", False,
         "Cây nông đọc được luật; mạng nơ-ron khó đọc lý do."),
)

W.ghi()
