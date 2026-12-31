# -*- coding: utf-8 -*-
"""Cac slide LAP LAI cua mach hoc sinh lam trung tam (khuon Bai 5 ban 2, da gom sua tay cua thay).

Moi bai goi theo thu tu:
  bia_mach · hook (tu viet) · CP1 (tu viet) · muc_tieu_mach · bon_chang · web_mach · cap_doi ·
  chia_se · ket_qua (x2) · chot (tu viet, dung moc/moi/hien_khi_bam) · CP2-6 (tu viet) ·
  ghi_bai · kahoot · dan_do
"""
from lib_slide import *   # noqa

GHI_MACH = ("Mạch buổi học: hook 5' → tự học trên web 22' → thử thách cặp 15' → chia sẻ, kết "
            "quả tham khảo, chốt, ClassPoint 12' → Kahoot 6'.")


def bia_mach(prs, bai, ten, cau_hoi):
    sl = bia(prs, KHOA["bia"], "BÀI %d — %s" % (bai, ten.upper()),
             cau_hoi)
    them_notes(sl, "Không giảng. Vào thẳng slide 2.\n" + GHI_MACH)
    return sl


def muc_tieu_mach(prs, biet, hieu, lam):
    sl = slide(prs, "Mục tiêu bài học", icon_khoa="muc_tieu")   # heading chinh, khong nhan nho
    ba_cot(sl, sl._y_body + Inches(0.3), [("BIẾT", biet, XANH_DAM), ("HIỂU", hieu, XANH_CHINH),
                                          ("LÀM ĐƯỢC", lam, TEAL)], cao=Inches(3.3))
    them_notes(sl, "Đọc lướt 30 giây. Các con tự kiểm tra mục tiêu bằng checkpoint trên web.")
    return sl


def the_buoc(sl, x, y, w, khoa, ten, phu, cao=Inches(1.6)):
    """The mot buoc: icon tren, ten, dong phu (vd so phut) — chu khong de len nhau khi ten dai."""
    khoi(sl, x, y, w, cao, fill=TRANG, vien=VIEN)
    icon(sl, khoa, x + Inches(0.22), y + Inches(0.2), co=Inches(0.52))
    hop(sl, x + Inches(0.22), y + Inches(0.82), w - Inches(0.4), Inches(0.36), ten, size=16.5, bold=True, color=NAVY)
    hop(sl, x + Inches(0.22), y + Inches(1.18), w - Inches(0.4), Inches(0.32), phu, size=13.5, color=CHU_PHU)


def bon_chang(prs, bai, cap_tren="colab"):
    """cap_tren='colab' (notebook cap doi) | 'web' (Bai 1-2: thu thach cap tren trang web, khong notebook)."""
    sl = slide(prs, "Tiến trình", icon_khoa="tien_trinh")
    buoc = [("tu_hoc", "Tự học trên web", "22 phút · cá nhân"),
            ("cap_doi", "Thử thách cặp đôi", "15 phút · " + ("Colab" if cap_tren == "colab" else "trên web")),
            ("chia_se", "Chia sẻ và chốt", "12 phút · cả lớp"), ("kahoot", "Kahoot", "6 phút")]
    gw = (W - Inches(1.5) - Inches(0.6)) / 4
    for i, (k, ten, phu) in enumerate(buoc):
        the_buoc(sl, Inches(0.75) + i * (gw + Inches(0.2)), sl._y_body + Inches(0.35), gw, k, ten, phu)
    mo = ["Canvas → Bài học trên web"]                # thay sua tay Bai 5 (27/09): bo "Bai N →"
    mo.append("Canvas → Notebook cặp đôi" if cap_tren == "colab"
              else "Thử thách cặp đôi nằm ở cuối trang web")
    hai_cot(sl, sl._y_body + Inches(2.3),
            ("Con cần", ["Máy tính, tai nghe nếu muốn xem video", "Vở ghi"], XANH_DAM),
            ("Mở ở đâu", mo, TEAL), cao=Inches(1.4))
    _chu_giai_icon(sl, ["quan_sat", "doan_truoc", "ghi_bai", "classpoint"] + (["gemini"] if cap_tren == "colab" else []))
    them_notes(sl, "Quy tắc 'hỏi 3 trước 1'. Giáo viên đi quanh lớp, nhìn thanh tiến độ trên đầu "
                   "trang web của từng con.")
    return sl


