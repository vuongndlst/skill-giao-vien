# -*- coding: utf-8 -*-
"""Rút chữ và hình từ tài liệu giáo viên đưa (Word, PowerPoint, PDF, Excel, web, văn bản).
    python doc_tai_lieu.py thu_muc_ra tep_hoac_thu_muc [...]
Ra: noi_dung.md (có tên file và số trang để đối chiếu) và thư mục hinh/."""
import glob, html, os, re, sys, zipfile

sys.stdout.reconfigure(encoding="utf-8")
DUOI = (".docx", ".pptx", ".pdf", ".xlsx", ".html", ".htm", ".txt", ".md", ".srt", ".vtt", ".csv")


def hinh(f, ra, ten):
    n = 0
    with zipfile.ZipFile(f) as z:
        for x in z.namelist():
            if "/media/" in x and x.lower().endswith((".png", ".jpg", ".jpeg")) and z.getinfo(x).file_size > 8000:
                n += 1; open(os.path.join(ra, "hinh", f"{ten}_{n:02d}{os.path.splitext(x)[1].lower()}"), "wb").write(z.read(x))
    return n


def doc(f, ra):
    d = os.path.splitext(f)[1].lower(); ten = re.sub(r"\W+", "_", os.path.splitext(os.path.basename(f))[0])[:40]; o = []
    if d == ".docx":
        from docx import Document
        from docx.table import Table
        from docx.text.paragraph import Paragraph
        D = Document(f)
        for e in D.element.body.iterchildren():
            if e.tag.endswith("}p"): p = Paragraph(e, D); o.append(("## " if p.style.name.startswith("Heading") else "") + p.text)
            elif e.tag.endswith("}tbl"): o += ["| " + " | ".join(c.text.replace("\n", " / ") for c in r.cells) + " |" for r in Table(e, D).rows]
        o.append(f"(đã lưu {hinh(f, ra, ten)} hình)")
    elif d == ".pptx":
        from pptx import Presentation
        def moi(ds):
            for s in ds:
                if s.shape_type == 6: yield from moi(s.shapes)
                else: yield s
        for i, s in enumerate(Presentation(f).slides, 1):
            o.append(f"## Slide {i}")
            for k in moi(s.shapes):
                if k.has_text_frame and k.text_frame.text.strip(): o.append(k.text_frame.text)
                if getattr(k, "has_table", False) and k.has_table: o += ["| " + " | ".join(c.text for c in r.cells) + " |" for r in k.table.rows]
            if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip(): o.append("Ghi chú: " + s.notes_slide.notes_text_frame.text)
        o.append(f"(đã lưu {hinh(f, ra, ten)} hình)")
    elif d == ".pdf":
        from pypdf import PdfReader
        trong = 0
        for i, p in enumerate(PdfReader(f).pages, 1):
            t = (p.extract_text() or "").strip(); trong += len(t) < 20; o += [f"## Trang {i}", t]
        if trong: o.append(f"CHÚ Ý: {trong} trang gần như không có chữ, có thể là bản quét. Hãy mở và đọc bằng mắt.")
    elif d == ".xlsx":
        from openpyxl import load_workbook
        for w in load_workbook(f, read_only=True, data_only=True).worksheets:
            o.append(f"## Sheet {w.title}"); o += [" | ".join("" if c is None else str(c) for c in r) for r in w.iter_rows(max_row=400, values_only=True) if any(c is not None for c in r)]
    else:
        t = open(f, encoding="utf-8", errors="replace").read()
        if d.startswith(".htm"): t = html.unescape(re.sub(r"\n\s*\n+", "\n", re.sub(r"<[^>]+>", "\n", re.sub(r"(?s)<(script|style).*?</\1>", "", t))))
        o.append(t)
    return "\n".join(x for x in o if x.strip())


def main():
    ra = sys.argv[1]; os.makedirs(os.path.join(ra, "hinh"), exist_ok=True); ds = []
    for x in sys.argv[2:]: ds += sorted(p for p in glob.glob(os.path.join(glob.escape(x), "**", "*"), recursive=True)) if os.path.isdir(x) else [x]
    kq = []
    for f in ds:
        if os.path.isdir(f) or os.path.basename(f).startswith("~$"): continue
        if not f.lower().endswith(DUOI): print("Bỏ qua (chưa đọc được):", os.path.basename(f)); continue
        try: t = doc(f, ra); kq.append(f"# FILE: {os.path.basename(f)}\n\n{t}\n"); print(f"Đã đọc: {os.path.basename(f)} ({len(t)} ký tự)")
        except Exception as e: print(f"LỖI khi đọc {os.path.basename(f)}: {type(e).__name__}: {e}")
    open(os.path.join(ra, "noi_dung.md"), "w", encoding="utf-8").write("\n".join(kq)); print("→", os.path.join(ra, "noi_dung.md"))


if __name__ == "__main__": main()
