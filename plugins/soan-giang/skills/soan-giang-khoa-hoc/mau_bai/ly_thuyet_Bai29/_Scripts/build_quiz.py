# -*- coding: utf-8 -*-
"""Quiz Canvas + Kahoot Bai 29 (moi, 27/09/2026) — Mang no-ron: scikit-learn, PyTorch, TensorFlow.
Boi canh khac web va ClassPoint: am nhac, the thao, nong nghiep, giao thong, thoi tiet."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
from lib_quiz import viet_quiz, viet_kahoot
from lib_slide import doc_so_lieu, vn

S = doc_so_lieu(HERE)
P = lambda x: vn(x) + "%"
B3, CS = S["ba_thu_vien"], S["chu_so"]
MO0, MO4, MO32 = [m["acc"] for m in S["moons"]]
LR = {x["lr"]: x for x in S["lr"]}

N1 = [
    dict(q="Trong một nơ-ron nhân tạo, mỗi đầu vào được nhân với gì?", d="Một trọng số",
         s=["Một nhãn", "Một epoch", "Một tập kiểm tra"]),
    dict(q="Lớp nằm giữa lớp vào và lớp ra của mạng nơ-ron gọi là gì?", d="Lớp ẩn",
         s=["Lớp nhãn", "Lớp kiểm tra", "Lớp làm sạch"]),
    dict(q="Hàm kích hoạt ReLU làm gì với một số âm?", d="Đổi thành 0", s=["Giữ nguyên", "Đổi dấu", "Nhân đôi"]),
    dict(q="Nhóm muốn đưa model lên điện thoại bằng thư viện của Google (có Keras). Đó là thư viện nào?",
         d="TensorFlow", s=["PyTorch", "pandas", "Gradio"]),
    dict(q="Vòng huấn luyện của nhóm thiếu dòng tính độ dốc cho mọi trọng số. Cần thêm dòng nào?",
         d="loss.backward()", s=["toi_uu.step()", "mang.eval()", "print(loss)"]),
    dict(q="App nhận diện giọng hát học 400 epoch. Con số 400 nói lên điều gì?", d="Xem hết tập học 400 lần",
         s=["Có 400 nơ-ron ẩn", "Có 400 bài hát", "Đổi 400 thư viện"]),
    dict(q="Lệnh scikit-learn nào tạo một mạng nơ-ron phân loại?", d="MLPClassifier",
         s=["KMeans", "LinearRegression", "MinMaxScaler"]),
    dict(q="Deep Learning (học sâu) là mạng nơ-ron có đặc điểm gì?", d="Nhiều lớp ẩn",
         s=["Không có trọng số", "Chỉ một nơ-ron", "Không cần dữ liệu"]),
    dict(q="Đúng hay Sai: mạng không có lớp ẩn, chỉ một nơ-ron ra dùng sigmoid, chính là một model con đã học ở Bài 16.",
         dung=True),
    dict(q="Đúng hay Sai: trên Google Colab phải tự cài PyTorch trước khi import.", dung=False),
]

N2 = [
    dict(q="Nơ-ron dự đoán bài hát có hit không: w<sub>1</sub> = 2 (nhịp), w<sub>2</sub> = 1 (độ vui), b = −2. Với "
           "x<sub>1</sub> = 0,5 và x<sub>2</sub> = 1, z bằng bao nhiêu?", d="0", s=["1", "−2", "3"]),
    dict(q="Mạng dự đoán kết quả trận bóng từ 4 chỉ số, lớp ẩn 3 nơ-ron, 1 đầu ra. Có bao nhiêu tham số?", d="19",
         s=["15", "12", "8"]),
    dict(q="Loss trên tập huấn luyện giảm mãi, loss trên tập kiểm tra tăng dần. Mạng đang gặp chuyện gì?",
         d="Học vẹt", s=["Chưa khớp", "Học rất tốt", "Thiếu thư viện"]),
    dict(q="Một hãng nhạc có 2 triệu đoạn âm thanh cần gắn thể loại. Model nào hợp nhất để thử?", d="Mạng nơ-ron",
         s=["Cây sâu 2", "Luôn đoán nhạc pop", "Hồi quy tuyến tính"]),
    dict(q="Đội bóng có bảng 150 trận, 3 cột số, cần giải thích cho huấn luyện viên. Nên thử gì trước?",
         d="Cây nông hoặc logistic", s=["Mạng 12 lớp ẩn", "Mạng tích chập ảnh", "Không dùng model"]),
    dict(q="Learning rate quá nhỏ thì sau 300 epoch điều gì dễ xảy ra?", d="Loss vẫn còn cao",
         s=["Loss về đúng 0", "Mạng xoá dữ liệu", "Mạng tự đổi thư viện"]),
    dict(q="Vì sao cần đưa các cột về 0 – 1 trước khi cho mạng nơ-ron học?", d="Mạng nhạy với thang đo",
         s=["Để có nhiều cột hơn", "Để xoá giá trị lạ", "Để đổi nhãn thành số"]),
    dict(q="Cùng mạng 2 – 8 – 1 viết bằng PyTorch và bằng Keras cho kết quả gần như nhau. Vì sao?",
         d="Cùng ý tưởng, khác cách viết", s=["Vì Keras chính là PyTorch", "Vì chạy may mắn", "Vì dữ liệu bị lỗi"]),
    dict(q="App nhận diện biển số xe từ camera giao thông dùng loại model nào là hợp lý?", d="Mạng nơ-ron",
         s=["K-Means", "Hồi quy tuyến tính", "Model luôn đoán một số"]),
    dict(q="Đúng hay Sai: thêm thật nhiều nơ-ron luôn làm mạng đoán tốt hơn trên dữ liệu mới.", dung=False),
    dict(q="Đúng hay Sai: trọng số của mạng nơ-ron do máy tự học từ dữ liệu.", dung=True),
]

N3 = [
    dict(q="Nhìn hình: một nơ-ron cho bạn học 4 giờ, dùng mạng 120 phút xác suất Đạt bao nhiêu?",
         d=P(round(100 * S["vd"]["p"])), s=["50%", "90%", "20%"], img="Mot no ron"),
    dict(q="Nhìn hình: trọng số của cột phút mạng xã hội mang dấu gì?", d="Âm", s=["Dương", "Bằng 0", "Không có"],
         img="Mot no ron"),
    dict(q="Nhìn hình: lớp ẩn của mạng có bao nhiêu nơ-ron?", d="8", s=["2", "1", "33"], img="Mang nhieu lop"),
    dict(q="Nhìn hình: model nào tách hai nhóm trăng khuyết tốt nhất?", d="Mạng 32 nơ-ron ẩn",
         s=["Logistic", "Mạng 4 nơ-ron ẩn", "Ba model như nhau"], img="Ranh gioi theo so no ron"),
    dict(q="Nhìn hình: loss thay đổi thế nào qua các epoch?", d="Giảm dần rồi chậm lại",
         s=["Tăng đều", "Luôn bằng 0", "Nhảy lung tung"], img="Duong loss khi huan luyen"),
    dict(q="Nhìn hình: ba thư viện cho độ chính xác thế nào?", d="Gần như bằng nhau",
         s=["TensorFlow hơn hẳn", "PyTorch kém hẳn", "scikit-learn thấp nhất"], img="Ba thu vien cung mot model"),
    dict(q="Nhìn hình: mốc “luôn đoán nhãn nhiều nhất” đúng bao nhiêu?", d=P(S["luoi"]),
         s=[P(S["acc_lg"]), P(B3["PyTorch"]), "100,0%"], img="Ba thu vien cung mot model"),
    dict(q="Nhìn hình: mỗi ảnh chữ số có kích thước bao nhiêu điểm ảnh?", d="8 × 8",
         s=["28 × 28", "2 × 2", "100 × 100"], img="Chu so viet tay"),
]

N4 = [
    dict(q="Nhóm muốn huấn luyện mạng nhận diện biển báo giao thông. Hai thư viện nào hợp nhất? (Chọn 2 đáp án đúng.)",
         dung_ds=["PyTorch", "TensorFlow"], sai_ds=["pandas", "matplotlib"], giai="PyTorch, TensorFlow / Keras."),
    dict(q="Mỗi epoch, mạng dự báo mưa làm những việc nào? (Chọn 2 đáp án đúng.)",
         dung_ds=["Tính loss", "Lan truyền ngược"], sai_ds=["Vẽ biểu đồ hộp", "Xoá tập kiểm tra"],
         giai="Đoán → loss → lan truyền ngược → cập nhật."),
    dict(q="Bảo tàng muốn một app hướng dẫn thông minh. Hai loại dữ liệu nào nên giao cho mạng nơ-ron? (Chọn 2 đáp án đúng.)",
         dung_ds=["Ảnh hiện vật", "Giọng nói khách"], sai_ds=["Bảng 40 dòng giá vé", "Bảng 2 cột giờ mở cửa"],
         giai="Dữ liệu nhiều chi tiết."),
    dict(q="Công ty muốn thay model cây bằng mạng nơ-ron rất lớn. Hai điều nào công ty phải chấp nhận? (Chọn 2 đáp án đúng.)",
         dung_ds=["Cần nhiều dữ liệu", "Khó giải thích"], sai_ds=["Không học được ảnh", "Không cần máy tính"],
         giai="Nhiều dữ liệu, máy mạnh, khó đọc lý do."),
    dict(q="Hai hàm kích hoạt nào xuất hiện trong bài? (Chọn 2 đáp án đúng.)", dung_ds=["sigmoid", "ReLU"],
         sai_ds=["MSE", "Gini"], giai="MSE là sai số, Gini là độ lẫn lộn."),
    dict(q="Mạng dự đoán giá vé máy bay có 1 000 tham số. Hai điều nào đúng về các tham số đó? (Chọn 2 đáp án đúng.)",
         dung_ds=["Gồm trọng số và hệ số chặn", "Máy học từ dữ liệu"], sai_ds=["Luôn bằng 1", "Do người đặt tay"],
         giai="Tham số được học."),
]

GHI_SO = " Nhập số, dùng DẤU CHẤM cho phần thập phân (ví dụ 5.5)."
N5 = [
    dict(q="Nơ-ron đoán cây trồng cần tưới: w<sub>1</sub> = 4 (nắng), w<sub>2</sub> = −2 (độ ẩm đất), b = 1; nắng 0,5; "
           "độ ẩm 1. Tính z."
         + GHI_SO, so=1, sai_so=0.01, giai="4 × 0,5 − 2 × 1 + 1 = 1."),
    dict(q="Mạng 2 – 5 – 1 có bao nhiêu tham số (trọng số và hệ số chặn)?" + GHI_SO, so=21, sai_so=0.01,
         giai="2 × 5 + 5 + 5 × 1 + 1 = 21."),
    dict(q="Mạng 3 – 4 – 2 có bao nhiêu trọng số (chưa tính hệ số chặn)?" + GHI_SO, so=20, sai_so=0.01,
         giai="3 × 4 + 4 × 2 = 20."),
    dict(q="Tập huấn luyện 500 ảnh, mỗi lần máy xem 100 ảnh rồi cập nhật. Một epoch có bao nhiêu lần cập nhật?"
         + GHI_SO, so=5, sai_so=0.01, giai="500 : 100 = 5."),
    dict(q="Mạng đúng 67 trên 72 bạn kiểm tra. Độ chính xác bao nhiêu phần trăm? Làm tròn một chữ số thập phân."
         + GHI_SO, so=93.1, sai_so=0.06, giai="67 : 72 ≈ 93,1%."),
    dict(q="ReLU(−5) + ReLU(3) bằng bao nhiêu?" + GHI_SO, so=3, sai_so=0.01, giai="0 + 3 = 3."),
]

viet_quiz(BAI, "Quiz_Canvas_MangNoRon_Bai29.docx", "Bài 29", "Mạng nơ-ron: từ scikit-learn đến PyTorch và TensorFlow",
          [("Nhóm 1: Nhận biết", N1, 5), ("Nhóm 2: Hiểu và vận dụng", N2, 5),
           ("Nhóm 3: Đọc hình", N3, 4), ("Nhóm 4: Nhiều đáp án", N4, 3),
           ("Nhóm 5: Tính toán", N5, 3)], diem=0.5,
          mo_ta_them=" Câu nhiều đáp án ghi rõ số đáp án cần chọn; câu tính toán nhập số bằng dấu chấm thập phân.")

K = [
    ("Nơ-ron nhân đầu vào với?", ["Trọng số", "Nhãn", "Epoch", "Loss"], 20),
    ("Lớp giữa gọi là?", ["Lớp ẩn", "Lớp nhãn", "Lớp test", "Lớp gốc"], 20),
    ("ReLU(−3) = ?", ["0", "−3", "3", "1"], 20),
    ("Sigmoid cho ra?", ["Số 0 – 1", "Số âm", "Chữ", "Số lớn"], 20),
    ("1 epoch là?", ["Xem hết tập học", "1 nơ-ron", "1 dòng", "1 lớp"], 20),
    ("Lan truyền ngược?", ["backward()", "step()", "print()", "eval()"], 20),
    ("Bước xuống dốc?", ["step()", "backward()", "head()", "fit_transform()"], 20),
    ("Google phát triển?", ["TensorFlow", "PyTorch", "pandas", "Gradio"], 20),
    ("Meta tạo ra?", ["PyTorch", "TensorFlow", "Keras", "NumPy"], 20),
    ("Mạng trong sklearn?", ["MLPClassifier", "KMeans", "SVC", "GaussianNB"], 20),
    ("Mạng 2–8–1: tham số?", [str(S["tham_so"]), "16", "24", "11"], 20),
    ("Hợp mạng nơ-ron?", ["Ảnh, âm thanh", "Bảng 50 dòng", "Bảng 2 cột", "Không dữ liệu"], 20),
    ("Bảng nhỏ nên thử?", ["Logistic, cây", "Mạng 20 lớp", "Mạng ảnh", "Không gì"], 20),
    ("Loss test tăng dần?", ["Học vẹt", "Học tốt", "Chưa chạy", "Hết dữ liệu"], 20),
    ("lr quá nhỏ?", ["Học rất chậm", "Nhảy lung tung", "Xoá dữ liệu", "Không đổi"], 20),
]
viet_kahoot(BAI, "Kahoot_MangNoRon_Bai29_15Q.xlsx", K)
