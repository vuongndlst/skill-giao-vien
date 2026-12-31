# -*- coding: utf-8 -*-
"""Notebook Bài 23 — ban nhom + ban tham khao (giao vien giu). Code tham khao lay tu
ma_tham_khao.py, nhan xet mau lay tu so_lieu.json -> khop voi slide."""
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
sys.path.insert(0, HERE)
from lib_thuc_hanh import SoTayTH, tao_hai_ban_th, chay_thu
from lib_slide import doc_so_lieu, vn
import ma_tham_khao as M

S = doc_so_lieu(HERE)
P = lambda x: vn(x) + "%"
CM = S["cm"]
TR = S["trong"]

COT = [("ph", "Độ pH (WHO khuyến nghị 6,5 – 8,5)"), ("Hardness", "Độ cứng (mg/L)"),
       ("Solids", "Tổng chất rắn hoà tan (mg/L)"), ("Chloramines", "Chloramine (ppm)"),
       ("Sulfate", "Sulfate (mg/L)"), ("Conductivity", "Độ dẫn điện (μS/cm)"),
       ("Organic_carbon", "Carbon hữu cơ (ppm)"), ("Trihalomethanes", "Trihalomethane (μg/L)"),
       ("Turbidity", "Độ đục (NTU)"), ("Potability", "**target**: 1 = uống được, 0 = không")]


