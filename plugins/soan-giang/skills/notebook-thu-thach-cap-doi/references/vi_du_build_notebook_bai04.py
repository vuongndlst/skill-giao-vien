# -*- coding: utf-8 -*-
"""Notebook THU THACH CAP DOI cua Bai 4 (mach moi, 15 phut) — ban 2.

Ly thuyet hoc sinh da tu doc tren web; notebook chi con thu thach ap dung, hai tang:
  CO BAN (moi cap):  1. Lop nao dong deu nhat?   2. Cap tu dat dieu kien, tinh xac suat Dat
  NANG CAO (cap xong som): tu viet ham do lech chuan · tim dieu kien lam xac suat doi nhieu nhat
Moi thu thach co THE NHIEM VU: muc tieu bai hoc · yeu cau tung buoc · goi y lenh · dat khi.
O dau: ho ten + lop cua CA HAI ban (co the khac lop). San pham: 3 cau de chia se.
"""
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(BAI), "_Chung"))
from lib_notebook import SoTay, tao_hai_ban, chay_thu
from lib_slide import vn
import pandas as pd

csv = open(os.path.join(BAI, "Colab", "khoi10_hocky2.csv"), encoding="utf-8").read()
df = pd.read_csv(os.path.join(BAI, "Colab", "khoi10_hocky2.csv"))
t = df.groupby("Lop")["Score"].agg(["mean", "median", "std"])
DEU = t["std"].idxmin()
t["chenh"] = t["mean"] - t["median"]
CHENH = t["chenh"].abs().idxmax()

nb = SoTay(4, "Thử thách cặp đôi — Thống kê và xác suất",
           "Một con số có đủ để mô tả cả một lớp không?",
           du_lieu={"khoi10_hocky2.csv": csv}, loai="khong", cap=True)


