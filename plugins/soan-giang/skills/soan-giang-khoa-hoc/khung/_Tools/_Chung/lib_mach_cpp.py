# -*- coding: utf-8 -*-
"""Slide LẶP LẠI của khoá C++ khối 8 — buổi 70 phút (khung Tuần 1 của thầy, 28/09/2026):
HOOK → LEARN (web) → PAIR (web) → CHECK (chốt + ClassPoint) → PLAN → CODE (OnlineGDB: cặp đôi Đồng → Vàng, rồi
CÁ NHÂN Debug + Boss làm trọn trên lớp — thầy chốt 30/09/2026) → EXIT.
Không Gemini/AI viết code. Gọi học sinh là "con". Mỗi bài tự viết: hook, chốt (moc/moi/hien_khi_bam), ClassPoint.

  bia_cpp · muc_tieu_mach (lib_mach) · tien_trinh_cpp · learn · pair · plan · code_rank · loi_hay_gap · exit_ticket
  · ghi_bai (lib_mach) · dan_do_cpp · code_cua_so (khung code kiểu trình soạn thảo, có số dòng, tô màu cú pháp)
"""
import re

from lib_mach import *   # noqa
from lib_mach import _chu_giai_icon  # noqa: F401
from lib_slide import _rgb, _logo  # noqa: F401

GHI_CPP = ("Mạch 70 phút: HOOK → LEARN (web) → PAIR (web) → CHECK → PLAN → CODE cặp đôi → CODE cá nhân → EXIT. "
           "Quy tắc: NGHĨ → TRAO ĐỔI → LÊN KẾ HOẠCH → CODE → KIỂM THỬ. Không dùng AI để viết code.")

# ------------------------------------------------------------------ tô màu cú pháp (kiểu trình soạn thảo tối)
TU_KHOA = {"int", "double", "char", "string", "bool", "return", "using", "namespace", "if", "else", "for", "while",
           "void", "true", "false", "const", "long", "float", "do", "break", "continue"}
M_KHOA, M_CHUOI, M_SO, M_CHU_THICH, M_TIEN_XL, M_THUONG = "#C4B5FD", "#FDBA74", "#86EFAC", "#7C8DA6", "#F9A8D4", "#E2E8F0"


def _to_mau(dong):
    """-> [(đoạn, {"color": RGB}), ...] cho hop()."""
    out = []
    if dong.strip().startswith("#"):
        return [(dong, {"color": _rgb(M_TIEN_XL)})]
    i = 0
    for m in re.finditer(r'(//.*$)|("(?:[^"\\]|\\.)*")|(\'(?:[^\'\\]|\\.)\')|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*\b)', dong):
        if m.start() > i:
            out.append((dong[i:m.start()], {"color": _rgb(M_THUONG)}))
        t = m.group(0)
        if m.group(1):
            c = M_CHU_THICH
        elif m.group(2) or m.group(3):
            c = M_CHUOI
        elif m.group(4):
            c = M_SO
        elif t in TU_KHOA:
            c = M_KHOA
        else:
            c = M_THUONG
        out.append((t, {"color": _rgb(c)}))
        i = m.end()
    if i < len(dong):
        out.append((dong[i:], {"color": _rgb(M_THUONG)}))
    return out or [(" ", {"color": _rgb(M_THUONG)})]


