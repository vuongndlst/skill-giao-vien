# -*- coding: utf-8 -*-
"""Thu vien dung slide chung — giao dien DATA LAB (27/09/2026): nen trang, navy + xanh duong + teal,
font Be Vietnam Pro, icon Tabler thay nhan chu (lib_icon). Mau lay tu bang_mau.py.

Moi bai goi dat_bai(<thu muc bai>) truoc, roi dung cac ham ben duoi.
Cuoi build_slide.py goi ket_thuc(prs, ten_file, kieu="ly_thuyet"|"thuc_hanh"|"du_an")
— ham nay luu file VA chay toan bo kiem tra; khong dat thi dung lai (assert).

Kiem tra ap dung (references/thiet-ke-slide.md, muc 6 · 10c · 11 · 18):
  - moi slide deu co teacher notes
  - ly_thuyet: >= 6 cau ClassPoint, >= 2 cau doc hinh; thuc_hanh/du_an: >= 2 cau
  - dap an ClassPoint dung it nhat 3 chu cai khac nhau, khong 3 cau lien tiep trung dap an
  - khong slide nao qua 560 ky tu (tru slide Muc tieu va slide dang bang >= 18 o chu)
  - tieu de <= 46 ky tu
  - khong goi hoc sinh la "em"
  - hinh nao trong Assets cung phai duoc dung (slide HOAC quiz) — slide chi bao cao
"""
import os
import re
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

import bang_mau as BM
from khoa_hoc import K as KHOA
from lib_icon import icon_png, y_nghia, DANG_CP


def _rgb(h):
    return RGBColor.from_string(h.strip("#"))


NAVY = _rgb(BM.NAVY)             # chu tieu de, nen bia va slide ClassPoint
XANH_DAM = _rgb(BM.XANH_DAM)     # khoi dam: dau bang, dai nhan, cot "BIET"
XANH_CHINH = _rgb(BM.XANH_CHINH)
XANH_TUOI = _rgb(BM.XANH)        # mau chinh: vach tren, so thu tu, diem nhan
XANH_NHAT = _rgb(BM.XANH_RAT_NHAT)
XANH_RN = _rgb(BM.NEN)
VIEN = _rgb(BM.VIEN)
CHU = _rgb(BM.NAVY)
CHU_PHU = _rgb(BM.XAM)
TEAL = _rgb(BM.TEAL)
DO = _rgb(BM.DO)
TRANG = _rgb(BM.TRANG)
VANG = _rgb(BM.AMBER_DAM)
XANH_MO = _rgb(BM.XANH_MO)
SLATE = _rgb(BM.NAVY_2)          # the phuong an tren nen navy
XANH_SANG = _rgb(BM.SANG)      # chu nhan tren nen navy

FONT = BM.FONT
W, H = Inches(13.333), Inches(7.5)

CHUNG = os.path.dirname(os.path.abspath(__file__))
LOGO_DIR = os.path.join(CHUNG, "assets")
BAI_DIR = None
ASSETS = None
DA_DUNG = []


def dat_bai(thu_muc):
    """Goi dau tien trong moi build_slide.py."""
    global BAI_DIR, ASSETS
    BAI_DIR = thu_muc
    ASSETS = os.path.join(thu_muc, "Assets")
    DA_DUNG.clear()


def anh(ten):
    p = os.path.join(ASSETS, ten + ".png")
    if not os.path.exists(p):
        raise FileNotFoundError(p)
    return p


# ------------------------------------------------------------------ chu va khoi
def _txt(tf, runs, size=18, bold=False, color=CHU, align=PP_ALIGN.LEFT,
         space_after=4, line=1.15):
    tf.word_wrap = True
    if isinstance(runs, str):
        runs = [runs]
    first = True
    for item in runs:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        p.space_after = Pt(space_after)
        p.line_spacing = line
        parts = item if isinstance(item, list) else [item]
        for part in parts:
            text, opt = part if isinstance(part, tuple) else (part, {})
            r = p.add_run()
            r.text = text
            f = r.font
            f.name = opt.get("font", FONT)
            f.size = Pt(opt.get("size", size))
            f.bold = opt.get("bold", bold)
            f.italic = opt.get("italic", False)
            f.color.rgb = opt.get("color", color)
    return tf


def hop(sl, x, y, w, h, runs, size=18, bold=False, color=CHU,
        align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=4, line=1.15):
    tb = sl.shapes.add_textbox(x, y, w, h)
    tb.text_frame.vertical_anchor = anchor
    tb.text_frame.margin_left = tb.text_frame.margin_right = Inches(0.02)
    tb.text_frame.margin_top = tb.text_frame.margin_bottom = 0
    _txt(tb.text_frame, runs, size, bold, color, align, space_after, line)
    return tb


def khoi(sl, x, y, w, h, fill=XANH_NHAT, vien=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
         radius=0.06):
    s = sl.shapes.add_shape(shape, x, y, w, h)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            s.adjustments[0] = radius
        except Exception:
            pass
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if vien is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = vien
        s.line.width = Pt(1)
    s.shadow.inherit = False
    return s


def the(sl, x, y, w, h, tieu_de, noi_dung, mau_tieu_de=XANH_DAM, size_td=18,
        size_nd=15.5):
    khoi(sl, x, y, w, h, fill=TRANG, vien=VIEN)
    hop(sl, x + Inches(0.18), y + Inches(0.14), w - Inches(0.36), Inches(0.4),
        tieu_de, size=size_td, bold=True, color=mau_tieu_de)
    if noi_dung:
        hop(sl, x + Inches(0.18), y + Inches(0.6), w - Inches(0.36), h - Inches(0.72),
            noi_dung, size=size_nd, color=CHU, space_after=5, line=1.22)


