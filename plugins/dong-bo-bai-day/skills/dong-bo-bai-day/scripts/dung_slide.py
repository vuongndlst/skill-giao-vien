# -*- coding: utf-8 -*-
"""Slide PowerPoint có thiết kế: nhãn hoạt động, thẻ, bảng, bước, công thức, hình, câu chốt cuối trang. Mọi chữ sửa được."""
import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt
TEAL, CAM, NAVY, DO, XANH, CHU, XAM, VIEN, NEN = "0D9488", "D97706", "1E3A8A", "DC2626", "2563EB", "0F172A", "475569", "E2E8F0", "F8FAFC"
MAU = {"teal": TEAL, "cam": CAM, "navy": NAVY, "do": DO, "xanh": XANH}; XOAY = [TEAL, CAM, NAVY, XANH]
c_ = RGBColor.from_string
KIEU = ("hoi", "cong_thuc", "hinh", "bang", "buoc", "so_sanh", "the", "so_lon", "tu_kiem_tra", "ghi_nho", "video")


def vua(t, rong, cao, lon, nho=14):
    """Cỡ chữ lớn nhất còn nằm gọn trong khung (inch)."""
    ds = t if isinstance(t, list) else [t]
    for c in range(lon, nho - 1, -1):
        kt = max(1, rong * 72 / (c * .53)); dong = sum(max(1, -(-len(str(x)) // kt)) for x in ds)
        if dong * c * 1.24 / 72 + (len(ds) - 1) * .09 <= cao: return c
    return nho


class Bo:
    def __init__(s, b, goc):
        s.b, s.goc = b, goc; s.P = Presentation(); s.P.slide_width, s.P.slide_height = Inches(13.333), Inches(7.5); s.n = 0; s.tran = []
    def moi(s, tieu, nhan="", ghi="", chot=""):
        sl = s.P.slides.add_slide(s.P.slide_layouts[5]); s.sl = sl; s.n += 1; sl.background.fill.solid(); sl.background.fill.fore_color.rgb = c_(NEN)
        t = sl.shapes.title; s.o(0, 0, 13.333, 1.0, nen="FFFFFF"); s.o(0, 0, 13.333, .09, nen=TEAL); s.o(0, 1.0, 13.333, .015, nen=VIEN)
        sl.shapes._spTree.remove(t._element); sl.shapes._spTree.append(t._element)
        t.left, t.top, t.width, t.height = Inches(.55), Inches(.2), Inches(10.2), Inches(.72); s.chu(t.text_frame, [(tieu, vua(tieu, 10, .62, 28, 20), True, CHU)]); t.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE; t.text_frame.margin_left = 0
        if nhan: s.o(11.0, .33, 1.8, .42, [(nhan.upper(), 12, True, "FFFFFF")], TEAL, tron=.5, giua=True, can="c", le=.05)
        if chot: s.o(.55, 6.48, 12.23, .62, [(chot, vua(chot, 11, .5, 20), True, CHU)], "CCFBF1", vien=TEAL, tron=.18, giua=True, can="c")
        s.day = 6.3 if chot else 7.0; sl.notes_slide.notes_text_frame.text = ghi or tieu
        s.o(12.2, 7.12, .9, .3, [(str(s.n), 11, False, XAM)], can="r"); return sl
    def chu(s, tf, ds, can="l"):
        tf.word_wrap = True
        for i, x in enumerate(ds):
            t, c, dam, m = x[:4]; p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[can]; r = p.add_run(); r.text = str(t); r.font.size, r.font.bold, r.font.name, r.font.color.rgb = Pt(c), dam, "Arial", c_(m); p.space_after = Pt(4)
    def o(s, x, y, w, h, ds=(), nen=None, vien=None, tron=0, giua=False, can="l", le=.18):
        k = s.sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if tron else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)); e = k._element.find(qn("p:style"))
        if e is not None: k._element.remove(e)
        if tron: k.adjustments[0] = min(.5, tron)
        if nen: k.fill.solid(); k.fill.fore_color.rgb = c_(nen)
        else: k.fill.background()
        if vien: k.line.color.rgb = c_(vien); k.line.width = Pt(1.25)
        else: k.line.fill.background()
        f = k.text_frame; f.margin_left = f.margin_right = Inches(le); f.margin_top = f.margin_bottom = Inches(.06); f.vertical_anchor = MSO_ANCHOR.MIDDLE if giua else MSO_ANCHOR.TOP
        if ds: s.chu(f, ds, can)
        return k
    def the(s, x, y, w, h, ten, noi, mau=TEAL, giua=False):
        """Thẻ trắng có vạch màu trên: tên thẻ và nội dung."""
        noi = noi if isinstance(noi, list) else [noi] if noi else []; s.o(x, y, w, h, nen="FFFFFF", vien=VIEN, tron=.03); s.o(x, y, w, .07, nen=mau)
        ct = vua(ten, w - .5, .75, 21, 15) if ten else 0; ht = (.2 + ct * 1.25 / 72 * max(1, -(-len(ten) // max(1, (w - .4) * 72 / (ct * .56))))) if ten else .1
        c = vua(noi, w - .45, (h - ht - .3) * .92, 27) if noi else 18
        s.o(x + .03, y + .12, w - .06, h - .16, ([(ten, ct, True, mau)] if ten else []) + [(t, c, False, CHU) for t in noi], giua=giua, can="c" if giua else "l")
    def buoc(s, x, y, w, h, ds, mau=CAM):
        n = len(ds); g = .14; cao = min(1.35, (h - g * (n - 1)) / n)
        for i, d in enumerate(ds):
            d = d if isinstance(d, dict) else {"ten": d}; Y = y + i * (cao + g); s.o(x, Y, w, cao, nen="FFFFFF", vien=VIEN, tron=.08); k = min(.56, cao - .2)
            s.o(x + .18, Y + (cao - k) / 2, k, k, [(str(i + 1), 18, True, "FFFFFF")], mau, tron=.5, giua=True, can="c", le=0); r = w - k - .5
            p2 = d.get("phu"); c = vua(d["ten"], r - .2, (cao - .2) * (.52 if p2 else 1), 23, 13); c2 = min(c - 2, vua(p2, r - .2, (cao - .2) * .46, 18, 12)) if p2 else 0
            s.o(x + k + .3, Y, r, cao, [(d["ten"], c, True, CHU)] + ([(d["phu"], c2, False, XAM)] if d.get("phu") else []), giua=True, le=.08)
    def bang(s, x, y, w, h, cot, dong, manh=(), rong=None):
        n, m = len(dong) + 1, len(cot); cao = min(.72, h / n); gf = s.sl.shapes.add_table(n, m, Inches(x), Inches(y), Inches(w), Inches(cao * n)); t = gf.table
        tp = t._tbl.tblPr; tp.set("bandRow", "0"); tp.set("firstRow", "1"); tp.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
        cr = rong or [max(4, max(len(str(r[j])) for r in [cot] + dong)) ** .75 for j in range(m)]; T = sum(cr); W = [w * v / T for v in cr]
        c = min(min(vua(str(v), W[j] - .2, cao - .12, 19, 11) for r in [cot] + dong for j, v in enumerate(r)), 19)
        for j in range(m): t.columns[j].width = Inches(W[j])
        for i, r in enumerate([cot] + dong):
            t.rows[i].height = Inches(cao)
            for j, v in enumerate(r):
                e = t.cell(i, j); e.fill.solid(); e.fill.fore_color.rgb = c_(NAVY if i == 0 else "FFF7ED" if i - 1 in manh else "FFFFFF" if i % 2 else "F1F5F9"); e.margin_left = e.margin_right = Inches(.1); e.margin_top = e.margin_bottom = Inches(.03); e.vertical_anchor = MSO_ANCHOR.MIDDLE
                s.chu(e.text_frame, [(v, c, i == 0 or i - 1 in manh or j == 0, "FFFFFF" if i == 0 else CAM if i - 1 in manh else CHU)], "l" if j == 0 or len(str(v)) > 14 else "c"); e.text_frame.paragraphs[0].space_after = Pt(0)
        return cao * n
    def anh(s, f, x, y, w, h, mo_ta=""):
        from PIL import Image
        a, z = Image.open(f).size; k = min(w / a, h / z); W, H = a * k, z * k; s.o(x, y, w, h, nen="FFFFFF", vien=VIEN, tron=.02); p = s.sl.shapes.add_picture(f, Inches(x + (w - W * .97) / 2), Inches(y + (h - H * .97) / 2), Inches(W * .97)); p._element.nvPicPr.cNvPr.set("descr", mo_ta)
    def cot_phai(s, x, w, d, y=1.3):
        """Cột bên phải: các thẻ 'the' hoặc các bước 'buoc'."""
        h = s.day - y
        if d.get("buoc"): s.buoc(x, y, w, h, d["buoc"]); return
        ds = d.get("the") or []; g = .2
        if not ds: return
        can = [.8 + sum(-(-len(t) // max(1, int((w - .4) * 6.4))) for t in (q["noi"] if isinstance(q["noi"], list) else [q["noi"]])) * .4 for q in ds]; con = h - g * (len(ds) - 1); T = sum(can); Y = y
        for i, q in enumerate(ds): H = con * can[i] / T; s.the(x, Y, w, H, q.get("ten", ""), q["noi"], MAU.get(q.get("mau"), XOAY[i % 4])); Y += H + g


def ve_hinh(h, f, goc, ty=(1400, 1000)):
    import dung_video
    from PIL import Image, ImageDraw
    if h["loai"] == "anh": Image.open(os.path.join(goc, h["tep"])).convert("RGB").save(f); return f
    im = Image.new("RGB", ty, "white"); dung_video.hinh(im, ImageDraw.Draw(im), h, (30, 30, ty[0] - 30, ty[1] - 30), goc); im.save(f); return f


def dung(b, f, goc, tam, vid=None, xao=None):
    s = Bo(b, goc); m = b["muc_tieu"]; D = b["slide"]; dem = [0]
    def png(h):
        dem[0] += 1; return ve_hinh(h, os.path.join(tam, f"s{dem[0]}.png"), goc)
    # bìa
    s.moi(b["ten"], ghi="Mở bài bằng câu hỏi lớn, cho học sinh đoán trước."); t = s.sl.shapes.title; s.sl.background.fill.fore_color.rgb = c_(TEAL)
    for e in list(s.sl.shapes):
        if e.shape_id != t.shape_id: e._element.getparent().remove(e._element)
    s.o(9.9, -1.2, 4.6, 4.6, nen="14B8A6", tron=.5); s.o(-1.4, 5.4, 3.6, 3.6, nen="14B8A6", tron=.5); s.sl.shapes._spTree.remove(t._element); s.sl.shapes._spTree.append(t._element)
    bi = b.get("bia") or {}; r = 7.2 if bi else 12; t.left, t.top, t.width, t.height = Inches(.8), Inches(2.1), Inches(r), Inches(1.6); t.text_frame.clear(); s.chu(t.text_frame, [(b["ten"], vua(b["ten"], r, 1.5, 44, 28), True, "FFFFFF")]); t.text_frame.vertical_anchor = MSO_ANCHOR.BOTTOM; t.text_frame.margin_left = Inches(.18)
    s.o(.8, 1.5, r, .5, [(f"{b['mon']} · LỚP {b['lop']}".upper(), 16, True, "CCFBF1")]); s.o(.8, 3.85, r, 1.5, [(b["cau_hoi_lon"], vua(b["cau_hoi_lon"], r - .4, 1.3, 24, 18), False, "FFFFFF")]); s.o(.8, 6.6, 9, .4, [(" · ".join(x for x in (b.get("truong"), b.get("thoi_luong")) if x), 14, False, "CCFBF1")])
    if bi.get("hinh"): s.anh(png(bi["hinh"]), 8.5, 1.0, 4.1, 2.9, bi["hinh"].get("mo_ta", ""))
    for i, x in enumerate((bi.get("the") or [])[:2]): s.o(8.5, 4.15 + i * 1.35, 4.1, 1.2, [(x["ten"], 20, True, NAVY), (x["noi"], 15, False, XAM)], "FFFFFF", tron=.1, giua=True)
    # mục tiêu
    s.moi("Hôm nay bạn sẽ...", "Mục tiêu", "Đọc nhanh. Nhấn vào phần Làm được."); 
    for i, (te, ds, mu) in enumerate((("BIẾT", m["K"], TEAL), ("HIỂU", [m["U"]["generalization"]], CAM), ("LÀM ĐƯỢC", m["D"], NAVY))): s.the(.55 + i * 4.14, 1.3, 3.95, 3.85, te, [("• " + x) if te != "HIỂU" else x for x in ds], mu)
    s.o(.55, 5.35, 6, .35, [("Tiến trình buổi học", 14, True, XAM)], le=0); n = len(b["tien_trinh"]); w = 12.23 / n
    for i, x in enumerate(b["tien_trinh"]):
        k = s.sl.shapes.add_shape(MSO_SHAPE.PENTAGON, Inches(.55 + i * w), Inches(5.8), Inches(w - .05), Inches(.95)); k._element.remove(k._element.find(qn("p:style"))); k.fill.solid(); k.fill.fore_color.rgb = c_(TEAL if i % 2 == 0 else "0F766E"); k.line.fill.background(); k.text_frame.margin_left = k.text_frame.margin_right = Inches(.1); k.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE; s.chu(k.text_frame, [(x["ten"], vua(x["ten"], w - .75, .5, 15, 11), True, "FFFFFF"), (f"{x['phut']} phút", 11, False, "CCFBF1")], "c")
    kt = []
    for d in D:
        k = d["kieu"]; s.moi(d["tieu_de"], d.get("nhan", ""), d.get("ghi_chu", ""), d.get("chot", "")); H = s.day - 1.3
        if k == "hoi":
            if d.get("hinh"): s.anh(png(d["hinh"]), .55, 1.3, 6.3, H, d["hinh"].get("mo_ta", "")); x, w = 7.1, 5.68
            else: x, w = .55, 12.23
            h1 = H * (.5 if d.get("the") else 1); s.o(x, 1.3, w, h1 - .1, [(d["hoi"], vua(d["hoi"], w - .6, h1 - .5, 30, 20), True, CHU)], "CCFBF1", TEAL, .04, True, le=.3)
            if d.get("the"): s.cot_phai(x, w, d, 1.3 + h1 + .1)
        elif k == "cong_thuc":
            O = d["o"]; n = len(O); w = (12.23 - .5 * (n - 1)) / n
            for i, q in enumerate(O):
                x = .55 + i * (w + .5); s.the(x, 1.3, w, 2.2, "", [], XOAY[i % 4]); s.o(x, 1.45, w, .9, [(q["ky"], vua(q["ky"], w - .2, .8, 44, 18), True, XOAY[i % 4])], giua=True, can="c", le=.05); s.o(x, 2.32, w, 1.1, [(q["ten"], vua(q["ten"], w - .2, .45, 19, 12), True, CHU)] + ([(q["phu"], vua(q["phu"], w - .2, .5, 15, 11), False, XAM)] if q.get("phu") else []), can="c", le=.08)
                if i < n - 1: s.o(x + w, 1.45, .5, 1.6, [((d.get("dau") or ["→"] * n)[i], 28, True, CHU)], giua=True, can="c", le=0)
            T = d.get("the") or []; w = (12.23 - .25 * (len(T) - 1)) / max(1, len(T))
            for i, q in enumerate(T): s.the(.55 + i * (w + .25), 3.75, w, s.day - 3.75, q.get("ten", ""), q["noi"], MAU.get(q.get("mau"), XOAY[i % 4]))
        elif k in ("hinh", "bang", "video"):
            co = bool(d.get("the") or d.get("buoc")); w = 7.4 if co else 12.23
            if k == "hinh": s.anh(png(d["hinh"]), .55, 1.3, w, H, d["hinh"].get("mo_ta", ""))
            elif k == "bang": s.bang(.55, 1.3, w, H, d["cot"], d["dong"], d.get("nhan_manh", ()))
            elif vid:
                H = min(H, w * 9 / 16); W = H * 16 / 9; s.sl.shapes.add_movie(vid, Inches(.55 + (w - W) / 2), Inches(1.3), Inches(W), Inches(H), poster_frame_image=os.path.splitext(vid)[0] + ".png", mime_type="video/mp4")
            else: s.o(.55, 1.3, w, H, [("Mở video trong website của bài hoặc trên Canvas.", 24, True, NAVY)], "FFFFFF", VIEN, .03, True, "c")
            s.cot_phai(8.2, 4.58, d)
        elif k == "buoc":
            co = bool(d.get("the")); s.buoc(.55, 1.3, 7.6 if co else 12.23, H, d["buoc"]); s.cot_phai(8.4, 4.38, {"the": d.get("the")}) if co else None
        elif k == "so_sanh":
            for i, q in enumerate(d["hai"]):
                x = .55 + i * 6.24; mu = MAU.get(q.get("mau"), [XANH, CAM][i % 2])
                if q.get("cot"): s.o(x, 1.25, 5.99, .5, [(q["ten"], 20, True, mu)], can="c"); s.bang(x, 1.8, 5.99, s.day - 1.8, q["cot"], q["dong"], q.get("nhan_manh", ()))
                else: s.the(x, 1.3, 5.99, H, q["ten"], q["noi"], mu)
        elif k == "the":
            T = d["the"]; n = len(T); hg = 2 if n > 4 else 1; cot = -(-n // hg); w = (12.23 - .25 * (cot - 1)) / cot; h = (H - .25 * (hg - 1)) / hg
            for i, q in enumerate(T): s.the(.55 + (i % cot) * (w + .25), 1.3 + (i // cot) * (h + .25), w, h, q.get("ten", ""), q["noi"], MAU.get(q.get("mau"), XOAY[i % 4]))
        elif k == "so_lon":
            s.o(.55, 1.3, 6, H, nen="FFFFFF", vien=VIEN, tron=.03); s.o(.7, 1.3 + H * .2, 5.7, H * .35, [(d["so"], vua(d["so"], 5.5, H * .3, 54, 26), True, NAVY)], giua=True, can="c"); s.o(.7, 1.3 + H * .55, 5.7, H * .35, [(d["y"], vua(d["y"], 5.3, H * .3, 22), False, XAM)], can="c"); s.cot_phai(6.8, 5.98, d)
        elif k == "tu_kiem_tra":
            q = b["quiz"][d["cau"] - 1]; l = xao(d["cau"], q); kt.append((q, l)); s.o(.55, 1.3, 12.23, 1.45, [(q["hoi"], vua(q["hoi"], 11.6, 1.2, 25, 17), True, NAVY)], "FFFFFF", VIEN, .06, True, le=.3); s.sl.notes_slide.notes_text_frame.text = f"Đáp án {'ABCDE'[l.index(q['dung'])]}. {q['dung']}. {q['giai']}"
            for i, a in enumerate(l): x, y = .55 + (i % 2) * 6.24, 3.0 + (i // 2) * 1.6; s.o(x, y, 5.99, 1.4, nen="FFFFFF", vien=VIEN, tron=.08); s.o(x + .22, y + .4, .6, .6, [("ABCDE"[i], 19, True, "FFFFFF")], NAVY, tron=.5, giua=True, can="c", le=0); s.o(x + .95, y, 4.9, 1.4, [(a, vua(a, 4.7, 1.15, 21, 14), False, CHU)], giua=True, le=.08)
        elif k == "ghi_nho":
            Y = d["y"]; n = len(Y); w = (12.23 - .3 * (n - 1)) / n; co = bool(d.get("the")); h = 3.1 if co else H
            for i, y in enumerate(Y): x = .55 + i * (w + .3); s.o(x, 1.3, w, h, nen="FFFFFF", vien=VIEN, tron=.04); s.o(x + .1, 1.4, 1, .85, [(str(i + 1), 38, True, CAM)]); s.o(x + .1, 2.25, w - .2, h - 1.05, [(y, vua(y, w - .6, h - 1.2, 23), True, CHU)])
            for i, q in enumerate(d.get("the") or []): w2 = (12.23 - .3 * (len(d["the"]) - 1)) / len(d["the"]); s.the(.55 + i * (w2 + .3), 4.65, w2, s.day - 4.65, q["ten"], q["noi"], XOAY[(i * 2) % 4])
    if kt:
        s.moi("Đáp án phần Tự kiểm tra", "Đáp án", "Trang này dành cho học sinh ôn lại. Khi chiếu trên lớp, dừng ở trang trước."); s.bang(.55, 1.3, 12.23, 5.6, ["Câu", "Đáp án", "Vì sao"], [[f"{i}. {q['hoi']}", f"{'ABCDE'[l.index(q['dung'])]}. {q['dung']}", q["giai"]] for i, (q, l) in enumerate(kt, 1)], rong=[5, 3, 4.2])
    s.P.save(f); return s.n
