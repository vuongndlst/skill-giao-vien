# -*- coding: utf-8 -*-
"""Slide Bai 29 (moi, 27/09/2026) — Mang no-ron: tu scikit-learn den PyTorch va TensorFlow. Giao dien DATA LAB, lib_mach.
ClassPoint: trac nghiem du doan · Dien cho trong (tinh z) · Ve tren slide (noi mang 3 - 2 - 1) · trac nghiem (hoc vet
qua duong loss) · Tra loi ngan (anh khuon mat: vi sao dung mang, dieu can can nhac) · trac nghiem (chon model cho bang nho)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
from lib_mach import *   # noqa

dat_bai(BAI)
S = doc_so_lieu(HERE)
prs = tao_prs()
P = lambda x: vn(x) + "%"
B3, TH, CS = S["ba_thu_vien"], S["torch"], S["chu_so"]
MO0, MO4, MO32 = [m["acc"] for m in S["moons"]]
LR = {x["lr"]: x for x in S["lr"]}

bia_mach(prs, 29, "Mạng nơ-ron: từ scikit-learn đến PyTorch và TensorFlow",
         "Mạng nơ-ron là gì — và vì sao cả thế giới AI dùng nó?")

sl = slide(prs, "Máy đọc chữ số viết tay", icon_khoa="quan_sat")
H_(sl, "Chu so viet tay", y=sl._y_body + Inches(0.2), w=Inches(11.4), h=Inches(3.6))
dai(sl, Inches(5.95), "Hãy quan sát: máy đoán đúng những ảnh nào, sai ảnh nào?")
them_notes(sl, "Ảnh chữ số 8 × 8 của scikit-learn (1 797 ảnh thật, viết tay). Nhắc Bài 2: hôm đó máy đoán chữ số — hôm "
               "nay con biết model bên trong là gì.\nCho lớp nhìn 30 giây. Hỏi: 'Hai ảnh đỏ — con có đọc được không?'")

sl = slide_classpoint(prs, 1, "Đoán trước: trên bảng khối 10 (2 cột, 240 bạn), mạng nơ-ron so với hồi quy logistic của "
                      "Bài 16 sẽ thế nào?",
    ["Hơn hẳn, khoảng 30 điểm", "Gần như bằng nhau", "Kém hẳn, khoảng 20 điểm", "Không chạy được trên bảng"])
them_notes(sl, "ĐÁP ÁN: B.\n\nHỏi TRƯỚC khi học — không chữa. Số thật (chặng 4 trên web): logistic %s, mạng nơ-ron %s "
               "(cả ba thư viện). Bảng nhỏ 2 cột thì model cổ điển đã gần tối đa.\nNói: 'Giữ câu trả lời. Cuối giờ "
               "mình xem số.'" % (P(S["acc_lg"]), P(B3["PyTorch"])))

muc_tieu_mach(prs, ["Nơ-ron, trọng số, hàm kích hoạt", "Lớp vào – lớp ẩn – lớp ra", "Epoch, loss, lan truyền ngược"],
              ["Một nơ-ron sigmoid = hồi quy logistic", "Lớp ẩn cho ranh giới cong",
               "Cùng một mạng, ba thư viện"],
              ["Đếm tham số của mạng nhỏ", "Huấn luyện mạng bằng scikit-learn, PyTorch",
               "Chọn khi nào dùng Deep Learning"])
bon_chang(prs, 29)
web_mach(prs, [("1 · Một nơ-ron", "Kéo w₁, w₂, b — thấy đường ranh giới"),
               ("2 · Nhiều lớp", "Lớp ẩn, ReLU, đếm tham số"),
               ("3 · Huấn luyện", "Loss qua từng epoch (PyTorch)"),
               ("4 · Ba thư viện", "scikit-learn · PyTorch · TensorFlow"),
               ("5 · Khi nào dùng", "Ảnh, âm thanh, văn bản, dữ liệu lớn")],
         "Chỗ hay vấp: chặng 2 (đếm cả hệ số chặn) và chặng 3 (epoch là xem HẾT tập huấn luyện một lần).\n"
         "Nguồn đối chiếu: Google ML Crash Course (Neural networks), tài liệu chính thức scikit-learn, PyTorch, "
         "TensorFlow / Keras; 3Blue1Brown.")
cap_doi(prs, ["Thử thách 1: MLPClassifier — đổi số nơ-ron ẩn, so với logistic",
              "Thử thách 2: PyTorch — chạy vòng huấn luyện, đổi learning rate"],
        ["Viết cùng mạng bằng Keras (TensorFlow)", "Mạng nơ-ron đọc chữ số viết tay"],
        "Colab có sẵn scikit-learn, PyTorch, TensorFlow — không cần cài. Dòng cặp tự viết: hidden_layer_sizes=(…) và "
        "lr=… .\nGemini: hỏi loss.backward() làm gì, epoch là gì; không nhờ viết lời giải. Ghi Nhật ký AI.")
chia_se(prs, ["Thêm nơ-ron có luôn tốt hơn không?", "Learning rate nào học quá chậm?"])


def trai1(sl):
    H_(sl, "Ba thu vien cung mot model", x=Inches(0.5), y=sl._y_body + Inches(0.2), w=Inches(7.3), h=Inches(3.6))


ket_qua(prs, 1, trai1,
        ["Mốc %s · logistic %s." % (P(S["luoi"]), P(S["acc_lg"])),
         "Ba thư viện cùng mạng 2 – 8 – 1: %s." % P(B3["PyTorch"]),
         "Hơn logistic đúng 1 bạn trên %d." % S["n_test"],
         "Bảng nhỏ: model cổ điển thường đã đủ."],
        "Số chạy thật (dữ liệu mô phỏng). Ba thư viện ra cùng %s vì cùng mạng, cùng dữ liệu, cùng thuật toán tối ưu "
        "(Adam) — khác nhau ở cách viết code." % P(B3["PyTorch"]))


def trai2(sl):
    H_(sl, "Duong loss khi huan luyen", x=Inches(0.5), y=sl._y_body + Inches(0.2), w=Inches(7.3), h=Inches(3.6))


ket_qua(prs, 2, trai2,
        ["Loss từ %s xuống %s sau %d epoch." % (vn(TH["loss_tr"][0], 2), vn(TH["loss_tr"][-1], 2), TH["ep"][-1]),
         "20 epoch đầu giảm chậm (%s → %s), rồi giảm nhanh." % (vn(TH["loss_tr"][0], 2), vn(TH["loss_tr"][3], 2)),
         "Loss test đi sát loss train: chưa học vẹt.",
         "Learning rate 0,001: sau %d epoch mới đúng %s — học quá chậm." % (TH["ep"][-1], P(LR[0.001]["acc"]))],
        "PyTorch, Adam, learning rate 0,01. Ý 4 là thử thách 2 của cặp: 0,001 → %s · 0,01 → %s · 0,1 → %s · 1,0 → %s. "
        "Với Adam, learning rate lớn vẫn hội tụ trên bài nhỏ này; nhưng quá nhỏ thì 300 epoch chưa đủ."
        % tuple(P(LR[k]["acc"]) for k in (0.001, 0.01, 0.1, 1.0)))

sl = slide(prs, "Chốt 1 — Nơ-ron và mạng", icon_khoa="chot")
n0 = moc(sl)
bang(sl, sl._y_body + Inches(0.3), ["Khái niệm", "Là gì", "Trong bài"],
     [["Nơ-ron", "Nhân trọng số, cộng b, qua kích hoạt", "Một nơ-ron sigmoid = logistic"],
      ["Lớp ẩn (ReLU)", "Biến đổi dữ liệu, cho ranh giới cong", "32 nơ-ron: %s trăng khuyết" % P(MO32)],
      ["Tham số", "Trọng số + hệ số chặn", "Mạng 2 – 8 – 1: %d tham số" % S["tham_so"]]],
     rong=[1.1, 1.8, 1.7], size=16, cao_dong=Inches(0.7))
o = moi(sl, n0)
dai(sl, Inches(5.5), "Mạng nơ-ron = rất nhiều phép nhân và cộng, học trọng số từ dữ liệu.", size=18)
hien_khi_bam(sl, [[o[3 + 3 * r + k]] for r in range(3) for k in (1, 2)], "fade")
them_notes(sl, "Hỏi lớp trước từng ô rồi mới bấm hiện. Trả lời ClassPoint 1: đáp án B.")

sl = slide(prs, "Chốt 2 — Huấn luyện và ba thư viện", icon_khoa="chot")
n0 = moc(sl)
hai_cot(sl, sl._y_body + Inches(0.3),
        ("Huấn luyện", ["Đoán → loss → lan truyền ngược → bước", "Lặp nhiều epoch = gradient descent Bài 6",
                        "Theo dõi loss train và test"], XANH_DAM),
        ("Ba thư viện", ["scikit-learn: MLPClassifier, gọn nhất", "PyTorch (Meta → PyTorch Foundation)",
                         "TensorFlow + Keras (Google)"], TEAL), cao=Inches(2.6))
o = moi(sl, n0)
dai(sl, Inches(5.5), "Deep Learning mạnh với ảnh, âm thanh, văn bản — bảng nhỏ thì model cổ điển đủ.",
    mau=XANH_DAM, chu=TRANG, size=18)
hien_khi_bam(sl, [[o[1]], [o[3]]], "appear")
them_notes(sl, "PyTorch do Meta tạo ra, từ 2022 thuộc PyTorch Foundation (Linux Foundation). TensorFlow do Google phát "
               "triển; Keras là lớp viết gọn, từ Keras 3 chạy được trên TensorFlow, JAX hoặc PyTorch. Cả ba thư viện đều "
               "mã nguồn mở.")

sl = slide_classpoint(prs, 2, "Nơ-ron đoán trời mưa: w₁ = 3 (độ ẩm), w₂ = −2 (gió), b = −1. Với x₁ = 1 và x₂ = 0,5 thì "
                      "z = ___.", dang="fill", huong_dan="Điền một số.")
them_notes_cp(sl, "1",
              "3 × 1 + (−2) × 0,5 + (−1) = 3 − 1 − 1 = 1. z > 0 nên sigmoid(z) > 0,5 — nơ-ron nghiêng về 'mưa'. Lỗi hay "
              "gặp: quên cộng b (ra 2) hoặc quên dấu trừ của w₂ (ra 3).")

sl = slide_classpoint(prs, 3, "Nối đủ các đường cho mạng 3 – 2 – 1 (mỗi đường một trọng số), rồi ghi tổng số tham số.",
                      anh="Mang de ve", dang="draw", huong_dan="Vẽ các đường nối · ghi số tham số.")
them_notes_cp(sl, "3 × 2 + 2 × 1 = 8 đường nối (trọng số) + 3 hệ số chặn (2 nơ-ron ẩn, 1 nơ-ron ra) = 11 tham số.",
              "Câu VẼ trên hình (ĐỌC HÌNH). Chiếu bài nối thiếu (chỉ nối thẳng hàng) và bài quên hệ số chặn. Nhấn: mọi nơ-ron lớp trước nối "
              "với MỌI nơ-ron lớp sau; lớp vào không có hệ số chặn.")

sl = slide_classpoint(prs, 4, "Nhìn hình. Sau 300 epoch, mạng này có đang học vẹt không?",
    ["Không — loss test đi sát, còn thấp hơn loss train", "Có — loss test tăng vọt ở cuối",
     "Có — loss train đã về đúng 0", "Không đọc được từ hình này"], anh="Duong loss khi huan luyen")
them_notes(sl, "ĐÁP ÁN: A.\n\nCâu ĐỌC HÌNH. Loss test %s, loss train %s ở epoch %d — hai đường đi sát nhau. Dấu hiệu "
               "học vẹt (Bài 12) sẽ là: loss train giảm mãi còn loss test bắt đầu TĂNG — khi đó dừng sớm, bớt nơ-ron "
               "hoặc thêm dữ liệu." % (vn(TH["loss_te"][-1], 3), vn(TH["loss_tr"][-1], 3), TH["ep"][-1]))

sl = slide_classpoint(prs, 5, "Một trường muốn app nhận ra học sinh qua ảnh khuôn mặt ở cổng. Nêu MỘT lý do nên dùng mạng "
                      "nơ-ron và MỘT điều cần cân nhắc trước khi làm.", dang="short",
                      huong_dan="Viết hai ý: lý do · điều cần cân nhắc.")
them_notes_cp(sl, "Lý do: dữ liệu là ảnh, rất nhiều điểm ảnh — việc mạng nơ-ron làm tốt. Cân nhắc: quyền riêng tư và sự "
                  "đồng ý của học sinh, phụ huynh; ảnh được lưu ở đâu; model nhận nhầm người thì sao.",
              "Câu vận dụng + đạo đức. Chiếu câu trả lời chỉ nói về độ chính xác để lớp bổ sung ý quyền riêng tư. Không "
              "phán xét — mục đích là tập đặt câu hỏi trước khi dùng AI.")

sl = slide_classpoint(prs, 6, "Nhóm có bảng 200 dòng, 4 cột số, và phải giải thích từng dự đoán cho phụ huynh. Nên thử "
                      "gì trước?",
    ["Mạng nơ-ron 10 lớp ẩn", "Mạng nơ-ron tích chập cho ảnh", "Cây quyết định nông hoặc logistic",
     "Không dùng model nào cả"])
them_notes(sl, "ĐÁP ÁN: C.\n\nBảng nhỏ + cần giải thích → model cổ điển (Bài 25). Mạng nơ-ron lớn cần nhiều dữ liệu và "
               "khó đọc lý do; mạng tích chập dành cho ảnh.")

ghi_bai(prs, ["Nơ-ron: nhân trọng số, cộng b, qua hàm kích hoạt",
              "Mạng: lớp vào → lớp ẩn (ReLU) → lớp ra",
              "Huấn luyện: loss → lan truyền ngược → bước, lặp nhiều epoch",
              "scikit-learn, PyTorch, TensorFlow: cùng ý tưởng, khác cách viết"],
        "Deep Learning mạnh khi dữ liệu lớn và phức tạp — không phải lúc nào cũng cần.",
        minh_hoa=["Mot no ron", "Ranh gioi theo so no ron"])
kahoot(prs, "Kahoot_MangNoRon_Bai29_15Q.xlsx", "Bài 30")
dan_do(prs, 29, "Buổi sau: Bài 30 — Dự báo theo thời gian (có LSTM viết bằng PyTorch).")

ket_thuc(prs, "Slide_MangNoRon_Bai29.pptx")
