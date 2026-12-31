# -*- coding: utf-8 -*-
"""Ve so do khoi cho khoa C++ khoi 8 (chep tu _Tai nguyen chung/_Scripts; mau theo bang_mau, font Be Vietnam Pro).

Ly do tu ve thay vi dung Flowgorithm: Flowgorithm ghi «Main», «Real», «String»
- khong khop voi C++ (int / double / string) va khong khop voi tieng Viet.
Module nay cho phep ghi dung nhan muon dung, va thong nhat mau voi theme slide.

Quy uoc da chot:
- Bat dau / Ket thuc : hinh bau duc
- Nhap / In ra       : hinh binh hanh
- Xu ly, tinh toan   : hinh chu nhat
- Quyet dinh         : hinh thoi, nhanh DUNG ben TRAI, nhanh SAI ben PHAI
"""
import os
from PIL import Image, ImageDraw, ImageFont

# ---------- mau lay tu bang_mau (chu de cua khoa) ----------
import bang_mau as BM


def _c(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


NAVY = _c(BM.XANH_DAM)
BLUE = _c(BM.XANH_CHINH)
BLUE_M = _c(BM.XANH)
BLUE_L = _c(BM.XANH_NHAT)
BLUE_XL = _c(BM.XANH_RAT_NHAT)
IO_NEN = _c(BM.TEAL_NHAT)
IO_VIEN = _c(BM.TEAL)
RED = _c(BM.AMBER_DAM)
RED_L = _c(BM.AMBER_NHAT)
GREEN_OK = _c(BM.TEAL)
GREY_LINE = _c(BM.CHU_PHU)
DARK = _c(BM.NAVY)
WHITE = (255, 255, 255)

_F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")
FONT_VN = os.path.join(_F, "BeVietnamPro-Regular.ttf")
FONT_VN_B = os.path.join(_F, "BeVietnamPro-SemiBold.ttf")
FONT_CODE = r"C:\Windows\Fonts\consola.ttf"

SZ = 22
PAD_X, PAD_Y = 26, 16
GAP_Y = 44          # khoang cach doc giua hai khoi
GAP_X = 60          # khoang cach ngang giua hai nhanh
MIN_W = 210
SCALE = 2           # ve o do phan giai gap doi roi thu nho -> net


def _f(path, size):
    return ImageFont.truetype(path, int(size * SCALE))


class Khoi:
    """Mot khoi don. kind: batdau | ketthuc | io | xuly"""

    def __init__(self, kind, text, code=False):
        self.kind = kind
        self.text = text
        self.code = code
        self.w = self.h = 0

    def do(self, d):
        f = _f(FONT_CODE if self.code else FONT_VN, SZ)
        lines = self.text.split("\n")
        tw = max(d.textbbox((0, 0), l, font=f)[2] for l in lines)
        th = sum(d.textbbox((0, 0), l, font=f)[3] for l in lines) + (len(lines) - 1) * 6 * SCALE
        self.w = max(tw + 2 * PAD_X * SCALE, MIN_W * SCALE)
        self.h = th + 2 * PAD_Y * SCALE
        if self.kind == "io":
            self.w += 34 * SCALE
        return self.w, self.h

    def ve(self, d, cx, y):
        f = _f(FONT_CODE if self.code else FONT_VN, SZ)
        x0, x1 = cx - self.w / 2, cx + self.w / 2
        y0, y1 = y, y + self.h
        if self.kind in ("batdau", "ketthuc"):
            d.rounded_rectangle([x0, y0, x1, y1], radius=self.h / 2,
                                fill=BLUE_L, outline=NAVY, width=3 * SCALE)
        elif self.kind == "io":
            o = 26 * SCALE
            d.polygon([(x0 + o, y0), (x1, y0), (x1 - o, y1), (x0, y1)],
                      fill=IO_NEN, outline=IO_VIEN)
            d.line([(x0 + o, y0), (x1, y0), (x1 - o, y1), (x0, y1), (x0 + o, y0)],
                   fill=IO_VIEN, width=3 * SCALE)
        else:
            d.rectangle([x0, y0, x1, y1], fill=BLUE_XL, outline=BLUE, width=3 * SCALE)
        _text_giua(d, cx, y0 + self.h / 2, self.text, f, DARK)


class Hoi:
    """Khoi quyet dinh + hai nhanh. Nhanh DUNG ben trai, SAI ben phai."""

    def __init__(self, dieu_kien, dung, sai):
        self.dk = dieu_kien
        self.dung = dung or []
        self.sai = sai or []

    def do(self, d):
        f = _f(FONT_CODE, SZ)
        b = d.textbbox((0, 0), self.dk, font=f)
        self.dw = max(b[2] + 90 * SCALE, 250 * SCALE)
        self.dh = b[3] + 70 * SCALE
        self.w_dung, self.h_dung = _do_chuoi(d, self.dung)
        self.w_sai, self.h_sai = _do_chuoi(d, self.sai)
        self.w = max(self.w_dung + self.w_sai + GAP_X * SCALE, self.dw)
        self.h = self.dh + GAP_Y * SCALE + max(self.h_dung, self.h_sai) + GAP_Y * SCALE
        return self.w, self.h

    def ve(self, d, cx, y):
        f = _f(FONT_CODE, SZ)
        x0, x1 = cx - self.dw / 2, cx + self.dw / 2
        y0, y1 = y, y + self.dh
        d.polygon([(cx, y0), (x1, (y0 + y1) / 2), (cx, y1), (x0, (y0 + y1) / 2)],
                  fill=RED_L, outline=RED)
        d.line([(cx, y0), (x1, (y0 + y1) / 2), (cx, y1), (x0, (y0 + y1) / 2), (cx, y0)],
               fill=RED, width=3 * SCALE)
        _text_giua(d, cx, (y0 + y1) / 2, self.dk, f, RED)

        # tam cua hai nhanh
        tong = self.w_dung + self.w_sai + GAP_X * SCALE
        x_trai = cx - tong / 2 + self.w_dung / 2
        x_phai = cx + tong / 2 - self.w_sai / 2
        y_nhanh = y + self.dh + GAP_Y * SCALE
        y_gap = y + self.h          # noi hai nhanh gap lai

        fl = _f(FONT_VN_B, 17)
        # nhanh DUNG (trai)
        d.line([(x0, (y0 + y1) / 2), (x_trai, (y0 + y1) / 2)], fill=GREY_LINE, width=3 * SCALE)
        _mui_ten_xuong(d, x_trai, (y0 + y1) / 2, y_nhanh)
        d.text((x_trai + 12 * SCALE, (y0 + y1) / 2 - 30 * SCALE), "Đúng", font=fl, fill=GREEN_OK)
        # nhanh SAI (phai)
        d.line([(x1, (y0 + y1) / 2), (x_phai, (y0 + y1) / 2)], fill=GREY_LINE, width=3 * SCALE)
        _mui_ten_xuong(d, x_phai, (y0 + y1) / 2, y_nhanh)
        d.text((x_phai - 62 * SCALE, (y0 + y1) / 2 - 30 * SCALE), "Sai", font=fl, fill=RED)

        h_t = _ve_chuoi(d, self.dung, x_trai, y_nhanh)
        h_p = _ve_chuoi(d, self.sai, x_phai, y_nhanh)

        # hai nhanh di xuong roi gap nhau
        for xx, hh in ((x_trai, h_t), (x_phai, h_p)):
            d.line([(xx, y_nhanh + hh), (xx, y_gap)], fill=GREY_LINE, width=3 * SCALE)
        d.line([(x_trai, y_gap), (x_phai, y_gap)], fill=GREY_LINE, width=3 * SCALE)
        d.ellipse([cx - 9 * SCALE, y_gap - 9 * SCALE, cx + 9 * SCALE, y_gap + 9 * SCALE],
                  fill=WHITE, outline=GREY_LINE, width=3 * SCALE)


class Lap:
    """Vong lap (for / while): hinh thoi dieu kien; DUNG di xuong vao than lap, cuoi than co mui ten vong ve dinh
    trai hinh thoi; SAI ra ben phai roi di xuong, thoat vong lap."""

    def __init__(self, dieu_kien, than):
        self.dk = dieu_kien
        self.than = than or []

    def do(self, d):
        f = _f(FONT_CODE, SZ)
        b = d.textbbox((0, 0), self.dk, font=f)
        self.dw = max(b[2] + 90 * SCALE, 250 * SCALE)
        self.dh = b[3] + 70 * SCALE
        self.w_than, self.h_than = _do_chuoi(d, self.than)
        self.le = 80 * SCALE
        self.rong = max(self.dw, self.w_than)
        self.w = self.rong + 2 * self.le + 40 * SCALE
        self.h = self.dh + GAP_Y * SCALE + self.h_than + GAP_Y * SCALE
        return self.w, self.h

    def ve(self, d, cx, y):
        f = _f(FONT_CODE, SZ)
        x0, x1 = cx - self.dw / 2, cx + self.dw / 2
        y0, y1 = y, y + self.dh
        ym = (y0 + y1) / 2
        d.polygon([(cx, y0), (x1, ym), (cx, y1), (x0, ym)], fill=RED_L, outline=RED)
        d.line([(cx, y0), (x1, ym), (cx, y1), (x0, ym), (cx, y0)], fill=RED, width=3 * SCALE)
        _text_giua(d, cx, ym, self.dk, f, RED)
        fl = _f(FONT_VN_B, 17)
        w3 = 3 * SCALE
        # DUNG: xuong than lap
        y_than = y1 + GAP_Y * SCALE
        _mui_ten_xuong(d, cx, y1, y_than)
        d.text((cx + 12 * SCALE, y1 + 2 * SCALE), "Đúng", font=fl, fill=GREEN_OK)
        h_than = _ve_chuoi(d, self.than, cx, y_than)
        y_cuoi = y_than + h_than
        # quay lai: cuoi than -> xuong -> sang trai -> len -> vao dinh trai hinh thoi
        xl = cx - self.rong / 2 - self.le
        yb = y_cuoi + GAP_Y * SCALE * 0.5
        d.line([(cx, y_cuoi), (cx, yb), (xl, yb), (xl, ym), (x0, ym)], fill=GREY_LINE, width=w3, joint="curve")
        m = 9 * SCALE
        d.polygon([(x0, ym), (x0 - 2 * m, ym - m), (x0 - 2 * m, ym + m)], fill=GREY_LINE)
        # SAI: sang phai -> xuong -> ve giua, thoat vong lap
        xr = cx + self.rong / 2 + self.le
        y_ra = y + self.h
        d.line([(x1, ym), (xr, ym), (xr, y_ra), (cx, y_ra)], fill=GREY_LINE, width=w3, joint="curve")
        d.text((x1 + 14 * SCALE, ym - 32 * SCALE), "Sai", font=fl, fill=RED)
        d.ellipse([cx - 9 * SCALE, y_ra - 9 * SCALE, cx + 9 * SCALE, y_ra + 9 * SCALE],
                  fill=WHITE, outline=GREY_LINE, width=w3)


def _text_giua(d, cx, cy, text, f, mau):
    lines = text.split("\n")
    hs = [d.textbbox((0, 0), l, font=f)[3] for l in lines]
    tot = sum(hs) + (len(lines) - 1) * 6 * SCALE
    yy = cy - tot / 2
    for l, h in zip(lines, hs):
        w = d.textbbox((0, 0), l, font=f)[2]
        d.text((cx - w / 2, yy), l, font=f, fill=mau)
        yy += h + 6 * SCALE


def _mui_ten_xuong(d, x, y_tu, y_den, dai=True):
    d.line([(x, y_tu), (x, y_den)], fill=GREY_LINE, width=3 * SCALE)
    m = 9 * SCALE
    d.polygon([(x, y_den), (x - m, y_den - 2 * m), (x + m, y_den - 2 * m)], fill=GREY_LINE)


def _do_chuoi(d, chuoi):
    w = h = 0
    for i, k in enumerate(chuoi):
        kw, kh = k.do(d)
        w = max(w, kw)
        h += kh + (GAP_Y * SCALE if i else 0)
    return w, h


def _ve_chuoi(d, chuoi, cx, y):
    yy = y
    for i, k in enumerate(chuoi):
        if i:
            _mui_ten_xuong(d, cx, yy - GAP_Y * SCALE, yy)
        k.ve(d, cx, yy)
        yy += k.h + GAP_Y * SCALE
    return yy - y - GAP_Y * SCALE if chuoi else 0


def ve_so_do(chuoi, duong_dan, le=40):
    tmp = Image.new("RGB", (10, 10), WHITE)
    d0 = ImageDraw.Draw(tmp)
    w, h = _do_chuoi(d0, chuoi)
    W = int(w + 2 * le * SCALE)
    H = int(h + 2 * le * SCALE)
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    _ve_chuoi(d, chuoi, W / 2, le * SCALE)
    im = im.resize((W // SCALE, H // SCALE), Image.LANCZOS)
    os.makedirs(os.path.dirname(duong_dan), exist_ok=True)
    im.save(duong_dan)
    return im.size


def ve_mau_khoi(kind, text, duong_dan, code=False, le=14):
    """Xuat mot khoi don le - dung lam hinh minh hoa trong phan ly thuyet."""
    tmp = Image.new("RGB", (10, 10), WHITE)
    d0 = ImageDraw.Draw(tmp)
    if kind == "hoi":
        k = Hoi(text, [], [])
        k.do(d0)
        w, h = k.dw, k.dh
    else:
        k = Khoi(kind, text, code)
        w, h = k.do(d0)
    W, H = int(w + 2 * le * SCALE), int(h + 2 * le * SCALE)
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    if kind == "hoi":
        f = _f(FONT_CODE, SZ)
        cx, y0, y1 = W / 2, le * SCALE, le * SCALE + h
        x0, x1 = cx - w / 2, cx + w / 2
        d.polygon([(cx, y0), (x1, (y0 + y1) / 2), (cx, y1), (x0, (y0 + y1) / 2)],
                  fill=RED_L, outline=RED)
        d.line([(cx, y0), (x1, (y0 + y1) / 2), (cx, y1), (x0, (y0 + y1) / 2), (cx, y0)],
               fill=RED, width=3 * SCALE)
        _text_giua(d, cx, (y0 + y1) / 2, text, f, RED)
    else:
        k.ve(d, W / 2, le * SCALE)
    im = im.resize((W // SCALE, H // SCALE), Image.LANCZOS)
    os.makedirs(os.path.dirname(duong_dan), exist_ok=True)
    im.save(duong_dan)
    return im.size


# tien ich ngan gon
def batdau():
    return Khoi("batdau", "Bắt đầu")


def ketthuc():
    return Khoi("ketthuc", "Kết thúc")


def khaibao(t):
    return Khoi("xuly", t, code=True)


def nhap(t):
    return Khoi("io", "Nhập " + t, code=False)


def inra(t):
    return Khoi("io", "In ra " + t, code=False)


def tinh(t):
    return Khoi("xuly", t, code=True)


def hoi(dk, dung, sai):
    return Hoi(dk, dung, sai)


def lap(dk, than):
    return Lap(dk, than)
