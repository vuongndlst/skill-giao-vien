# -*- coding: utf-8 -*-
"""Bo MAU cho moi buoi thuc hanh nhom (Bài 11 - Bài 27) va du an cuoi khoa.

Sinh ra trong _ThucHanh/:
  Template_BaoCao_ThucHanh.pptx   khung 8 slide trong + slide huong dan + slide rubric
  BaoCao_Mau_ThucHanh.pptx        mot bao cao lam day du tren bang khoi 10 (du lieu mo phong)
  Template_Notebook_ThucHanh.ipynb  khung notebook 6 buoc
  Notebook_Mau_ThucHanh.ipynb     notebook di kem bao cao mau — chay thu 0 loi
  Assets/                         bieu do cua bao cao mau (tinh that tu du lieu)

Moi con so trong bao cao mau do script nay tinh lai — khong go tay.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TH = os.path.dirname(HERE)
V2 = os.path.dirname(TH)
sys.path.insert(0, os.path.join(V2, "_Chung"))
from lib_slide import *   # noqa
from lib_hinh import luu, tieu_de as td_hinh, XANH_DAM as HX, DO as HD, XANH_MO, plt
from lib_notebook import chay_thu
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import MinMaxScaler

os.makedirs(os.path.join(TH, "Assets"), exist_ok=True)
os.makedirs(os.path.join(TH, "Colab"), exist_ok=True)
import glob
CSV = os.path.join(glob.glob(os.path.join(os.path.dirname(V2), "*", "Lesson 05.*"))[0], "Colab", "khoi10_hocky2.csv")
df = pd.read_csv(CSV)
csv_text = open(CSV, encoding="utf-8").read()

# ============================================================== phan tich that cho bao cao mau
S = {"n": len(df), "cot": df.shape[1], "trong": int(df.isnull().sum().sum()),
     "trung": int(df.duplicated().sum()), "n_pass": int((df.Result == "Pass").sum()),
     "n_fail": int((df.Result == "Fail").sum()), "max_tre": int(df.SoLanNopTre.max())}
S["tq"] = df[["StudyHours", "SleepHours", "PhutMangXH", "SoLanNopTre"]].corrwith(df.Score).round(2)
S["tv"] = df.groupby("Result")[["StudyHours", "PhutMangXH"]].median()
COT = ["StudyHours", "SleepHours", "PhutMangXH"]
Xtr, Xte, ytr, yte = train_test_split(df[COT], df.Result, test_size=0.3, random_state=42,
                                      stratify=df.Result)
sc = MinMaxScaler().fit(Xtr)
knn = KNeighborsClassifier(5).fit(sc.transform(Xtr), ytr)
du = knn.predict(sc.transform(Xte))
S["n_train"], S["n_test"] = len(ytr), len(yte)
S["acc"] = 100 * accuracy_score(yte, du)
S["moc"] = 100 * float((yte == "Pass").mean())
S["cm"] = confusion_matrix(yte, du, labels=["Fail", "Pass"])
sai = Xte[(yte.values != du)]
S["sai_gio"] = (float(sai.StudyHours.min()), float(sai.StudyHours.max()))

# ---- bieu do
fig, axs = plt.subplots(1, 2, figsize=(10, 3.9))
for ax, cot, nhan in [(axs[0], "StudyHours", "Giờ tự học mỗi ngày"),
                      (axs[1], "PhutMangXH", "Phút mạng xã hội mỗi ngày")]:
    bp = ax.boxplot([df[df.Result == "Fail"][cot], df[df.Result == "Pass"][cot]],
                    labels=["Chưa đạt", "Đạt"], patch_artist=True, widths=.5)
    for b, m in zip(bp["boxes"], [HD, HX]):
        b.set_facecolor(m); b.set_alpha(.35)
    ax.set_ylabel(nhan)
axs[0].set_title("Nhóm Đạt học nhiều hơn hẳn", fontsize=12.5, fontweight="bold", color=HX)
axs[1].set_title("Nhóm Đạt dùng mạng ít hơn", fontsize=12.5, fontweight="bold", color=HX)
fig.tight_layout()
luu(fig, TH, "Mau BD1 hai nhom theo ket qua")

fig, ax = plt.subplots(figsize=(8.6, 4.3))
tq = S["tq"].sort_values()
ten_vn = {"StudyHours": "Giờ tự học", "SleepHours": "Giờ ngủ", "PhutMangXH": "Phút mạng XH",
          "SoLanNopTre": "Số lần nộp trễ"}
ax.barh([ten_vn[k] for k in tq.index], tq.values, color=[HD if v < 0 else HX for v in tq.values])
for i, v in enumerate(tq.values):
    ax.text(v + (.02 if v >= 0 else -.02), i, ("%.2f" % v).replace(".", ","), va="center",
            ha="left" if v >= 0 else "right", fontsize=12, fontweight="bold")
ax.axvline(0, color="#888", lw=1)
ax.set_xlim(-1, 1.1)
ax.set_xlabel("Hệ số tương quan với điểm học kỳ")
td_hinh(ax, "Cột nào đi cùng với điểm?")
luu(fig, TH, "Mau BD2 tuong quan voi diem")

fig, ax = plt.subplots(figsize=(6.6, 4.2))
cm = S["cm"]
for i in range(2):
    for j in range(2):
        ax.add_patch(plt.Rectangle((j, 1 - i), 1, 1, color="#E1F1E8" if i == j else "#FBE3E0",
                                   ec="white", lw=3))
        ax.text(j + .5, 1.5 - i, str(cm[i, j]), ha="center", va="center", fontsize=28,
                fontweight="bold", color=HX if i == j else HD)
ax.set_xlim(0, 2); ax.set_ylim(0, 2)
ax.set_xticks([.5, 1.5]); ax.set_xticklabels(["Đoán: Chưa đạt", "Đoán: Đạt"], fontsize=12)
ax.set_yticks([.5, 1.5]); ax.set_yticklabels(["Thật: Đạt", "Thật: Chưa đạt"], fontsize=12)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)
td_hinh(ax, "Bảng nhầm lẫn trên %d bạn kiểm tra" % S["n_test"])
luu(fig, TH, "Mau BD3 bang nham lan")

# ============================================================== slide helpers (khong logo GV)
dat_bai(TH)


def trang(prs, so, tong, nhan, tieu_de_s):
    sl = nen_trang(prs)
    hop(sl, Inches(0.55), Inches(0.32), Inches(10.2), Inches(0.55), tieu_de_s, size=25,
        bold=True, color=XANH_DAM)
    chip(sl, "PHẦN %s · %s" % (so, nhan), y=Inches(0.36), x=W - Inches(3.3))
    khoi(sl, Inches(0.55), Inches(1.0), W - Inches(1.1), Emu(9525), fill=VIEN, vien=None,
         shape=MSO_SHAPE.RECTANGLE)
    sl._y_body = Inches(1.25)
    return sl


def goi_y(sl, text, y=Inches(6.25)):
    khoi(sl, Inches(0.55), y, W - Inches(1.1), Inches(0.8), fill=RGBColor(0xFB, 0xF3, 0xDC),
         vien=RGBColor(0xEF, 0xDF, 0xAE))
    hop(sl, Inches(0.75), y + Inches(0.12), W - Inches(1.5), Inches(0.6),
        [("Gợi ý: ", {"bold": True, "color": RGBColor(0x8A, 0x6A, 0x10)}), (text, {})],
        size=13.5, color=CHU)


def o_trong(sl, x, y, w, h, tieu_de_o, huong_dan):
    khoi(sl, x, y, w, h, fill=TRANG, vien=VIEN)
    hop(sl, x + Inches(0.18), y + Inches(0.14), w - Inches(0.36), Inches(0.4), tieu_de_o,
        size=17, bold=True, color=XANH_DAM)
    hop(sl, x + Inches(0.18), y + Inches(0.6), w - Inches(0.36), h - Inches(0.7),
        [(huong_dan, {"italic": True})], size=14.5, color=CHU_PHU, line=1.2)


TONG = 8
RUBRIC = [
    ("Quy trình dữ liệu", "3,0", "Khám phá, làm sạch, EDA đủ; mỗi bước ghi rõ vấn đề và cách xử lý",
     "Đủ bước nhưng làm sạch sơ sài hoặc thiếu số liệu trước/sau",
     "Thiếu một bước; biểu đồ không có nhận xét", "Chỉ chạy code mẫu, không có bước nào của nhóm"),
    ("Model và đánh giá", "2,5", "Chia train/test, có chỉ số, so với mốc đoán bừa, chỉ ra model sai ở đâu",
     "Có chỉ số và chia train/test, thiếu so sánh mốc", "Có model nhưng đo trên chính dữ liệu train",
     "Không có model hoặc kết quả không chạy được"),
    ("Trình bày", "2,0", "Đúng 5 phút, đủ các phần, biểu đồ đủ nhãn, kết luận trả lời câu hỏi",
     "Quá giờ ≤ 1 phút hoặc một biểu đồ thiếu nhãn", "Slide nhiều chữ, đọc slide, kết luận mơ hồ",
     "Không trả lời được câu hỏi của dự án"),
    ("Hiểu và vấn đáp", "1,5", "Thành viên được gọi ngẫu nhiên giải thích đúng code và kết quả",
     "Giải thích đúng nhưng cần gợi ý", "Chỉ một bạn giải thích được",
     "Không bạn nào giải thích được phần mình làm"),
    ("Hợp tác và nhật ký AI", "1,0", "Vai trò rõ; nhật ký AI ghi đủ hỏi gì, AI trả lời gì, nhóm kiểm chứng gì",
     "Có nhật ký nhưng thiếu phần kiểm chứng", "Nhật ký sơ sài hoặc chỉ một bạn làm",
     "Không có nhật ký AI / không rõ ai làm gì"),
]


def slide_rubric(prs, tieu):
    sl = nen_trang(prs)
    hop(sl, Inches(0.55), Inches(0.32), Inches(10.2), Inches(0.55), tieu, size=25, bold=True,
        color=XANH_DAM)
    bang(sl, Inches(1.15), ["Tiêu chí", "Điểm", "Tốt (đủ điểm)", "Khá", "Cần cố gắng", "Chưa đạt"],
         [list(r) for r in RUBRIC], rong=[1.25, 0.55, 2.3, 1.75, 1.75, 1.75], size=11.5,
         cao_dong=Inches(0.98))
    hop(sl, Inches(0.55), Inches(6.9), W - Inches(1.1), Inches(0.4),
        "Tổng 10 điểm. Buổi chưa có model: tiêu chí 2 chấm “Kết luận từ dữ liệu” — kết luận có "
        "số liệu đi kèm và nêu được hạn chế.", size=12.5, color=CHU_PHU)
    return sl


# ============================================================== TEMPLATE
prs = tao_prs()
sl = nen_trang(prs)
khoi(sl, 0, 0, W, H, fill=RGBColor(0xFB, 0xF3, 0xDC), vien=None, shape=MSO_SHAPE.RECTANGLE)
hop(sl, Inches(0.7), Inches(0.5), Inches(11.5), Inches(0.6), "HƯỚNG DẪN — XOÁ SLIDE NÀY TRƯỚC "
    "KHI TRÌNH BÀY", size=24, bold=True, color=RGBColor(0x8A, 0x6A, 0x10))
danh_sach_so(sl, Inches(1.4), [
    "Báo cáo 5 phút. Đủ 8 phần dưới đây; mỗi phần 1–2 slide — số slide tuỳ dự án.",
    "Mở file này trên Canva: Tạo thiết kế → Nhập tệp → chọn file .pptx.",
    "Thay chữ nghiêng màu xám bằng nội dung của nhóm. Giữ thứ tự các phần.",
    "Mỗi biểu đồ phải có tiêu đề, nhãn trục và MỘT câu nhận xét bên dưới.",
    "Nộp Canvas: link Canva (chế độ xem) + link notebook Colab (Người xem).",
    "Xem file BaoCao_Mau_ThucHanh.pptx để biết một báo cáo hoàn chỉnh trông thế nào."],
    size=17, buoc=Inches(0.72))
them_notes(sl, "Slide hướng dẫn cho học sinh — xoá trước khi trình bày.")

sl = trang(prs, 1, TONG, "MỞ ĐẦU", "[Tên dự án — một câu hỏi ngắn]")
o_trong(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(4.6), "Nhóm … · Lớp …",
        "Tên dự án nên là một câu hỏi: “Thói quen nào dự đoán được…?”\n\nNguồn ý tưởng: "
        "link dự án Science Buddies / Kaggle thầy cô giao.")
o_trong(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(4.6), "Thành viên và vai trò",
        "• Người lo dữ liệu: …\n• Người viết code: …\n• Người kiểm chứng: …\n• Người trình bày: …\n\n"
        "Vai trò đổi giữa các buổi thực hành.")
goi_y(sl, "Người trình bày mở đầu bằng câu hỏi của dự án, không đọc tên file hay tên bài.")
them_notes(sl, "Khoảng 20 giây. Nói câu hỏi dự án và giới thiệu vai trò.")

sl = trang(prs, 2, TONG, "CÂU HỎI", "Câu hỏi và bối cảnh")
o_trong(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(4.6), "Câu hỏi của nhóm",
        "Một câu hỏi, trả lời được bằng dữ liệu. Ví dụ: “Có đoán được một mẫu nước an toàn "
        "để uống từ 9 chỉ số hoá học không?”")
o_trong(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(4.6), "Vì sao đáng quan tâm?",
        "Ai cần câu trả lời này? Họ sẽ dùng nó làm gì?\n\nDự đoán ban đầu của nhóm "
        "(trước khi xem dữ liệu) là gì?")
goi_y(sl, "Ghi lại dự đoán ban đầu — slide 8 sẽ so với kết quả thật.")
them_notes(sl, "Khoảng 35 giây.")

sl = trang(prs, 3, TONG, "DỮ LIỆU", "Dữ liệu của nhóm")
o_trong(sl, Inches(0.55), sl._y_body, Inches(4.2), Inches(4.6), "Nguồn và kích thước",
        "Nguồn: tên bộ dữ liệu + link.\n\nKích thước: … dòng × … cột.\n\nMỗi dòng là một …\n\n"
        "Cột cần dự đoán (target): …")
o_trong(sl, Inches(5.0), sl._y_body, Inches(7.78), Inches(4.6), "Các cột chính",
        "Bảng 3 cột: Tên cột | Ý nghĩa | Kiểu (số / chữ).\n\nChỉ liệt kê 4–6 cột nhóm dùng. "
        "Có thể dán ảnh df.head() thay cho bảng.")
goi_y(sl, "Người nghe phải hiểu “một dòng là gì” trong 10 giây.")
them_notes(sl, "Khoảng 35 giây.")

sl = trang(prs, 4, TONG, "LÀM SẠCH", "Khám phá và làm sạch")
bang(sl, sl._y_body, ["Vấn đề phát hiện", "Cách phát hiện", "Nhóm xử lý thế nào", "Số dòng"],
     [["[vd: 12 ô trống ở cột …]", "[isnull().sum()]", "[điền trung vị vì …]", "[… → …]"],
      ["[vd: 5 dòng trùng]", "[duplicated()]", "[xoá]", "[… → …]"],
      ["[vd: giá trị phi lý …]", "[describe(), biểu đồ hộp]", "[đổi thành ô trống / giữ vì …]",
       "[… → …]"]],
     rong=[1.6, 1.3, 1.8, 0.8], size=14, cao_dong=Inches(0.75))
goi_y(sl, "Không có lỗi nào? Vẫn ghi đã kiểm tra những gì và kết quả — đó cũng là một phát hiện.")
them_notes(sl, "Khoảng 40 giây. Nói vì sao chọn cách xử lý, không chỉ nói đã làm gì.")

sl = trang(prs, 5, TONG, "EDA", "Dữ liệu nói gì?")
o_trong(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(4.6), "Biểu đồ 1",
        "[Dán biểu đồ]\n\nMột câu nhận xét có số liệu: “Nhóm … có trung vị … cao gấp … lần "
        "nhóm …”")
o_trong(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(4.6), "Biểu đồ 2",
        "[Dán biểu đồ]\n\nMột câu nhận xét có số liệu.")
goi_y(sl, "Chọn 2 biểu đồ trả lời thẳng câu hỏi dự án. Biểu đồ đẹp mà không liên quan thì bỏ.")
them_notes(sl, "Khoảng 45 giây — slide quan trọng nhất phần dữ liệu.")

sl = trang(prs, 6, TONG, "MODEL", "Model và kết quả")
o_trong(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(4.6), "Cách làm",
        "Model: …\nFeature dùng: …\nChia dữ liệu: …% train, …% test\n\nVì sao chọn model và "
        "các feature này?")
o_trong(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(4.6), "Kết quả",
        "Độ chính xác (hoặc sai số): …\n\nMốc so sánh — một model đoán bừa / luôn đoán nhãn "
        "nhiều nhất: …\n\n[Dán bảng nhầm lẫn]")
goi_y(sl, "Con số chỉ có nghĩa khi đặt cạnh mốc so sánh. 90% là giỏi hay tệ — so với gì?")
them_notes(sl, "Khoảng 45 giây. Buổi chưa học model: thay bằng 'Kết luận từ dữ liệu'.")

sl = trang(prs, 7, TONG, "ĐÁNH GIÁ", "Đánh giá và hạn chế")
ba_cot(sl, sl._y_body, [
    ("Model sai ở đâu?", ["[Những trường hợp nào bị đoán sai? Chúng có gì chung?]"], XANH_DAM),
    ("Dữ liệu còn thiếu gì?", ["[Ít dòng? Thiếu cột quan trọng? Lệch nhãn? Mô phỏng?]"],
     XANH_CHINH),
    ("Nếu có thêm thời gian", ["[Nhóm sẽ thử gì tiếp theo?]"], TEAL)], cao=Inches(3.4))
goi_y(sl, "Nhóm nói được hạn chế của chính mình là nhóm hiểu bài nhất.", y=Inches(5.0))
them_notes(sl, "Khoảng 35 giây.")

sl = trang(prs, 8, TONG, "KẾT LUẬN", "Kết luận và nhật ký AI")
o_trong(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(4.6), "Trả lời câu hỏi",
        "Ba câu: (1) trả lời câu hỏi dự án, (2) một con số chứng minh, (3) so với dự đoán ban "
        "đầu ở slide 2.")
o_trong(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(4.6), "Nhật ký AI",
        "• Nhóm đã hỏi AI: …\n• AI trả lời / viết giúp: …\n• Nhóm kiểm chứng và sửa: …\n\n"
        "Không dùng AI? Ghi “Không dùng”.")
goi_y(sl, "Dùng AI là được phép. Không hiểu phần AI viết thì không được đưa vào báo cáo.")
them_notes(sl, "Khoảng 40 giây. Sau đó 1–2 phút hỏi đáp: giáo viên gọi ngẫu nhiên một thành "
               "viên giải thích một đoạn code.")

sl = slide_rubric(prs, "Rubric chấm — XOÁ SLIDE NÀY TRƯỚC KHI TRÌNH BÀY")
them_notes(sl, "Rubric dùng chung cho mọi buổi thực hành nhóm.")
prs.save(os.path.join(TH, "Template_BaoCao_ThucHanh.pptx"))

# ============================================================== BAO CAO MAU
prs = tao_prs()
tv = S["tv"]
sl = trang(prs, 1, TONG, "MỞ ĐẦU", "Thói quen nào dự đoán được kết quả học kỳ?")
the(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(3.3), "Nhóm Mẫu · Lớp 10A0",
    ["Báo cáo mẫu để tham khảo cách trình bày.", "",
     "Dữ liệu: bảng khối 10 của khoá học — dữ liệu mô phỏng %d học sinh, không phải học "
     "sinh thật." % S["n"]], size_nd=16)
the(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(3.3), "Thành viên và vai trò",
    ["• Người lo dữ liệu: An", "• Người viết code: Bình", "• Người kiểm chứng: Chi",
     "• Người trình bày: Dũng"], size_nd=16)
them_notes(sl, "Dũng mở đầu: 'Nhóm em muốn biết thói quen nào dự đoán được kết quả học kỳ.'\n"
               "(Báo cáo mẫu — tên thành viên là giả định.)")

sl = trang(prs, 2, TONG, "CÂU HỎI", "Câu hỏi và bối cảnh")
the(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(3.3), "Câu hỏi của nhóm",
    ["Từ giờ tự học, giờ ngủ và phút mạng xã hội, có đoán được một bạn Đạt hay Chưa đạt "
     "học kỳ không?"], size_nd=17)
the(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(3.3), "Vì sao đáng quan tâm?",
    ["Giáo viên chủ nhiệm muốn nhận ra sớm bạn cần hỗ trợ, trước kỳ thi.", "",
     "Dự đoán ban đầu: giờ ngủ quan trọng nhất."], size_nd=16)
them_notes(sl, "Nhớ ghi dự đoán ban đầu — slide 8 quay lại.")

sl = trang(prs, 3, TONG, "DỮ LIỆU", "Dữ liệu của nhóm")
the(sl, Inches(0.55), sl._y_body, Inches(4.2), Inches(4.6), "Nguồn và kích thước",
    ["khoi10_hocky2.csv (mô phỏng)", "", "%d dòng × %d cột" % (S["n"], S["cot"]),
     "Mỗi dòng là một học sinh.", "", "Target: Result (Đạt / Chưa đạt)"], size_nd=15.5)
bang(sl, sl._y_body, ["Cột", "Ý nghĩa", "Kiểu"],
     [["StudyHours", "Giờ tự học mỗi ngày", "số"], ["SleepHours", "Giờ ngủ mỗi đêm", "số"],
      ["PhutMangXH", "Phút mạng xã hội mỗi ngày", "số"],
      ["Result", "Đạt / Chưa đạt học kỳ", "chữ"]],
     rong=[1.3, 2.2, 0.7], size=15, cao_dong=Inches(0.62), x0=Inches(5.0),
     tong=Inches(7.78))
them_notes(sl, "Nói rõ đây là dữ liệu mô phỏng.")

sl = trang(prs, 4, TONG, "LÀM SẠCH", "Khám phá và làm sạch")
bang(sl, sl._y_body, ["Kiểm tra", "Cách kiểm tra", "Kết quả và xử lý", "Số dòng"],
     [["Ô trống", "df.isnull().sum()", "%d ô trống — không cần xử lý" % S["trong"],
       "%d → %d" % (S["n"], S["n"])],
      ["Dòng trùng", "df.duplicated().sum()", "%d dòng trùng" % S["trung"],
       "%d → %d" % (S["n"], S["n"])],
      ["Giá trị lạ", "df.describe()", "Nộp trễ tối đa %d lần — hiếm nhưng có thể, giữ lại"
       % S["max_tre"], "%d → %d" % (S["n"], S["n"])],
      ["Cân bằng nhãn", "value_counts()", "%d Đạt · %d Chưa đạt — khá cân bằng"
       % (S["n_pass"], S["n_fail"]), "—"]],
     rong=[1.2, 1.5, 2.6, 0.8], size=14, cao_dong=Inches(0.72))
them_notes(sl, "Bảng này sạch sẵn — nhóm vẫn báo cáo đã kiểm tra gì. Dữ liệu buổi thực hành "
               "thật thường có lỗi.")

sl = trang(prs, 5, TONG, "EDA", "Dữ liệu nói gì?")
H_(sl, "Mau BD1 hai nhom theo ket qua", x=Inches(0.55), y=sl._y_body, w=Inches(7.3),
   h=Inches(3.6))
H_(sl, "Mau BD2 tuong quan voi diem", x=Inches(8.05), y=sl._y_body + Inches(0.3),
   w=Inches(4.75), h=Inches(2.6))
hop(sl, Inches(0.55), Inches(5.1), Inches(7.3), Inches(1.0),
    "Trung vị giờ tự học: nhóm Đạt %s giờ, nhóm Chưa đạt %s giờ — gấp gần %d lần."
    % (vn(tv.loc["Pass", "StudyHours"]), vn(tv.loc["Fail", "StudyHours"]),
       round(tv.loc["Pass", "StudyHours"] / tv.loc["Fail", "StudyHours"])), size=15)
hop(sl, Inches(8.05), Inches(5.1), Inches(4.75), Inches(1.2),
    "Giờ tự học tương quan %s với điểm; giờ ngủ chỉ %s."
    % (vn(S["tq"]["StudyHours"], 2), vn(S["tq"]["SleepHours"], 2)), size=15)
them_notes(sl, "Mỗi biểu đồ một câu có số liệu. Đây là lúc nhóm thấy dự đoán ban đầu (giờ ngủ) "
               "sai.\nNhận xét khách quan: chỉ nói điều số liệu cho thấy (đi cùng nhau), không "
               "nói 'học nhiều làm điểm cao' — tương quan không phải nguyên nhân.")

sl = trang(prs, 6, TONG, "MODEL", "Model và kết quả")
the(sl, Inches(0.55), sl._y_body, Inches(5.6), Inches(4.6), "Cách làm",
    ["Model: KNN, K = 5", "Feature: giờ tự học, giờ ngủ, phút mạng XH", "Đưa 3 cột về 0 – 1",
     "Chia %d bạn train, %d bạn test" % (S["n_train"], S["n_test"]), "",
     "Chọn KNN vì bạn giống nhau thường có kết quả giống nhau."], size_nd=15)
H_(sl, "Mau BD3 bang nham lan", x=Inches(6.4), y=sl._y_body, w=Inches(4.2), h=Inches(2.9))
hop(sl, Inches(6.4), Inches(4.35), Inches(6.4), Inches(1.4),
    [("Độ chính xác: %s%%" % vn(S["acc"]), {"bold": True, "color": XANH_DAM}),
     "\nMốc “luôn đoán Đạt”: %s%% — model hơn %s điểm." % (vn(S["moc"]),
                                                           vn(S["acc"] - S["moc"]))],
    size=17)
them_notes(sl, "Luôn so với mốc. %s%% nghe cao, nhưng phải cao hơn %s%% mới có ý nghĩa."
               % (vn(S["acc"]), vn(S["moc"])))

sl = trang(prs, 7, TONG, "ĐÁNH GIÁ", "Đánh giá và hạn chế")
ba_cot(sl, sl._y_body, [
    ("Model sai ở đâu?", ["%d bạn bị đoán sai, đều học từ %s đến %s giờ — vùng giáp ranh "
                          "giữa hai nhóm." % (int(S["cm"][0, 1] + S["cm"][1, 0]),
                                             vn(S["sai_gio"][0]), vn(S["sai_gio"][1]))],
     XANH_DAM),
    ("Dữ liệu còn thiếu gì?", ["Dữ liệu mô phỏng, một học kỳ, một khối.",
                               "Thiếu điểm các kỳ trước, hoàn cảnh gia đình.",
                               "Chỉ thấy liên quan, chưa chứng minh nguyên nhân."], XANH_CHINH),
    ("Nếu có thêm thời gian", ["Thử K khác nhau.", "Thử bỏ cột giờ ngủ xem có giảm không."],
     TEAL)], cao=Inches(3.4), size=15)
them_notes(sl, "Chỉ ra đúng chỗ model sai — không chỉ nói 'model tốt'.")

sl = trang(prs, 8, TONG, "KẾT LUẬN", "Kết luận và nhật ký AI")
the(sl, Inches(0.55), sl._y_body, Inches(6.0), Inches(4.6), "Trả lời câu hỏi",
    ["1. Đoán được: đúng %s%%, cao hơn mốc %s%%." % (vn(S["acc"]), vn(S["moc"])),
     "2. Giờ tự học là manh mối mạnh nhất (tương quan %s)." % vn(S["tq"]["StudyHours"], 2),
     "3. Dự đoán ban đầu (giờ ngủ) sai — dữ liệu sửa lại suy nghĩ của nhóm."], size_nd=15)
the(sl, Inches(6.8), sl._y_body, Inches(5.98), Inches(4.6), "Nhật ký AI",
    ["• Hỏi: “vẽ boxplot hai nhóm bằng matplotlib”.",
     "• AI viết code; biểu đồ bị ngược thứ tự nhóm.",
     "• Nhóm tự sửa thứ tự và thêm tiêu đề tiếng Việt.",
     "• Tự kiểm chứng độ chính xác bằng bảng nhầm lẫn."], size_nd=15)
them_notes(sl, "Kết thúc bằng câu trả lời, không bằng 'em xin hết'. Sau đó hỏi đáp.")
prs.save(os.path.join(TH, "BaoCao_Mau_ThucHanh.pptx"))

# ---- kiem tra hai deck
for f in ["Template_BaoCao_ThucHanh.pptx", "BaoCao_Mau_ThucHanh.pptx"]:
    from pptx import Presentation as P
    d = P(os.path.join(TH, f))
    loi = []
    for i, s in enumerate(d.slides, 1):
        ky = sum(len(sh.text_frame.text) for sh in s.shapes if sh.has_text_frame)
        o = sum(1 for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip())
        if not s.notes_slide.notes_text_frame.text.strip():
            loi.append("slide %d thieu notes" % i)
        if ky > 620 and o < 18:
            loi.append("slide %d qua dac (%d)" % (i, ky))
    print("%-34s %d slide | %s" % (f, len(d.slides), "; ".join(loi) or "OK"))
    assert not loi

# ============================================================== NOTEBOOK
def md(*l):
    return {"cell_type": "markdown", "metadata": {}, "source": [x + "\n" for x in l]}


def code(*l):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
            "source": [x + "\n" for x in l]}


def nb(cells):
    return {"cells": cells, "metadata": {"colab": {"provenance": []},
                                         "kernelspec": {"display_name": "Python 3",
                                                        "name": "python3"},
                                         "language_info": {"name": "python"}},
            "nbformat": 4, "nbformat_minor": 0}


BUOC = [("1", "Khám phá", "Dữ liệu có bao nhiêu dòng, cột? Mỗi dòng là gì? Cột nào là target?"),
        ("2", "Làm sạch", "Ô trống, dòng trùng, giá trị phi lý, chữ viết nhiều kiểu — kiểm tra "
                          "từng loại, ghi số dòng trước/sau."),
        ("3", "EDA", "Hai biểu đồ trả lời câu hỏi dự án, mỗi biểu đồ một câu nhận xét có số."),
        ("4", "Model", "Chia train/test, huấn luyện, đo trên tập test."),
        ("5", "Đánh giá", "So với mốc đoán bừa; model sai ở đâu; hạn chế của dữ liệu."),
        ("6", "Nhật ký AI", "Hỏi AI gì, AI trả lời gì, nhóm kiểm chứng và sửa gì.")]
tpl = [md("# [Tên dự án — một câu hỏi]", "**Nhóm … · Lớp … · Thành viên và vai trò:** …", "",
          "**Nguồn dự án:** [link Science Buddies / Kaggle] · **Dữ liệu:** [link]", "",
          "Làm đủ 6 bước dưới đây. Mỗi bước kết thúc bằng một ô *Nhận xét của nhóm*."),
       code("# Nap thu vien va du lieu", "import pandas as pd", "import matplotlib.pyplot as plt",
            'df = pd.read_csv("DAN_LINK_DU_LIEU_VAO_DAY")', "df.head()")]
for so, ten, mo in BUOC:
    tpl.append(md("---", "## Bước %s — %s" % (so, ten), "", mo))
    if so != "6":
        tpl.append(code("# Buoc %s - code cua nhom" % so, ""))
    tpl.append(md("**Nhận xét của nhóm:** …"))
json.dump(nb(tpl), open(os.path.join(TH, "Template_Notebook_ThucHanh.ipynb"), "w",
                        encoding="utf-8"), ensure_ascii=False, indent=1)

mau = [md("# Thói quen nào dự đoán được kết quả học kỳ?",
          "**Nhóm Mẫu · Lớp 10A0** — notebook đi kèm `BaoCao_Mau_ThucHanh.pptx`.", "",
          "Dữ liệu: bảng khối 10 của khoá học (**mô phỏng**, %d học sinh)." % S["n"]),
       code("# Tao file du lieu (buoi that: doc tu link)",
            'du_lieu = """%s"""' % csv_text.rstrip(),
            'open("khoi10_hocky2.csv", "w", encoding="utf-8").write(du_lieu)',
            "import pandas as pd", "import matplotlib.pyplot as plt",
            'df = pd.read_csv("khoi10_hocky2.csv")', "df.head()"),
       md("---", "## Bước 1 — Khám phá"),
       code("print(df.shape)", "print(df.dtypes)", 'print(df["Result"].value_counts())'),
       md("**Nhận xét của nhóm:** %d dòng × %d cột, mỗi dòng là một học sinh; target là "
          "`Result`, %d Đạt và %d Chưa đạt — khá cân bằng." % (S["n"], S["cot"], S["n_pass"],
                                                               S["n_fail"])),
       md("---", "## Bước 2 — Làm sạch"),
       code('print("O trong:", df.isnull().sum().sum())',
            'print("Dong trung:", df.duplicated().sum())',
            'df[["StudyHours", "SleepHours", "PhutMangXH", "SoLanNopTre"]].describe().round(1)'),
       md("**Nhận xét của nhóm:** không có ô trống hay dòng trùng. Số lần nộp trễ tối đa %d — "
          "hiếm nhưng có thể, nhóm giữ lại. Bảng giữ nguyên %d dòng." % (S["max_tre"], S["n"])),
       md("---", "## Bước 3 — EDA"),
       code('fig, ax = plt.subplots(1, 2, figsize=(10, 4))',
            'df.boxplot(column="StudyHours", by="Result", ax=ax[0])',
            'df.boxplot(column="PhutMangXH", by="Result", ax=ax[1])', "plt.show()",
            'print(df[["StudyHours", "SleepHours", "PhutMangXH"]].corrwith(df["Score"]).round(2))'),
       md("**Nhận xét của nhóm:** trung vị giờ tự học nhóm Đạt %s giờ, nhóm Chưa đạt %s giờ. "
          "Giờ tự học tương quan %s với điểm, giờ ngủ chỉ %s."
          % (vn(tv.loc["Pass", "StudyHours"]), vn(tv.loc["Fail", "StudyHours"]),
             vn(S["tq"]["StudyHours"], 2), vn(S["tq"]["SleepHours"], 2))),
       md("---", "## Bước 4 — Model"),
       code("from sklearn.model_selection import train_test_split",
            "from sklearn.preprocessing import MinMaxScaler",
            "from sklearn.neighbors import KNeighborsClassifier",
            "from sklearn.metrics import accuracy_score, confusion_matrix",
            'X = df[["StudyHours", "SleepHours", "PhutMangXH"]]', 'y = df["Result"]',
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, "
            "random_state=42, stratify=y)",
            "sc = MinMaxScaler().fit(X_train)",
            "model = KNeighborsClassifier(5).fit(sc.transform(X_train), y_train)",
            "du_doan = model.predict(sc.transform(X_test))",
            'print("Do chinh xac:", round(accuracy_score(y_test, du_doan) * 100, 1), "%")'),
       md("---", "## Bước 5 — Đánh giá"),
       code('print("Moc luon doan Dat:", round((y_test == "Pass").mean() * 100, 1), "%")',
            'print(confusion_matrix(y_test, du_doan, labels=["Fail", "Pass"]))',
            'sai = X_test[y_test.values != du_doan]', "sai"),
       md("**Nhận xét của nhóm:** đúng %s%%, cao hơn mốc %s%%. Các bạn bị đoán sai đều học từ "
          "%s đến %s giờ — vùng giáp ranh. Hạn chế: dữ liệu mô phỏng, chỉ một học kỳ."
          % (vn(S["acc"]), vn(S["moc"]), vn(S["sai_gio"][0]), vn(S["sai_gio"][1]))),
       md("---", "## Bước 6 — Nhật ký AI", "",
          "| Nhóm hỏi AI | AI trả lời / viết | Nhóm kiểm chứng và sửa |", "|---|---|---|",
          "| Vẽ boxplot hai nhóm bằng matplotlib | Code boxplot | Sửa thứ tự nhóm, thêm tiêu đề |",
          "| Vì sao phải đưa cột về 0 – 1 với KNN? | Giải thích khoảng cách bị cột lớn lấn át "
          "| Đối chiếu với Bài 6, chạy thử khi không đưa về 0 – 1 |")]
p = os.path.join(TH, "Notebook_Mau_ThucHanh.ipynb")
json.dump(nb(mau), open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
chay_thu(p, phai_mo_khoa=False)
print("Bao cao mau: acc %.1f%% | moc %.1f%% | sai o gio %s" % (S["acc"], S["moc"], S["sai_gio"]))