def code_cua_so(sl, x, y, w, dong, size=15, tieu_de="main.cpp", so_dong=True, sang=None):
    """Khung code kiểu trình soạn thảo: thanh tiêu đề 3 chấm, số dòng, tô màu cú pháp. sang = [chỉ số dòng tô nền]."""
    cao_dong = Inches(size * 1.32 / 72)
    cao = Inches(0.42) + cao_dong * len(dong) + Inches(0.25)
    khoi(sl, x, y, w, cao, fill=NAVY, vien=None, radius=0.03)
    khoi(sl, x, y, w, Inches(0.36), fill=_rgb(BM.NAVY_2), vien=None, radius=0.1)
    for k, m in enumerate(("#F87171", "#FBBF24", "#4ADE80")):
        khoi(sl, x + Inches(0.16 + 0.2 * k), y + Inches(0.12), Inches(0.12), Inches(0.12), fill=_rgb(m), vien=None,
             shape=MSO_SHAPE.OVAL)
    hop(sl, x + Inches(0.9), y + Inches(0.05), w - Inches(1.0), Inches(0.28), tieu_de, size=11, color=_rgb(BM.XAM_NHAT))
    yy = y + Inches(0.48)
    for j in (sang or []):
        khoi(sl, x + Inches(0.05), yy + cao_dong * j - Inches(0.02), w - Inches(0.1), cao_dong, fill=_rgb("#1E3A5F"),
             vien=None, shape=MSO_SHAPE.RECTANGLE)
    rong_so = len(str(len(dong)))
    runs = []
    for i, d in enumerate(dong):
        so = [("%*d   " % (rong_so, i + 1), {"color": _rgb("#5B6B7F")})] if so_dong else []
        runs.append(so + _to_mau(d))
    tb = hop(sl, x + Inches(0.18), yy, w - Inches(0.3), cao_dong * len(dong), runs, size=size, line=1.12,
             space_after=0)
    for p in tb.text_frame.paragraphs:
        for r in p.runs:
            r.font.name = "Consolas"
    return y + cao


# ------------------------------------------------------------------ bìa
def bia_cpp(prs, bai, ten, cau_hoi, code_trang_tri=None):
    sl = nen_trang(prs)
    khoi(sl, 0, 0, W, H, fill=NAVY, vien=None, shape=MSO_SHAPE.RECTANGLE)
    khoi(sl, 0, 0, W, Inches(0.12), fill=_rgb(BM.XANH_CHINH), vien=None, shape=MSO_SHAPE.RECTANGLE)
    _logo(sl, x=W - Inches(1.9), y=Inches(0.5), w=Inches(1.15), trang=True)
    hop(sl, Inches(0.9), Inches(1.55), Inches(7.2), Inches(0.45), KHOA["bia"], size=16, bold=True, color=XANH_SANG)
    hop(sl, Inches(0.9), Inches(2.05), Inches(7.0), Inches(0.5), "BÀI %d" % bai, size=20, bold=True,
        color=_rgb(BM.TEAL_SANG))
    hop(sl, Inches(0.9), Inches(2.55), Inches(6.6), Inches(1.5), ten, size=40, bold=True, color=TRANG, line=1.05)
    khoi(sl, Inches(0.9), Inches(4.25), Inches(5.6), Emu(19050), fill=_rgb(BM.XANH_CHINH), vien=None,
         shape=MSO_SHAPE.RECTANGLE)
    hop(sl, Inches(0.9), Inches(4.45), Inches(6.5), Inches(1.0), cau_hoi, size=19, color=TRANG, line=1.25)
    hop(sl, Inches(0.9), Inches(6.55), Inches(7.0), Inches(0.4), KHOA["truong"], size=14, color=_rgb(BM.XAM_NHAT))
    code_cua_so(sl, Inches(7.75), Inches(2.1), Inches(5.0), code_trang_tri or [
        "#include <iostream>", "using namespace std;", "", "int main() {",
        '    cout << "Bai %d";' % bai, "    return 0;", "}"], size=12.5, tieu_de="bai%02d.cpp" % bai)
    them_notes(sl, "Không giảng. Vào thẳng hook.\n" + GHI_CPP)
    return sl


