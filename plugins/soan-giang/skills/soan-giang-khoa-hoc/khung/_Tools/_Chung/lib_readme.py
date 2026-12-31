# -*- coding: utf-8 -*-
"""Viet README.md cho mot bai v2.

Phan tu dong (rut tu file THAT, khong go lai): bang file, so slide, bang dap an
ClassPoint (doc tu teacher notes), so cau quiz/Kahoot, so o notebook.
Phan viet tay: tien trinh, so lieu, chuan bi — truyen vao qua tham so.
"""
import glob
import json
import os
import re

from pptx import Presentation


def _cp(pptx):
    ds = []
    for i, s in enumerate(Presentation(pptx).slides, 1):
        tf = s.notes_slide.notes_text_frame if s.has_notes_slide else None
        t = tf.text if tf is not None else ""
        dong_ds = [d.strip() for d in t.split("\n") if d.strip()]
        if t.startswith("ĐÁP ÁN:"):
            dong = dong_ds[0].replace("ĐÁP ÁN:", "").strip()
            giai = dong[3:].strip() or (dong_ds[1] if len(dong_ds) > 1 else "")
            giai = giai.replace("Câu ĐỌC HÌNH, khởi động. ", "").replace("Câu ĐỌC HÌNH. ", "")
            loai = "Trắc nghiệm · đọc hình" if "ĐỌC HÌNH" in t.upper() else "Trắc nghiệm"
            ds.append((i, dong[0], giai.split(". ")[0].rstrip("."), loai))
        elif t.startswith("CLASSPOINT ·"):
            dang = dong_ds[0].split("·", 1)[1].strip()
            ky = next((d.replace("KỲ VỌNG:", "").strip() for d in dong_ds if d.startswith("KỲ VỌNG:")), "")
            loai = dang + (" · đọc hình" if "ĐỌC HÌNH" in t.upper() else "")
            ds.append((i, "—", ky.rstrip("."), loai))
    return ds


TEN_DANG = {"mc": "một đáp án", "ma": "nhiều đáp án", "sx": "sắp xếp", "dd": "điền khuyết",
            "ds": "đúng/sai"}


def _web(thu_muc):
    m = re.search(r"Lesson (\d+)\b", os.path.basename(thu_muc))
    if not m:
        return None
    p = os.path.join(os.path.dirname(os.path.dirname(thu_muc)), "_Tools", "_Web", "bai%02d" % int(m.group(1)), "data.js")
    if not os.path.exists(p):
        return None
    t = open(p, encoding="utf-8").read()
    return json.loads(t[t.index("{"):t.rindex("}") + 1])


