# -*- coding: utf-8 -*-
"""Ra soat toan bo chuong trinh v2 (Bai 1 – 34). Chay: python ra_soat_v2.py

Kiem tra tung buoi:
  1. Bo file du: slide · 2 notebook · README · NGUON_ANH (+ quiz, Kahoot neu la bai ly thuyet)
  2. Slide: notes du · ClassPoint du so · dap an >= 3 chu cai · <= 560 ky tu · tieu de <= 46
  3. Quiz: so cau = so dau ! · 3 GROUP · khong con 'em'
  4. Hinh: moi hinh trong Assets duoc dung o slide HOAC quiz (tra ten trong script)
  5. Notebook: <= 5 phan, <= 2 o tra loi, ban hoc sinh khong lo dap an
"""
import glob
import json
import os
import re

from pptx import Presentation

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    from khoa_hoc import K as _KHOA
except Exception:      # noqa: BLE001
    _KHOA = {}
CPP = _KHOA.get("ngon_ngu") == "cpp"   # khoa C++: bai OnlineGDB thay cho notebook Colab
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def loai_buoi(ten):
    if "_Thực hành" in ten:
        return "thuc_hanh"
    if "_Dự án" in ten:
        return "du_an"
    if "_Ôn tập" in ten:
        return "on_tap"
    return "ly_thuyet"


def kiem_slide(f_pptx, kieu, loi):
    """Kiem mot bo slide; ghi loi vao loi. Tra ve (so slide, danh sach dap an ClassPoint)."""
    try:
        sls = list(Presentation(f_pptx).slides)
    except Exception:      # file dang mo / dang luu trong PowerPoint (thay sua tay)
        loi.append("khong doc duoc slide (dang mo trong PowerPoint?)")
        return 0, []
    cp = []
    doc_hinh = 0
    for i, s in enumerate(sls, 1):
        nt = s.notes_slide.notes_text_frame.text if s.has_notes_slide and s.notes_slide.notes_text_frame is not None else ""
        if not nt.strip():
            loi.append("slide %d thieu notes" % i)
        if nt.startswith("ĐÁP ÁN:"):
            cp.append(nt.split("ĐÁP ÁN:")[1].strip()[0])
            doc_hinh += "ĐỌC HÌNH" in nt.upper()
        elif nt.startswith("CLASSPOINT ·"):
            cp.append("*")                      # dang khong trac nghiem (Word Cloud, Short Answer, ...)
            doc_hinh += "ĐỌC HÌNH" in nt.upper()
        chu = [sh.text_frame.text for sh in s.shapes if sh.has_text_frame]
        t0 = next((c.strip().split("\n")[0] for c in chu if c.strip()), "")
        o = sum(1 for c in chu if c.strip())
        if sum(map(len, chu)) > 560 and "mục tiêu" not in t0.lower() \
                and "sẽ làm được gì" not in t0.lower() and o < 18:
            loi.append("slide %d qua dac" % i)
        if i > 1 and len(t0) > 46 and "·" not in t0 and "CÂU HỎI" not in t0.upper():
            loi.append("slide %d tieu de dai" % i)
        if any(re.search(r"\b(các em|mỗi em|em học sinh)\b", c) for c in chu):
            loi.append("slide %d goi 'em'" % i)
    can = 6 if kieu == "ly_thuyet" else 2
    if len(cp) < can:
        loi.append("chi %d ClassPoint (can %d)" % (len(cp), can))
    if kieu == "ly_thuyet" and doc_hinh < 2:
        loi.append("chi %d cau doc hinh" % doc_hinh)
    tn = [c for c in cp if c != "*"]           # chi xet chu cai cua cau trac nghiem
    if len(tn) >= 5 and len(set(tn)) < 3:
        loi.append("dap an ClassPoint it chu cai: %s" % "".join(cp))
    return len(sls), cp

