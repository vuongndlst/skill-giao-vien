# -*- coding: utf-8 -*-
"""Slide Bài 23 — Nuoc co uong duoc khong? Tiet thuc hanh nhom 80 phut (lib_thuc_hanh).
2 ClassPoint boi canh moi (du lieu nhieu vs thuat toan · kieu sai nguy hiem)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(BAI)), "_Tools", "_Chung"))
from lib_thuc_hanh import *   # noqa

dat_bai(BAI)
S = doc_so_lieu(HERE)
P = lambda x: vn(x) + "%"
CM = S["cm"]
TR = S["trong"]
MA = "Bài 23 – Thực hành"
prs = tao_prs()

bia_th(prs, 23, "Nước có uống được không?", "Random Forest đoán đúng tới đâu — và có nên tin không?")

sl = slide(prs, "Đoán trước khi dựng model", nhan_chip="ĐOÁN TRƯỚC")
the(sl, Inches(0.75), sl._y_body + Inches(0.3), Inches(12.03), Inches(2.6),
    "%d mẫu nước · 9 chỉ số hoá lý · nhãn uống được / không" % S["n"],
    ["Rừng 200 cây (Bài 20) sẽ đoán đúng khoảng bao nhiêu phần trăm? Mốc luôn đoán “không uống "
     "được” là %s." % P(S["moc"])], size_nd=22)
dai(sl, Inches(4.6), "Mỗi nhóm ghi một con số vào góc bảng. Cuối buổi so với kết quả.", size=19)
them_notes(sl, "Chưa nói đáp án: rừng chỉ %s (hơn mốc %s điểm). Nhiều nhóm sẽ đoán 90%% — cú bất "
               "ngờ này là điểm chính của buổi." % (P(S["rung"]), vn(S["rung"] - S["moc"])))

sl = slide_classpoint(prs, 1, "Nhóm A có model rất mạnh nhưng dữ liệu đo sai nhiều. Nhóm B có model "
                      "đơn giản với dữ liệu đo cẩn thận. Nhóm nào dễ có kết quả đáng tin hơn?",
    ["Nhóm A, vì model mạnh sửa được lỗi", "Nhóm B, vì dữ liệu tốt hơn",
     "Hai nhóm như nhau", "Không so sánh được"])
them_notes(sl, "ĐÁP ÁN: B.\n\n“Rác vào, rác ra” — model không vượt được dữ liệu. Hôm nay các con sẽ "
               "gặp đúng tình huống này.")

du_an(prs, ["Ý tưởng: Science Buddies — dự án AI về nước (p019)",
            "Dữ liệu: Kaggle Water Quality, CC0",
            "%d mẫu × %d cột · bản sao ở web khoá học" % (S["n"], S["cot"])],
      "Từ 9 chỉ số hoá lý, Random Forest đoán nước uống được hay không đúng tới đâu — và có nên "
      "tin không?", ["Notebook Colab + slide Canva 5 phút"], True)

sl = slide(prs, "Dữ liệu: một dòng là một mẫu nước", nhan_chip="DỮ LIỆU")
bang(sl, sl._y_body + Inches(0.15), ["Cột", "Ý nghĩa", "Ô trống"],
     [["ph", "Độ pH (WHO: 6,5 – 8,5)", str(TR["ph"])],
      ["Sulfate", "Sulfate (mg/L)", str(TR["Sulfate"])],
      ["Trihalomethanes", "Trihalomethane (μg/L)", str(TR["Trihalomethanes"])],
      ["Hardness, Solids, …", "6 chỉ số khác", "0"],
      ["Potability", "Target: 1 uống được, 0 không", "0"]],
     rong=[1.7, 2.9, 0.9], size=16, cao_dong=Inches(0.6))
dai(sl, Inches(5.95), "%d không uống được · %d uống được · %d ô trống" % (S["n_khong"], S["n_uong"],
                                                                        sum(TR.values())), size=17)
them_notes(sl, "Nhắc: chia train / test TRƯỚC rồi mới điền ô trống bằng trung vị của tập huấn "
               "luyện (Bài 7, 13).")

sau_buoc(prs, ["Mỗi dòng là gì? Mốc bao nhiêu? Cột nào đơn vị lớn?",
               "Chia trước, điền ô trống bằng trung vị tập huấn luyện",
               "Hai nhóm có khác nhau? Nhãn có khớp chuẩn WHO?",
               "Cây sâu 5 và rừng 200 cây, so mốc",
               "Kiểu sai nào nguy hiểm? Có nên dùng model?",
               "Hỏi AI gì, kiểm chứng gì"], True)
vai_tro(prs)
tien_trinh(prs)
ai_va_nop(prs, MA)
rubric_th(prs, True)
bao_cao(prs, ["Hơn mốc bao nhiêu điểm?", "Sai kiểu nào nguy hiểm?", "Lỗi ở model hay dữ liệu?"])


def trai1(sl):
    H_(sl, "Hai nhom gan nhu trung khit", x=Inches(0.5), y=sl._y_body + Inches(0.2),
       w=Inches(7.3), h=Inches(3.8))


ket_qua_th(prs, "Kết quả tham khảo — Bước 2 và 3", trai1,
           ["Ô trống: pH %d · Sulfate %d · THM %d." % (TR["ph"], TR["Sulfate"],
                                                     TR["Trihalomethanes"]),
            "Trung vị pH hai nhóm đều %s." % vn(S["tv"]["0"]["ph"]),
            "Mọi tương quan với nhãn < %s." % vn(S["he_so_max"], 3),
            "%s mẫu “uống được” có pH ngoài chuẩn WHO." % P(S["ngoai_ph"])],
           "Dữ liệu gần như không có tín hiệu và nhãn mâu thuẫn chuẩn WHO — trước khi đổ lỗi cho "
           "model, hãy nghi dữ liệu.")


def trai2(sl):
    H_(sl, "Model so voi moc", x=Inches(0.5), y=sl._y_body + Inches(0.2), w=Inches(7.3),
       h=Inches(3.8))


ket_qua_th(prs, "Kết quả tham khảo — Bước 4 và 5", trai2,
           ["Mốc %s · cây %s · rừng %s." % (P(S["moc"]), P(S["cay5"]), P(S["rung"])),
            "Rừng: train %s — học thuộc, không học được." % P(S["rung_tr"]),
            "%d mẫu không uống được bị đoán “uống được”." % CM["nguy_hiem"],
            "Không dùng model này — model không vượt được dữ liệu."],
           "Đáp án câu đoán trước: %s. So với con số các nhóm ghi ở góc bảng." % P(S["rung"]))

sl = slide_classpoint(prs, 2, "Máy kiểm tra sữa cho trẻ em có thể sai theo hai kiểu. Kiểu sai nào cần tránh nhất? Mô tả "
                      "nó và nói vì sao.", dang="short", huong_dan="Viết một câu: kiểu sai · vì sao.")
them_notes_cp(sl, "Báo “an toàn” cho hộp sữa hỏng — trẻ uống phải sữa hỏng; còn báo nhầm hộp tốt chỉ làm phí một hộp.",
              "Giống ô 'nguy hiểm' hôm nay: nước không uống được bị đoán là uống được (%d mẫu). Nhắc: model của lớp là "
              "bài tập, không dùng để kiểm tra nước thật." % CM["nguy_hiem"])

ghi_bai(prs, ["Luôn so với mốc — %s nghe cao nhưng chỉ hơn mốc %s điểm"
              % (P(S["rung"]), vn(S["rung"] - S["moc"])),
              "Điền ô trống bằng thông tin của tập huấn luyện",
              "Kiểm tra nhãn có hợp lý trước khi tin model",
              "Model không vượt được chất lượng dữ liệu"],
        "Rác vào, rác ra — hãy hỏi dữ liệu trước khi hỏi model.",
        minh_hoa=["Model so voi moc", "Hai nhom gan nhu trung khit"])
dan_do_th(prs, MA, "Buổi sau: Bài 24 — Đánh giá cho công bằng: kiểm định chéo.")

ket_thuc(prs, "Slide_ThucHanh_Nuoc_Bai23.pptx", kieu="thuc_hanh")