def noi_dung(nb):
    nb.mo_dau(
        ["Nước sạch là quyền cơ bản của con người. Bộ dữ liệu hôm nay có %d mẫu nước, mỗi mẫu đo "
         "9 chỉ số hoá lý và được gắn nhãn *uống được* hay *không*." % S["n"],
         "Nhóm con dựng Random Forest (Bài 20) để đoán nhãn — và phải trả lời thẳng thắn: model "
         "có đáng tin để quyết định **uống hay không uống** không?"],
        [("Nguồn ý tưởng", "Science Buddies — dự án AI về chất lượng nước (p019, [trang dự án]"
                           "(https://www.sciencebuddies.org/science-fair-projects/project-ideas/"
                           "ArtificialIntelligence_p019/artificial-intelligence/dissolved_oxygen))"),
         ("Dữ liệu", "Kaggle — [Water Quality](https://www.kaggle.com/datasets/adityakadiwal/"
                     "water-potability), CC0; bản sao ở web khoá học.")],
        True, COT,
        luu_y="Đây là bài tập học máy. Model của nhóm **không dùng để quyết định nước có uống được "
              "hay không** — việc đó cần xét nghiệm của cơ quan y tế.")
    nb.buoc0(M.DOC)
    nb.buoc(1, "Khám phá",
            "Biết dữ liệu có gì, hai nhãn chênh nhau thế nào.",
            ["Đếm dòng, cột. Mỗi dòng là gì?", "Đếm hai nhãn. Mốc luôn đoán nhãn nhiều nhất là bao "
                                                "nhiêu?", "Cột nào có đơn vị rất lớn?"],
            [("df.shape", "dòng, cột"), ('df["Potability"].value_counts()', "đếm nhãn")],
            "nêu được mốc và các cột có đơn vị khác nhau.",
            [""], 'print(df.shape)\nprint(df["Potability"].value_counts(normalize=True).round(3))',
            "%d mẫu × %d cột, mỗi dòng một mẫu nước. %d không uống được, %d uống được — mốc luôn "
            "đoán “không” đúng khoảng %s. Solids lên tới hàng chục nghìn, pH chỉ 0 – 14."
            % (S["n"], S["cot"], S["n_khong"], S["n_uong"], P(100 * S["n_khong"] / S["n"])))
    nb.buoc(2, "Làm sạch",
            "Xử lý ô trống đúng quy trình.",
            ["Đếm ô trống từng cột.", "Chia train / test **trước**, rồi điền ô trống bằng trung vị "
                                      "của tập huấn luyện.", "Ghi số dòng, số ô đã điền."],
            [("X_train.median()", "trung vị từng cột của tập huấn luyện"),
             ("X_test.fillna(trung_vi)", "điền cho tập kiểm tra bằng CÙNG trung vị")],
            "có bảng: cột → số ô trống → cách xử lý → lý do.",
            [""], M.LAM_SACH,
            "0 dòng trùng. Ô trống: pH %d, Sulfate %d, Trihalomethane %d. Nếu bỏ hết dòng thiếu chỉ "
            "còn %d / %d dòng — mất gần 40%%. Nhóm chia trước rồi điền trung vị của tập huấn luyện "
            "(không nhìn tập kiểm tra)." % (TR["ph"], TR["Sulfate"], TR["Trihalomethanes"],
                                            S["n_dropna"], S["n"]))
    nb.buoc(3, "EDA",
            "Tìm cột tách hai nhóm — và kiểm tra nhãn có hợp lý không.",
            ["Biểu đồ hộp pH và Sulfate theo nhãn. Hai nhóm khác nhau nhiều không?",
             "Tương quan từng cột với nhãn.",
             "Trong các mẫu ghi *uống được*, bao nhiêu phần trăm có pH ngoài 6,5 – 8,5?"],
            [('df.boxplot(column="ph", by="Potability")', "biểu đồ hộp"),
             ('df.drop(columns="Potability").corrwith(df["Potability"])', "tương quan")],
            "hai biểu đồ và một nhận xét về độ tin cậy của nhãn.",
            [""], M.EDA,
            "Trung vị pH hai nhóm đều %s; mọi tương quan với nhãn đều dưới %s — gần như không có "
            "cột nào tách được. Đáng lo hơn: %s mẫu ghi *uống được* có pH ngoài chuẩn WHO — nhãn "
            "và chỉ số không khớp nhau."
            % (vn(S["tv"]["0"]["ph"]), vn(S["he_so_max"], 3), P(S["ngoai_ph"])))
    nb.buoc(4, "Model",
            "Dựng cây và Random Forest, so với mốc.",
            ["Cây sâu 5 và rừng 200 cây trên cùng tập huấn luyện đã điền ô trống.",
             "In độ chính xác trên tập huấn luyện và tập kiểm tra của rừng."],
            [("RandomForestClassifier(n_estimators=200, random_state=42)", "rừng"),
             ("rung.score(X_test, y_test)", "độ chính xác")],
            "có bảng mốc – cây – rừng.",
            [""], M.MODEL,
            "Mốc %s · cây sâu 5 %s · rừng %s (train %s). Rừng học thuộc tập huấn luyện nhưng chỉ "
            "hơn mốc %s điểm." % (P(S["moc"]), P(S["cay5"]), P(S["rung"]), P(S["rung_tr"]),
                                  vn(S["rung"] - S["moc"])))
    nb.buoc(5, "Đánh giá",
            "Model có đủ tin để dùng không? Sai kiểu nào nguy hiểm?",
            ["Bảng nhầm lẫn: bao nhiêu mẫu **không uống được** bị đoán là uống được?",
             "Mức quan trọng các cột có cột nào nổi bật không?",
             "Hạn chế của dữ liệu là gì? Nhóm có khuyên dùng model này không?"],
            [("confusion_matrix(y_test, du_doan, labels=[1, 0])", "bảng nhầm lẫn")],
            "chỉ ra kiểu sai nguy hiểm, 3 hạn chế và một khuyến nghị rõ ràng.",
            [""], M.DANH_GIA,
            "%d mẫu không uống được bị đoán là uống được — kiểu sai nguy hiểm nhất. %d mẫu uống "
            "được bị bỏ sót. Mức quan trọng các cột gần bằng nhau (khoảng 0,1) — không cột nào "
            "mang tín hiệu rõ. Hạn chế: không rõ nguồn đo, tương quan gần 0, nhãn mâu thuẫn chuẩn "
            "WHO, nhiều ô trống. Khuyến nghị: **không dùng** model này; cần dữ liệu tốt hơn — model "
            "không vượt được dữ liệu." % (CM["nguy_hiem"], CM["bo_sot"]))
    nb.nhat_ky([("Điền ô trống thế nào cho đúng?", "Gợi ý SimpleImputer, fit trên train",
                 "Tự viết bằng median() — kiểm tra không còn ô trống"),
                ("Vì sao model chỉ đúng 67%?", "Gợi ý thử thêm model, dò tham số",
                 "Nhóm kiểm tra dữ liệu trước: tương quan ≈ 0, nhãn mâu thuẫn WHO")])
    nb.mo_rong(["Bỏ hẳn dòng thiếu thay vì điền trung vị. Kết quả khác bao nhiêu? So với mốc mới.",
                "Thử đổi ngưỡng xác suất để giảm số mẫu nguy hiểm bị đoán “uống được”."],
               M.MO_RONG)
    nb.truoc_khi_nop()


nb = SoTayTH(23, "Nước có uống được không? — Random Forest",
             "Từ 9 chỉ số hoá lý, Random Forest đoán nước uống được hay không đúng tới đâu — và có "
             "nên tin không?")
ket = tao_hai_ban_th(nb, noi_dung, BAI, "Bai23_ThucHanh_Nuoc")
# CHAY THAT ban tham khao (doc du lieu qua link web nhu hoc sinh), ghi dau ra vao file
chay_thu(ket["ThamKhao"], phai_mo_khoa=False)