def kiem(thu_muc):
    ten = os.path.basename(thu_muc)
    kieu = loai_buoi(ten)
    loi = []
    g = lambda p: glob.glob(os.path.join(thu_muc, p))
    pptx = g("Slide_*.pptx")
    nbs = g("Colab/*.ipynb")
    if not pptx:
        loi.append("thieu slide")
    co_cap = os.path.exists(os.path.join(thu_muc, "_Scripts", "build_notebook.py"))   # Bai 1-2: khong notebook cap
    if CPP:
        if not g("OnlineGDB/*.json"):
            loi.append("thieu bai OnlineGDB (JSON)")
        if not g("Canvas_*.docx"):
            loi.append("thieu Word Canvas")
    elif len(nbs) < (2 if kieu == "ly_thuyet" and co_cap else 1):
        loi.append("thieu notebook")
    for f in ["README.md", "Assets/NGUON_ANH.md"]:
        if not os.path.exists(os.path.join(thu_muc, f)):
            loi.append("thieu " + f)
    if kieu in ("ly_thuyet", "on_tap"):
        if not g("Quiz_*.docx"):
            loi.append("thieu quiz")
        if not g("Kahoot_*.xlsx"):
            loi.append("thieu Kahoot")

    # ---- web bai hoc (mach moi)
    m = re.search(r"Lesson (\d+)\b", ten)
    if kieu in ("ly_thuyet", "on_tap") and m:
        web = os.path.join(V2, "_Web", "bai%02d" % int(m.group(1)), "data.js")
        if not os.path.exists(web):
            loi.append("chua co web bai hoc")

    # ---- slide (thu muc du an co nhieu bo slide: kiem tung bo)
    n_slide, cp = 0, []
    for f_pptx in sorted(pptx):
        n, cp1 = kiem_slide(f_pptx, kieu, loi)
        n_slide += n
        cp += cp1 + ([" "] if len(pptx) > 1 else [])

    # ---- quiz
    n_cau = 0
    for q in g("Quiz_*.docx"):
        from docx import Document
        ps = Document(q).paragraphs

        def lv(p):
            e = p._p.find(".//" + W + "ilvl")
            return None if e is None else e.get(W + "val")
        n_cau = sum(1 for p in ps if lv(p) == "0")
        n_dung, dang = 0, False
        for p in ps:
            if lv(p) == "0":
                dang = True
            elif dang and ((lv(p) == "1" and p.text.startswith("!"))
                           or p.text.startswith("[*] ") or p.text.startswith("= ")):
                n_dung, dang = n_dung + 1, False
        if n_cau != n_dung:
            loi.append("quiz: %d cau nhung %d cau co dap an" % (n_cau, n_dung))
        if sum(1 for p in ps if re.search(r"\bem\b", p.text)):
            loi.append("quiz con 'em'")

    # ---- hinh
    assets = os.path.join(thu_muc, "Assets")
    src = ""
    for f in g("_Scripts/*.py"):
        src += open(f, encoding="utf-8").read()
    hinh = [f[:-4] for f in os.listdir(assets) if f.endswith(".png")
            and not f.startswith(("logo_", "_"))] if os.path.isdir(assets) else []
    thua = [h for h in hinh if ('"%s"' % h) not in src]
    if thua:
        loi.append("%d hinh khong dung: %s" % (len(thua), ", ".join(thua)))

    # ---- notebook
    for f in nbs:
        nb = json.load(open(f, encoding="utf-8"))
        md = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "markdown"]
        so_phan = sum(1 for m in md if re.search(r"^# PHẦN \d", m, re.M))
        so_tl = sum(1 for m in md if "### Ô TRẢ LỜI CỦA CON — Phần" in m)
        if so_phan > 5:
            loi.append("%s: %d phan (>5)" % (os.path.basename(f), so_phan))
        if so_tl > 2:
            loi.append("%s: %d o tra loi (>2)" % (os.path.basename(f), so_tl))
    # ---- ClassPoint khong duoc trung web / Kahoot / Canvas
    if pptx:
        import do_trung
        trung, _cb = do_trung.kiem(thu_muc, in_ra=False)
        if trung:
            loi.append("%d cau ClassPoint trung kenh khac (chay do_trung.py)" % len(trung))
    return dict(ten=ten, kieu=kieu, slide=n_slide, cp="".join(cp), cau=n_cau,
                hinh=len(hinh), loi=loi)


if __name__ == "__main__":
    # moi buoi mot thu muc "Lesson NN. …", "Lesson NN_Thực hành. …", "Lesson 32-34_Dự án. …" (trong thu muc module "NN. …")
    ds = sorted(d for d in glob.glob(os.path.join(os.path.dirname(V2), "[0-9][0-9]. *", "Lesson *")) if os.path.isdir(d))
    tong = 0
    print("%-46s %-9s %5s %-9s %5s %5s  %s" % ("Buổi", "loại", "slide", "ClassP",
                                               "quiz", "hình", "lỗi"))
    for d in ds:
        r = kiem(d)
        tong += len(r["loi"])
        print("%-46s %-9s %5d %-9s %5d %5d  %s" % (r["ten"][:46], r["kieu"], r["slide"],
              r["cp"], r["cau"], r["hinh"], "OK" if not r["loi"] else "; ".join(r["loi"])))
    print("\nTONG SO LOI: %d  (%d buoi)" % (tong, len(ds)))