def _chu_giai_icon(sl, khoa, y=Inches(6.62)):
    """Dong chu giai icon o chan slide Tien trinh — hoc sinh biet moi icon nghia la gi."""
    x = Inches(0.75)
    hop(sl, x, y + Inches(0.08), Inches(1.3), Inches(0.3), "Ký hiệu:", size=12.5, bold=True, color=CHU_PHU)
    x += Inches(1.05)
    for k in khoa:
        ten, nhan = y_nghia(k)
        sl.shapes.add_picture(icon_png(ten, BM.XANH, nen=BM.XANH_RAT_NHAT), x, y, width=Inches(0.42), height=Inches(0.42))
        hop(sl, x + Inches(0.5), y + Inches(0.08), Inches(1.9), Inches(0.3), nhan, size=12.5, color=CHU_PHU)
        x += Inches(0.6) + Inches(0.105 * len(nhan)) + Inches(0.2)


def web_mach(prs, cac_chang, ghi_chu):
    """cac_chang = [("1 · Ten ngan", "Con tim hieu"), ...] — dung 5 chang."""
    sl = slide(prs, "Chặng 1 — Tự học trên web", icon_khoa="tu_hoc")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "22 phút")
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Cá nhân")
    bang(sl, sl._y_body + Inches(0.7), ["Chặng trên web", "Con tìm hiểu"],
         [list(r) for r in cac_chang], rong=[1.2, 2.0], size=16, cao_dong=Inches(0.45))
    dai(sl, Inches(5.95), "Hết 5 chặng → checkpoint 10 câu → đạt 8/10 thì tải chứng chỉ, nộp "
        "Canvas.", size=17)
    them_notes(sl, ghi_chu + "\nCheckpoint mỗi chặng: sai lần đầu hiện gợi ý, sai từ lần hai "
                   "hiện lời giải.\nCon xong sớm: ngồi cạnh một bạn chưa xong, giải thích bằng "
                   "lời — không làm hộ.")
    return sl


def cap_doi(prs, co_ban, nang_cao, ghi_chu, cap_tren="colab"):
    sl = slide(prs, "Chặng 2 — Thử thách cặp đôi", icon_khoa="cap_doi")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "15 phút")
    xx = the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Hai bạn một máy")
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Colab" if cap_tren == "colab" else "Trên web")
    hai_cot(sl, sl._y_body + Inches(0.7), ("Cơ bản — mọi cặp", co_ban, XANH_DAM),
            ("Nâng cao — nếu xong sớm", nang_cao, TEAL), cao=Inches(2.2))   # thay sua tay Bai 5 (27/09)
    dai(sl, Inches(5.7), "Sau khi xong nộp bài lên Canvas")
    them_notes(sl, ("Ô đầu notebook: điền họ tên và lớp của CẢ HAI bạn (hai bạn có thể khác lớp).\n"
                    "Một bạn gõ, một bạn đọc thẻ nhiệm vụ. Sang thử thách 2 đổi vai.\n" if cap_tren == "colab" else
                    "Thử thách nằm ở cuối trang web (sau chặng 5). Một bạn thao tác, một bạn ghi kết quả vào vở; "
                    "sang thử thách 2 đổi vai.\n") + ghi_chu)
    return sl


def chia_se(prs, hai_cau_hoi, ghi_chu=""):
    sl = slide(prs, "Chặng 3 — Chia sẻ của các cặp", icon_khoa="chia_se")
    the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "4 phút")
    n0 = moc(sl)
    hai_cot(sl, sl._y_body + Inches(0.7),
            ("Cặp trình bày", ["2–3 cặp, mỗi cặp 1 phút", "Đọc ba câu trả lời cuối thử thách"], XANH_DAM),
            ("Câu hỏi", hai_cau_hoi, TEAL), cao=Inches(2.2))
    o = moi(sl, n0)
    dai(sl, Inches(5.5), "Câu hỏi hay quan trọng hơn câu trả lời đúng.", size=18)
    hien_khi_bam(sl, [[o[3]]], "fade")
    them_notes(sl, "Mời cặp có kết quả khác nhau. Giáo viên chỉ đặt câu hỏi, không chấm đúng sai.\n"
                   "BẤM để hiện hai câu hỏi phản biện sau khi các cặp trình bày xong." +
               ("\n" + ghi_chu if ghi_chu else ""))
    return sl


def ket_qua(prs, so, ve_trai, nhan_xet, ghi_chu, co=14.5):
    """ve_trai(sl) ve bang/hinh ben trai (rong ~7,1 in). nhan_xet: 3-4 y, y cuoi to do."""
    sl = slide(prs, "Kết quả tham khảo — Thử thách %d" % so, icon_khoa="doi_chieu")
    ve_trai(sl)
    hs = [hop(sl, Inches(7.95), sl._y_body + Inches(0.15 + 1.02 * i), Inches(4.65),
              Inches(0.95), "•  " + t, size=co, line=1.15, bold=(i == len(nhan_xet) - 1),
              color=DO if i == len(nhan_xet) - 1 else CHU) for i, t in enumerate(nhan_xet)]
    hien_khi_bam(sl, [[t] for t in hs], "fade")
    them_notes(sl, ghi_chu + "\nHỏi lớp trước mỗi cú bấm: 'Các con đọc được gì?' rồi mới hiện "
                   "nhận xét. Ý cuối là nhận xét khách quan.")
    return sl