# ------------------------------------------------------------------ tiến trình 70'
MAC_DINH_PHUT = [("HOOK", 5), ("LEARN", 10), ("PAIR", 8), ("CHECK", 7), ("PLAN", 7), ("CẶP ĐÔI", 15), ("CÁ NHÂN", 13), ("EXIT", 5)]
VIEC = {"THÁM TỬ": "Sửa lỗi code", "BẢN ĐỒ": "Ôn 5 bài", "CHUẨN BỊ": "Quy định KT", "QUIZ": "Canvas",
        "CODE KT": "OnlineGDB", "KAHOOT": "Ôn bài trước", "HOOK": "Đoán, thử", "LEARN": "Web", "PAIR": "Cặp đôi — web", "CHECK": "Chốt + ClassPoint",
        "PLAN": "Nhập – Xử lý – Xuất", "CODE": "OnlineGDB", "CẶP ĐÔI": "Đồng → Vàng",
        "CÁ NHÂN": "Debug + Boss", "EXIT": "1 câu cá nhân"}


def tien_trinh_cpp(prs, phut=None):
    phut = phut or MAC_DINH_PHUT
    assert sum(p for _, p in phut) == KHOA.get("so_phut_buoi", 70), "Tong so phut phai = %s" % KHOA.get("so_phut_buoi")
    sl = slide(prs, "Tiến trình", phu_de="%d phút" % sum(p for _, p in phut), icon_khoa="tien_trinh")
    luong(sl, sl._y_body + Inches(0.35), ["%s\n%d'\n%s" % (t, p, VIEC.get(t, "")) for t, p in phut],
          size=12.5 if len(phut) <= 7 else 11 if len(phut) == 8 else 10, cao=Inches(1.35))
    hai_cot(sl, sl._y_body + Inches(2.0),
            ("Quy tắc cả khoá", ["NGHĨ → TRAO ĐỔI → LÊN KẾ HOẠCH → CODE → KIỂM THỬ",
                                 "Gõ đúng y như đề — máy chấm từng chữ",
                                 "Kẹt lúc nào cũng giơ tay; hỗ trợ bạn đủ 3 lần: +1 điểm"], XANH_DAM),
            ("Mở ở đâu", ["Canvas → Bài học trên web", "Canvas → OnlineGDB Classroom"], TEAL), cao=Inches(2.25), size=14.5)
    _chu_giai_icon(sl, ["quan_sat", "doan_truoc", "ghi_bai", "classpoint"], y=Inches(6.55))
    them_notes(sl, "Đọc quy tắc cả khoá thật chậm — dùng suốt 6 buổi. Gặp lỗi: đọc thông báo lỗi → bảng lỗi "
                   "thường gặp → kẹt quá 3 phút thì giơ tay (cả phần cá nhân). Người hỗ trợ là thầy hoặc bạn đã xong, "
                   "chỉ lỗi bằng lời. Ghi nhận người hỗ trợ; đủ 3 lần +1 điểm. Không dùng AI để viết code.")
    return sl


def learn(prs, cac_chang, phut=10, ghi_chu=""):
    sl = slide(prs, "LEARN — Tự học trên web", icon_khoa="tu_hoc")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "%d phút" % phut)
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Cá nhân")
    bang(sl, sl._y_body + Inches(0.7), ["Chặng trên web", "Con tìm hiểu"], [list(r) for r in cac_chang],
         rong=[1.3, 2.0], size=16, cao_dong=Inches(0.5))
    dai(sl, Inches(5.95), "Mỗi chặng: đoán trước → bấm chạy từng dòng → trả lời câu hỏi nhanh.", size=17)
    them_notes(sl, "Chỉ đi các chặng lý thuyết; checkpoint cuối và chứng chỉ làm ở nhà.\n"
                   "Con xong sớm: ngồi cạnh bạn chưa xong, giải thích bằng lời — không làm hộ.\n" + ghi_chu)
    return sl