def icon(sl, khoa, x, y, co=Inches(0.52), mau=BM.XANH, nen=BM.XANH_RAT_NHAT):
    """O icon vuong bo goc (Tabler). khoa = nhan cu ('ĐOÁN TRƯỚC') hoac khoa lib_icon ('doan_truoc')."""
    ten, _nhan = y_nghia(khoa)
    sl.shapes.add_picture(icon_png(ten, mau, nen=nen), x, y, width=co, height=co)
    return x + co


def chip(sl, nhan, mau=XANH_TUOI, y=Inches(1.02), x=None, chu=TRANG):
    """(Cu) nhan chu goc phai -> nay la icon; giu ten ham cho script cu."""
    x = W - Inches(1.12) if x is None else x
    icon(sl, nhan, x, y - Inches(0.08))
    return x


def the_thoi_gian(sl, x, y, nhan):
    """Chip 'HS lam: 10 phut' — hoc tu slide nhiem vu Bai 3 thay Vuong sua tay."""
    w = Inches(0.11 * len(nhan) + 0.4)
    khoi(sl, x, y, w, Inches(0.34), fill=XANH_NHAT, vien=None)
    hop(sl, x, y + Inches(0.05), w, Inches(0.26), nhan, size=12, bold=True,
        color=XANH_DAM, align=PP_ALIGN.CENTER)
    return x + w + Inches(0.14)


def hinh(sl, ten_anh, x=None, y=None, w=None, h=None):
    p = anh(ten_anh)
    iw, ih = Image.open(p).size
    ty = ih / iw
    if w is None and h is None:
        w = Inches(6.0)
    if w is not None and h is not None:
        # vua khung: lay kich thuoc nho hon de khong tran
        if w * ty > h:
            w = None
        else:
            h = None
    if w is not None:
        ww, hh = w, Emu(int(w * ty))
    else:
        hh, ww = h, Emu(int(h / ty))
    if x is None:
        x = int((W - ww) / 2)
    sl.shapes.add_picture(p, x, y, width=ww, height=hh)
    return x, y, ww, hh


def H_(sl, ten, x=None, y=None, w=None, h=None, cap=None, cap_size=13):
    """Chen hinh (co the dat ca w lan h — hinh tu vua khung). Tra ve y ben duoi."""
    DA_DUNG.append(ten)
    x, y, ww, hh = hinh(sl, ten, x=x, y=y, w=w, h=h)
    duoi = y + hh
    if cap:
        hop(sl, x - Inches(0.3), duoi + Inches(0.08), ww + Inches(0.6), Inches(0.5),
            cap, size=cap_size, color=CHU_PHU, align=PP_ALIGN.CENTER, line=1.1)
        duoi += Inches(0.58)
    return duoi


def _logo(sl, x=None, y=Inches(0.28), w=Inches(0.95), trang=False):
    p = os.path.join(LOGO_DIR, "logo_lsts_trang.png" if trang else "logo_lsts.png")
    iw, ih = Image.open(p).size
    sl.shapes.add_picture(p, x if x is not None else W - Inches(1.5), y,
                          width=w, height=Emu(int(w * ih / iw)))