def noi_dung(nb):
    nb.mo_dau(["Lý thuyết con đã đọc trên web. Giờ **hai bạn một máy** dùng chính những con số "
               "đó để trả lời hai câu hỏi về bảng khối 10 (dữ liệu mô phỏng). Cuối giờ, vài cặp "
               "chia sẻ trước lớp.",
               "",
               "**Cách làm cặp:** một bạn gõ, một bạn đọc thẻ nhiệm vụ và kiểm tra kết quả. Sang "
               "thử thách 2 thì đổi vai.",
               "",
               "**Hai tầng:** mọi cặp làm phần **Cơ bản**. Cặp nào xong sớm làm tiếp phần "
               "**Nâng cao**."],
              [("0", "Điền tên, lớp của cả hai bạn; nạp bảng khối 10"),
               ("1", "Cơ bản — Lớp nào có điểm đồng đều nhất?"),
               ("2", "Cơ bản — Cặp tự đặt điều kiện, tính xác suất Đạt"),
               ("3", "Nâng cao — Tự viết hàm độ lệch chuẩn · tìm điều kiện mạnh nhất"),
               ("Cuối", "Ba câu để chia sẻ trước lớp")])
    nb.phan0(['# O 4 - nap thu vien va doc bang khoi 10',
              'import pandas as pd',
              'df = pd.read_csv("khoi10_hocky2.csv")',
              'print(df.shape)',
              'df.head()'])

    # ------------------------------------------------------------ 1
    nb.phan("1", "Cơ bản — Lớp nào có điểm đồng đều nhất?", 6,
            "Thầy cô muốn biết lớp nào có kết quả **đồng đều nhất** — ít bạn rất cao hay rất "
            "thấp.")
    nb.the_nhiem_vu(
        "dùng độ lệch chuẩn để so sánh mức phân tán của các nhóm.",
        ["Chạy ô 5 để có bảng số trung bình, trung vị, độ lệch chuẩn của 8 lớp.",
         "Ở ô 6, **tự viết một dòng** sắp xếp bảng để lớp đồng đều nhất lên đầu.",
         "Trả lời câu a, b ở ô trả lời."],
        goi_y_lenh=[('bang.sort_values("tên cột")', "sắp xếp tăng dần theo một cột"),
                    ('bang.sort_values("tên cột", ascending=False)', "sắp xếp giảm dần")],
        dat_khi="lớp đứng đầu bảng có độ lệch chuẩn nhỏ nhất, và câu trả lời có con số đi kèm.")
    nb.code('# O 5 - so trung binh, trung vi, do lech chuan diem cua tung lop',
            'bang = df.groupby("Lop")["Score"].agg(["mean", "median", "std"]).round(2)',
            'bang')
    if nb.dap_an:
        nb.code('# O 6 - CAP TU VIET (ban giao vien)', 'bang.sort_values("std")')
    else:
        nb.code('# O 6 - CAP TU VIET: sap xep bang theo cot phu hop', 'bang.sort_values(...)')
    nb.tra_loi("1",
               "Lớp nào đồng đều nhất, độ lệch chuẩn bao nhiêu? Vì sao không dựa vào cột mean "
               "để trả lời câu này?",
               "Tìm lớp có số trung bình và trung vị chênh nhau nhiều nhất. Điều đó gợi ý gì về "
               "điểm của lớp đó?")
    nb.chi_dap_an("a) %s, độ lệch chuẩn %s — mean chỉ cho biết mức trung tâm, không cho biết "
                  "độ tản. b) %s: trung bình %s, trung vị %s — vài điểm cao kéo số trung bình lên."
                  % (DEU, vn(t.loc[DEU, "std"], 2), CHENH, vn(t.loc[CHENH, "mean"], 2),
                     vn(t.loc[CHENH, "median"], 2)))

    # ------------------------------------------------------------ 2
    nb.phan("2", "Cơ bản — Cặp tự đặt điều kiện", 7,
            "Xác suất Đạt của cả khối là bao nhiêu? **Biết thêm** một điều về một bạn thì xác "
            "suất đổi thế nào?")
    nb.the_nhiem_vu(
        "tính xác suất có điều kiện bằng cách đếm trong bảng dữ liệu.",
        ["Chạy ô 7 để có xác suất Đạt của cả khối.",
         "Chọn **một** điều kiện chưa có trên web, ví dụ ngủ dưới 6 giờ, nộp trễ từ 3 lần.",
         "Ở ô 8, **tự viết điều kiện** vào chỗ `...`, chạy và ghi lại kết quả.",
         "So với cả khối rồi trả lời câu a, b."],
        goi_y_lenh=[('df[df["SleepHours"] < 6]', "lọc các bạn ngủ dưới 6 giờ"),
                    ('df[df["SoLanNopTre"] >= 3]', "lọc các bạn nộp trễ từ 3 lần"),
                    ('df[df["PhutMangXH"] > 200]', "lọc các bạn dùng mạng hơn 200 phút")],
        dat_khi="in ra được số bạn trong nhóm và xác suất Đạt của nhóm, rồi so với cả khối.",
        san_pham="một câu dạng: “Biết …, xác suất Đạt là …% (… bạn), so với …% của cả khối.”")
    nb.code('# O 7 - xac suat Dat cua ca khoi',
            'p = (df["Result"] == "Pass").mean() * 100',
            'print("Ca khoi: %.1f%% Dat" % p)')
    if nb.dap_an:
        nb.code('# O 8 - CAP TU VIET (ban giao vien: vi du)',
                'nhom = df[df["SoLanNopTre"] >= 3]',
                'p = (nhom["Result"] == "Pass").mean() * 100',
                'print("So ban trong nhom:", len(nhom), "| Xac suat Dat: %.1f%%" % p)')
    else:
        nb.code('# O 8 - CAP TU VIET dieu kien vao cho ...',
                'nhom = df[ ... ]',
                'p = (nhom["Result"] == "Pass").mean() * 100',
                'print("So ban trong nhom:", len(nhom), "| Xac suat Dat: %.1f%%" % p)')
    nb.tra_loi("2",
               "Cặp chọn điều kiện gì? Xác suất Đạt tăng hay giảm so với cả khối, bao nhiêu điểm "
               "phần trăm?",
               "Nhóm có bao nhiêu bạn — con số có đủ tin cậy không? Nó có chứng minh điều kiện "
               "đó **gây ra** kết quả không?")
    nb.chi_dap_an("Không có đáp án duy nhất. Nhận xét tốt nói được ba ý: (1) so với cả khối, "
                  "(2) cỡ nhóm, (3) liên quan không có nghĩa là gây ra.")

    # ------------------------------------------------------------ 3 nang cao
    nb.phan("3", "Nâng cao — dành cho cặp xong sớm", 5,
            "Không bắt buộc. Hai thử thách dưới đây khó hơn: tự viết lại một công thức, và dùng "
            "vòng lặp để khám phá dữ liệu.")
    nb.the_nhiem_vu(
        "hiểu từng bước tính độ lệch chuẩn bằng cách tự lập trình lại.",
        ["Hoàn thành hàm `do_lech_chuan(ds)` theo 4 bước trên web: trung bình → độ lệch → "
         "phương sai → căn bậc hai.",
         "Thử với chiều cao 6 người (phải ra khoảng 8,54).",
         "So với Pandas: `pd.Series(ds).std(ddof=0)` — `ddof=0` nghĩa là chia cho n như SGK."],
        goi_y_lenh=[("sum(ds) / len(ds)", "số trung bình"),
                    ("[(x - tb) ** 2 for x in ds]", "danh sách bình phương độ lệch"),
                    ("so ** 0.5", "căn bậc hai")],
        dat_khi="hàm của cặp và Pandas cho cùng một số.")
    if nb.dap_an:
        nb.code('# O 9 - NANG CAO 1 (ban giao vien)',
                'def do_lech_chuan(ds):',
                '    tb = sum(ds) / len(ds)',
                '    binh_phuong = [(x - tb) ** 2 for x in ds]',
                '    phuong_sai = sum(binh_phuong) / len(ds)',
                '    return phuong_sai ** 0.5',
                '',
                'chieu_cao = [150, 155, 160, 165, 170, 175]',
                'print(round(do_lech_chuan(chieu_cao), 2), round(pd.Series(chieu_cao).std(ddof=0), 2))')
    else:
        nb.code('# O 9 - NANG CAO 1: hoan thanh ham',
                'def do_lech_chuan(ds):',
                '    tb = ...',
                '    binh_phuong = ...',
                '    phuong_sai = ...',
                '    return ...',
                '',
                'chieu_cao = [150, 155, 160, 165, 170, 175]',
                '# print(round(do_lech_chuan(chieu_cao), 2), round(pd.Series(chieu_cao).std(ddof=0), 2))')
    nb.the_nhiem_vu(
        "tìm trong dữ liệu điều kiện liên quan mạnh nhất tới kết quả — và đọc nó một cách thận "
        "trọng.",
        ["Chạy ô 10: máy thử nhiều ngưỡng giờ tự học, in số bạn và xác suất Đạt.",
         "Thêm vào danh sách `thu` ít nhất hai điều kiện của cặp.",
         "Chỉ tin những nhóm có từ 20 bạn trở lên. Điều kiện nào làm xác suất đổi nhiều nhất?"],
        goi_y_lenh=[('("ten", df["cot"] > so)', "một điều kiện trong danh sách")],
        dat_khi="chỉ ra được điều kiện mạnh nhất và nói rõ cỡ nhóm.")
    nb.code('# O 10 - NANG CAO 2: thu nhieu dieu kien',
            'ca_khoi = (df["Result"] == "Pass").mean() * 100',
            'thu = [',
            '    ("Tu hoc > 2 gio", df["StudyHours"] > 2),',
            '    ("Tu hoc > 4 gio", df["StudyHours"] > 4),',
            '    ("Ngu < 6 gio", df["SleepHours"] < 6),',
            '    # cap them dieu kien o day',
            ']',
            'for ten, dk in thu:',
            '    nhom = df[dk]',
            '    p = (nhom["Result"] == "Pass").mean() * 100',
            '    print("%-18s %4d ban | %5.1f%% Dat | lech %+.1f" % (ten, len(nhom), p, p - ca_khoi))')

    nb.md("---", "## Ba câu để chia sẻ trước lớp", "",
          "Cặp nào được gọi sẽ đọc ba câu này:", "",
          "1. **Một con số:** con số quan trọng nhất cặp tìm được là…",
          "2. **Một so sánh:** so với cả khối / lớp khác thì…",
          "3. **Một lời cảnh báo:** con số này cần đọc cẩn thận vì…")
    nb.ket({}, ["Trung binh va trung vi ta con so o giua; co gia tri la thi tin trung vi.",
                "Do lech chuan cho biet du lieu tan ra hay chum lai.",
                "Biet them mot dieu thi tinh lai xac suat trong nhom do.",
                "Nhom nho thi con so kem tin cay; lien quan khong co nghia la gay ra."],
           "Bài 5 — máy so hai học sinh bằng khoảng cách.")


for f in glob.glob(os.path.join(BAI, "Colab", "*.ipynb")):
    os.remove(f)
ban = tao_hai_ban(nb, noi_dung, BAI, "Bai04_ThuThachCap")
chay_thu(ban["DapAn"], phai_mo_khoa=False)
