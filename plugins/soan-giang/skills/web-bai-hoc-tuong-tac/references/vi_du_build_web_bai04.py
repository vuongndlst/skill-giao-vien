# -*- coding: utf-8 -*-
"""Trang web bai hoc Bai 4 — Thong ke va xac suat (mach moi, ban 2).

Moi chang theo khung su pham: muc tieu -> cau hoi mo dau -> dinh nghia chuan -> vi du dang bang
-> tu thu -> loi hay gap -> tom tat -> checkpoint (goi y lan sai dau, loi giai tu lan hai).
Thuat ngu khop SGK Toan 10 (so trung binh, trung vi, mot, gia tri bat thuong, phuong sai,
do lech chuan, xac suat co dien n(A)/n(Omega)).
Moi con so doc tu so_lieu.json hoac tinh lai tu khoi10_hocky2.csv — khong go tay.
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(BAI), "_Chung"))
from lib_web import BaiWeb
from lib_slide import doc_so_lieu, vn

S = doc_so_lieu(HERE)
df = pd.read_csv(os.path.join(BAI, "Colab", "khoi10_hocky2.csv"))
BAY = S["bay_gia_tri"]
TB7, TV7 = vn(S["bay_tb"]), str(S["bay_tv"])
N_DAT_HOC4 = int(((df.StudyHours > 4) & (df.Result == "Pass")).sum())
N_DAT_MANG = int(((df.PhutMangXH > 300) & (df.Result == "Pass")).sum())
assert N_DAT_HOC4 == round(S["p_hoc4"] * S["n_hoc4"] / 100)

MOC = []
for i in range(0, 14):
    x = i * 0.5
    nhom = df[df.StudyHours > x]
    MOC.append({"x": x, "n": int(len(nhom)),
                "p": round(100 * float((nhom.Result == "Pass").mean()), 1) if len(nhom) else 0})

# vi du do lech chuan: 6 nguoi trong hinh GfG (chia cho n nhu SGK Toan 10)
CAO = [150, 155, 160, 165, 170, 175]
TBC = sum(CAO) / len(CAO)
LECH = [c - TBC for c in CAO]
BP = [d * d for d in LECH]
PS = sum(BP) / len(CAO)
DLC = PS ** 0.5


def s(x, d=2):
    return ("%.*f" % (d, x)).replace(".", ",").replace("-", "−")


W = BaiWeb(4, "Thống kê và xác suất", "Phần A · Nền tảng dữ liệu",
           "Một con số có đủ để mô tả cả một lớp không?",
           ["Đầu giờ con đã nhìn hai lớp <b>10A1</b> và <b>10A8</b>: điểm trung bình gần bằng "
            "nhau (%s và %s). Vậy hai lớp có học lực giống nhau không?"
            % (vn(S["tb_10A1"], 2), vn(S["tb_10A8"], 2)),
            "Năm chặng dưới đây giúp con trả lời bằng số liệu. Mọi ví dụ lấy từ <b>bảng dữ liệu "
            "%d học sinh khối 10</b> — bảng mô phỏng, dựng giống một khối lớp thật để luyện tập, "
            "cũng là bảng con mở trên Colab." % S["n_tong"],
            "Nhiều khái niệm con đã gặp ở chương Thống kê, Toán 10. Ở đây con dùng lại chúng để "
            "đọc dữ liệu như một người làm Machine Learning."],
           BAI,
           muc_tieu=["Tính và giải thích được số trung bình, trung vị, mốt của một dãy số liệu.",
                     "Nhận ra giá trị bất thường và chọn đúng con số đại diện.",
                     "Dùng độ lệch chuẩn để so sánh mức phân tán của hai nhóm.",
                     "Tính xác suất và xác suất có điều kiện bằng cách đếm trong bảng dữ liệu.",
                     "Đọc đúng một dự đoán dạng xác suất của model Machine Learning."])

# ============================================================== CHANG 1
c = W.chang("Số đặc trưng đo xu thế trung tâm", "Con số ở giữa", 6,
            "tính được số trung bình, trung vị, mốt của một dãy số liệu và biết lệnh Pandas "
            "tương ứng.",
            khoi_dong="Muốn tóm tắt cả một cột số bằng <b>một con số</b> — ví dụ “một bạn khối "
                      "10 dùng mạng xã hội bao lâu mỗi ngày?” — con chọn con số nào?")
c.p("Các số đặc trưng đo <b>xu thế trung tâm</b> cho biết dữ liệu “tập trung” quanh giá trị "
    "nào. Có ba số hay dùng, mỗi số hiểu chữ “ở giữa” theo một cách.")
c.dinh_nghia("Số trung bình (mean)",
             "Tổng tất cả các giá trị chia cho số giá trị.",
             "Với n giá trị x<sub>1</sub>, x<sub>2</sub>, …, x<sub>n</sub>: &nbsp; "
             '<span class="frac"><span>x<sub>1</sub> + x<sub>2</sub> + … + x<sub>n</sub></span>'
             "<span>n</span></span>, ký hiệu x̄ (đọc là “x ngang”).")
c.anh("Minh hoa cong thuc tinh trung binh cong", "Công thức số trung bình",
      chu_giai=[("Mean (X̄)", "Số trung bình"), ("Sum Of Values", "Tổng các giá trị"),
                ("Number Of Values", "Số giá trị")])
c.dinh_nghia("Trung vị (median)",
             "Sắp xếp dãy theo thứ tự <b>không giảm</b>, trung vị là giá trị đứng chính giữa. "
             "Nếu số giá trị n là số chẵn, trung vị là <b>trung bình cộng của hai giá trị đứng "
             "giữa</b>.",
             "n lẻ: giá trị thứ <span class=\"frac\"><span>n + 1</span><span>2</span></span> · "
             "n chẵn: trung bình của giá trị thứ <span class=\"frac\"><span>n</span><span>2</span>"
             "</span> và thứ <span class=\"frac\"><span>n</span><span>2</span></span> + 1")
c.anh("Minh hoa cong thuc median khi so phan tu le", "Trung vị khi n lẻ",
      chu_giai=[("Median", "Trung vị"), ("N = Odd Number", "n là số lẻ"),
                ("th Term", "giá trị thứ …")])
c.anh("Minh hoa cong thuc median khi so phan tu chan", "Trung vị khi n chẵn",
      chu_giai=[("N = Even Number", "n là số chẵn"), ("term", "giá trị (số hạng) thứ …")])
c.dinh_nghia("Mốt (mode)",
             "Giá trị xuất hiện <b>nhiều lần nhất</b> (có tần số lớn nhất). Một dãy có thể có "
             "nhiều mốt. Mốt dùng được cả với dữ liệu dạng chữ — ví dụ lớp nào đông học sinh "
             "nhất.")
c.anh("Minh hoa dinh nghia mode", "Mốt là giá trị có tần số lớn nhất",
      chu_giai=[("Mode", "Mốt"), ("Highest Frequency Term", "Giá trị có tần số lớn nhất")])
c.vi_du("7 học sinh trong bảng khối 10",
        "Số phút dùng mạng xã hội mỗi ngày của 7 bạn (%s): <b>%s</b>."
        % (", ".join(S["bay_id"]), " · ".join(str(v) for v in BAY)),
        ["Bước", "Làm gì", "Kết quả"],
        [["1", "Sắp xếp theo thứ tự không giảm", " · ".join(str(v) for v in sorted(BAY))],
         ["2", "Cộng tất cả các giá trị", "%s = %d" % (" + ".join(str(v) for v in BAY), sum(BAY))],
         ["3", "Số trung bình = tổng : số giá trị", "%d : 7 ≈ <b>%s phút</b>" % (sum(BAY), TB7)],
         ["4", "n = 7 lẻ → trung vị là giá trị thứ (7 + 1) : 2 = 4", "<b>%s phút</b>" % TV7],
         ["5", "Mốt: có giá trị nào lặp lại không?", "Không — mỗi giá trị xuất hiện một lần"]],
        ket_luan="Hai con số “ở giữa” lệch nhau hơn 20 phút. Chặng 2 giải thích vì sao.",
        nhan_manh=[2, 3])
c.bang(["Số đặc trưng", "Cách tính", "Lệnh Pandas"],
       [["Số trung bình", "Tổng chia số giá trị", "<code>df[\"cột\"].mean()</code>"],
        ["Trung vị", "Sắp xếp, lấy giá trị giữa", "<code>df[\"cột\"].median()</code>"],
        ["Mốt", "Giá trị có tần số lớn nhất", "<code>df[\"cột\"].mode()</code>"]])
c.loi_hay_gap("Tìm trung vị mà <b>quên sắp xếp</b> dãy trước.",
              "Với n chẵn, lấy một trong hai giá trị giữa thay vì <b>trung bình của cả hai</b>.",
              "Nghĩ rằng trung vị luôn là một giá trị có trong dãy — với n chẵn thì chưa chắc.")
c.video("h8EYEJ32oQ8", "Khan Academy — Statistics intro: Mean, median, and mode",
        "tiếng Anh, có phụ đề (CC); không bắt buộc — xem nếu con muốn thêm ví dụ")
c.tom_tat("Số trung bình cộng mọi giá trị; trung vị là giá trị đứng giữa dãy đã sắp xếp; mốt "
          "là giá trị gặp nhiều nhất.")
c.doc_them(("Mean, Median and Mode", "https://www.geeksforgeeks.org/maths/mean-median-mode/",
            "GeeksforGeeks, tiếng Anh"))
c.cau(
    W.mc("Dãy số liệu: 4 · 6 · 6 · 9 · 10. Trung vị của dãy bằng bao nhiêu?", "6",
         ["7", "9", "8"],
         "Dãy đã sắp xếp, n = 5 lẻ nên trung vị là giá trị thứ 3: 6. Số 7 là số trung bình "
         "(35 : 5).",
         goi_y="Dãy đã sắp xếp chưa? Có mấy giá trị — lẻ hay chẵn? Giá trị thứ mấy đứng giữa?"),
    W.mc("Dãy 6 giá trị đã sắp xếp: 2 · 4 · 5 · 7 · 8 · 9. Trung vị bằng bao nhiêu?", "6",
         ["5", "7", "5,8"],
         "n = 6 chẵn nên trung vị là trung bình hai giá trị thứ 3 và thứ 4: (5 + 7) : 2 = 6. "
         "5,8 là số trung bình của cả dãy.",
         goi_y="Với n chẵn, không có một giá trị nào đứng chính giữa. Nhìn lại định nghĩa."),
    W.dd("Chọn lệnh Pandas đúng cho mỗi chỗ trống.",
         "Lệnh {0} tính số trung bình của một cột, còn lệnh {1} tính trung vị.",
         [(".mean()", [".median()", ".mode()", ".sum()"]),
          (".median()", [".mean()", ".mode()", ".max()"])],
         "mean = số trung bình, median = trung vị, mode = mốt.",
         goi_y="Tên lệnh chính là tên tiếng Anh của số đặc trưng — xem bảng cuối chặng."))

# ============================================================== CHANG 2
c = W.chang("Giá trị bất thường và lựa chọn con số đại diện", "Giá trị bất thường", 4,
            "giải thích được vì sao số trung bình bị giá trị bất thường kéo lệch còn trung vị "
            "thì không, và chọn đúng con số đại diện.",
            khoi_dong="Trong 7 bạn ở chặng 1, bạn cuối dùng mạng %d phút mỗi ngày — hơn 7 tiếng. "
                      "Nếu con số đó còn lớn hơn nữa, số trung bình và trung vị thay đổi thế nào?"
                      % BAY[-1])
c.demo_tb_tv("số trung bình và trung vị", "Sửa ô màu vàng (bạn thứ 7) thành 1000, rồi 2000. "
             "Quan sát hai ô kết quả.", BAY, len(BAY) - 1)
c.vi_du("đổi một giá trị",
        "So sánh dãy gốc với dãy sau khi đổi %d thành 1000:" % BAY[-1],
        ["", "Dãy gốc", "Đổi %d → 1000" % BAY[-1]],
        [["Số trung bình", "%s phút" % TB7, "<b>%s phút</b>" % vn(S["bay_tb_1000"])],
         ["Trung vị", "%s phút" % TV7, "<b>%s phút</b>" % str(S["bay_tv_1000"])]],
        ket_luan="Số trung bình cộng mọi giá trị nên bị kéo theo. Trung vị chỉ phụ thuộc vị trí "
                 "— bạn thứ 7 vẫn đứng cuối dãy, giá trị thứ 4 vẫn là %s." % TV7)
c.dinh_nghia("Giá trị bất thường (ngoại lai, outlier)",
             "Giá trị khác biệt hẳn so với phần lớn các giá trị còn lại của dãy.",
             "Khi dãy có giá trị bất thường, nên dùng <b>trung vị</b> làm con số đại diện.")
c.anh("Minh hoa cac loai gia tri ngoai lai", "Ba dạng giá trị bất thường",
      chu_giai=[("Types of Outliers", "Các dạng giá trị bất thường"),
                ("Global Outliers", "Bất thường toàn cục — tách khỏi toàn bộ dữ liệu"),
                ("Contextual Outliers", "Bất thường theo bối cảnh — ví dụ 35 °C vào tháng 12"),
                ("Collective Outliers", "Bất thường theo cụm — một nhóm nhỏ cùng lạ")])
c.anh("Trung binh bi keo lech", "Phút mạng xã hội của %d học sinh: trung bình %s, trung vị %s "
      "— vài bạn dùng rất nhiều kéo số trung bình sang phải"
      % (S["n_tong"], vn(S["tb_mang"]), vn(S["tv_mang"], 0)))
c.hop("chu-y", "Giá trị bất thường không phải lúc nào cũng là lỗi",
      "Một bạn học 7 giờ và được 9,8 điểm là hiếm nhưng có thể — cần giữ. Một bạn học 25 giờ "
      "mỗi ngày là lỗi nhập liệu — cần sửa. Bài 6 con sẽ tự phân biệt hai trường hợp này.")
c.loi_hay_gap("Thấy giá trị lạ là xoá ngay, không kiểm tra nó có thể xảy ra thật không.",
              "Dùng số trung bình để mô tả dữ liệu có vài giá trị rất lớn (thu nhập, phút mạng "
              "xã hội…).")
c.tom_tat("Giá trị bất thường kéo số trung bình về phía nó; trung vị thì không. Dữ liệu có giá "
          "trị bất thường nên dùng trung vị.")
c.cau(
    W.mc("Vài bạn dùng mạng xã hội rất nhiều. Muốn mô tả “một bạn bình thường dùng mạng bao "
         "lâu”, nên dùng số đặc trưng nào?",
         "Trung vị, vì không bị giá trị bất thường kéo lệch",
         ["Số trung bình, vì dùng đến mọi giá trị của dãy", "Giá trị lớn nhất, vì dễ nhận ra nhất",
          "Mốt, vì luôn là giá trị đứng giữa dãy"],
         "Giá trị bất thường kéo số trung bình về phía nó; trung vị chỉ phụ thuộc vị trí.",
         goi_y="Nhớ lại phần Tự thử: khi đổi số cuối thành 1000, ô nào đứng yên?"),
    W.ds("Đổi giá trị lớn nhất của một dãy 7 số thành một số còn lớn hơn nữa thì trung vị "
         "của dãy không đổi.", True,
         "Giá trị lớn nhất vẫn đứng cuối dãy, giá trị thứ 4 vẫn là giá trị thứ 4.",
         goi_y="Sau khi đổi, thứ tự sắp xếp của dãy có thay đổi không?"))

# ============================================================== CHANG 3
c = W.chang("Số đặc trưng đo mức độ phân tán", "Độ lệch chuẩn", 6,
            "nêu được các bước tính phương sai, độ lệch chuẩn và dùng độ lệch chuẩn để so "
            "sánh mức phân tán của hai nhóm.",
            khoi_dong="10A1 và 10A8 có số trung bình gần bằng nhau. Làm sao biết điểm lớp nào "
                      "<b>đồng đều</b> hơn?")
c.p("Số trung bình chỉ cho biết dữ liệu tập trung quanh đâu, chưa cho biết các giá trị "
    "<b>tản ra</b> hay <b>chụm lại</b>. Cần một số đặc trưng đo <b>mức độ phân tán</b>.")
c.dinh_nghia("Phương sai và độ lệch chuẩn",
             "<b>Độ lệch</b> của một giá trị là hiệu của giá trị đó với số trung bình. "
             "<b>Phương sai</b> là trung bình cộng các bình phương độ lệch. <b>Độ lệch chuẩn</b> "
             "là căn bậc hai của phương sai — nó cho biết các giá trị thường cách số trung bình "
             "bao xa, và có cùng đơn vị với dữ liệu.",
             'Phương sai s<sup>2</sup> = <span class="frac"><span>(x<sub>1</sub> − x̄)<sup>2</sup>'
             " + … + (x<sub>n</sub> − x̄)<sup>2</sup></span><span>n</span></span> &nbsp;·&nbsp; "
             "Độ lệch chuẩn s = √s<sup>2</sup>")
c.anh("Minh hoa chieu cao cua sau nguoi phan tan the nao", "Chiều cao (cm) của 6 người",
      chu_giai=[("How spread out are people's Height?", "Chiều cao của mọi người tản ra đến mức "
                                                         "nào?")])
c.vi_du("độ lệch chuẩn chiều cao 6 người",
        "Chiều cao: %s cm. Số trung bình x̄ = %d : 6 = <b>%s cm</b>."
        % (" · ".join(str(v) for v in CAO), sum(CAO), s(TBC, 1)),
        ["Chiều cao x (cm)", "Độ lệch x − x̄", "Bình phương (x − x̄)<sup>2</sup>"],
        [[str(c_), s(d, 1), s(b, 2)] for c_, d, b in zip(CAO, LECH, BP)] +
        [["Tổng", "0", "<b>%s</b>" % s(sum(BP), 2)]],
        ket_luan="Phương sai s<sup>2</sup> = %s : 6 ≈ %s · Độ lệch chuẩn s = √%s ≈ <b>%s cm</b>: "
                 "chiều cao mỗi người thường cách số trung bình khoảng %s cm."
                 % (s(sum(BP), 1), s(PS, 2), s(PS, 2), s(DLC, 2), s(DLC, 1)),
        nhan_manh=[len(CAO)])
c.anh("Minh hoa do lech cua tung gia tri so voi trung binh", "Độ lệch của từng người so với số "
      "trung bình 162,5 cm",
      chu_giai=[("Step 2: Deviation from the mean", "Bước 2: độ lệch so với số trung bình"),
                ("Mean", "Số trung bình")])
c.anh("Minh hoa ket qua tinh do lech chuan", "Kết quả: độ lệch chuẩn ≈ 8,5 cm",
      chu_giai=[("Step 4: Calculate the Standard Deviation", "Bước 4: tính độ lệch chuẩn"),
                ("Square root of Variance", "Căn bậc hai của phương sai"),
                ("Standard Deviation shows the typical distance from the mean",
                 "Độ lệch chuẩn cho biết khoảng cách điển hình tới số trung bình")])
c.vi_du("so sánh hai lớp đầu giờ", None, ["Lớp", "Số trung bình", "Độ lệch chuẩn", "Nhận xét"],
        [["10A1", vn(S["tb_10A1"], 2), vn(S["dlc_10A1"], 2), "Điểm tản ra hơn"],
         ["10A8", vn(S["tb_10A8"], 2), vn(S["dlc_10A8"], 2), "Điểm đồng đều hơn"]],
        ket_luan="Số trung bình gần bằng nhau nhưng độ lệch chuẩn khác nhau: một con số không "
                 "đủ để mô tả cả một lớp.", nhan_manh=[1])
c.anh("Hai lop gan cung trung binh", "Phân bố điểm của 10A1 và 10A8 — 10A8 chụm quanh số trung "
      "bình, 10A1 trải rộng hơn")
c.loi_hay_gap("Cộng các độ lệch rồi chia n — tổng các độ lệch luôn bằng 0, nên phải <b>bình "
              "phương</b> trước.",
              "Quên lấy căn bậc hai: phương sai có đơn vị cm², độ lệch chuẩn mới có đơn vị cm.",
              "Nghĩ độ lệch chuẩn lớn là lớp học giỏi hơn — nó chỉ nói mức phân tán.")
c.video("SzZ6GpcfoQY", "StatQuest — Calculating the Mean, Variance and Standard Deviation",
        "tiếng Anh, có phụ đề; xem từ đầu tới phút 7", ket_thuc=420)
c.tom_tat("Độ lệch chuẩn đo các giá trị tản ra quanh số trung bình bao xa: càng nhỏ càng đồng "
          "đều.")
c.doc_them(("Standard Deviation Formula",
            "https://www.geeksforgeeks.org/maths/standard-deviation-formula/",
            "GeeksforGeeks, tiếng Anh"))
c.cau(
    W.mc("Lớp A và lớp B cùng có số trung bình 6,0. Độ lệch chuẩn của lớp A là 0,5, của lớp B "
         "là 2,5. Nhận xét nào đúng?",
         "Điểm lớp A đồng đều hơn điểm lớp B",
         ["Điểm lớp B đồng đều hơn điểm lớp A", "Học lực hai lớp giống hệt nhau",
          "Lớp B học giỏi hơn lớp A"],
         "Độ lệch chuẩn nhỏ nghĩa là các điểm nằm sát số trung bình, tức là đồng đều hơn.",
         goi_y="Độ lệch chuẩn đo điều gì: mức giỏi hay mức tản ra?"),
    W.sx("Sắp xếp các bước tính độ lệch chuẩn theo đúng thứ tự.",
         ["Tính số trung bình của dãy", "Tính độ lệch của từng giá trị",
          "Tính trung bình các bình phương độ lệch", "Lấy căn bậc hai của phương sai"],
         "Số trung bình → độ lệch → phương sai → độ lệch chuẩn.",
         goi_y="Muốn có độ lệch, cần biết số trung bình trước. Bước cuối cho ra đơn vị cm."),
    W.mc("Độ lệch chuẩn của một dãy số liệu bằng 0. Điều đó nghĩa là gì?",
         "Mọi giá trị trong dãy đều bằng nhau",
         ["Mọi giá trị trong dãy đều bằng 0", "Dãy số liệu không có giá trị nào",
          "Số trung bình bằng đúng trung vị"],
         "Không giá trị nào lệch khỏi số trung bình, tức là tất cả bằng nhau — không nhất thiết "
         "bằng 0.",
         goi_y="Độ lệch chuẩn bằng 0 thì mọi độ lệch x − x̄ bằng bao nhiêu?"))

# ============================================================== CHANG 4
c = W.chang("Xác suất và xác suất có điều kiện", "Xác suất", 6,
            "tính được xác suất bằng cách đếm trong bảng dữ liệu, và tính lại xác suất khi biết "
            "thêm một điều kiện.",
            khoi_dong="Chọn ngẫu nhiên một bạn khối 10. Khả năng bạn ấy Đạt là bao nhiêu? Nếu "
                      "biết thêm bạn ấy tự học hơn 4 giờ mỗi ngày thì sao?")
c.dinh_nghia("Xác suất của biến cố",
             "Xác suất của biến cố A là số đo khả năng A xảy ra, nằm từ 0 (không thể xảy ra) "
             "đến 1 (chắc chắn xảy ra). Khi các kết quả có khả năng như nhau:",
             'P(A) = <span class="frac"><span>n(A)</span><span>n(Ω)</span></span> '
             "— n(A): số kết quả thuận lợi cho A; n(Ω): số kết quả có thể.")
c.anh("Minh hoa cong thuc xac suat co ban", "Công thức xác suất cổ điển",
      chu_giai=[("Event", "Biến cố"), ("Number of favourable outcomes", "Số kết quả thuận lợi"),
                ("Total number of possible outcomes", "Tổng số kết quả có thể")])
c.dinh_nghia("Xác suất có điều kiện",
             "Xác suất của A <b>khi biết</b> B đã xảy ra, ký hiệu P(A | B). Với bảng dữ liệu: "
             "chỉ đếm trong nhóm thoả B.",
             'P(A | B) = <span class="frac"><span>số trường hợp có cả A và B</span><span>số '
             "trường hợp có B</span></span> — Toán 12 sẽ học kỹ hơn.")
c.vi_du("xác suất Đạt trong bảng khối 10", None,
        ["Nhóm (điều kiện đã biết)", "Số học sinh", "Số học sinh Đạt", "Xác suất Đạt"],
        [["Cả khối — chưa biết gì thêm", str(S["n_tong"]), str(S["n_dat"]),
          "%d : %d ≈ %s%%" % (S["n_dat"], S["n_tong"], vn(S["p_dat"]))],
         ["Tự học hơn 4 giờ mỗi ngày", str(S["n_hoc4"]), str(N_DAT_HOC4),
          "%d : %d ≈ <b>%s%%</b>" % (N_DAT_HOC4, S["n_hoc4"], vn(S["p_hoc4"]))],
         ["Dùng mạng hơn 300 phút mỗi ngày", str(S["n_mang300"]), str(N_DAT_MANG),
          "%d : %d = %s%%" % (N_DAT_MANG, S["n_mang300"], vn(S["p_mang300"]))]],
        ket_luan="Biết thêm một điều kiện thì mẫu số đổi thành số học sinh của nhóm đó — và xác "
                 "suất có thể thay đổi rất nhiều.", nhan_manh=[1])
c.anh("Xac suat Dat khi biet them", "Tỉ lệ Đạt của cả khối và của hai nhóm điều kiện")
c.demo_truot("xác suất Đạt khi biết giờ tự học",
             "Kéo thanh trượt để đổi điều kiện. Máy đếm lại trong nhóm mới rồi chia.",
             "Điều kiện: tự học <b>hơn</b> {x} giờ mỗi ngày", MOC, "Số học sinh trong nhóm",
             "Xác suất Đạt trong nhóm", 1, 8)
c.hop("chu-y", "Hai điều cần cẩn thận",
      "<b>Nhóm càng nhỏ, con số càng kém tin cậy:</b> nhóm dùng mạng hơn 300 phút chỉ có %d "
      "học sinh — thêm hoặc bớt 1 bạn là xác suất đổi 10 điểm phần trăm.<br><b>Liên quan không "
      "có nghĩa là gây ra:</b> xác suất Đạt thấp ở nhóm đó chưa chứng minh mạng xã hội làm "
      "học sinh trượt." % S["n_mang300"])
c.loi_hay_gap("Tính xác suất có điều kiện nhưng vẫn chia cho cả khối %d học sinh." % S["n_tong"],
              "Hiểu xác suất 0,96 là “chắc chắn” — chỉ xác suất 1 mới là chắc chắn.")
c.video("_IgyaD7vOOA", "StatQuest — Conditional Probabilities, Clearly Explained",
        "tiếng Anh, có phụ đề; không bắt buộc")
c.tom_tat("Xác suất = đếm rồi chia. Biết thêm điều kiện B thì chỉ đếm và chia trong nhóm "
          "thoả B.")
c.doc_them(("Probability Formulas", "https://www.geeksforgeeks.org/maths/probability-formulas/",
            "GeeksforGeeks, tiếng Anh"))
c.cau(
    W.mc("Khối 10 có %d học sinh Đạt trong %d học sinh. Chọn ngẫu nhiên một bạn, xác suất "
         "chọn được bạn Đạt xấp xỉ bao nhiêu?" % (S["n_dat"], S["n_tong"]),
         "%s%%" % vn(S["p_dat"]),
         ["%s%%" % vn(100 - S["p_dat"]), "%s%%" % vn(S["p_hoc4"]), "50,0%"],
         "n(A) = %d, n(Ω) = %d → %d : %d ≈ %s%%." % (S["n_dat"], S["n_tong"], S["n_dat"],
                                                     S["n_tong"], vn(S["p_dat"])),
         goi_y="Số kết quả thuận lợi là bao nhiêu, tổng số kết quả là bao nhiêu?"),
    W.dd("Chọn cụm từ đúng cho mỗi chỗ trống.",
         "P(Đạt | tự học hơn 4 giờ): tử số là {0}, mẫu số là {1}.",
         [("số học sinh vừa Đạt vừa tự học hơn 4 giờ",
           ["số học sinh Đạt của cả khối", "số học sinh tự học hơn 4 giờ",
            "tổng số học sinh cả khối"]),
          ("số học sinh tự học hơn 4 giờ",
           ["tổng số học sinh cả khối", "số học sinh Đạt của cả khối",
            "số học sinh vừa Đạt vừa tự học hơn 4 giờ"])],
         "Chỉ đếm trong nhóm đã biết: mẫu số là cả nhóm tự học hơn 4 giờ, tử số là những bạn "
         "Đạt trong nhóm đó.",
         goi_y="Điều kiện đứng sau dấu | cho biết con đếm trong nhóm nào."),
    W.ds("Xác suất Đạt của một bạn là 0,96 nghĩa là bạn đó chắc chắn sẽ Đạt.", False,
         "0,96 là rất có khả năng, nhưng chỉ xác suất 1 mới là chắc chắn: cứ 100 bạn như vậy "
         "vẫn có khoảng 4 bạn không Đạt.",
         goi_y="Xác suất bằng bao nhiêu thì mới là “chắc chắn xảy ra”?"))

# ============================================================== CHANG 5
c = W.chang("Thống kê và xác suất trong Machine Learning", "Nối với ML", 3,
            "giải thích được vì sao Machine Learning cần thống kê và xác suất, và đọc đúng một "
            "dự đoán dạng xác suất.",
            khoi_dong="Một ứng dụng báo: “bạn có 80% khả năng Đạt học kỳ này”. Con hiểu câu đó "
                      "thế nào?")
c.p("Model Machine Learning học từ một <b>mẫu</b> dữ liệu — ví dụ %d học sinh trong bảng khối "
    "10 — để dự đoán cho những học sinh nó chưa gặp. Vì chỉ thấy một phần, mọi dự đoán đều có "
    "<b>độ không chắc chắn</b>; xác suất là cách nói ra độ không chắc chắn đó." % S["n_tong"])
c.anh("Minh hoa vi sao xac suat quan trong voi Machine Learning", "Từ tổng thể lấy mẫu, phân "
      "tích mẫu, xây model để dự đoán cho tổng thể",
      chu_giai=[("Population — all possible data", "Tổng thể — toàn bộ dữ liệu có thể có"),
                ("Sampled Data", "Mẫu — phần dữ liệu thu được"),
                ("Data Collection", "Thu thập dữ liệu"),
                ("Exploratory Data Analysis", "Phân tích khám phá dữ liệu"),
                ("Building Model — Predicting about Population", "Xây model — dự đoán cho tổng thể"),
                ("Inference", "Suy luận")])
c.anh("Minh hoa cac ung dung cua xac suat trong Machine Learning", "Sáu ứng dụng của xác suất "
      "trong Machine Learning",
      chu_giai=[("Classification Algorithms", "Thuật toán phân loại"),
                ("Hidden Markov Models", "Mô hình Markov ẩn"),
                ("Anomaly Detection", "Phát hiện bất thường"),
                ("Reinforcement Learning", "Học tăng cường"),
                ("Bayesian Inference", "Suy luận Bayes"),
                ("Uncertainty Estimation", "Ước lượng độ không chắc chắn")])
c.hop("ml", "Đọc đúng một dự đoán",
      "“80% khả năng Đạt” nghĩa là: trong 10 học sinh có đặc điểm giống vậy, khoảng 8 bạn "
      "Đạt. Không có nghĩa là bạn ấy chắc chắn Đạt, cũng không có nghĩa là bạn ấy được 8 điểm.")
c.bang(["Hôm nay con học", "Sẽ dùng lại ở"],
       [["Trung vị, giá trị bất thường", "Bài 6 — làm sạch dữ liệu"],
        ["Độ lệch chuẩn, mức phân tán", "Bài 5, Bài 7 — khoảng cách, chuẩn bị feature"],
        ["Xác suất", "Bài 13 — hồi quy logistic trả về xác suất"],
        ["Xác suất có điều kiện", "Bài 15 — Naïve Bayes"]])
c.tom_tat("Model học từ mẫu nên dự đoán luôn kèm độ không chắc chắn — và được nói ra bằng xác "
          "suất.")
c.doc_them(("Probability in Machine Learning",
            "https://www.geeksforgeeks.org/machine-learning/probability-in-machine-learning/",
            "GeeksforGeeks, tiếng Anh"))
c.cau(
    W.mc("Model dự đoán một bạn có 80% khả năng Đạt. Cách hiểu nào đúng nhất?",
         "Mười bạn như vậy thì khoảng tám bạn Đạt",
         ["Bạn ấy chắc chắn sẽ Đạt kỳ thi này", "Bạn ấy sẽ được đúng 8 điểm kỳ thi này",
          "Model dự đoán đúng 80% mọi học sinh"],
         "Xác suất nói về tần suất trong nhiều trường hợp giống nhau — không phải điểm số, không "
         "phải độ chính xác của model.",
         goi_y="Đọc lại khung “Đọc đúng một dự đoán”."),
    W.ma_("Theo hình “Sáu ứng dụng của xác suất”, những ứng dụng nào dưới đây có trong hình?",
          ["Phát hiện bất thường (Anomaly Detection)", "Suy luận Bayes (Bayesian Inference)"],
          ["Đưa dữ liệu về cùng thang đo (Feature Scaling)",
           "Làm sạch dữ liệu (Data Cleaning)"],
          "Hình liệt kê: phân loại, mô hình Markov ẩn, phát hiện bất thường, học tăng cường, suy "
          "luận Bayes, ước lượng độ không chắc chắn.",
          img="Minh hoa cac ung dung cua xac suat trong Machine Learning",
          goi_y="Đối chiếu từng phương án với sáu dòng trong hình và bảng chú giải."))

# ============================================================== NGAN HANG CUOI BAI
B7 = ", ".join(str(v) for v in BAY)
W.cuoi(
    W.mc("Bảy học sinh dùng mạng xã hội %s phút mỗi ngày. Trung vị bằng bao nhiêu phút?" % B7,
         TV7 + " phút", [TB7 + " phút", "182 phút", "108 phút"],
         "n = 7 lẻ → giá trị thứ 4 của dãy đã sắp xếp: %s. %s là số trung bình." % (TV7, TB7)),
    W.mc("Bảy học sinh dùng mạng xã hội %s phút mỗi ngày. Số trung bình xấp xỉ bao nhiêu phút?"
         % B7, TB7 + " phút", [TV7 + ",0 phút", "182,0 phút", "226,5 phút"],
         "Tổng %d chia 7 ≈ %s." % (sum(BAY), TB7)),
    W.mc("Trong dãy %s, đổi 445 thành 1000. Số trung bình và trung vị thay đổi thế nào?" % B7,
         "Số trung bình tăng, trung vị giữ nguyên",
         ["Cả hai cùng tăng lên như nhau", "Trung vị tăng, số trung bình giữ nguyên",
          "Cả hai cùng giữ nguyên như cũ"],
         "Số trung bình cộng cả 1000 nên tăng lên %s; giá trị thứ 4 vẫn là %s."
         % (vn(S["bay_tb_1000"]), TV7)),
    W.mc("Nhìn hai biểu đồ phân bố điểm. Lớp nào có điểm đồng đều hơn, và vì sao?",
         "10A8, vì độ lệch chuẩn nhỏ hơn",
         ["10A1, vì số trung bình cao hơn", "10A1, vì độ lệch chuẩn lớn hơn",
          "Như nhau, vì số trung bình gần bằng"],
         "Độ lệch chuẩn 10A8 là %s, nhỏ hơn %s của 10A1." % (vn(S["dlc_10A8"], 2),
                                                             vn(S["dlc_10A1"], 2)),
         img="Hai lop gan cung trung binh"),
    W.mc("Nhìn biểu đồ phút mạng xã hội. Vì sao đường số trung bình nằm bên phải đường trung "
         "vị?", "Có vài bạn dùng mạng xã hội rất nhiều",
         ["Đa số các bạn dùng trên 150 phút", "Số trung bình luôn lớn hơn trung vị",
          "Biểu đồ được vẽ lệch sang bên phải"],
         "Vài giá trị rất lớn kéo số trung bình về phía chúng; trung vị không bị kéo.",
         img="Trung binh bi keo lech"),
    W.mc("Nhìn biểu đồ. Biết một bạn dùng mạng hơn 300 phút mỗi ngày, xác suất bạn ấy Đạt là "
         "bao nhiêu?", vn(S["p_mang300"]) + "%",
         [vn(S["p_dat"]) + "%", vn(S["p_hoc4"]) + "%", "80,0%"],
         "Cột của nhóm dùng mạng hơn 300 phút: %s%%." % vn(S["p_mang300"]),
         img="Xac suat Dat khi biet them"),
    W.mc("Hai biểu đồ hộp (box plot) của nhóm Plot A và Plot B. Đường kẻ ngang giữa mỗi hộp là "
         "trung vị. Nhóm nào có trung vị cao hơn?", "Nhóm Plot B",
         ["Nhóm Plot A", "Hai nhóm bằng nhau", "Không đọc được từ hình"],
         "Đường giữa hộp của Plot B nằm cao hơn của Plot A.",
         img="Minh hoa bieu do hop so sanh hai nhom du lieu"),
    W.mc("Biểu đồ cột cho biết số trận đã chơi (Games Played) của bốn bạn. Số trận trung bình "
         "của bốn bạn là bao nhiêu?", "6,75 trận", ["6,00 trận", "7,00 trận", "9,00 trận"],
         "(5 + 7 + 9 + 6) : 4 = 27 : 4 = 6,75 trận.",
         img="Minh hoa bieu do cot so tran da choi"),
    W.mc("Chiều cao sáu người có số trung bình 162,5 cm, độ lệch chuẩn 8,5 cm. Câu nào mô tả "
         "đúng?", "Chiều cao thường cách số trung bình khoảng 8,5 cm",
         ["Người cao nhất hơn người thấp nhất đúng 8,5 cm", "Có 8,5% số người cao hơn số trung bình",
          "Chiều cao trung bình của cả nhóm là 8,5 cm"],
         "Độ lệch chuẩn là khoảng cách điển hình từ mỗi giá trị tới số trung bình."),
    W.mc("Nhóm dùng mạng hơn 300 phút chỉ có %d học sinh, xác suất Đạt %s%%. Nên hiểu con số "
         "này thế nào?" % (S["n_mang300"], vn(S["p_mang300"])),
         "Tính đúng nhưng kém tin cậy vì nhóm quá nhỏ",
         ["Sai hoàn toàn nên phải bỏ đi", "Đúng tuyệt đối với mọi học sinh",
          "Chứng minh mạng xã hội gây ra việc trượt"],
         "Nhóm nhỏ thì thêm bớt một bạn là con số đổi nhiều; liên quan không có nghĩa là gây ra."),
    W.mc("Cột Lop ghi tên lớp của %d học sinh. Số đặc trưng nào dùng được để tóm tắt cột này?"
         % S["n_tong"], "Mốt", ["Số trung bình", "Trung vị", "Độ lệch chuẩn"],
         "Tên lớp là chữ, không cộng chia hay sắp xếp theo độ lớn được; chỉ đếm được lớp nào "
         "gặp nhiều nhất."),
    W.ma_("Những lệnh Pandas nào cho ra số đặc trưng đo xu thế trung tâm của một cột số?",
          [".mean()", ".median()"], [".std()", ".count()", ".max()"],
          ".mean() là số trung bình, .median() là trung vị; .std() đo mức phân tán, .count() "
          "đếm, .max() lấy giá trị lớn nhất."),
    W.ma_("Những phát biểu nào đúng về trung vị?",
          ["Là giá trị đứng giữa khi dãy đã sắp xếp", "Ít bị ảnh hưởng bởi giá trị bất thường"],
          ["Luôn lớn hơn số trung bình của dãy", "Chỉ tính được khi dãy có số lẻ giá trị"],
          "Trung vị có thể lớn hay nhỏ hơn số trung bình; dãy chẵn thì lấy trung bình hai giá "
          "trị giữa."),
    W.ma_("Những phát biểu nào đúng về độ lệch chuẩn?",
          ["Càng lớn thì dữ liệu càng tản ra", "Bằng 0 khi mọi giá trị bằng nhau"],
          ["Luôn bằng số trung bình chia cho hai", "Có thể âm khi dữ liệu giảm dần"],
          "Độ lệch chuẩn là căn bậc hai nên không bao giờ âm."),
    W.ma_("Những số nào có thể là xác suất của một biến cố?",
          ["0", "0,75", "1"], ["1,2", "−0,3"],
          "Xác suất nằm từ 0 đến 1, tính cả 0 và 1."),
    W.ma_("Theo hình “Sáu ứng dụng của xác suất”, những ứng dụng nào có trong hình?",
          ["Phát hiện bất thường (Anomaly Detection)", "Học tăng cường (Reinforcement Learning)"],
          ["Đưa dữ liệu về cùng thang đo (Feature Scaling)", "Làm sạch dữ liệu (Data Cleaning)"],
          "Đưa về cùng thang đo và làm sạch là bước chuẩn bị dữ liệu, không có trong hình.",
          img="Minh hoa cac ung dung cua xac suat trong Machine Learning"),
    W.sx("Sắp xếp các bước tính độ lệch chuẩn theo đúng thứ tự.",
         ["Tính số trung bình của dãy", "Tính độ lệch của từng giá trị",
          "Tính trung bình các bình phương độ lệch", "Lấy căn bậc hai của phương sai"],
         "Số trung bình → độ lệch → phương sai → độ lệch chuẩn."),
    W.sx("Sắp xếp các bước tìm trung vị của một dãy có số chẵn giá trị.",
         ["Sắp xếp các giá trị theo thứ tự không giảm", "Tìm hai giá trị đứng ở chính giữa",
          "Cộng hai giá trị đó lại", "Chia tổng vừa được cho 2"],
         "Phải sắp xếp trước, rồi lấy trung bình hai giá trị giữa."),
    W.sx("Sắp xếp các bước tính xác suất Đạt của nhóm học sinh tự học hơn 4 giờ.",
         ["Lọc ra các bạn tự học hơn 4 giờ", "Đếm số học sinh trong nhóm vừa lọc",
          "Đếm số học sinh Đạt trong nhóm đó", "Chia số học sinh Đạt cho số học sinh của nhóm"],
         "Xác suất có điều kiện: lọc nhóm trước, rồi đếm và chia trong nhóm."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "Số trung bình: {0} tất cả các giá trị, rồi {1} "
         "cho số giá trị.",
         [("cộng", ["nhân", "sắp xếp", "đếm"]), ("chia", ["nhân", "cộng", "trừ"])],
         "Cộng hết rồi chia cho số giá trị."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "Dãy có giá trị bất thường thì nên mô tả bằng {0}, "
         "vì số đặc trưng này {1}.",
         [("trung vị", ["số trung bình", "giá trị lớn nhất", "độ lệch chuẩn"]),
          ("không bị kéo lệch", ["luôn lớn hơn", "dễ tính hơn", "luôn bằng 0"])],
         "Trung vị chỉ phụ thuộc vị trí nên không bị giá trị bất thường kéo lệch."),
    W.dd("Chọn từ đúng cho mỗi chỗ trống.", "Độ lệch chuẩn là căn bậc hai của {0}; con số này "
         "càng {1} thì dữ liệu càng đồng đều.",
         [("phương sai", ["số trung bình", "trung vị", "xác suất"]),
          ("nhỏ", ["lớn", "gần 1", "gần 100"])],
         "Phương sai là trung bình các bình phương độ lệch; độ lệch chuẩn nhỏ nghĩa là dữ liệu "
         "đồng đều."),
    W.dd("Chọn số đúng cho mỗi chỗ trống.", "Khối 10 có %d học sinh Đạt trong %d học sinh. Xác "
         "suất chọn ngẫu nhiên được một bạn Đạt bằng {0} chia cho {1}." % (S["n_dat"], S["n_tong"]),
         [(str(S["n_dat"]), [str(S["n_tong"]), str(S["n_tong"] - S["n_dat"]),
                             str(S["n_hoc4"])]),
          (str(S["n_tong"]), [str(S["n_dat"]), str(S["n_tong"] - S["n_dat"]),
                              str(S["n_hoc4"])])],
         "n(A) là số học sinh Đạt, n(Ω) là tổng số học sinh."),
    W.dd("Chọn lệnh đúng cho mỗi chỗ trống.", "Lệnh {0} tính độ lệch chuẩn của một cột, còn "
         "lệnh {1} đếm số ô có dữ liệu trong cột.",
         [(".std()", [".mean()", ".var()", ".mode()"]),
          (".count()", [".sum()", ".max()", ".min()"])],
         ".std() là standard deviation (độ lệch chuẩn); .count() đếm số ô có dữ liệu."),
    W.ds("Xác suất 0,96 nghĩa là chắc chắn biến cố sẽ xảy ra.", False,
         "Chỉ xác suất 1 mới là chắc chắn."),
    W.ds("Hai lớp có cùng số trung bình thì điểm của hai lớp phân bố giống hệt nhau.", False,
         "Cùng số trung bình vẫn có thể khác mức phân tán — xem 10A1 và 10A8."),
    W.ds("Giá trị bất thường không phải lúc nào cũng là lỗi nhập liệu.", True,
         "Có giá trị bất thường thật (hiếm nhưng có thể) và có giá trị do nhập sai."),
    W.ds("Biết thêm thông tin về một học sinh có thể làm thay đổi xác suất Đạt của bạn đó.", True,
         "Đó chính là xác suất có điều kiện: %s%% → %s%% khi biết bạn ấy tự học hơn 4 giờ."
         % (vn(S["p_dat"]), vn(S["p_hoc4"]))),
    W.ds("Trung vị của một dãy số liệu luôn là một giá trị có mặt trong dãy.", False,
         "Dãy có số chẵn giá trị thì trung vị là trung bình hai giá trị giữa — có thể không có "
         "mặt trong dãy."),
)

W.ghi()