def nen_trang(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    khoi(sl, 0, 0, W, H, fill=TRANG, vien=None, shape=MSO_SHAPE.RECTANGLE)
    khoi(sl, 0, 0, W, Inches(0.085), fill=XANH_TUOI, vien=None, shape=MSO_SHAPE.RECTANGLE)
    return sl


def slide(prs, tieu_de, phu_de=None, nhan_chip=None, icon_khoa=None):
    """nhan_chip / icon_khoa -> icon dung truoc tieu de (thay nhan chu cu)."""
    sl = nen_trang(prs)
    k = icon_khoa or nhan_chip
    x_td = Inches(0.55)
    if k:
        icon(sl, k, Inches(0.55), Inches(0.3), co=Inches(0.56))
        x_td = Inches(1.28)
    hop(sl, x_td, Inches(0.36), Inches(10.4) - (x_td - Inches(0.55)), Inches(0.52), tieu_de, size=24,
        bold=True, color=NAVY)
    y_line = Inches(0.98) if not phu_de else Inches(1.22)
    if phu_de:
        hop(sl, Inches(0.55), Inches(0.85), Inches(10.4), Inches(0.32),
            [(phu_de, {"italic": True})], size=14, color=CHU_PHU)
    khoi(sl, Inches(0.55), y_line, W - Inches(1.1), Emu(9525), fill=VIEN, vien=None,
         shape=MSO_SHAPE.RECTANGLE)
    _logo(sl)
    sl._y_body = y_line + Inches(0.22)
    return sl


def bia(prs, dong_tren, tieu_de, phu_de, cau_hoi=None):
    sl = nen_trang(prs)
    khoi(sl, 0, 0, W, H, fill=NAVY, vien=None, shape=MSO_SHAPE.RECTANGLE)
    khoi(sl, 0, 0, W, Inches(0.12), fill=XANH_TUOI, vien=None, shape=MSO_SHAPE.RECTANGLE)
    _hoa_van_mang(sl)
    _logo(sl, x=W - Inches(1.9), y=Inches(0.55), w=Inches(1.15), trang=True)
    import math
    # Vi tri doc tinh theo so dong uoc luong: tieu de dai thi co chu nho lai, cac khoi day xuong — khong de len nhau,
    # phu de hep lai de khong lan vao hoa van mang o goc phai duoi.
    co_td = 40 if len(tieu_de) <= 26 else 34
    dong_td = math.ceil(len(tieu_de) / (26 if co_td == 40 else 31))
    y = 2.0
    hop(sl, Inches(1.0), Inches(y), Inches(9.5), Inches(0.5), dong_tren, size=16, bold=True, color=XANH_SANG)
    y += 0.55
    hop(sl, Inches(1.0), Inches(y), Inches(10.6), Inches(dong_td * co_td * 1.12 / 72), tieu_de, size=co_td,
        bold=True, color=TRANG, line=1.08)
    y += dong_td * co_td * 1.12 / 72 + 0.2
    dong_pd = math.ceil(len(phu_de) / 52)
    hop(sl, Inches(1.0), Inches(y), Inches(8.3), Inches(dong_pd * 0.42), phu_de, size=21, color=XANH_MO, line=1.2)
    y += dong_pd * 0.42 + 0.3
    khoi(sl, Inches(1.0), Inches(y), Inches(6.6), Emu(19050), fill=XANH_TUOI,
         vien=None, shape=MSO_SHAPE.RECTANGLE)
    y += 0.25
    if cau_hoi:
        hop(sl, Inches(1.0), Inches(y), Inches(8.3), Inches(0.9), cau_hoi, size=20, color=TRANG, line=1.25)
        y += 1.1
    # Ban thay sua tay Bai 5: bo dong tagline thi dua ten truong len ngay duoi vach ke
    hop(sl, Inches(1.0), Inches(y), Inches(8.3), Inches(0.4),
        KHOA["truong"], size=14, color=_rgb(BM.XAM_NHAT))
    return sl


def _hoa_van_mang(sl):
    """Hoa van mang no-ron mo o goc phai bia: vai lop nut noi day — chi trang tri, mau tram."""
    import random
    rd = random.Random(7)
    lop = [3, 5, 5, 2]
    x0, y0, rong, cao = Inches(9.6), Inches(4.35), Inches(3.1), Inches(2.75)
    nut = []
    for i, n in enumerate(lop):
        x = x0 + int(rong * i / (len(lop) - 1))
        nut.append([(x, y0 + int(cao * (j + 0.5) / n)) for j in range(n)])
    for a, b in zip(nut, nut[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                c = sl.shapes.add_connector(1, x1, y1, x2, y2)
                c.line.color.rgb = _rgb(BM.NAVY_2)
                c.line.width = Pt(0.75)
    rr = Inches(0.1)
    for tang in nut:
        for (x, y) in tang:
            khoi(sl, x - rr, y - rr, 2 * rr, 2 * rr, fill=_rgb(BM.XANH_CHINH) if rd.random() < 0.3 else _rgb(BM.NAVY_2),
                 vien=None, shape=MSO_SHAPE.OVAL)


def slide_classpoint(prs, so_cau, cau_hoi, phuong_an=None, anh=None, ghi_chu=None, dang="mc",
                     huong_dan=None):
    """Slide cau hoi ClassPoint nen navy. anh=<ten file> -> hinh ben phai.
    dang: mc (trac nghiem, can phuong_an) | word_cloud | short | fill | draw | upload | poll.
    Dang khac mc: huong_dan = dong nhac cach tra loi (vd "Gõ 1–3 từ"); notes dung them_notes_cp."""
    assert dang in DANG_CP, dang
    assert (dang in ("mc", "poll")) == bool(phuong_an), "mc/poll can phuong_an; dang khac thi khong"
    ve = dang == "draw" and anh is not None      # VE TREN SLIDE: hinh to, rong het trang de hoc sinh ve len
    hep = anh is not None and not ve
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    khoi(sl, 0, 0, W, H, fill=NAVY, vien=None, shape=MSO_SHAPE.RECTANGLE)
    khoi(sl, 0, 0, W, Inches(0.085), fill=XANH_TUOI, vien=None, shape=MSO_SHAPE.RECTANGLE)
    _logo(sl, x=W - Inches(1.25), y=Inches(0.3), w=Inches(0.62), trang=True)
    ten_icon, ten_dang = DANG_CP[dang]
    sl.shapes.add_picture(icon_png(ten_icon, BM.SANG, nen=BM.NAVY_2), Inches(0.75), Inches(0.42),
                          width=Inches(0.5), height=Inches(0.5))
    hop(sl, Inches(1.4), Inches(0.52), Inches(6.5), Inches(0.4),
        [[("CÂU HỎI %d" % so_cau, {"bold": True, "color": XANH_SANG}),
          ("   ·   ClassPoint · %s" % ten_dang, {"color": _rgb(BM.XAM_NHAT)})]], size=15)
    rong = Inches(6.35) if hep else Inches(8.7) if ve else W - Inches(3.2)   # ve: chua cho nut ClassPoint goc phai
    hop(sl, Inches(0.75), Inches(1.2), rong, Inches(1.6), cau_hoi,
        size=23 if hep or ve else 26, bold=True, color=TRANG, line=1.2)
    # cau hoi dai (4 dong khi co hinh ben phai, 3 dong khi rong) -> lui phan dap an xuong, khong de chu
    dai_qua = len(cau_hoi) > (95 if hep else 135)
    y = Inches(3.5 if dai_qua else 3.05)
    rong_the = Inches(6.35) if hep else W - Inches(2.6)
    for i, pa in enumerate(phuong_an or []):
        khoi(sl, Inches(0.9), y, rong_the, Inches(0.72), fill=SLATE, vien=None)
        hop(sl, Inches(1.15), y + Inches(0.18), Inches(0.5), Inches(0.4), chr(65 + i) + ".",
            size=18, bold=True, color=XANH_SANG)
        hop(sl, Inches(1.7), y + Inches(0.17), rong_the - Inches(1.05), Inches(0.45), pa,
            size=16 if hep else 18, color=TRANG)
        y += Inches(0.85)
    if ve and huong_dan:
        hop(sl, Inches(0.75), Inches(2.3), Inches(8.7), Inches(0.4), "✎  " + huong_dan, size=16, color=XANH_MO)
    elif not phuong_an and huong_dan:
        khoi(sl, Inches(0.9), y, rong_the, Inches(0.9), fill=SLATE, vien=None)
        sl.shapes.add_picture(icon_png(ten_icon, BM.SANG), Inches(1.15), y + Inches(0.2),
                              width=Inches(0.5), height=Inches(0.5))
        hop(sl, Inches(1.9), y + Inches(0.25), rong_the - Inches(1.3), Inches(0.5), huong_dan,
            size=19, color=_rgb("#E2E8F0"))
    sl._dang_cp = dang
    sl._so_pa = len(phuong_an or []) or 4
    # VI TRI NUT CLASSPOINT (theo cho thay dat o Bai 5): giua duoi hinh ben phai | goc phai tren (ve) |
    # giua trang ngay duoi cac phuong an (trac nghiem rong) | giua trang, duoi o huong dan (dang khac)
    RONG_NUT, CAO_NUT = Inches(2.43), Inches(0.64)
    if ve:
        sl._cp_nut = (W - Inches(3.68), Inches(1.82))
    elif phuong_an:
        sl._cp_nut = (int((W - RONG_NUT) / 2), min(y + Inches(0.11), H - CAO_NUT - Inches(0.08)))
    else:
        sl._cp_nut = (int((W - RONG_NUT) / 2), Inches(5.91))
    if ve:
        DA_DUNG.append(anh)
        p = os.path.join(ASSETS, anh + ".png")
        iw, ih = Image.open(p).size
        ww = W - Inches(1.8)
        hh = Emu(int(ww * ih / iw))
        if hh > Inches(4.35):
            hh = Inches(4.35)
            ww = Emu(int(hh * iw / ih))
        vx, vy, d = int((W - ww) / 2), Inches(2.85) + int((Inches(4.35) - hh) / 2), Inches(0.14)
        khoi(sl, vx - d, vy - d, ww + 2 * d, hh + 2 * d, fill=TRANG, vien=None)
        sl.shapes.add_picture(p, vx, vy, width=ww, height=hh)
    elif anh:
        DA_DUNG.append(anh)
        p = os.path.join(ASSETS, anh + ".png")
        iw, ih = Image.open(p).size
        ww = Inches(5.05)
        hh = Emu(int(ww * ih / iw))
        if hh > Inches(4.5):
            hh = Inches(4.5)
            ww = Emu(int(hh * iw / ih))
        vx = Inches(7.55) + int((Inches(5.05) - ww) / 2)
        vy = Inches(1.55) + int((Inches(4.5) - hh) / 2)
        d = Inches(0.16)
        khoi(sl, vx - d, vy - d, ww + 2 * d, hh + 2 * d, fill=TRANG, vien=None)
        sl.shapes.add_picture(p, vx, vy, width=ww, height=hh)
        sl._cp_nut = (Inches(7.55) + int((Inches(5.05) - RONG_NUT) / 2),
                      min(vy + hh + d + Inches(0.3), H - CAO_NUT - Inches(0.3)))
    if ghi_chu:
        # co dong ghi chu chan slide: thu hep dong do, dat nut ClassPoint o goc phai duoi
        sl._cp_nut = (W - RONG_NUT - Inches(0.45), H - CAO_NUT - Inches(0.1))
        hop(sl, Inches(0.75), H - Inches(0.62), W - Inches(4.0), Inches(0.4), ghi_chu,
            size=13, color=XANH_MO)
    return sl


def them_notes_cp(sl, ky_vong, giai_thich="", chap_nhan=None):
    """Notes cho ClassPoint KHONG trac nghiem: dong dau 'CLASSPOINT · <dang>' (cac cong cu doc dong nay).
    Cau doc hinh: ghi "ĐỌC HÌNH" trong giai_thich.
    Dien cho trong: nut ClassPoint cham theo KỲ VỌNG (phan truoc dau ngoac); chap_nhan=["40", "bốn mươi"] them
    cach viet dung khac -> dong 'CHẤP NHẬN: 40 | bốn mươi' (nhieu cho trong: [[...], [...]] -> cach nhau ';')."""
    ten = DANG_CP[sl._dang_cp][1]
    cn = ""
    if chap_nhan:
        ds = chap_nhan if isinstance(chap_nhan[0], (list, tuple)) else [chap_nhan]
        cn = "\nCHẤP NHẬN: " + "; ".join(" | ".join(c) for c in ds)
    them_notes(sl, "CLASSPOINT · %s\nKỲ VỌNG: %s%s%s" % (ten, ky_vong, cn,
                                                         ("\n\n" + giai_thich) if giai_thich else ""))


def them_notes(sl, text):
    tf = sl.notes_slide.notes_text_frame
    cu = tf.text
    tf.text = (cu.rstrip() + "\n\n" + text) if cu.strip() else text


def dai(sl, y, text, mau=XANH_NHAT, chu=XANH_DAM, size=19, cao=Inches(0.85)):
    """Dai nhan rong het trang cho y chinh cua slide (hoc tu o HIEU cua Bai 3)."""
    khoi(sl, Inches(0.75), y, W - Inches(1.5), cao, fill=mau, vien=None)
    hop(sl, Inches(1.1), y + Inches(0.2), W - Inches(2.2), cao - Inches(0.3), text,
        size=size, bold=True, color=chu, align=PP_ALIGN.CENTER, line=1.25)


def hai_cot(sl, y, trai, phai, cao=Inches(3.0), size=16):
    """trai/phai = (tieu de, [dong...], mau). Hai the dung canh nhau."""
    gw = (W - Inches(1.5) - Inches(0.4)) / 2
    for i, (td, ds, mau) in enumerate([trai, phai]):
        x = Inches(0.75) + i * (gw + Inches(0.4))
        khoi(sl, x, y, gw, Inches(0.56), fill=mau, vien=None, shape=MSO_SHAPE.RECTANGLE)
        hop(sl, x, y + Inches(0.13), gw, Inches(0.35), td, size=18, bold=True,
            color=TRANG, align=PP_ALIGN.CENTER)
        khoi(sl, x, y + Inches(0.56), gw, cao, fill=XANH_RN, vien=VIEN,
             shape=MSO_SHAPE.RECTANGLE)
        hop(sl, x + Inches(0.28), y + Inches(0.8), gw - Inches(0.56), cao - Inches(0.35),
            ["•  " + t for t in ds], size=size, space_after=10, line=1.25)


def ba_cot(sl, y, cot, cao=Inches(2.6), size=15.5):
    """cot = [(tieu de, [dong...], mau), x3]."""
    gw = (W - Inches(1.5) - Inches(0.4)) / 3
    for i, (td, ds, mau) in enumerate(cot):
        x = Inches(0.75) + i * (gw + Inches(0.2))
        khoi(sl, x, y, gw, Inches(0.52), fill=mau, vien=None, shape=MSO_SHAPE.RECTANGLE)
        hop(sl, x, y + Inches(0.12), gw, Inches(0.32), td, size=16, bold=True,
            color=TRANG, align=PP_ALIGN.CENTER)
        khoi(sl, x, y + Inches(0.52), gw, cao, fill=XANH_RN, vien=VIEN,
             shape=MSO_SHAPE.RECTANGLE)
        hop(sl, x + Inches(0.2), y + Inches(0.74), gw - Inches(0.4), cao - Inches(0.3),
            ["•  " + t for t in ds], size=size, space_after=9, line=1.2)


def danh_sach_so(sl, y, dong, size=19, buoc=Inches(0.72)):
    for i, d in enumerate(dong):
        yy = y + i * buoc
        khoi(sl, Inches(0.75), yy, Inches(0.44), Inches(0.44), fill=XANH_TUOI, vien=None)
        hop(sl, Inches(0.75), yy + Inches(0.06), Inches(0.44), Inches(0.32), str(i + 1),
            size=15, bold=True, color=TRANG, align=PP_ALIGN.CENTER)
        hop(sl, Inches(1.45), yy + Inches(0.03), W - Inches(2.4), Inches(0.55), d,
            size=size, color=CHU)


def bang(sl, y, cot, dong, rong=None, size=15, cao_dong=Inches(0.55), x0=None, tong=None):
    x0 = Inches(0.75) if x0 is None else x0
    tong = W - Inches(1.5) if tong is None else tong
    if rong is None:
        rong = [tong / len(cot)] * len(cot)
    else:
        s = sum(rong)
        rong = [int(tong * r / s) for r in rong]
    x = x0
    for i, c in enumerate(cot):
        khoi(sl, x, y, rong[i], Inches(0.5), fill=XANH_DAM, vien=None,
             shape=MSO_SHAPE.RECTANGLE)
        hop(sl, x + Inches(0.12), y + Inches(0.11), rong[i] - Inches(0.24), Inches(0.3), c,
            size=size, bold=True, color=TRANG)
        x += rong[i]
    yy = y + Inches(0.5)
    for j, d in enumerate(dong):
        x = x0
        for i, o in enumerate(d):
            khoi(sl, x, yy, rong[i], cao_dong, fill=TRANG if j % 2 == 0 else XANH_RN,
                 vien=VIEN, shape=MSO_SHAPE.RECTANGLE)
            hop(sl, x + Inches(0.12), yy + Inches(0.1), rong[i] - Inches(0.24),
                cao_dong - Inches(0.18), o, size=size, bold=(i == 0),
                color=XANH_CHINH if i == 0 else CHU)
            x += rong[i]
        yy += cao_dong
    return yy


def luong(sl, y, buoc, size=14, cao=Inches(1.1)):
    n = len(buoc)
    gap = Inches(0.1)
    bw = int((W - Inches(1.5) - gap * (n - 1)) / n)
    x = Inches(0.75)
    for i, b in enumerate(buoc):
        khoi(sl, x, y, bw, cao, fill=XANH_NHAT, vien=VIEN,
             shape=MSO_SHAPE.PENTAGON if i < n - 1 else MSO_SHAPE.ROUNDED_RECTANGLE)
        hop(sl, x + Inches(0.06), y + Inches(0.2), bw - Inches(0.42 if i < n - 1 else 0.12),
            cao - Inches(0.3), b, size=size, bold=True, color=XANH_DAM, align=PP_ALIGN.CENTER)
        x += bw + gap


def code_box(sl, x, y, w, dong, size=15, tieu_de=None):
    cao = Inches(0.3) * len(dong) + Inches(0.4) + (Inches(0.35) if tieu_de else 0)
    khoi(sl, x, y, w, cao, fill=NAVY, vien=None)
    yy = y + Inches(0.2)
    if tieu_de:
        hop(sl, x + Inches(0.25), yy, w - Inches(0.5), Inches(0.3), tieu_de, size=12.5,
            bold=True, color=_rgb(BM.TEAL_SANG))
        yy += Inches(0.35)
    tb = hop(sl, x + Inches(0.25), yy, w - Inches(0.5), cao - Inches(0.4), dong, size=size,
             color=_rgb("#E2E8F0"), space_after=2, line=1.1)
    for p in tb.text_frame.paragraphs:
        for r in p.runs:
            r.font.name = "Consolas"
    return y + cao


def mach_khoa(sl, x, y, w, cao, cac_bai, hom_nay):
    """Dai mach ca khoa — thay cho the liet ke tung dong (muc 18)."""
    khoi(sl, x, y, w, cao, fill=TRANG, vien=VIEN)
    hop(sl, x + Inches(0.18), y + Inches(0.14), w - Inches(0.36), Inches(0.35),
        "Mạch cả khoá", size=18, bold=True, color=TEAL)
    n = len(cac_bai)
    o = (w - Inches(0.4)) / n
    yy = y + Inches(0.68)
    for i, (so, _t) in enumerate(cac_bai):
        xx = x + Inches(0.2) + i * o
        nay = (so == hom_nay)
        khoi(sl, xx + Inches(0.03), yy, o - Inches(0.06), Inches(0.54),
             fill=XANH_DAM if nay else XANH_RN, vien=None if nay else VIEN)
        hop(sl, xx, yy + Inches(0.13), o, Inches(0.3), str(so), size=14,
            bold=True, color=TRANG if nay else CHU, align=PP_ALIGN.CENTER)
    ten = dict(cac_bai)
    sau = [s for s, _ in cac_bai if _thu_tu(s) > _thu_tu(hom_nay)]
    hop(sl, x + Inches(0.2), yy + Inches(0.85), w - Inches(0.4), Inches(0.5),
        [[("Hôm nay  ", {"bold": True, "color": XANH_DAM}), (ten[hom_nay], {})]],
        size=15, color=CHU, line=1.2)
    if sau:
        hop(sl, x + Inches(0.2), yy + Inches(1.38), w - Inches(0.4), Inches(0.5),
            [[("Buổi sau  ", {"bold": True, "color": TEAL}), (ten[sau[0]], {})]],
            size=15, color=CHU, line=1.2)


def _thu_tu(so):
    """'9' < 'Bài 11' < '10' — sap xep theo thu tu buoi hoc, khong theo chu."""
    return THU_TU.index(str(so)) if str(so) in THU_TU else 999


# Thu tu buoi hoc v2 (27/09/2026): moi buoi mot so Lesson lien tuc — ly thuyet, thuc hanh, du an
# dung chung mot day so. Khong gan so tuan (thay dan: lich tuan khong co dinh).
THU_TU = [str(i) for i in range(1, 35)]
THUC_HANH = {11, 14, 17, 19, 23, 27}
DU_AN = {32, 33, 34}


def thu_muc(so):
    """Duong dan thu muc cua Lesson <so> (vd 6, 10) — khong phu thuoc phan ten tieng Anh."""
    import glob
    ds = [d for d in glob.glob(os.path.join(os.path.dirname(os.path.dirname(CHUNG)), "[0-9][0-9]. *", "Lesson *"))
          if re.match(r"Lesson (\d+)(-\d+)?[._]", os.path.basename(d))
          and int(re.match(r"Lesson (\d+)", os.path.basename(d)).group(1)) == int(so)]
    assert len(ds) == 1, "khong tim thay thu muc Lesson %s" % so
    return ds[0]


def tao_prs():
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    return prs


# ------------------------------------------------------------------ kiem tra
def _tieu_de(s):
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            return sh.text_frame.text.strip().split("\n")[0]
    return ""


# ------------------------------------------------------------------ bao ve file thay sua tay
# Moi lan script ghi mot file (pptx/docx/xlsx), luu ma bam vao _Scripts/.dau_file.json. Lan sau, neu file tren dia
# KHAC ma da luu (thay mo PowerPoint sua tay roi luu), sao file do vao _Backup/Sửa tay/ truoc khi ghi de va bao to.
def _so_dau():
    import json
    p = os.path.join(BAI_DIR, "_Scripts", ".dau_file.json")
    return p, (json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {})


def _bam_tho(p):
    import hashlib
    return hashlib.md5(open(p, "rb").read()).hexdigest()


def _bam(p):
    """Dau noi dung file Office: bo qua phan SharePoint/OneDrive tu chen sau khi tai len
    (customXml/, docProps/, [trash]/) de khong bao nham la thay sua tay."""
    import hashlib
    import zipfile
    try:
        z = zipfile.ZipFile(p)
    except zipfile.BadZipFile:
        return _bam_tho(p)
    h = hashlib.md5()
    for n in sorted(z.namelist()):
        # SharePoint/OneDrive con sua [Content_Types].xml va cac file .rels (tro toi customXml) — bo qua luon
        if n.startswith(("customXml/", "docProps/", "[trash]/")) or n == "[Content_Types].xml" or n.endswith(".rels"):
            continue
        h.update(n.encode("utf-8"))
        h.update(z.read(n))
    return h.hexdigest()


def bao_ve_sua_tay(out):
    import shutil
    import time
    if not os.path.exists(out):
        return
    try:
        open(out, "ab").close()
    except PermissionError:
        raise SystemExit("DUNG: %s dang mo trong PowerPoint/Word/Excel — dong file roi chay lai (khong ghi de)."
                         % os.path.basename(out))
    p, dau = _so_dau()
    ten = os.path.basename(out)
    if ten in dau and dau[ten] not in (_bam(out), _bam_tho(out)):
        goc = os.path.dirname(os.path.dirname(BAI_DIR))          # <goc>/<module>/<Lesson>
        thu = os.path.join(goc, "_Backup", "Sửa tay", os.path.basename(BAI_DIR))
        os.makedirs(thu, exist_ok=True)
        dich = os.path.join(thu, time.strftime("%Y%m%d_%H%M_") + ten)
        shutil.copy2(out, dich)
        print("!!! %s DA BI SUA TAY sau lan dung truoc — da sao luu: %s\n!!! Hay dua sua doi vao script." % (ten, dich))


def _giu_nut_classpoint(prs, out):
    """Chep NUT CLASSPOINT (hinh ten btnInknoe* + the ACTIVITYMODEL: loai, dap an, thoi gian) thay da gan trong ban cu
    sang slide cung cau hoi cua ban moi — dung lai deck khong lam mat cau hinh ClassPoint.
    Bo qua (va bao) khi cau hoi da doi, hoac dap an trac nghiem trong ClassPoint khac dap an moi trong notes."""
    if not os.path.exists(out):
        return
    import copy
    import io as _io
    import json as _json
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    from pptx.opc.package import Part
    from pptx.opc.packuri import PackURI
    try:
        cu = Presentation(out)
    except Exception:
        return
    R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

    def cau(s):
        ds = [sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()
              and not sh.text_frame.text.strip().upper().startswith("CÂU HỎI")]
        return max(ds, key=len, default="")

    moi = {cau(s): s for s in prs.slides}
    pkg = prs.part.package
    ten_da_co = {str(p.partname) for p in pkg.iter_parts()}
    giu, bo = [], []
    for i, s in enumerate(cu.slides, 1):
        nut = [sh for sh in s.shapes if sh.shape_type == 13 and sh.name.startswith("btnInknoe")]
        if not nut:
            continue
        dich = moi.get(cau(s))
        if dich is None:
            bo.append("slide %d (câu hỏi đã đổi)" % i)
            continue
        if any(sh.name == n.name for sh in dich.shapes for n in nut):
            continue                                             # ban moi da co nut (khong chep 2 lan)
        for sh in nut:
            el = copy.deepcopy(sh._element)
            tags = el.xpath(".//p:custDataLst/p:tags")
            the = [s.part.related_part(t.get(R + "id")) for t in tags]
            dap = None
            for tp in the:
                m = re.search(r'val="([^"]+)"', tp.blob.decode("utf-8", "ignore"))
                if m:
                    try:
                        dap = _json.loads(m.group(1).replace("&quot;", '"'))["ActivityBase"]["mcCorrectAnswers"]["$values"]
                    except (ValueError, KeyError, TypeError):
                        pass
            nd = dich.notes_slide.notes_text_frame.text
            if dap and nd.startswith("ĐÁP ÁN:") and nd.split("ĐÁP ÁN:")[1].strip()[:1] not in dap:
                bo.append("slide %d (đáp án đã đổi)" % i)
                continue
            blip = el.xpath(".//a:blip")[0]
            if blip.get(R + "embed"):
                anh = s.part.related_part(blip.get(R + "embed"))
                _p, rid = dich.part.get_or_add_image_part(_io.BytesIO(anh.blob))
                blip.set(R + "embed", rid)
            if blip.get(R + "link"):
                blip.set(R + "link", dich.part.relate_to(s.part.target_ref(blip.get(R + "link")), RT.IMAGE,
                                                         is_external=True))
            for t, tp in zip(tags, the):
                n = 1
                while "/ppt/tags/cp_tag%d.xml" % n in ten_da_co:
                    n += 1
                ten_da_co.add("/ppt/tags/cp_tag%d.xml" % n)
                t.set(R + "id", dich.part.relate_to(Part(PackURI("/ppt/tags/cp_tag%d.xml" % n), tp.content_type, pkg,
                                                         tp.blob), RT.TAGS))
            ids = [int(x) for x in dich.shapes._spTree.xpath(".//p:cNvPr/@id")]
            el.xpath(".//p:cNvPr")[0].set("id", str(max(ids + [1]) + 1))
            dich.shapes._spTree.append(el)
            giu.append("slide %d" % i)
    if giu or bo:
        print("Nút ClassPoint thầy đã gắn: giữ %s%s" % (", ".join(giu) or "—",
                                                       ("; BỎ (thầy gắn lại): " + ", ".join(bo)) if bo else ""))


def _ghi_dau(out):
    import json
    p, dau = _so_dau()
    dau[os.path.basename(out)] = _bam(out)
    json.dump(dau, open(p, "w", encoding="utf-8"), indent=1)


def ket_thuc(prs, ten_file, kieu="ly_thuyet"):
    """Luu deck roi kiem tra theo quy uoc. Khong dat -> AssertionError, khong giao."""
    out = os.path.join(BAI_DIR, ten_file)
    bao_ve_sua_tay(out)
    _giu_nut_classpoint(prs, out)
    import lib_classpoint
    gan = lib_classpoint.gan_tat_ca(prs, W, H)                  # slide ClassPoint chua co nut -> gan theo mau thay
    if gan:
        print("Nút ClassPoint tự gắn: " + ", ".join(gan))
    prs.save(out)
    _ghi_dau(out)
    d = Presentation(out)
    sls = list(d.slides)
    n = len(sls)
    thieu = [i + 1 for i, s in enumerate(sls) if not s.notes_slide.notes_text_frame.text.strip()]
    khong_nut = [i + 1 for i, s in enumerate(sls)
                 if s.notes_slide.notes_text_frame.text.startswith(("ĐÁP ÁN:", "CLASSPOINT ·"))
                 and not any(sh.name.startswith("btnInknoe") for sh in s.shapes)]
    assert not khong_nut, "Slide ClassPoint chua co nut: %s" % khong_nut
    cp, doc_hinh, dang_khac = [], 0, []
    for i, s in enumerate(sls):
        t = s.notes_slide.notes_text_frame.text
        if t.startswith("ĐÁP ÁN:"):
            cp.append(t.split("ĐÁP ÁN:")[1].strip()[0])
        elif t.startswith("CLASSPOINT ·"):
            dang_khac.append(t.split("\n")[0].split("·", 1)[1].strip())
        if (t.startswith("ĐÁP ÁN:") or t.startswith("CLASSPOINT ·")) and "ĐỌC HÌNH" in t.upper():
            doc_hinh += 1
    dac, td_dai, em = [], [], []
    for i, s in enumerate(sls):
        t0 = _tieu_de(s)
        o = sum(1 for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip())
        ky = sum(len(sh.text_frame.text) for sh in s.shapes if sh.has_text_frame)
        if ky > 560 and "mục tiêu" not in t0.lower() and "sẽ làm được gì" not in t0.lower() \
                and o < 18:
            dac.append((i + 1, ky))
        if len(t0) > 46 and "·" not in t0 and "CÂU HỎI" not in t0.upper() and i > 0:
            td_dai.append((i + 1, len(t0), t0))
        for sh in s.shapes:
            if sh.has_text_frame and re.search(r"\b(các em|mỗi em|em học sinh|cho em)\b",
                                               sh.text_frame.text):
                em.append(i + 1)
    lien = any(cp[k] == cp[k + 1] == cp[k + 2] for k in range(len(cp) - 2))
    so_cp = len(cp) + len(dang_khac)
    tb = sum(sum(len(sh.text_frame.text) for sh in s.shapes if sh.has_text_frame)
             for s in sls) / max(n, 1)
    toi_thieu = 6 if kieu == "ly_thuyet" else 2
    tat_ca = {f[:-4] for f in os.listdir(ASSETS) if f.endswith(".png")
              and not f.startswith("logo_") and not f.startswith("_")}
    thua = sorted(tat_ca - set(DA_DUNG))

    print("Da luu:", out)
    print("So slide: %d | TB %d ky tu/slide" % (n, tb))
    print("ClassPoint: %d cau (%d doc hinh) — trac nghiem %s | dang khac: %s"
          % (so_cp, doc_hinh, " ".join(cp) or "-", ", ".join(dang_khac) or "-"))
    if kieu == "ly_thuyet" and len(set(dang_khac)) < 2:
        print("  (goi y) nen dung >= 2 dang ClassPoint khac trac nghiem — Word Cloud, Short Answer, ...")
    print("Thieu notes: %s | qua dac: %s | tieu de dai: %s | 'em': %s"
          % (thieu or "-", dac or "-", td_dai or "-", sorted(set(em)) or "-"))
    print("Hinh len slide: %d | chua len slide: %d%s"
          % (len(set(DA_DUNG)), len(thua), (" -> " + ", ".join(thua)) if thua else ""))
    assert not thieu, "Con slide thieu teacher notes"
    assert so_cp >= toi_thieu, "Thieu cau ClassPoint (can >= %d)" % toi_thieu
    if kieu == "ly_thuyet":
        assert doc_hinh >= 2, "Can >= 2 cau ClassPoint doc hinh"
    if len(cp) >= 5:
        assert len(set(cp)) >= 3, "Dap an ClassPoint phai dung >= 3 chu cai"
    assert not lien, "Co 3 cau ClassPoint lien tiep trung dap an"
    assert not dac, "Con slide qua dac chu (muc 18)"
    assert not td_dai, "Con tieu de qua 46 ky tu (muc 18)"
    assert not em, "Con goi hoc sinh la 'em'"
    return dict(n=n, cp=cp, dang_khac=dang_khac, thua=thua)


# ------------------------------------------------------------------ so lieu
def vn(x, d=1):
    """Định dạng số theo cú pháp Python: 53.75 -> '53.8'."""
    return ("%." + str(d) + "f") % x


def doc_so_lieu(thu_muc_scripts):
    """Doc so_lieu.json (dau ra notebook hinh chay that, chay_hinh.py) — moi con so tren slide lay tu day."""
    import json
    return json.load(open(os.path.join(thu_muc_scripts, "so_lieu.json"), encoding="utf-8"))


# ------------------------------------------------------------------ animation hé lộ
# Học từ bản thầy sửa tay Bài 5 (26/09/2026): ở slide CHIA SẺ và CHỐT, phần câu hỏi hiện sẵn,
# phần đáp án hiện theo từng cú bấm (Fade = presetID 10, Appear = presetID 1) — học sinh đoán
# trước rồi mới thấy đáp án. Chỉ dùng ở slide chia sẻ / chốt / kết quả tham khảo.
def moc(sl):
    """Đánh dấu số shape hiện có — dùng với moi() để lấy các shape vừa vẽ."""
    return len(sl.shapes)


def moi(sl, n0, chi_chu=True):
    """Các shape tạo sau mốc n0 (mặc định chỉ lấy khung có chữ)."""
    ds = list(sl.shapes)[n0:]
    return [s for s in ds if (s.has_text_frame and s.text_frame.text.strip()) or not chi_chu]


def hien_khi_bam(sl, buoc, hieu_ung="fade"):
    """buoc = [[shape, ...], ...] — mỗi phần tử là MỘT cú bấm; các shape trong cùng một cú bấm
    hiện cùng lúc. hieu_ung: 'fade' (mờ dần) | 'appear' (hiện ngay)."""
    from lxml import etree
    buoc = [b if isinstance(b, (list, tuple)) else [b] for b in buoc if b]
    if not buoc:
        return
    pid = "10" if hieu_ung == "fade" else "1"
    n = [2]

    def cid():
        n[0] += 1
        return n[0]
    pars, bld = [], []
    for nhom in buoc:
        con = []
        for k, sh in enumerate(nhom):
            sp = sh.shape_id
            bld.append(sp)
            a, b = cid(), cid()
            hieu = ('<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="%d" '
                    'dur="500"/><p:tgtEl><p:spTgt spid="%d"/></p:tgtEl></p:cBhvr></p:animEffect>'
                    % (cid(), sp)) if pid == "10" else ""
            con.append('<p:par><p:cTn id="%d" presetID="%s" presetClass="entr" presetSubtype="0" '
                       'fill="hold" grpId="0" nodeType="%s"><p:stCondLst><p:cond delay="0"/>'
                       '</p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="%d" dur="1" '
                       'fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                       '<p:tgtEl><p:spTgt spid="%d"/></p:tgtEl><p:attrNameLst><p:attrName>'
                       'style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal '
                       'val="visible"/></p:to></p:set>%s</p:childTnLst></p:cTn></p:par>'
                       % (a, pid, "clickEffect" if k == 0 else "withEffect", b, sp, hieu))
        c1, c2 = cid(), cid()
        pars.append('<p:par><p:cTn id="%d" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>'
                    '</p:stCondLst><p:childTnLst><p:par><p:cTn id="%d" fill="hold"><p:stCondLst>'
                    '<p:cond delay="0"/></p:stCondLst><p:childTnLst>%s</p:childTnLst></p:cTn>'
                    '</p:par></p:childTnLst></p:cTn></p:par>' % (c1, c2, "".join(con)))
    xml = ('<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
           '<p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
           '<p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" '
           'nodeType="mainSeq"><p:childTnLst>%s</p:childTnLst></p:cTn><p:prevCondLst><p:cond '
           'evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
           '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl>'
           '</p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
           '<p:bldLst>%s</p:bldLst></p:timing>'
           % ("".join(pars), "".join('<p:bldP spid="%d" grpId="0"/>' % s for s in bld)))
    el = etree.fromstring(xml)
    goc = sl._element
    cu = goc.find("{http://schemas.openxmlformats.org/presentationml/2006/main}timing")
    if cu is not None:
        goc.remove(cu)
    ext = goc.find("{http://schemas.openxmlformats.org/presentationml/2006/main}extLst")
    if ext is not None:
        ext.addprevious(el)
    else:
        goc.append(el)
    sl._so_buoc_hien = len(buoc)