def viet_readme(thu_muc, tieu_de, dong_phu, mo_dau, tien_trinh, so_lieu=None,
                chuan_bi=None, them=None, kieu="ly_thuyet"):
    """tien_trinh: [(phut, chang, slide, hs lam gi)]. so_lieu: [(nhan, gia tri)].
    chuan_bi / them: list dong markdown."""
    ten = lambda pat: (glob.glob(os.path.join(thu_muc, pat)) or [None])[0]
    pptxs = sorted(glob.glob(os.path.join(thu_muc, "Slide_*.pptx")))    # du an: nhieu bo slide
    pptx = pptxs[0] if pptxs else None
    khac = sorted(f for f in glob.glob(os.path.join(thu_muc, "*.pptx")) if f not in pptxs)
    quiz = ten("Quiz_*.docx")
    kahoot = ten("Kahoot_*.xlsx")
    nbs = sorted(glob.glob(os.path.join(thu_muc, "Colab", "*.ipynb")))
    du_lieu = [os.path.basename(f) for f in glob.glob(os.path.join(thu_muc, "Colab", "*"))
               if not f.endswith(".ipynb")]
    cp, dong_slide = [], []
    for f in pptxs:
        cp1 = _cp(f)
        dong_slide.append("| `%s` | **%d slide** · %d câu ClassPoint (%d đọc hình) · đáp án và giải "
                          "thích nằm trong teacher notes |" % (os.path.basename(f), len(Presentation(f).slides),
                                                               len(cp1), sum(1 for c in cp1 if c[3] != "—")))
        cp += [c + (os.path.basename(f)[6:-5],) for c in cp1]
    d = ["# " + tieu_de, "", "**%s**" % dong_phu, ""] + list(mo_dau) + ["", "---", "",
         "## 1. File của buổi", "", "| File | Nội dung |", "|---|---|"]
    d += dong_slide
    d += ["| `%s` | poster / mẫu trình bày (không phải slide dạy) |" % os.path.basename(f) for f in khac]
    for f in nbs:
        nb = json.load(open(f, encoding="utf-8"))
        n = len(nb["cells"])
        nc = sum(1 for c in nb["cells"] if c["cell_type"] == "code")
        loai = ("bản giáo viên giữ" if ("DapAn" in f or "ThamKhao" in f) else
                "bản phát cho nhóm" if "_Nhom" in f else "bản phát cho học sinh")
        d.append("| `Colab/%s` | %d ô (%d code) — %s |" % (os.path.basename(f), n, nc, loai))
    for f in du_lieu:
        d.append("| `Colab/%s` | dữ liệu dùng trong notebook |" % f)
    if quiz:
        from docx import Document
        ps = Document(quiz).paragraphs
        mo_ta = next((p.text for p in ps if p.text.startswith("quiz description:")), "")
        m = re.search(r"gồm (\d+) câu.*?ngân hàng (\d+) câu", mo_ta)
        d.append("| `%s` | Ngân hàng **%s câu** → Canvas rút %s câu |"
                 % (os.path.basename(quiz), m.group(2) if m else "?", m.group(1) if m else "?"))
    if kahoot:
        d.append("| `%s` | Kahoot, vị trí đáp án đã xáo sẵn |" % os.path.basename(kahoot))
    d += ["| `Assets/` | hình — nguồn từng hình ở `Assets/NGUON_ANH.md` |",
          "| `_Scripts/` | script sinh lại toàn bộ file trên |", ""]
    web = _web(thu_muc)
    if web:
        d += ["", "### Bài học trên web — `_Web/%s/`" % web["ma"], "",
              "Học sinh tự học lý thuyết ở đây (mạch mới). Mỗi chặng có checkpoint; hết các chặng "
              "là checkpoint cuối **%d câu**, đạt **%d** thì tải chứng chỉ PNG có mã xác nhận "
              "(đối chiếu ở `kiem-tra.html`)." % (web["cuoi"]["so_cau"], web["cuoi"]["dat"]), "",
              "| Chặng | Phút | Checkpoint |", "|---|---|---|"]
        d += ["| %d. %s | %s | %d câu |" % (i + 1, c["ten"], c["phut"], len(c["checkpoint"]))
              for i, c in enumerate(web["chang"])]
        nh = web["cuoi"]["ngan_hang"]
        d += ["", "Ngân hàng checkpoint cuối: **%d câu** — %s. Mỗi lần làm rút %s."
              % (len(nh), ", ".join("%s %d" % (TEN_DANG[k], sum(1 for q in nh if q["k"] == k))
                                   for k in TEN_DANG),
                 ", ".join("%d %s" % (v, TEN_DANG[k]) for k, v in web["cuoi"]["co_cau"].items()))]
        vid = [k for c in web["chang"] for k in c["khoi"] if k["t"] == "video"]
        if vid:
            d += ["", "Video nhúng: " + " · ".join("[%s](https://www.youtube.com/watch?v=%s)"
                                                   % (v["ten"], v["yt"]) for v in vid)]
        d.append("")
    if kieu == "ly_thuyet":
        d += ["Theo quy ước v2: **không có giáo án, không có phiếu học tập**. Trên Canvas: link "
              "bài học trên web, link notebook cặp đôi, ô nộp chứng chỉ, Quiz cuối bài.", ""]
    d += ["---", "", "## 2. Tiến trình %s phút" % ("80" if kieu == "thuc_hanh" else "60"), "",
          "| Phút | Chặng | Slide | Học sinh làm gì |", "|---|---|---|---|"]
    d += ["| %s | %s | %s | %s |" % t for t in tien_trinh]
    if cp:
        nhieu = len(pptxs) > 1
        d += ["", "---", "", "## 3. Đáp án ClassPoint", "",
              "| Câu | %sSlide | Đáp án | Loại |" % ("Bộ slide | " if nhieu else ""),
              "|---|---|---|---|" + ("---|" if nhieu else "")]
        d += ["| %d | %s%d | **%s** — %s | %s |" % (k + 1, (c[4] + " | ") if nhieu else "", c[0], c[1],
                                                     c[2], c[3]) for k, c in enumerate(cp)]
        d += ["", "Giải thích từng phương án nhiễu nằm trong **teacher notes của chính slide "
              "câu hỏi** — không có slide đáp án riêng."]
    if so_lieu:
        d += ["", "---", "", "## 4. Số liệu đã kiểm chứng", "",
              "Mọi con số là đầu ra của notebook `Colab/Bai*_HinhVaSoLieu.ipynb` chạy thật (ghi ra `so_lieu.json`); "
              "slide, notebook, quiz đều đọc từ file đó — không gõ tay.", "",
              "| | |", "|---|---|"]
        d += ["| %s | %s |" % s for s in so_lieu]
    if chuan_bi:
        d += ["", "---", "", "## 5. Chuẩn bị trước khi lên lớp", ""] + list(chuan_bi)
    if them:
        d += [""] + list(them)
    d += ["", "---", "", "## Dựng lại file", "", "```bash",
          'python ../_Chung/chay_hinh.py "%s"' % os.path.basename(thu_muc), "cd _Scripts"]
    for f in ["build_web.py", "build_slide.py", "build_notebook.py", "build_quiz.py"]:
        if os.path.exists(os.path.join(thu_muc, "_Scripts", f)):
            d.append("python %s" % f)
    d += ["```", "",
          "Chạy đúng thứ tự trên. Bước đầu **chạy thật** notebook hình (`_Scripts/hinh_notebook.py` là "
          "nguồn của nó) rồi lấy hình vào `Assets/`, số liệu vào `so_lieu.json`; web, slide, notebook, "
          "quiz chỉ đọc từ đó. `build_notebook.py` chạy thật bản đáp án và lưu kết quả vào file. "
          "Thêm `PYTHONIOENCODING=utf-8` nếu console báo lỗi mã hoá.",
          "",
          "**Nếu sửa tay file .pptx** thì phải mang sửa đổi đó vào `build_slide.py`, hoặc ghi "
          "cảnh báo ở đầu README này — chạy lại script sẽ ghi đè phần sửa tay."]
    open(os.path.join(thu_muc, "README.md"), "w", encoding="utf-8").write("\n".join(d) + "\n")
    n_slide = sum(len(Presentation(f).slides) for f in pptxs)
    print("README.md: %d slide, %d ClassPoint, %d notebook" % (n_slide, len(cp), len(nbs)))