def pair(prs, nhiem_vu, phut=8, ghi_chu=""):
    sl = slide(prs, "PAIR — Thử thách cặp đôi", icon_khoa="cap_doi")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "%d phút" % phut)
    xx = the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Hai bạn một máy")
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Web — chặng cuối")
    danh_sach_so(sl, sl._y_body + Inches(0.75), nhiem_vu, size=18, buoc=Inches(0.78))
    dai(sl, Inches(5.95), "Mỗi bạn phải tự giải thích ít nhất một dòng code cho bạn kia nghe.", size=17)
    them_notes(sl, "Một bạn thao tác, một bạn đọc đề và kiểm tra; đổi vai sau mỗi nhiệm vụ.\n" + ghi_chu)
    return sl


def plan(prs, bai_toan, nhap, xu_ly, xuat, phut=7, ghi_chu=""):
    """Bảng Nhập – Xử lý – Xuất: ô bên phải hé lộ theo cú bấm (học sinh nghĩ trước)."""
    sl = slide(prs, "PLAN — Lên kế hoạch trước khi code", icon_khoa="cac_buoc")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "%d phút" % phut)
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Chưa mở OnlineGDB")
    hop(sl, Inches(0.75), sl._y_body + Inches(0.6), W - Inches(1.5), Inches(0.8), [[("Bài toán:  ", {"bold": True}),
        (bai_toan, {})]], size=17, line=1.15)
    n0 = moc(sl)
    ba_cot(sl, sl._y_body + Inches(1.55), [("NHẬP", nhap, XANH_DAM), ("XỬ LÝ", xu_ly, TEAL),
                                           ("XUẤT", xuat, _rgb(BM.AMBER_DAM))], cao=Inches(2.3), size=16)
    o = moi(sl, n0)
    hien_khi_bam(sl, [[t] for t in o if t.text_frame.text.strip() not in ("NHẬP", "XỬ LÝ", "XUẤT")], "fade")
    dai(sl, Inches(5.95), "Kế hoạch rõ rồi mới gõ code — code chỉ là dịch kế hoạch sang C++.", size=17)
    them_notes(sl, "Cặp viết Nhập – Xử lý – Xuất vào vở trước. BẤM để hiện từng cột sau khi các cặp nói.\n" + ghi_chu)
    return sl


MAU_MUC = {"Đồng": "#B45309", "Bạc": "#64748B", "Vàng": "#CA8A04", "Debug": "#DC2626", "Boss": "#7C3AED",
           "KT1": "#0369A1", "KT2": "#0F766E", "KT3": "#7C3AED"}


def _the_muc(sl, ds, y, cao):
    gw = (W - Inches(1.5) - Inches(0.3) * (len(ds) - 1)) / len(ds)
    for i, t in enumerate(ds):
        x = Inches(0.75) + i * (gw + Inches(0.3))
        khoi(sl, x, y, gw, cao, fill=TRANG, vien=VIEN)
        khoi(sl, x, y, gw, Inches(0.5), fill=_rgb(MAU_MUC[t.muc]), vien=None)
        hop(sl, x, y + Inches(0.08), gw, Inches(0.36), t.muc.upper(), size=16, bold=True, color=TRANG,
            align=PP_ALIGN.CENTER)
        hop(sl, x + Inches(0.15), y + Inches(0.62), gw - Inches(0.3), Inches(0.4), t.ten, size=15, bold=True, color=NAVY)
        hop(sl, x + Inches(0.15), y + Inches(1.05), gw - Inches(0.3), cao - Inches(1.15), t.de_ngan, size=12.5,
            color=CHU_PHU, line=1.15)


