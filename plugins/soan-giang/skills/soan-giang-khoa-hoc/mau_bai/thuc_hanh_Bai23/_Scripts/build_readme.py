# -*- coding: utf-8 -*-
"""README + NGUON_ANH cua Bài 23 — Nuoc co uong duoc khong?"""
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
CM = S["cm"]
viet_nguon(BAI, "Bài 23 – Thực hành — Nước có uống được không?", tu_ve={
    "Hai nhom gan nhu trung khit": "water_potability.csv (Kaggle, CC0): pH, Sulfate theo nhãn",
    "Model so voi moc": "Mốc, cây sâu 5, rừng 200 cây; bảng nhầm lẫn của rừng"})
viet_readme(
    BAI, "BÀI 23 — THỰC HÀNH — NƯỚC CÓ UỐNG ĐƯỢC KHÔNG? (RANDOM FOREST)",
    "Sau Bài 20 · Tiết thực hành riêng 80 phút · nhóm 4 bạn · Khối 10 · có model (Random Forest)",
    ["**Dữ liệu:** Kaggle [Water Quality](https://www.kaggle.com/datasets/adityakadiwal/"
     "water-potability), CC0 — đã tải thử: %d mẫu × %d cột, ô trống ở pH, Sulfate, "
     "Trihalomethanes. Bản sao tại `vuongndlst.github.io/ml-level1/du-lieu/water_potability.csv`. "
     "Science Buddies p019 (dự đoán oxy hoà tan) chỉ là nguồn ý tưởng — thầy đã duyệt dùng bộ "
     "Water Potability." % (S["n"], S["cot"]), "",
     "**Câu hỏi dự án:** Random Forest đoán nước uống được hay không đúng tới đâu — và có nên tin?  ",
     "**Câu chốt:** rác vào, rác ra — hãy hỏi dữ liệu trước khi hỏi model.", "",
     "**Điểm sư phạm chính:** kết quả kém là kết quả *đúng* của bộ dữ liệu này: tương quan mọi cột "
     "với nhãn < %s, %s mẫu “uống được” có pH ngoài chuẩn WHO. Học sinh học cách đánh giá chất lượng "
     "dữ liệu và từ chối dùng model khi không đủ tin." % (vn(S["he_so_max"], 3), P(S["ngoai_ph"]))],
    [("0 – 3", "Bìa · **đoán trước** độ chính xác của rừng", "1 – 2", "Nhóm ghi một con số"),
     ("3 – 5", "ClassPoint 1 — model mạnh hay dữ liệu tốt?", "3", "Rác vào, rác ra"),
     ("5 – 8", "Dự án · dữ liệu · 6 bước · vai · tiến trình · AI · rubric", "4 – 10",
      "Chia vai, mở notebook"),
     ("8 – 50", "**Nhóm làm notebook**", "6", "Người trình bày làm slide Canva từ phút 30"),
     ("50 – 75", "**Báo cáo** 5 phút + 1 phút vấn đáp", "11", "Bấm hiện câu hỏi của lớp"),
     ("75 – 80", "Kết quả tham khảo · ClassPoint 2 · ghi bài · dặn dò", "12 – 16",
      "Nhận xét hiện từng ý")],
    so_lieu=[("Nhãn", "%d không uống được · %d uống được" % (S["n_khong"], S["n_uong"])),
             ("Ô trống", " · ".join("%s %d" % (k, v) for k, v in S["trong"].items())),
             ("Test %d mẫu" % S["n_test"], "mốc %s · cây sâu 5 %s · rừng %s (train %s)"
              % (P(S["moc"]), P(S["cay5"]), P(S["rung"]), P(S["rung_tr"]))),
             ("Bảng nhầm lẫn rừng", "đúng uống được %d · bỏ sót %d · **nguy hiểm %d** · đúng không %d"
              % (CM["dung_uong"], CM["bo_sot"], CM["nguy_hiem"], CM["dung_khong"])),
             ("Bỏ dòng thiếu", "%d dòng · rừng %s · mốc %s" % (S["n_dropna"], P(S["rung_dropna"]),
                                                             P(S["moc_dropna"])))],
    chuan_bi=["**Trên Canvas (mục Bài 23 – Thực hành):** link notebook `Bai23_ThucHanh_Nuoc_Nhom`, template và "
              "báo cáo mẫu trong `_ThucHanh/`, bài tập nộp 2 link, rubric 10 điểm.", "",
              "**Nhắc khi chấm:** nhóm kết luận “model không đủ tin, cần dữ liệu tốt hơn” có số liệu "
              "đi kèm là kết luận tốt — không trừ điểm vì độ chính xác thấp."],
    kieu="thuc_hanh")
