# -*- coding: utf-8 -*-
"""Slide Bai 4 — Thong ke va xac suat. MACH MOI (hoc sinh lam trung tam), ban 2.

Da dua vao script moi sua tay cua thay (26/09/2026, ban goc luu trong scratchpad):
  bia bo "PHAN A" va tagline · hook chi ra lenh quan sat · Canvas "Bai 4 – Tuan 9" · cuoi slide
  cap doi "Sau khi xong nop bai len Canvas" · animation HE LO o slide chia se va chot · slide
  Kahoot co anh + dong giay phep · slide cuoi "Dan do", han Thu 7, bo mach khoa.
Them theo yeu cau: 2 slide KET QUA THAM KHAO sau phan chia se (he lo tung y) · ClassPoint on tap
viet lai theo huong VAN DUNG boi canh moi — khong trung web / Kahoot / Canvas (do_trung.py).

Slide KHONG giang ly thuyet — ly thuyet nam tren web (_Web/bai04).
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
BAI = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(BAI), "_Chung"))
from lib_slide import *   # noqa

dat_bai(BAI)
S = doc_so_lieu(HERE)
prs = tao_prs()
TUAN = 9
DL1, DL8 = vn(S["dlc_10A1"], 2), vn(S["dlc_10A8"], 2)
df = pd.read_csv(os.path.join(BAI, "Colab", "khoi10_hocky2.csv"))
LOP = df.groupby("Lop")["Score"].agg(["mean", "median", "std"]).sort_values("std")
DK = {t: (n, p) for t, n, p in S["dieu_kien"]}
NT = S["nop_tre"]
D3 = S["nhom3_dlc"]

# ==================================================================== 1 Bia
sl = bia(prs, "MACHINE LEARNING LEVEL 1   ·  KHỐI 10", "BÀI 4 — THỐNG KÊ VÀ XÁC SUẤT",
         "Một con số có đủ để mô tả cả một lớp không?")
them_notes(sl, "Không giảng. Vào thẳng slide 2.\n"
               "Mạch buổi học: hook 5' → tự học trên web 22' → thử thách cặp 15' → chia sẻ, kết "
               "quả tham khảo, chốt, ClassPoint 12' → Kahoot 6'.")

# ==================================================================== 2 Hook
sl = slide(prs, "Hai lớp, cùng một con số", nhan_chip="ĐOÁN TRƯỚC")
H_(sl, "Hai lop gan cung trung binh", y=sl._y_body + Inches(0.1), w=Inches(10.0),
   h=Inches(4.3))
dai(sl, Inches(5.95), "Hãy quan sát 2 biểu đồ này")
them_notes(sl, "Hai biểu đồ vẽ từ bảng khối 10 — dữ liệu mô phỏng dùng suốt khoá.\n"
               "Cho lớp nhìn 30 giây, không gợi ý. Không đọc số trung bình ra — để các con tự "
               "đọc trên tiêu đề hai biểu đồ.")

# ==================================================================== 3 CP1 (du doan)
sl = slide_classpoint(prs, 1, "Nhìn hình. Hai lớp có trung bình gần bằng nhau. Hai lớp có "
                      "học lực giống nhau không?",
    ["Giống nhau, vì điểm trung bình gần bằng nhau",
     "Chưa chắc, cần xem điểm tản ra thế nào",
     "Khác nhau, vì 10A1 có trung bình cao hơn",
     "Giống nhau, vì cùng học chương trình khối 10"],
    anh="Hai lop gan cung trung binh")
them_notes(sl, "ĐÁP ÁN: B — chưa chắc, cần xem điểm tản ra thế nào.\n\n"
               "Câu ĐỌC HÌNH, hỏi TRƯỚC khi học. Không chữa — chỉ nhìn phân bố lựa chọn.\n"
               "A: tin một con số. C: chênh %s điểm là quá nhỏ. D: không dựa vào dữ liệu.\n\n"
               "Nói: 'Giữ câu trả lời. Cuối giờ mình quay lại với con số chứng minh.'"
               % vn(S["tb_10A1"] - S["tb_10A8"], 2))

# ==================================================================== 4 Muc tieu
sl = slide(prs, "Sau bài này con sẽ làm được gì?", nhan_chip="MỤC TIÊU")
ba_cot(sl, sl._y_body + Inches(0.3), [
    ("BIẾT", ["Số trung bình, trung vị, mốt", "Phương sai, độ lệch chuẩn",
              "Xác suất, xác suất có điều kiện"], XANH_DAM),
    ("HIỂU", ["Một con số không đủ tả cả một lớp", "Giá trị bất thường kéo lệch số trung bình",
              "Biết thêm một điều thì xác suất đổi"], XANH_CHINH),
    ("LÀM ĐƯỢC", ["Tính và đọc các số đặc trưng", "So mức phân tán của hai nhóm",
                  "Tự đặt điều kiện, tính xác suất bằng Pandas"], TEAL)],
    cao=Inches(3.3))
them_notes(sl, "Đọc lướt 30 giây. Các con tự kiểm tra mục tiêu bằng checkpoint trên web.")

# ==================================================================== 5 Bon chang
sl = slide(prs, "Buổi học hôm nay: bốn chặng", nhan_chip="NHIỆM VỤ")
luong(sl, sl._y_body + Inches(0.5), ["Tự học trên web\n22 phút", "Thử thách cặp đôi\n15 phút",
                                     "Chia sẻ và chốt\n12 phút", "Kahoot\n6 phút"],
      size=17, cao=Inches(1.3))
hai_cot(sl, sl._y_body + Inches(2.1),
        ("Con cần", ["Máy tính, tai nghe nếu muốn xem video", "Vở ghi"], XANH_DAM),
        ("Mở ở đâu", ["Canvas → Bài 4 – Tuần %d → Bài học trên web" % TUAN,
                      "Canvas → Bài 4 – Tuần %d → Notebook cặp đôi" % TUAN], TEAL),
        cao=Inches(1.6))
dai(sl, Inches(5.95), "Tự học trước, hỏi bạn bên cạnh sau, hỏi thầy cô cuối cùng.")
them_notes(sl, "Quy tắc 'hỏi 3 trước 1'. Giáo viên đi quanh lớp, nhìn thanh tiến độ trên đầu "
               "trang web của từng con.")

# ==================================================================== 6 Web
sl = slide(prs, "Chặng 1 — Tự học trên web", nhan_chip="CÁ NHÂN")
xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "HS làm: 22 phút")
the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Cá nhân")
bang(sl, sl._y_body + Inches(0.7), ["Chặng trên web", "Con tìm hiểu"],
     [["1 · Con số ở giữa", "Số trung bình, trung vị, mốt"],
      ["2 · Giá trị bất thường", "Vì sao số trung bình bị kéo lệch"],
      ["3 · Độ lệch chuẩn", "Dữ liệu tản ra hay chụm lại"],
      ["4 · Xác suất", "Đếm rồi chia · biết thêm một điều kiện"],
      ["5 · Nối với ML", "Máy dùng những con số này thế nào"]],
     rong=[1.2, 2.0], size=16, cao_dong=Inches(0.45))
dai(sl, Inches(5.95), "Hết 5 chặng → checkpoint 10 câu → đạt 8/10 thì tải chứng chỉ, nộp Canvas.",
    size=17)
them_notes(sl, "Chỗ hay vấp: chặng 3 (độ lệch chuẩn) — nhắc xem bảng ví dụ 6 người.\n"
               "Checkpoint mỗi chặng: sai lần đầu hiện gợi ý, sai từ lần hai hiện lời giải.\n"
               "Con xong sớm: ngồi cạnh một bạn chưa xong, giải thích bằng lời — không làm hộ.")

# ==================================================================== 7 Cap doi
sl = slide(prs, "Chặng 2 — Thử thách cặp đôi", nhan_chip="COLAB · CẶP")
xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "HS làm: 15 phút")
the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Hai bạn một máy")
hai_cot(sl, sl._y_body + Inches(0.7),
        ("Cơ bản — mọi cặp", ["Thử thách 1: lớp nào có điểm đồng đều nhất?",
                              "Thử thách 2: tự chọn một điều kiện, tính xác suất Đạt"], XANH_DAM),
        ("Nâng cao — cặp xong sớm", ["Tự viết hàm tính độ lệch chuẩn, so với Pandas",
                                     "Tìm điều kiện làm xác suất Đạt thay đổi nhiều nhất"], TEAL),
        cao=Inches(2.2))
dai(sl, Inches(5.7), "Sau khi xong nộp bài lên Canvas")
them_notes(sl, "Ô đầu notebook: điền họ tên và lớp của CẢ HAI bạn (hai bạn có thể khác lớp).\n"
               "Một bạn gõ, một bạn đọc thẻ nhiệm vụ và kiểm tra. Sang thử thách 2 đổi vai.\n"
               "Đáp án thử thách 1: lớp đồng đều nhất là %s (độ lệch chuẩn %s).\n"
               "Đi quanh, chọn trước 2–3 cặp có điều kiện khác nhau để mời chia sẻ."
               % (LOP.index[0], vn(LOP["std"].iloc[0], 2)))

# ==================================================================== 8 Chia se (he lo)
sl = slide(prs, "Chặng 3 — Chia sẻ của các cặp", nhan_chip="CẢ LỚP")
the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "Chia sẻ: 4 phút")
n0 = moc(sl)
hai_cot(sl, sl._y_body + Inches(0.7),
        ("Cặp trình bày", ["2–3 cặp, mỗi cặp 1 phút", "Trình bày nhanh kết quả của nhóm"],
         XANH_DAM),
        ("Câu hỏi", ["Con số đó tính trên bao nhiêu bạn?",
                     "Có chắc điều kiện đó gây ra kết quả không?"], TEAL), cao=Inches(2.2))
o = moi(sl, n0)
dai(sl, Inches(5.5), "Câu hỏi hay quan trọng hơn câu trả lời đúng.", size=18)
hien_khi_bam(sl, [[o[3]]], "fade")
them_notes(sl, "Mời cặp có kết quả khác nhau. Giáo viên chỉ đặt câu hỏi, không chấm đúng sai.\n"
               "BẤM để hiện hai câu hỏi phản biện sau khi các cặp trình bày xong.")

# ==================================================================== 9 Ket qua tham khao 1
sl = slide(prs, "Kết quả tham khảo — Thử thách 1", nhan_chip="ĐỐI CHIẾU")
bang(sl, sl._y_body + Inches(0.15), ["Lớp", "Trung bình", "Trung vị", "Độ lệch chuẩn"],
     [[l, vn(r["mean"], 2), vn(r["median"], 2), vn(r["std"], 2)] for l, r in LOP.iterrows()],
     rong=[0.8, 1, 1, 1.2], size=14, cao_dong=Inches(0.43), x0=Inches(0.75), tong=Inches(6.4))
nx = [("Lớp đồng đều nhất: %s — độ lệch chuẩn nhỏ nhất (%s)." % (LOP.index[0],
                                                                  vn(LOP["std"].iloc[0], 2))),
      ("10A5: trung bình %s nhưng trung vị %s — vài điểm cao kéo số trung bình lên."
       % (vn(LOP.loc["10A5", "mean"], 2), vn(LOP.loc["10A5", "median"], 2))),
      ("Nhận xét khách quan: độ lệch chuẩn 8 lớp chỉ chênh từ %s đến %s — khác biệt có, "
       "nhưng không lớn." % (vn(LOP["std"].min(), 2), vn(LOP["std"].max(), 2)))]
hop(sl, Inches(7.45), sl._y_body + Inches(0.15), Inches(5.1), Inches(0.4), "Đọc bảng",
    size=18, bold=True, color=XANH_DAM)
nhan_xet = [hop(sl, Inches(7.45), sl._y_body + Inches(0.75 + 1.25 * i), Inches(5.1),
                Inches(1.1), "•  " + t, size=15.5, line=1.2) for i, t in enumerate(nx)]
hien_khi_bam(sl, [[t] for t in nhan_xet], "fade")
them_notes(sl, "Bảng tính từ bảng khối 10, sắp xếp theo độ lệch chuẩn tăng dần — đúng lệnh "
               "sort_values(\"std\") của thử thách 1.\n"
               "Hỏi lớp trước mỗi cú bấm: 'Các con đọc được gì từ bảng?' rồi mới hiện nhận xét.\n"
               "Nhấn ý thứ ba: nhận xét khoa học phải nói cả độ lớn của khác biệt.")

# ==================================================================== 10 Ket qua tham khao 2
sl = slide(prs, "Kết quả tham khảo — Thử thách 2", nhan_chip="ĐỐI CHIẾU")
H_(sl, "Xac suat Dat theo tung dieu kien", x=Inches(0.6), y=sl._y_body + Inches(0.1),
   w=Inches(7.2), h=Inches(3.6))
nx = ["Tự học hơn 4 giờ: %s%% trên %d bạn — liên quan mạnh, nhóm đủ lớn."
      % (vn(DK["Tự học hơn 4 giờ"][1]), DK["Tự học hơn 4 giờ"][0]),
      "Mạng hơn 300 phút: %s%% nhưng chỉ %d bạn — kém tin cậy."
      % (vn(DK["Mạng hơn 300 phút"][1]), DK["Mạng hơn 300 phút"][0]),
      "Ngủ dưới 6 giờ, nộp trễ từ 3 lần: gần mức cả khối (%s%%) — liên quan yếu."
      % vn(DK["Cả khối"][1]),
      "Liên quan không có nghĩa là gây ra."]
nhan_xet = [hop(sl, Inches(8.05), sl._y_body + Inches(0.15 + 1.05 * i), Inches(4.55),
                Inches(0.95), "•  " + t, size=15, line=1.18, bold=(i == 3), color=DO if i == 3 else CHU)
            for i, t in enumerate(nx)]
hien_khi_bam(sl, [[t] for t in nhan_xet], "fade")
them_notes(sl, "Mỗi cặp tự chọn một điều kiện — so kết quả của cặp với các thanh trong hình.\n"
               "Bấm từng ý. Ý cuối là câu phải nhớ: con số chỉ cho thấy LIÊN QUAN.")

# ==================================================================== 11 Chot 1 (he lo)
sl = slide(prs, "Chốt 1 — Con số ở giữa", nhan_chip="TỔNG KẾT")
n0 = moc(sl)
bang(sl, sl._y_body + Inches(0.3), ["Con số", "Cách tính", "Dùng khi"],
     [["Trung bình", "Cộng hết, chia số giá trị", "Dữ liệu không có giá trị lạ"],
      ["Trung vị", "Xếp tăng dần, lấy số giữa", "Có giá trị lạ kéo lệch"],
      ["Mốt", "Giá trị gặp nhiều nhất", "Cột chữ: lớp, giới tính…"]],
     rong=[1.0, 1.6, 1.6], size=17, cao_dong=Inches(0.7))
o = moi(sl, n0)
dai(sl, Inches(5.5), "Đổi 445 phút thành 1000: trung bình %s → %s, trung vị vẫn %d."
    % (vn(S["bay_tb"]), vn(S["bay_tb_1000"]), S["bay_tv"]), size=18)
hien_khi_bam(sl, [[o[3 + 3 * r + k]] for r in range(3) for k in (1, 2)], "fade")
them_notes(sl, "Hỏi lớp trước từng ô: 'Cách tính trung bình là gì? Dùng khi nào?' — mời một "
               "con trả lời rồi mới bấm hiện ô.")

# ==================================================================== 12 Chot 2 (he lo)
sl = slide(prs, "Chốt 2 — Độ tản và xác suất", nhan_chip="TỔNG KẾT")
n0 = moc(sl)
hai_cot(sl, sl._y_body + Inches(0.3),
        ("Độ lệch chuẩn", ["Đo dữ liệu tản ra hay chụm lại",
                           "10A1: %s — 10A8: %s" % (DL1, DL8),
                           "10A8 đều hơn, dù trung bình gần bằng"], XANH_DAM),
        ("Xác suất có điều kiện", ["Đếm rồi chia trong nhóm đã biết",
                                   "Cả khối: %s%% Đạt" % vn(S["p_dat"]),
                                   "Học trên 4 giờ: %s%% Đạt" % vn(S["p_hoc4"])], TEAL),
        cao=Inches(2.6))
o = moi(sl, n0)
dai(sl, Inches(5.5), "Quay lại câu đầu giờ: một con số không đủ tả cả một lớp.",
    mau=XANH_DAM, chu=TRANG, size=19)
hien_khi_bam(sl, [[o[1]], [o[3]]], "appear")
them_notes(sl, "Trả lời ClassPoint 1: đáp án B. Ai chọn 'chưa chắc' đã đúng — giờ có con số "
               "chứng minh.")

# ==================================================================== 13-17 ClassPoint on — van dung, boi canh moi
sl = slide_classpoint(prs, 2, "Công ty có 9 nhân viên lương 8–12 triệu/tháng và giám đốc lương "
                      "150 triệu. Nên báo “mức lương điển hình” bằng con số nào?",
    ["Số trung bình, vì tính đến lương của mọi người",
     "Mức lương cao nhất, vì đó là người quan trọng",
     "Trung vị, vì không bị lương giám đốc kéo lên",
     "Mốt, vì lúc nào cũng bằng đúng trung vị"])
them_notes(sl, "ĐÁP ÁN: C — trung vị.\n\n"
               "Bối cảnh MỚI (không có trên web): lương 150 triệu là giá trị bất thường.\n"
               "A: số trung bình bị kéo lên khoảng 24 triệu — không ai trong 9 nhân viên nhận "
               "mức đó.\nB: không đại diện cho ai.\nD: mốt không phải lúc nào cũng bằng trung vị.")

sl = slide_classpoint(prs, 3, "Nhìn hình. Ba nhóm cùng trung bình 6,0. Sắp xếp độ lệch chuẩn "
                      "từ nhỏ đến lớn.",
    ["X < Y < Z", "Z < X < Y", "Y < Z < X", "Y < X < Z"],
    anh="Ba nhom cung trung binh khac do tan")
them_notes(sl, "ĐÁP ÁN: D — Y < X < Z.\n\n"
               "Câu ĐỌC HÌNH (số liệu minh hoạ). Độ lệch chuẩn: Y ≈ %s, X ≈ %s, Z ≈ %s.\n"
               "Nhóm chụm sát đường trung bình có độ lệch chuẩn nhỏ nhất.\n"
               "B là thứ tự ngược. A, C: đọc theo vị trí trên hình chứ không theo độ tản."
               % (vn(D3["Nhóm Y"], 2), vn(D3["Nhóm X"], 2), vn(D3["Nhóm Z"], 2)))

sl = slide_classpoint(prs, 4, "Hai cầu thủ cùng ghi trung bình 15 điểm/trận. Độ lệch chuẩn: An "
                      "2 điểm, Bình 8 điểm. Trận chung kết cần người ổn định — chọn ai?",
    ["Bình, vì có những trận ghi rất nhiều điểm",
     "An, vì điểm các trận ít dao động hơn",
     "Ai cũng được, vì trung bình bằng nhau",
     "Bình, vì độ lệch chuẩn lớn là giỏi hơn"])
them_notes(sl, "ĐÁP ÁN: B — An.\n\n"
               "Vận dụng độ lệch chuẩn vào bối cảnh thể thao.\n"
               "A đúng một nửa: Bình có trận rất cao nhưng cũng có trận rất thấp — không ổn định.\n"
               "C: đúng là lỗi 'tin một con số'. D: độ lệch chuẩn không đo mức giỏi.")

sl = slide_classpoint(prs, 5, "Nhìn hình. Kết luận nào có căn cứ nhất từ biểu đồ?",
    ["Nộp trễ càng nhiều thì càng chắc chắn trượt",
     "Nộp trễ 2 lần giúp học sinh dễ Đạt hơn",
     "Từ 0 đến 3 lần, tỉ lệ Đạt gần như không đổi",
     "Nhóm từ 4 lần chứng minh nộp trễ gây trượt"],
    anh="Ti le Dat theo so lan nop tre")
them_notes(sl, "ĐÁP ÁN: C.\n\n"
               "Câu ĐỌC HÌNH, mức phân tích. Tỉ lệ Đạt nhóm 0–3 lần: %s — quanh mức cả khối.\n"
               "A: không có chữ 'chắc chắn' nào trong xác suất. B: %s%% so với %s%% là chênh "
               "nhỏ, không phải quy luật.\nD: nhóm từ 4 lần chỉ %d bạn, và liên quan không có "
               "nghĩa là gây ra."
               % (", ".join(vn(p) + "%" for _, _, p in NT[:4]), vn(NT[2][2]), vn(NT[0][2]),
                  NT[4][1]))

sl = slide_classpoint(prs, 6, "Ứng dụng thời tiết báo ngày mai có 70% khả năng mưa. Hôm sau "
                      "trời không mưa. Nhận xét nào đúng?",
    ["Ứng dụng đã dự báo sai hoàn toàn",
     "Chưa kết luận được — cứ 10 ngày như vậy khoảng 3 ngày không mưa",
     "70% nghĩa là 70% diện tích thành phố sẽ mưa",
     "Lẽ ra ứng dụng phải báo 100% mới đúng"])
them_notes(sl, "ĐÁP ÁN: B.\n\n"
               "Chuyển bài học '80% Đạt' sang bối cảnh thời tiết.\n"
               "A: một lần không mưa chưa nói được dự báo sai — phải xem nhiều ngày.\n"
               "C: hiểu sai ý nghĩa xác suất. D: không ai biết chắc tương lai.")

# ==================================================================== 18 Ghi bai
sl = slide(prs, "Ghi vào vở", nhan_chip="GHI BÀI")
danh_sach_so(sl, sl._y_body + Inches(0.45), [
    "Trung bình, trung vị, mode tả con số ở giữa của dữ liệu",
    "Có giá trị lạ, ngoại lai thì sử dụng trung vị thay vì trung bình",
    "Độ lệch chuẩn cho biết dữ liệu tản ra hay chụm lại",
    "Biết thêm một điều thì tính lại xác suất trong nhóm đó"], buoc=Inches(0.8))
dai(sl, Inches(5.95), "Một con số không đủ để mô tả cả một lớp.", mau=XANH_DAM, chu=TRANG,
    size=20)
them_notes(sl, "Cho 2 phút chép.")

# ==================================================================== 19 Kahoot
sl = slide(prs, "Kahoot", nhan_chip="KAHOOT")
khoi(sl, Inches(0.53), Inches(1.59), Inches(5.72), Inches(0.56), fill=XANH_DAM, vien=None,
     shape=MSO_SHAPE.RECTANGLE)
hop(sl, Inches(0.53), Inches(1.72), Inches(5.72), Inches(0.32), "Cách chơi", size=18, bold=True,
    color=TRANG, align=PP_ALIGN.CENTER)
khoi(sl, Inches(0.53), Inches(2.15), Inches(5.72), Inches(2.2), fill=XANH_RN, vien=VIEN,
     shape=MSO_SHAPE.RECTANGLE)
hop(sl, Inches(0.81), Inches(2.39), Inches(5.16), Inches(1.8),
    ["•  Vào kahoot.it, nhập mã PIN trên màn hình", "•  Đặt tên thật để cộng điểm"], size=16,
    space_after=10, line=1.25)
H_(sl, "Kahoot minh hoa", x=Inches(6.92), y=Inches(1.59), w=Inches(5.33), h=Inches(2.6))
hop(sl, Inches(6.92), Inches(4.2), Inches(5.33), Inches(0.25),
    "This Photo by Unknown Author is licensed under CC BY-SA", size=9, color=CHU_PHU)
them_notes(sl, "File Kahoot_ThongKe_XacSuat_Bai04_15Q.xlsx — import trước giờ học.\n"
               "Hết giờ thì chuyển Kahoot thành khởi động đầu Bài 5.")

# ==================================================================== 20 Dan do
sl = slide(prs, "Dặn dò", nhan_chip="NỘP BÀI")
the(sl, Inches(0.75), Inches(1.4), Inches(12.03), Inches(3.3),
    "Nộp trên Canvas trước 23:59 Thứ 7",
    ["1. Ảnh chứng chỉ Bài 4 (từ web)", "",
     "2. Link notebook cặp đôi — mỗi bạn nộp một lần", "", "3. Quiz Canvas cuối bài"],
    size_nd=16)
them_notes(sl, "Chưa đạt checkpoint trong giờ: làm tiếp ở nhà, không giới hạn số lần.\n"
               "Kiểm tra mã chứng chỉ: trang kiem-tra.html của web khoá học.")

ket_thuc(prs, "Slide_ThongKe_XacSuat_Bai04.pptx")