def code_rank(prs, ds, phut_cap=14, phut_ca_nhan=13, ghi_chu=""):
    """ds: các ThuThach (lib_cpp). Thầy chốt 30/09/2026: CODE tách 2 slide — CẶP ĐÔI (Đồng → Vàng, được chỉ lỗi
    cho nhau) rồi CÁ NHÂN (Debug + Boss, mỗi con tự nộp; kẹt vẫn giơ tay được hỗ trợ — thầy chốt 01/10/2026:
    bạn hỗ trợ đủ 3 lần +1 điểm)."""
    cap = [t for t in ds if not t.ca_nhan]
    rieng = [t for t in ds if t.ca_nhan]
    sl = slide(prs, "CODE 1 — Cặp đôi leo hạng", icon_khoa="cap_doi")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "%d phút" % phut_cap)
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Mỗi bạn một máy, ngồi cạnh bạn")
    _the_muc(sl, cap, sl._y_body + Inches(0.65), Inches(2.6))
    luong(sl, Inches(4.6), ["TỰ CODE\n5–7 phút đầu", "GỠ LỖI CẶP\nchỉ lỗi, không\nchạm bàn phím",
                            "KIỂM THỬ\nmong đợi ↔ thực tế", "SUBMIT\ntừng bài"], size=12.5, cao=Inches(1.15))
    hop(sl, Inches(0.75), Inches(5.95), W - Inches(1.5), Inches(0.6),
        "Gõ đúng y như đề — máy chấm từng chữ. Tên biến theo bảng; trước mỗi cin in câu dẫn nguyên văn. Kẹt: giơ tay.",
        size=14, color=CHU_PHU)
    them_notes(sl, "Đi quanh lớp, nhìn điểm test trên OnlineGDB Classroom. Con kẹt quá 3 phút: giơ tay — thầy hoặc "
                   "một bạn đã xong tới chỉ lỗi bằng lời. GHI NHẬN người hỗ trợ (bảng lớp / sổ): đủ 3 lần +1 điểm. Hết %d phút thì chuyển sang phần CÁ NHÂN dù chưa "
                   "xong — phần cặp đôi làm tiếp ở nhà.\n%s" % (phut_cap, ghi_chu))
    if not rieng:
        return sl
    sl = slide(prs, "CODE 2 — Thử thách cá nhân", icon_khoa="code")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "%d phút" % phut_ca_nhan)
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Bài của riêng con · kẹt thì giơ tay")
    _the_muc(sl, rieng, sl._y_body + Inches(0.65), Inches(2.6))
    luong(sl, Inches(4.6), ["DEBUG\nchạy thử → đọc lỗi\n→ sửa từng lỗi", "GHI CHÚ\n// Loi 1: ...",
                            "BOSS\ntự lập bảng biến", "SUBMIT\ntrước khi\nhết giờ"], size=12.5, cao=Inches(1.15))
    hop(sl, Inches(0.75), Inches(5.95), W - Inches(1.5), Inches(0.6),
        "Kẹt thì giơ tay — bạn hỗ trợ chỉ lỗi bằng lời, không gõ hộ. Hỗ trợ đủ 3 lần: +1 điểm.",
        size=14, color=CHU_PHU)
    them_notes(sl, "Mỗi con tự code và tự Submit. Con kẹt giơ tay: thầy hoặc một bạn đã xong (người hỗ trợ) tới chỉ lỗi "
                   "bằng lời — không gõ hộ, không cho chép. Ghi tên người hỗ trợ mỗi lần; đủ 3 lần +1 điểm. Due date của Debug và Boss "
                   "trên OnlineGDB đặt đúng giờ hết tiết.\n" + ghi_chu)
    return sl