def ghi_bai(prs, bon_dong, cau_chot, minh_hoa=None):
    """minh_hoa = [ten hinh Assets, ...] (toi da 2) -> hinh ben phai giup nho bai bang hinh."""
    sl = slide(prs, "Ghi vào vở", icon_khoa="ghi_bai")
    if minh_hoa:
        assert len(minh_hoa) <= 2
        DA_DUNG.extend(minh_hoa)
        y0 = sl._y_body + Inches(0.35)
        for i, d in enumerate(bon_dong):
            yy = y0 + i * Inches(0.95)
            khoi(sl, Inches(0.75), yy, Inches(0.44), Inches(0.44), fill=XANH_TUOI, vien=None)
            hop(sl, Inches(0.75), yy + Inches(0.06), Inches(0.44), Inches(0.32), str(i + 1), size=15,
                bold=True, color=TRANG, align=PP_ALIGN.CENTER)
            hop(sl, Inches(1.4), yy + Inches(0.02), Inches(5.9), Inches(0.85), d, size=17, color=CHU)
        o = (Inches(4.4) - Inches(0.15) * (len(minh_hoa) - 1)) / len(minh_hoa)
        for i, ten in enumerate(minh_hoa):
            yy = sl._y_body + Inches(0.3) + i * (o + Inches(0.15))
            khoi(sl, Inches(7.55), yy, Inches(5.05), o, fill=TRANG, vien=VIEN, radius=0.03)
            x, _y, ww, _h = hinh(sl, ten, x=Inches(7.65), y=yy + Inches(0.1), w=Inches(4.85), h=o - Inches(0.2))
            list(sl.shapes)[-1].left = int(Inches(7.55) + (Inches(5.05) - ww) / 2)
    else:
        danh_sach_so(sl, sl._y_body + Inches(0.45), bon_dong, buoc=Inches(0.8))
    dai(sl, Inches(5.95), cau_chot, mau=XANH_DAM, chu=TRANG, size=20)
    them_notes(sl, "Cho 2 phút chép. Hình bên phải để nhớ ý, không cần vẽ lại.")
    return sl


def kahoot(prs, file_kahoot, bai_sau):
    sl = slide(prs, "Kahoot", icon_khoa="kahoot")
    khoi(sl, Inches(0.53), Inches(1.59), Inches(5.72), Inches(0.56), fill=XANH_DAM, vien=None,
         shape=MSO_SHAPE.RECTANGLE)
    hop(sl, Inches(0.53), Inches(1.72), Inches(5.72), Inches(0.32), "Cách chơi", size=18,
        bold=True, color=TRANG, align=PP_ALIGN.CENTER)
    khoi(sl, Inches(0.53), Inches(2.15), Inches(5.72), Inches(2.2), fill=XANH_RN, vien=VIEN,
         shape=MSO_SHAPE.RECTANGLE)
    hop(sl, Inches(0.81), Inches(2.39), Inches(5.16), Inches(1.8),
        ["•  Vào kahoot.it, nhập mã PIN trên màn hình", "•  Đặt tên thật để cộng điểm"],
        size=16, space_after=10, line=1.25)
    H_(sl, "Kahoot minh hoa", x=Inches(6.92), y=Inches(1.59), w=Inches(5.33), h=Inches(2.6))
    hop(sl, Inches(6.92), Inches(4.2), Inches(5.33), Inches(0.25),
        "This Photo by Unknown Author is licensed under CC BY-SA", size=9, color=CHU_PHU)
    them_notes(sl, "File %s — import trước giờ học.\nHết giờ thì chuyển Kahoot thành khởi động "
                   "đầu %s." % (file_kahoot, bai_sau))
    return sl


def dan_do(prs, bai, them="", co_notebook=True):
    sl = slide(prs, "Dặn dò", icon_khoa="nop_bai")
    nop = ["1. Ảnh chứng chỉ Bài %d (từ web)" % bai, ""]
    nop += (["2. Link notebook cặp đôi — mỗi bạn nộp một lần", "", "3. Quiz Canvas cuối bài"] if co_notebook
            else ["2. Quiz Canvas cuối bài"])
    the(sl, Inches(0.75), Inches(1.4), Inches(12.03), Inches(3.3),
        "Nộp trên Canvas trước 23:59 Thứ 7", nop, size_nd=16)
    them_notes(sl, "Chưa đạt checkpoint trong giờ: làm tiếp ở nhà, không giới hạn số lần.\n"
                   "Kiểm tra mã chứng chỉ: trang kiem-tra.html của web khoá học." +
               ("\n" + them if them else ""))
    return sl
