# -*- coding: utf-8 -*-
"""Do trung cau hoi giua 4 kenh cua mot bai: web (checkpoint + ngan hang cuoi), ClassPoint
(slide), Kahoot, quiz Canvas.

Vai tro khac nhau nen KHONG duoc trung:
  web      — hieu khai niem trong luc hoc (nhan biet, thong hieu)
  ClassPoint — van dung trong boi canh MOI (van dung, phan tich)
  Kahoot   — nho lai nhanh
  Canvas   — tong ket cuoi bai
Quy tac: ClassPoint KHONG giong bat ky cau nao o 3 kenh kia (loi). Web–Canvas, web–Kahoot
giong nhau thi chi canh bao.

Chay: python do_trung.py "<thu muc bai>"   (nguong mac dinh 0,72)
"""
import difflib
import glob
import json
import os
import re
import sys
import unicodedata

from pptx import Presentation

NGUONG = 0.72


def chuan(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d")
    s = re.sub(r"\(chon \d+ dap an dung\.?\)|nhin hinh\.?|nhap so.*$|dung hay sai:?", " ", s)
    s = re.sub(r"[^a-z0-9%,. ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def cau_web(thu_muc):
    m = re.search(r"Lesson (\d+)\b", os.path.basename(thu_muc))
    if not m:                      # buoi thuc hanh: khong co web bai hoc
        return []
    p = os.path.join(os.path.dirname(os.path.dirname(thu_muc)), "_Tools", "_Web", "bai%02d" % int(m.group(1)), "data.js")
    if not os.path.exists(p):
        return []
    t = open(p, encoding="utf-8").read()
    d = json.loads(t[t.index("{"):t.rindex("}") + 1])
    ds = [("web-chang%d" % (i + 1), q["q"]) for i, c in enumerate(d["chang"]) for q in c["checkpoint"]]
    ds += [("web-cuoi", q["q"] + " " + q.get("mau", "")) for q in d["cuoi"]["ngan_hang"]]
    return ds


def cau_classpoint(thu_muc):
    ds = []
    for f in glob.glob(os.path.join(thu_muc, "Slide_*.pptx")):
        try:
            cac_slide = list(Presentation(f).slides)
        except Exception:          # dang mo / dang luu trong PowerPoint
            print("  (bo qua, khong doc duoc: %s)" % os.path.basename(f))
            continue
        for i, s in enumerate(cac_slide, 1):
            tf = s.notes_slide.notes_text_frame if s.has_notes_slide else None   # slide khong co o ghi chu
            if tf is None or not tf.text.startswith(("ĐÁP ÁN:", "CLASSPOINT ·")):
                continue
            chu = [sh.text_frame.text for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
            de = max((c for c in chu if not c.upper().startswith("CÂU HỎI") and c.upper() != "CLASSPOINT"),
                     key=len, default="")
            if not de:
                print("  (canh bao) %s slide %d: notes ClassPoint nhung khong thay chu cau hoi" % (os.path.basename(f), i))
                continue
            ds.append(("classpoint-slide%d" % i, de))
    return ds


def cau_kahoot(thu_muc):
    import openpyxl
    ds = []
    for f in glob.glob(os.path.join(thu_muc, "Kahoot_*.xlsx")):
        ws = openpyxl.load_workbook(f)["Sheet1"]
        for r in range(9, 70):
            v = ws.cell(row=r, column=2).value
            if v:
                ds.append(("kahoot", str(v)))
    return ds


def cau_canvas(thu_muc):
    from docx import Document
    from docx.oxml.ns import qn
    ds = []
    for f in glob.glob(os.path.join(thu_muc, "Quiz_*.docx")):
        for p in Document(f).paragraphs:
            pPr = p._p.find(qn("w:pPr"))
            n = None if pPr is None else pPr.find(qn("w:numPr"))
            if n is not None and n.find(qn("w:ilvl")).get(qn("w:val")) == "0":
                ds.append(("canvas", p.text))
    return ds


def giong(a, b):
    return difflib.SequenceMatcher(None, chuan(a), chuan(b)).ratio()


def kiem(thu_muc, nguong=NGUONG, in_ra=True):
    K = {"web": cau_web(thu_muc), "classpoint": cau_classpoint(thu_muc),
         "kahoot": cau_kahoot(thu_muc), "canvas": cau_canvas(thu_muc)}
    loi, canh_bao = [], []
    cap = [("classpoint", "web", loi), ("classpoint", "kahoot", loi), ("classpoint", "canvas", loi),
           ("web", "canvas", canh_bao), ("web", "kahoot", canh_bao)]
    for x, y, noi in cap:
        for nx, a in K[x]:
            for ny, b in K[y]:
                r = giong(a, b)
                if r >= nguong:
                    noi.append((round(r, 2), nx, a[:90], ny, b[:90]))
    if in_ra:
        print("So cau: " + " · ".join("%s %d" % (k, len(v)) for k, v in K.items()))
        print("TRUNG (ClassPoint phai khac het): %d" % len(loi))
        for r in sorted(loi, reverse=True):
            print("   %.2f  %s: %s\n         %s: %s" % r)
        print("Canh bao (web giong Canvas/Kahoot): %d" % len(canh_bao))
        for r in sorted(canh_bao, reverse=True)[:40]:
            print("   %.2f  %s: %s\n         %s: %s" % r)
    return loi, canh_bao


if __name__ == "__main__":
    kiem(os.path.abspath(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else NGUONG)