def loi_hay_gap(prs, ds_loi, ghi_chu=""):
    """ds_loi: [(tên lỗi, dòng code sai, thông báo g++ thật, cách sửa)] — tối đa 3."""
    sl = slide(prs, "Ba lỗi ai cũng gặp", icon_khoa="canh_bao")
    y = sl._y_body + Inches(0.3)
    for ten, sai, tb, sua in ds_loi:
        khoi(sl, Inches(0.75), y, W - Inches(1.5), Inches(1.45), fill=TRANG, vien=VIEN)
        hop(sl, Inches(1.0), y + Inches(0.12), Inches(3.2), Inches(0.4), ten, size=16, bold=True, color=DO)
        code_cua_so(sl, Inches(1.0), y + Inches(0.55), Inches(3.4), [sai], size=12, tieu_de="main.cpp", so_dong=False)
        hop(sl, Inches(4.7), y + Inches(0.15), Inches(4.5), Inches(1.2),
            [[("Máy báo:", {"bold": True, "color": CHU_PHU})], [(tb, {"color": DO, "font": "Consolas"})]], size=12.5,
            line=1.1)
        hop(sl, Inches(9.35), y + Inches(0.15), Inches(3.1), Inches(1.2),
            [[("Sửa:", {"bold": True, "color": CHU_PHU})], [(sua, {"color": TEAL})]], size=13, line=1.1)
        y += Inches(1.6)
    them_notes(sl, "Thông báo lỗi là của g++ thật (OnlineGDB cũng dùng g++, chữ gần như giống hệt). Dạy đọc: "
                   "số đầu là DÒNG, số sau là CỘT; lỗi thường nằm ở dòng đó hoặc ngay dòng trên.\n" + ghi_chu)
    return sl


def dan_do_cpp(prs, bai, them=""):
    sl = slide(prs, "Dặn dò", icon_khoa="nop_bai")
    the(sl, Inches(0.75), Inches(1.4), Inches(12.03), Inches(3.3), "Nộp trên Canvas trước %s" % KHOA["han_nop"],
        ["1. Ảnh chứng chỉ Bài %d (checkpoint cuối trên web — làm ở nhà, làm lại không giới hạn)" % bai, "",
         "2. OnlineGDB: phần cá nhân (Debug, Boss) đã nộp trên lớp; phần cặp đôi hoàn thành + dán link lên Canvas", "",
         "3. Quiz Canvas cuối bài"], size_nd=16)
    them_notes(sl, "Kiểm tra mã chứng chỉ: trang kiem-tra.html của web khoá học. Điểm code lấy từ OnlineGDB "
                   "Classroom (tự chấm theo test)." + ("\n" + them if them else ""))
    return sl


def kahoot_on(prs, file_kahoot, bai_truoc, phut=5):
    """Khởi động bằng Kahoot của bài trước (Bài N dặn "Kahoot Bài N dùng làm khởi động đầu Bài N+1").
    Hình 4 ô màu vẽ bằng shape — không dùng ảnh ngoài."""
    sl = slide(prs, "Khởi động — Kahoot Bài %d" % bai_truoc, icon_khoa="kahoot")
    xx = the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "%d phút" % phut)
    the_thoi_gian(sl, xx, sl._y_body + Inches(0.1), "Cá nhân · kahoot.it")
    hop(sl, Inches(0.75), sl._y_body + Inches(0.75), Inches(6.2), Inches(2.6),
        ["•  Vào kahoot.it, nhập mã PIN trên màn hình", "•  Đặt tên thật (họ tên + lớp)",
         "•  10 câu ôn Bài %d — đúng và nhanh mới nhiều điểm" % bai_truoc], size=18, space_after=12, line=1.25)
    for k, (mau, chu) in enumerate([("#E21B3C", "▲"), ("#1368CE", "◆"), ("#D89E00", "●"), ("#26890C", "■")]):
        x = Inches(7.5) + (k % 2) * Inches(2.6)
        y = sl._y_body + Inches(0.6) + (k // 2) * Inches(1.45)
        khoi(sl, x, y, Inches(2.45), Inches(1.3), fill=_rgb(mau), vien=None)
        hop(sl, x, y + Inches(0.3), Inches(2.45), Inches(0.7), chu, size=30, bold=True, color=TRANG,
            align=PP_ALIGN.CENTER)
    dai(sl, Inches(5.95), "Câu nào nhiều bạn sai, thầy dừng lại hỏi: vì sao?", size=17)
    them_notes(sl, "File %s — import vào Kahoot trước giờ học. Câu nào dưới 50%% đúng: dừng 30 giây, gọi một bạn "
                   "giải thích." % file_kahoot)
    return sl
