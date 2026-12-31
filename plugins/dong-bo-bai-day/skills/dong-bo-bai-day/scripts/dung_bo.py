# -*- coding: utf-8 -*-
"""Dựng trọn bộ học liệu từ MỘT file bai_day.json.
    python dung_bo.py bai_day.json [thu_muc_ra] [--video] [--pdf]
Ra: giáo án, slide, phiếu + đáp án, rubric, phiếu báo cáo, video có lời, website tự học,
gói Canvas (.imscc, có rubric và đủ file), báo cáo kiểm tra."""
import hashlib, html, json, os, random, re, shutil, subprocess, sys, tempfile, time, zipfile
from xml.dom import minidom

for s in (sys.stdout, sys.stderr):
    s.reconfigure(encoding="utf-8")
HT = os.path.dirname(os.path.abspath(__file__))
MAU = {"K": "1D4ED8", "U": "6D28D9", "D": "047857"}
TEN = {"K": "Biết (Know)", "U": "Hiểu (Understand)", "D": "Làm được (Do)"}
NAVY, CHU, XAM, NEN = "0B3B47", "1F2937", "64748B", "F1F5F9"
E = lambda t: html.escape(str(t), quote=True)


# ---------------------------------------------------------------- mục tiêu
def ma_muc_tieu(b):
    m = b["muc_tieu"]
    r = {f"K{i}": t for i, t in enumerate(m["K"], 1)}
    r.update({f"U{i}": f"{k['ten']}: {k['cau_hoi']}" for i, k in enumerate(m["U"]["khai_niem"], 1)})
    r.update({f"D{i}": t for i, t in enumerate(m["D"], 1)})
    return r


# ---------------------------------------------------------------- kiểm tra nội dung
def kiem_tra(b):
    loi, nhac = [], []
    for k in ("ma", "mon", "lop", "ten", "cau_hoi_lon", "san_pham", "muc_tieu", "chang", "tien_trinh", "kien_thuc", "phieu", "bai_tap", "quiz", "slide", "ngan_hang_web"):
        if not b.get(k): loi.append(f"Thiếu mục '{k}'.")
    if loi: return loi, nhac
    m = b["muc_tieu"]; u = m.get("U")
    if not isinstance(u, dict): return ["Phần HIỂU phải gồm 'generalization' và 'khai_niem'."], nhac
    g = (u.get("generalization") or "").strip()
    if not g: loi.append("Phần HIỂU thiếu Generalization (nhận định khái quát).")
    elif g.endswith("?"): loi.append("Generalization phải là câu khẳng định, không phải câu hỏi.")
    elif len(g.split()) < 10: loi.append("Generalization quá ngắn, chưa nối được các khái niệm.")
    if not u.get("khai_niem"): loi.append("Phần HIỂU thiếu bảng Concepts & Guiding Questions.")
    for i, k in enumerate(u.get("khai_niem", []), 1):
        if not k.get("ten"): loi.append(f"U{i} thiếu tên khái niệm.")
        if not k.get("cau_hoi", "").strip().endswith("?"): loi.append(f"U{i} phải có câu hỏi dẫn dắt (kết thúc bằng dấu hỏi).")
    co = set(ma_muc_tieu(b))
    def gom(ten, ds):
        r = set()
        for x in ds:
            for c in x.get("ma", []):
                r.add(c)
                if c not in co: loi.append(f"{ten}: mã {c} không có trong mục tiêu.")
        return r
    hd = gom("Chặng học", [h for c in b["chang"] for h in c["hoat_dong"]])
    tt = gom("Tiến trình", b["tien_trinh"]); gom("Kiến thức", b["kien_thuc"])
    dg = gom("Phiếu", b["phieu"]) | gom("Quiz", b["quiz"]) | gom("Bài tập", b["bai_tap"]["tieu_chi"])
    for c in sorted(co - hd): loi.append(f"{c} chưa gắn với hoạt động nào trong các chặng.")
    for c in sorted(co - tt): nhac.append(f"{c} chưa xuất hiện trong tiến trình trên lớp.")
    for c in sorted(co - dg): loi.append(f"{c} chưa được đánh giá (phiếu, quiz hoặc bài tập).")
    d, tong = b["bai_tap"]["diem"], sum(t["diem"] for t in b["bai_tap"]["tieu_chi"])
    if abs(d - tong) > 1e-9: loi.append(f"Tổng điểm tiêu chí là {tong}, khác điểm bài tập {d}.")
    for i, x in enumerate(b["bai_tap"]["tieu_chi"], 1):
        mu = x.get("muc") or []
        if len(mu) < 3: loi.append(f"Rubric tiêu chí {i}: cần ít nhất 3 mức, mỗi mức gồm điểm và mô tả."); continue
        if mu[0]["diem"] != x["diem"]: loi.append(f"Rubric tiêu chí {i}: mức cao nhất phải bằng {x['diem']} điểm.")
        if mu[-1]["diem"] != 0: loi.append(f"Rubric tiêu chí {i}: mức thấp nhất phải là 0 điểm.")
        if any(p["diem"] <= q["diem"] for p, q in zip(mu, mu[1:])): loi.append(f"Rubric tiêu chí {i}: điểm các mức phải giảm dần.")
        if len({m["mo_ta"] for m in mu}) < len(mu) or any(len(m["mo_ta"].split()) < 3 for m in mu): loi.append(f"Rubric tiêu chí {i}: mô tả từng mức phải khác nhau và nhìn thấy được trong bài làm.")
    for i, q in enumerate(b["quiz"], 1):
        if "so" in q:
            if not isinstance(q["so"], (int, float)) or not q.get("giai"): loi.append(f"Quiz câu {i}: câu điền số cần 'so' là một số và có 'giai'.")
            continue
        lc = [q["dung"], *q["sai"]]
        if len(set(lc)) != len(lc): loi.append(f"Quiz câu {i}: có đáp án trùng nhau.")
        if len(lc) != 4: loi.append(f"Quiz câu {i}: cần đúng 3 đáp án sai.")
        if len(q["dung"]) > 1.8 * max(map(len, q["sai"])): nhac.append(f"Quiz câu {i}: đáp án đúng dài hơn hẳn, học sinh dễ đoán.")
    phut = sum(t["phut"] for t in b["tien_trinh"])
    if b.get("tong_phut") and phut != b["tong_phut"]: loi.append(f"Tiến trình cộng lại {phut} phút, khác tổng {b['tong_phut']} phút.")
    for h in [h for c in b["chang"] for h in c["hoat_dong"]]:
        if h["loai"] == "web" and not h.get("link"): nhac.append(f"'{h['ten']}' chưa có link nên chưa đưa vào Canvas. Chạy len_web.py để đăng website.")
        if h["loai"] not in ("web", "video", "tom_tat", "phieu", "thao_luan", "chung_chi", "bai_tap", "quiz"): loi.append(f"'{h['ten']}': loại '{h['loai']}' không có. Dùng web, video, tom_tat, phieu, thao_luan, chung_chi, bai_tap hoặc quiz.")
        if h["loai"] == "thao_luan" and not h.get("buoc"): loi.append(f"'{h['ten']}' cần mục 'buoc' (các bước thảo luận).")
        if h["loai"] == "video" and not h.get("link") and not b.get("video"): loi.append(f"'{h['ten']}' không có link và bài cũng chưa có mục 'video' để dựng.")
    import dung_web; loi += dung_web.kiem_tra(b)
    if not b.get("gon"): loi += do_day(b)
    return loi, nhac


RUT = {"NB": 4, "TH": 4, "VD": 2}; TEN_NHOM = {"NB": "Nhận biết", "TH": "Thông hiểu", "VD": "Vận dụng"}


def do_day(b):
    """Mức chi tiết tối thiểu để bài dùng được trên lớp. Đặt "gon": true trong bai_day.json khi chỉ cần bản nháp."""
    L = []; can = lambda ok, t: ok or L.append("Chưa đủ chi tiết: " + t); hd = [h for c in b["chang"] for h in c["hoat_dong"]]; sl = b["slide"]; v = b.get("video") or []
    can(len(b["kien_thuc"]) >= 3, "cần ít nhất 3 mục kiến thức (3 chặng trên website).")
    can(sum(bool(k.get("vi_du_bang")) for k in b["kien_thuc"]) >= 2, "cần ít nhất 2 ví dụ giải mẫu từng bước ('vi_du_bang').")
    can(any(k.get("thu") for k in b["kien_thuc"]), "website cần ít nhất 1 phần tự thử ('thu').")
    can(sum(bool(k.get("loi_hay_gap")) for k in b["kien_thuc"]) >= 2, "ít nhất 2 mục kiến thức cần 'loi_hay_gap'.")
    can(len(sl) >= 14, f"slide có {len(sl)} trang nội dung, cần ít nhất 14.")
    import dung_slide; can(all(x["kieu"] in dung_slide.KIEU for x in sl), "slide có 'kieu' lạ. Dùng: " + ", ".join(dung_slide.KIEU)); can(len({x["kieu"] for x in sl}) >= 6, "slide cần ít nhất 6 kiểu trình bày khác nhau.")
    can(sum(x["kieu"] == "tu_kiem_tra" for x in sl) >= 3, "slide cần ít nhất 3 câu tự kiểm tra xen giữa bài.")
    can(sum(bool(x.get("hinh")) for x in sl) >= 3, "slide cần ít nhất 3 trang có hình, sơ đồ hoặc đồ thị.")
    can(all(x.get("chot") for x in sl if x["kieu"] not in ("tu_kiem_tra", "ghi_nho")), "mỗi slide nội dung cần câu chốt 'chot' ở cuối trang.")
    if v:
        can(len(v) >= 9, f"video có {len(v)} cảnh, cần ít nhất 9."); tu = sum(len(x["loi"].split()) for x in v); can(tu >= 300, f"lời video có {tu} tiếng, cần ít nhất 300 (khoảng 2 phút).")
        import doc_loi
        for x in v:
            for t_ in doc_loi.BOI.findall(doc_loi.bo_the(x["loi"])): can(False, f"lời video viết tiếng Anh kiểu bồi '{t_}'. Viết đúng chính tả, từ dễ đọc nhầm bọc <en>...</en>.")
        can(bool(b.get("phim")) or sum(any(x.get(k) for k in ("hinh", "bang", "cong_thuc", "the", "so_sanh")) for x in v) >= 6, "video cần ít nhất 6 cảnh có hình, bảng, công thức hoặc thẻ."); can(any(x.get("thu") or x.get("dung_lai") for x in v), "video cần một chỗ cho học sinh dừng lại tự làm ('thu' và 'dung_lai').")
    for x in sl:
        if x["kieu"] == "tu_kiem_tra": can(0 < x.get("cau", 0) <= len(b["quiz"]) and "so" not in b["quiz"][x["cau"] - 1], f"slide '{x['tieu_de']}' phải trỏ tới một câu trắc nghiệm trong quiz ('cau').")
    for k, n in RUT.items(): c = sum(q.get("nhom") == k for q in b["quiz"]); can(c >= n + 1, f"quiz nhóm {TEN_NHOM[k]} ({k}) có {c} câu, cần ít nhất {n + 1} để rút ngẫu nhiên {n} câu.")
    tl = [h for h in hd if h["loai"] == "thao_luan"]; can(len(tl) >= 2, "cần ít nhất 2 hoạt động nhóm ('thao_luan')."); can(any(h.get("dap_an") for h in tl), "ít nhất 1 hoạt động nhóm cần 'dap_an' để học sinh tự đối chiếu.")
    can(all(h.get("tinh_huong") for h in tl), "mỗi hoạt động nhóm cần 'tinh_huong'."); can(all(h.get("ket_qua") for h in tl), "mỗi hoạt động nhóm cần 'ket_qua' (nhìn thấy gì là xong).")
    p = b["phieu"]; can(len(p) >= 4, "phiếu học tập cần ít nhất 4 câu."); can(any((x.get("bang") or {}).get("lam_mau") for x in p), "phiếu cần một bảng có dòng làm mẫu ('lam_mau')."); can(any(x.get("nang_cao") for x in p), "phiếu cần một câu nâng cao ('nang_cao': true).")
    can(len((b.get("so_tay") or {}).get("phan", [])) >= 4, "cần sổ tay 'so_tay' với ít nhất 4 phần: một ví dụ khác, giải trọn từ đầu tới cuối."); can(len(b.get("bao_cao") or []) >= 3, "cần mẫu báo cáo 'bao_cao' với ít nhất 3 phần.")
    t = b["bai_tap"]; can(bool(t.get("tinh_huong") and t.get("goi_y") and t.get("tu_kiem")), "bài tập cần 'tinh_huong', 'goi_y' và 'tu_kiem'."); can(bool(b.get("chuan_bi") and b.get("phan_hoa")), "giáo án cần 'chuan_bi' và 'phan_hoa'.")
    return L


# ---------------------------------------------------------------- Word
def docx_moi(tieu, phu):
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    d = Document(); s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7); s.left_margin = s.right_margin = Cm(2); s.top_margin = s.bottom_margin = Cm(1.8)
    st = d.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(11); st.paragraph_format.space_after = Pt(5)
    for n, c in ((1, 15), (2, 12.5)):
        h = d.styles[f"Heading {n}"]; h.font.name = "Arial"; h.font.size = Pt(c); h.font.bold = True; h.font.color.rgb = RGBColor.from_string(NAVY)
        h.element.rPr.rFonts.attrib.clear(); h.element.rPr.rFonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}ascii", "Arial"); h.element.rPr.rFonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}hAnsi", "Arial")
        h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(4)
    p = d.add_paragraph(); r = p.add_run(tieu); r.bold = True; r.font.size = Pt(19); r.font.color.rgb = RGBColor.from_string(NAVY); p.paragraph_format.space_after = Pt(0)
    p = d.add_paragraph(); r = p.add_run(phu); r.font.color.rgb = RGBColor.from_string(XAM)
    return d


def bang(d, dau, hang, rong, mau=()):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, RGBColor
    t = d.add_table(rows=1, cols=len(dau)); t.style = "Table Grid"; t.autofit = False
    lap = OxmlElement("w:tblHeader"); t.rows[0]._tr.get_or_add_trPr().append(lap)
    for c, x in zip(t.rows[0].cells, dau):
        c.text = ""; r = c.paragraphs[0].add_run(x); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
        sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), NAVY); c._tc.get_or_add_tcPr().append(sh)
    for i, h in enumerate(hang):
        cs = t.add_row().cells
        for c, x in zip(cs, h):
            c.text = str(x)
            if i in mau: sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), "E2E8F0"); c._tc.get_or_add_tcPr().append(sh)
    for c, w in zip(t.columns, rong): c.width = Cm(w)
    for r in t.rows:
        k = OxmlElement("w:cantSplit"); r._tr.get_or_add_trPr().append(k)
        for c, w in zip(r.cells, rong): c.width = Cm(w)
    d.add_paragraph().paragraph_format.space_after = 0
    return t


def giao_an(b, f):
    m = b["muc_tieu"]
    d = docx_moi(f"Giáo án: {b['ten']}", f"{b['mon']} {b['lop']} · {b['ma']} · {b.get('thoi_luong', '')}")
    d.add_heading("1. Câu hỏi lớn và sản phẩm", 1); d.add_paragraph(b["cau_hoi_lon"]); d.add_paragraph("Sản phẩm: " + b["san_pham"])
    d.add_heading("2. Mục tiêu (KUD)", 1)
    d.add_heading("A. Know: học sinh sẽ có thể BIẾT", 2)
    for i, t in enumerate(m["K"], 1): d.add_paragraph(f"K{i}. {t}")
    d.add_heading("B. Understand: học sinh sẽ có thể HIỂU", 2)
    p = d.add_paragraph(); p.add_run("Generalization (khái quát hóa): ").bold = True; p.add_run(m["U"]["generalization"])
    bang(d, ["Mã", "Concept (khái niệm)", "Guiding question (câu hỏi dẫn dắt)"], [[f"U{i}", k["ten"], k["cau_hoi"]] for i, k in enumerate(m["U"]["khai_niem"], 1)], [1.5, 5, 10.5])
    d.add_heading("C. Do: học sinh sẽ có thể LÀM ĐƯỢC", 2)
    for i, t in enumerate(m["D"], 1): d.add_paragraph(f"D{i}. {t}")
    if b.get("chuan_bi"):
        d.add_heading("Chuẩn bị", 1)
        for x in b["chuan_bi"]: d.add_paragraph(x, style="List Bullet")
    d.add_heading("3. Tiến trình trên lớp", 1)
    bang(d, ["Phút", "Hoạt động", "Giáo viên", "Học sinh", "Mục tiêu"], [[t["phut"], t["ten"], t["gv"], t["hs"], " ".join(t["ma"])] for t in b["tien_trinh"]], [1.3, 3.2, 5.2, 5.2, 2.1])
    d.add_heading("4. Nội dung chính", 1)
    for i, k in enumerate(b["kien_thuc"], 1):
        d.add_heading(f"{i}. {k['ten']} ({' '.join(k['ma'])})", 2)
        for y in k["y"]: d.add_paragraph(y, style="List Bullet")
        if k.get("nhan_manh"): d.add_paragraph().add_run(k["nhan_manh"]).bold = True
        if k.get("vi_du"): d.add_paragraph("Ví dụ: " + k["vi_du"])
        for x in k.get("loi_hay_gap", []): d.add_paragraph("Lỗi hay gặp: " + x)
    if b.get("phan_hoa"): d.add_heading("Phân hóa", 1); bang(d, ["Nhóm học sinh", "Cách hỗ trợ"], [[x["nhom"], x["cach"]] for x in b["phan_hoa"]], [5, 12])
    d.add_heading("5. Bằng chứng học tập", 1)
    hang = []
    for c, t in ma_muc_tieu(b).items():
        o = [f"Phiếu câu {i}" for i, x in enumerate(b["phieu"], 1) if c in x["ma"]] + [f"Quiz câu {i}" for i, x in enumerate(b["quiz"], 1) if c in x["ma"]]
        if any(c in x["ma"] for x in b["bai_tap"]["tieu_chi"]): o.append("Bài tập")
        hang.append([c, t, ", ".join(o)])
    bang(d, ["Mã", "Mục tiêu", "Đánh giá bằng"], hang, [1.5, 9.5, 6])
    d.add_heading("6. Bài tập về nhà", 1); t = b["bai_tap"]; d.add_paragraph(f"{t['ten']} ({t['diem']} điểm)")
    for x in t["nhiem_vu"]: d.add_paragraph(x, style="List Number")
    bang_rubric(b, d)
    d.save(f)


def ten_muc(i, n): return ["Tốt", "Đạt", "Chưa đạt"][i] if n == 3 else ["Tốt", "Khá", "Đạt", "Chưa đạt"][i] if n == 4 else f"Mức {n - i}"


def bang_rubric(b, d):
    tc = b["bai_tap"]["tieu_chi"]; n = max(len(x["muc"]) for x in tc); w = (17 - 4.2) / n
    bang(d, ["Tiêu chí"] + [ten_muc(i, n) for i in range(n)], [[f"{x['ten']} ({' '.join(x['ma'])})\n{x['diem']} điểm"] + [f"{m['diem']} điểm: {m['mo_ta']}" for m in x["muc"]] + [""] * (n - len(x["muc"])) for x in tc], [4.2] + [w] * n)


def rubric(b, f):
    t = b["bai_tap"]; d = docx_moi("Rubric: " + t["ten"], f"{b['mon']} {b['lop']} · {b['ma']} · {t['diem']} điểm"); d.add_paragraph("Đọc rubric trước khi làm. Trước khi nộp, đối chiếu bài của bạn với cột Tốt.")
    bang_rubric(b, d); d.add_paragraph("Nhận xét của giáo viên:")
    for _ in range(3): d.add_paragraph("." * 124)
    d.save(f)


def bao_cao(b, f):
    """Phiếu báo cáo học sinh điền rồi nộp."""
    t = b["bai_tap"]; d = docx_moi("Phiếu báo cáo: " + t["ten"], f"{b['mon']} {b['lop']} · {b['ma']}")
    d.add_paragraph("Họ tên: ........................................................   Lớp: ...............   Ngày: ...................")
    d.add_paragraph(f"Lưu file với tên: {b['ma']}_Lop_HoTen_BaoCao")
    for i, x in enumerate(b.get("bao_cao") or [{"ten": y} for y in t["nhiem_vu"]], 1):
        d.add_heading(f"{i}. {x['ten']}", 1)
        if x.get("huong_dan"): d.add_paragraph(x["huong_dan"])
        if x.get("bang"): n = len(x["bang"]["cot"]); bang(d, x["bang"]["cot"], x["bang"]["dong"], [17 / n] * n)
        for y in x.get("cau", []) or ([""] if not x.get("bang") else []):
            if y: d.add_paragraph().add_run(y).bold = True
            for _ in range(x.get("dong", 3)): d.add_paragraph("." * 124)
    d.add_heading("Tự đánh giá trước khi nộp", 1)
    bang(d, ["Tiêu chí", "Bài làm tốt là khi", "Tôi tự chấm"], [[x["ten"], x["muc"][0]["mo_ta"], f"...... / {x['diem']}"] for x in t["tieu_chi"]], [5, 9, 3])
    d.add_heading("Cách nộp", 1)
    for x in t["cach_nop"]: d.add_paragraph(x, style="List Number")
    d.save(f)


def so_tay(b, f):
    """Sổ tay: một ví dụ khác với bài tập, giải trọn từ đầu tới cuối để học sinh tra khi làm bài."""
    from docx.shared import Cm, Pt
    s = b["so_tay"]; d = docx_moi("Sổ tay: " + s["ten"], f"{b['mon']} {b['lop']} · {b['ma']} · Dùng để tra khi làm bài, không phải đáp án bài tập."); d.add_paragraph(s["gioi_thieu"])
    for i, x in enumerate(s["phan"], 1):
        d.add_heading(f"{i}. {x['ten']}", 1)
        for y in x.get("y", []): d.add_paragraph(y)
        if x.get("bang"): n = len(x["bang"]["cot"]); bang(d, x["bang"]["cot"], x["bang"]["dong"], [17 / n] * n)
        if x.get("code"):
            t = d.add_table(rows=1, cols=1); t.style = "Table Grid"; c = t.rows[0].cells[0]; c.text = ""; q = c.paragraphs[0].add_run(x["code"]); q.font.name = "Consolas"; q.font.size = Pt(10); d.add_paragraph()
        if x.get("_png"): d.add_picture(x["_png"], width=Cm(11))
        if x.get("ket_qua"): p = d.add_paragraph(); p.add_run("Kết quả: ").bold = True; p.add_run(x["ket_qua"])
        if x.get("cua_ban"): p = d.add_paragraph(); p.add_run("Bài của bạn: ").bold = True; p.add_run(x["cua_ban"])
    d.save(f)


def kahoot(b, f):
    """File Excel theo mẫu nhập của Kahoot (dòng tiêu đề ở hàng 8)."""
    from openpyxl import Workbook
    w = Workbook(); s = w.active; s["B2"] = "Quiz template"
    for j, t in enumerate(["", "Question - max 120 characters", *[f"Answer {i} - max 75 characters" for i in range(1, 5)], "Time limit (sec) – 5, 10, 20, 30, 60, 90, 120, or 240 secs", "Correct answer(s) - choose at least one"], 1): s.cell(8, j, t)
    k = 0
    for i, q in enumerate(b["quiz"], 1):
        if "so" in q: continue
        l = xao(b, i, q)
        if len(q["hoi"]) <= 120 and max(map(len, l)) <= 75: k += 1; [s.cell(8 + k, j, v) for j, v in enumerate([k, q["hoi"], *l, 30, l.index(q["dung"]) + 1], 1)]
    for c, r_ in zip("BCDEF", (60, 30, 30, 30, 30)): s.column_dimensions[c].width = r_
    w.save(f); return k


def xuat_pdf(ds):
    """Đổi Word, PowerPoint sang PDF bằng LibreOffice hoặc Office có sẵn trên máy. Trả về các file đã tạo."""
    ds = [os.path.abspath(x) for x in ds]; ra = [os.path.splitext(x)[0] + ".pdf" for x in ds]; so = shutil.which("soffice") or r"C:\Program Files\LibreOffice\program\soffice.exe"
    for x in ra:
        if os.path.exists(x): os.remove(x)
    try:
        with tempfile.TemporaryDirectory() as t:
            tam = [os.path.join(t, f"{i}{os.path.splitext(x)[1]}") for i, x in enumerate(ds)]
            for x, y in zip(ds, tam): shutil.copy(x, y)
            if os.path.exists(so): subprocess.run([so, "--headless", "-env:UserInstallation=file:///" + os.path.join(t, "ho_so").replace("\\", "/"), "--convert-to", "pdf", "--outdir", t, *tam], capture_output=True, timeout=110)
            elif os.name == "nt":
                q = lambda x: "'" + x.replace("'", "''") + "'"; lenh = ["$w=New-Object -ComObject Word.Application"] + [f"$d=$w.Documents.Open({q(x)});$d.ExportAsFixedFormat({q(x[:-5] + '.pdf')},17);$d.Close(0)" for x in tam if x.endswith("docx")] + ["$w.Quit()", "$p=New-Object -ComObject PowerPoint.Application"] + [f"$d=$p.Presentations.Open({q(x)},-1,0,0);$d.SaveAs({q(x[:-5] + '.pdf')},32);$d.Close()" for x in tam if x.endswith("pptx")] + ["if($p.Presentations.Count -eq 0){$p.Quit()}"]
                subprocess.run(["powershell", "-NoProfile", "-Command", ";".join(lenh)], capture_output=True, timeout=110)
            for x, y in zip(tam, ra):
                p = os.path.splitext(x)[0] + ".pdf"
                if os.path.exists(p): shutil.copy(p, y)
    except (OSError, subprocess.SubprocessError): pass
    return [x for x in ra if os.path.exists(x)]


def phieu(b, f, dap_an):
    from docx.shared import RGBColor
    d = docx_moi(("ĐÁP ÁN: " if dap_an else "Phiếu học tập: ") + b["ten"], f"{b['mon']} {b['lop']} · {b['ma']}")
    if not dap_an: d.add_paragraph("Họ tên: ........................................................   Lớp: ...............   Ngày: ...................")
    for i, x in enumerate(b["phieu"], 1):
        if x.get("phan"): d.add_heading(x["phan"], 1)
        d.add_heading(f"Câu {i}{' (nâng cao)' if x.get('nang_cao') else ''} · {' '.join(x['ma'])}", 2); d.add_paragraph(x["cau"])
        for y in x.get("buoc", []): d.add_paragraph(y, style="List Bullet")
        if x.get("bang"):
            bang(d, x["bang"]["dau"], x["bang"]["dap_an" if dap_an else "hang"], [17 / len(x["bang"]["dau"])] * len(x["bang"]["dau"]), x["bang"].get("lam_mau", ()))
            if x["bang"].get("lam_mau") and not dap_an: d.add_paragraph("Dòng tô xám đã làm mẫu. Bạn làm tiếp các dòng còn lại.")
        if dap_an:
            r = d.add_paragraph().add_run("Đáp án: " + x["dap_an"]); r.bold = True; r.font.color.rgb = RGBColor.from_string(MAU["D"])
        else:
            if x.get("goi_y"): d.add_paragraph("Gợi ý: " + x["goi_y"])
            for _ in range(x.get("dong", 3)): d.add_paragraph("." * 124)
    d.save(f)


# ---------------------------------------------------------------- PowerPoint
def ve_hinh(b, goc, thu_muc):
    """Vẽ hình của kiến thức và sổ tay thành PNG dùng chung cho web, Canvas và Word."""
    import dung_slide
    for te, ds in (("hinh", b["kien_thuc"]), ("so_tay", (b.get("so_tay") or {}).get("phan", []))):
        for i, k in enumerate(ds, 1):
            if k.get("hinh"): k["_png"] = dung_slide.ve_hinh(k["hinh"], os.path.join(thu_muc, f"{b['ma']}_{te}_{i}.png"), goc, (1200, 800))


def xao(b, i, q):
    l = [q["dung"], *q["sai"]]; random.Random(f"{b['ma']}{i}").shuffle(l); return l


# ---------------------------------------------------------------- Canvas
def the_ma(ds): return " ".join(f'<span style="display: inline-block; background-color: #{MAU[c[0]]}; color: #ffffff; border-radius: 6px; padding: 1px 8px; font-weight: bold; font-size: 14px;">{c}</span>' for c in ds)
def cv_bia(t, p, tren="", chip=()):
    n = "".join(f'<span style="display: inline-block; background-color: #ffffff; color: #{NAVY}; border-radius: 14px; padding: 3px 12px; margin: 6px 6px 0 0; font-weight: bold; font-size: 14px;">{E(x)}</span>' for x in chip if x)
    return f'<div style="background-color: #{NAVY}; color: #ffffff; border-radius: 10px; padding: 18px 24px; margin-bottom: 12px;">' + (f'<p style="margin: 0; font-size: 15px; color: #ccfbf1;">{E(tren)}</p>' if tren else "") + f'<p style="margin: 4px 0 0 0; font-size: 24px; font-weight: bold; line-height: 1.3;">{E(t)}</p>' + (f'<p style="margin: 6px 0 0 0; font-size: 16px;">{E(p)}</p>' if p else "") + (f'<p style="margin: 4px 0 0 0;">{n}</p>' if n else "") + "</div>"
def cv_nav(ds, day):
    """Thanh đi lại giữa các trang của tuần: đã qua, đang mở, chưa tới."""
    if day not in [k for k, *_ in ds]: return ""
    v = [k for k, *_ in ds].index(day); o = ""
    for i, (k, t, l) in enumerate(ds):
        nen, m = ("0F766E", "ffffff") if i == v else ("CCE7E3", "0B3B47") if i < v else ("E8EDF0", "334155"); st = f"display: inline-block; background-color: #{nen}; color: #{m}; border-radius: 6px; padding: 4px 10px; margin: 0 6px 6px 0; font-size: 14px; font-weight: bold; text-decoration: none;"
        o += f'<span style="{st}">{E(t)}</span>' if i == v or not l else f'<a style="{st}" href="{E(l)}">{E(t)}</a>'
    return f'<p style="margin: 0 0 16px 0;">{o}</p>'
def cv_hop(t, n, m="0F766E", nen="ECF5F3"): return f'<div style="background-color: #{nen}; border: 1px solid #cfe3df; border-radius: 10px; padding: 14px 20px; margin: 14px 0;"><p style="margin: 0 0 6px 0; font-size: 19px; color: #{m};"><strong>{E(t)}</strong></p>{n}</div>'
def cv_nut(t, l): return f'<p style="margin: 10px 0;"><a style="display: inline-block; background-color: #0F766E; color: #ffffff; border-radius: 8px; padding: 10px 18px; font-weight: bold; text-decoration: none;" href="{E(l)}">{E(t)}</a></p>'
def cv_pre(t): return f'<pre style="background-color: #0f172a; color: #e2e8f0; border-radius: 8px; padding: 14px 18px; font-size: 15px; line-height: 1.5; white-space: pre-wrap;">{E(t)}</pre>'
def cv_ds(ds, so=True): k = "ol" if so else "ul"; return f"<{k}>" + "".join(f"<li>{E(x)}</li>" for x in ds) + f"</{k}>"
def cv_khoi(x):
    """Nội dung linh hoạt: chữ, danh sách, bảng {cot, dong}, hoặc {khung: chữ in máy}."""
    if isinstance(x, str): return P_(E(x))
    if isinstance(x, list): return cv_ds(x, False)
    if x.get("khung"): return cv_pre(x["khung"])
    return cv_bang(x["cot"], [[E(c) for c in h] for h in x["dong"]])
def cv_h(t): return f'<h3 style="color: #0F766E; margin: 26px 0 10px 0;"><strong>{E(t)}</strong></h3>'
def cv_the(m, n, rong=260): return f'<div style="flex: 1 1 {rong}px; border: 1px solid #cbd5e1; border-top: 4px solid #{m}; border-radius: 6px; padding: 14px 18px;">{n}</div>'
def cv_hang(ds): return f'<div style="display: flex; flex-wrap: wrap; gap: 14px;">{"".join(ds)}</div>'
P_ = lambda t: f'<p style="margin: 6px 0;">{t}</p>'
def cv_bang(dau, hang):
    return '<table style="border-collapse: collapse; width: 100%;"><thead><tr>' + "".join(f'<th scope="col" style="background-color: #{NAVY}; color: #ffffff; padding: 10px; text-align: left;">{E(x)}</th>' for x in dau) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f'<td style="border: 1px solid #cbd5e1; padding: 10px; vertical-align: top;">{c}</td>' for c in h) + "</tr>" for h in hang) + "</tbody></table>"


def trang_muc_tieu(b, link, dau_trang=""):
    m = b["muc_tieu"]; dau = lambda k: f'<p style="margin: 0 0 8px 0; font-size: 19px; color: #{MAU[k]};"><strong>{TEN[k]}</strong></p>'
    kd = lambda k: cv_the(MAU[k], dau(k) + "".join(P_(f"{the_ma([f'{k}{i}'])} {E(t)}") for i, t in enumerate(m[k], 1)), 320)
    u = cv_the(MAU["U"], dau("U") + P_("<strong>Generalization (khái quát hóa)</strong>") + f'<p style="margin: 6px 0 12px 0; background-color: #f5f3ff; padding: 10px 14px; border-radius: 4px;">{E(m["U"]["generalization"])}</p>'
               + cv_bang(["Mã", "Concept (khái niệm)", "Guiding question (câu hỏi dẫn dắt)"], [[the_ma([f"U{i}"]), f"<strong>{E(k['ten'])}</strong>", E(k["cau_hoi"])] for i, k in enumerate(m["U"]["khai_niem"], 1)]), 700)
    ch = []
    for i, c in enumerate(b["chang"], 1):
        n = f'<p style="margin: 0 0 8px 0; font-size: 18px; color: #{NAVY};"><strong>Chặng {i}. {E(c["ten"])}</strong></p>'
        for h in c["hoat_dong"]:
            l = link(h); ten = f'<a href="{E(l)}">{E(h["ten"])}</a>' if l else E(h["ten"])
            n += f'<p style="margin: 10px 0;"><strong>{ten}</strong><br>{E(h["mo_ta"])}<br>{the_ma(h["ma"])}</p>'
        ch.append(cv_the(NAVY, n, 380))
    return (dau_trang or cv_bia(b["cau_hoi_lon"], b["san_pham"])) + cv_h("Mục tiêu bài học") + cv_hang([kd("K"), kd("D"), u]) + cv_h("Bản đồ bài học") + P_("Đi lần lượt từng chặng. Mã màu cho biết hoạt động đó giúp bạn đạt mục tiêu nào.") + cv_hang(ch)


def the_kien_thuc(k, i):
    m = MAU[k["ma"][0][0]]; n = f'<h3 style="color: #{m}; margin: 0 0 8px 0;"><strong>{i}. {E(k["ten"])}</strong> {the_ma(k["ma"])}</h3>' + "".join(P_(f"<strong>{E(x['ten'])}:</strong> {x['html']}") for x in k.get("dinh_nghia", [])) + cv_ds(k["y"], False)
    if k.get("nhan_manh"): n += f'<p style="text-align: center; background-color: #f1f5f9; border-radius: 6px; padding: 10px; margin: 10px 0; font-size: 21px; color: #{m};"><strong>{E(k["nhan_manh"])}</strong></p>'
    if k.get("_png"): n += f'<p style="text-align: center;"><img src="$IMS-CC-FILEBASE$/{E(os.path.basename(k["_png"]))}" alt="{E(k["hinh"].get("mo_ta", k["ten"]))}" width="600" style="max-width: 100%;"></p>'
    v = k.get("vi_du_bang")
    if v: n += P_(f"<strong>{E(v['tieu_de'])}.</strong> {v['de']}") + cv_bang(v["cot"], [[str(c) for c in h] for h in v["dong"]]) + (P_("<strong>Kết luận:</strong> " + v["ket_luan"]) if v.get("ket_luan") else "")
    if k.get("vi_du"): n += P_("<strong>Ví dụ:</strong> " + E(k["vi_du"]))
    if k.get("loi_hay_gap"): n += '<div style="background-color: #FFFBEB; border-left: 4px solid #D97706; padding: 8px 16px; margin: 10px 0;">' + P_("<strong>Lỗi hay gặp</strong>") + cv_ds(k["loi_hay_gap"], False) + "</div>"
    return f'<div style="border: 1px solid #cbd5e1; border-left: 4px solid #{m}; border-radius: 6px; padding: 14px 18px; margin: 14px 0;">{n}</div>'


def trang_tom_tat(b, dau=""):
    return (dau or cv_bia("Tóm tắt: " + b["ten"], "Quên chỗ nào, mở lại chỗ đó.")) + "".join(the_kien_thuc(k, i) for i, k in enumerate(b["kien_thuc"], 1))


def cv_rubric(b):
    tc = b["bai_tap"]["tieu_chi"]; n = max(len(x["muc"]) for x in tc)
    return cv_bang(["Tiêu chí"] + [ten_muc(i, n) for i in range(n)], [[f"<strong>{E(x['ten'])}</strong><br>{the_ma(x['ma'])}"] + [f"<strong>{m['diem']} điểm.</strong> {E(m['mo_ta'])}" for m in x["muc"]] + [""] * (n - len(x["muc"])) for x in tc])


def yt_nhung(u, ten):
    m = re.search(r"(?:youtu\.be/|v=|embed/|shorts/)([\w-]{11})", u)
    if not m: return P_(f'<a href="{E(u)}">Mở video</a>')
    return f'<p><iframe src="https://www.youtube.com/embed/{m[1]}" title="{E(ten)}" width="800" height="450" allowfullscreen="allowfullscreen" style="max-width: 100%;"></iframe></p>' + P_(f'Không xem được? <a href="{E(u)}">Mở trên YouTube</a>.')


def trang_thao_luan(b, h, dau=""):
    n = dau + P_(the_ma(h["ma"]))
    if h.get("tinh_huong"): n += cv_hop("Tình huống", P_(E(h["tinh_huong"])))
    if h.get("cho_san"): n += cv_h("Cho sẵn") + cv_khoi(h["cho_san"])
    n += cv_h("Yêu cầu") + cv_ds(h["buoc"])
    if h.get("phan_viec"): n += P_("<strong>Phân việc:</strong> " + E(h["phan_viec"]))
    if h.get("ket_qua"): n += cv_h("Kết quả cần thấy") + cv_khoi(h["ket_qua"])
    if h.get("goi_y"): n += cv_hop("Gợi ý khi bí", cv_khoi(h["goi_y"]), "B45309", "FFFBEB")
    if h.get("mau_cau"): n += cv_h("Mẫu câu trả lời") + "".join(P_(E(x)) for x in h["mau_cau"])
    return n + cv_h("Cách nộp") + cv_ds(h.get("cach_nop") or ["Mỗi bạn bấm Reply, dán câu trả lời của nhóm và ghi tên các bạn trong nhóm.", "Đọc bài của một nhóm khác, viết một câu góp ý hoặc một câu hỏi.", "Bấm Next để sang phần tiếp theo."])


def trang_dap_an(b, h, dau=""):
    a = h["dap_an"]; a = a if isinstance(a, dict) else {"mau": a}; n = dau + P_("Đây là một cách làm. Bài của bạn khác mà vẫn đúng yêu cầu thì vẫn đúng.") + cv_h("Đáp án mẫu") + cv_khoi(a["mau"])
    if a.get("nhin_ky"): n += cv_h("Nhìn kỹ những chỗ này") + cv_ds(a["nhin_ky"], False)
    return n + cv_hop("So với bài của bạn", cv_ds(a.get("so_lai") or ["Tìm chỗ bài của bạn khác đáp án. Tự giải thích vì sao khác.", "Còn sai thì tự sửa trong bài của bạn. Đừng chép cả bài."], False))


def trang_chung_chi(b, h, dau=""):
    return (dau or cv_bia(h["ten"], h["mo_ta"])) + P_(the_ma(h["ma"])) + (cv_nut("Mở website của bài", h["link"]) if h.get("link") else "") + cv_ds(["Nhập đúng họ tên có dấu và lớp. Thông tin này in trên chứng chỉ.", "Học hết các chặng. Trả lời đúng câu hỏi thì chặng sau mở ra.", "Làm bài kiểm tra cuối: 10 câu, đúng từ 8 câu là đạt. Chưa đạt thì làm lại, mỗi lần một đề khác.", "Bấm Tải chứng chỉ, rồi nộp ảnh vào bài này."]) + (cv_hop("Dành cho bạn học nhanh", P_(E(h["nang_cao"])), "B45309", "FFFBEB") if h.get("nang_cao") else "")


def trang_chang(b, c, ten_vid, yt, link, dau):
    """Trang của một chặng: video, web, phiếu, kiến thức nằm chung, học sinh đi từ trên xuống."""
    n = dau
    for h in c["hoat_dong"]:
        L = h.get("link")
        if h["loai"] == "video":
            n += cv_h(h["ten"]) + P_(E(h["mo_ta"]) + " " + the_ma(h["ma"]))
            if L or yt: n += yt_nhung(L or yt, h["ten"])
            elif ten_vid: n += f'<p><video controls="controls" width="800" height="450" src="$IMS-CC-FILEBASE$/{E(ten_vid)}">Trình duyệt không phát được video.</video></p>' + P_(f'Không xem được? <a href="$IMS-CC-FILEBASE$/{E(ten_vid)}">Mở file video</a>.')
            if h.get("buoc"): n += cv_ds(h["buoc"])
            if not h.get("link") or h.get("link") == yt: n += cv_h("Các đoạn trong video") + "<ul>" + "".join(f"<li><strong>{E(x['tieu_de'])}</strong></li>" for x in (b.get("video") or [])[1:]) + "</ul>"
        elif h["loai"] in ("web", "phieu"):
            n += cv_h(h["ten"]) + P_(E(h["mo_ta"]) + " " + the_ma(h["ma"])) + (cv_nut(("Tải " if h["loai"] == "phieu" else "Mở ") + h["ten"], link(h)) if link(h) else "") + (cv_ds(h["buoc"]) if h.get("buoc") else "")
    for i in c.get("kien_thuc", []): n += the_kien_thuc(b["kien_thuc"][i - 1], i)
    if c.get("dan_do"): n += cv_hop("Trước khi sang phần sau", cv_khoi(c["dan_do"]))
    return n


def xml_rubric(b, ident):
    t = b["bai_tap"]; o = f'{XM}<rubrics {NS}><rubric identifier="{ident}"><read_only>false</read_only><title>{E("Rubric: " + t["ten"])}</title><reusable>false</reusable><public>false</public><points_possible>{float(t["diem"])}</points_possible><hide_score_total>false</hide_score_total><free_form_criterion_comments>false</free_form_criterion_comments><criteria>'
    for i, x in enumerate(t["tieu_chi"], 1):
        n = len(x["muc"]); o += f'<criterion><criterion_id>tc{i}</criterion_id><points>{float(x["diem"])}</points><description>{E(x["ten"])}</description><long_description>{E("Mục tiêu: " + ", ".join(x["ma"]))}</long_description><ratings>'
        o += "".join(f'<rating><description>{ten_muc(j, n)}</description><points>{float(m["diem"])}</points><criterion_id>tc{i}</criterion_id><long_description>{E(m["mo_ta"])}</long_description><id>tc{i}m{j}</id></rating>' for j, m in enumerate(x["muc"])) + "</ratings></criterion>"
    return o + "</criteria></rubric></rubrics>"


def trang_bai_tap(b, tep=(), dau=""):
    t = b["bai_tap"]; n = dau or cv_bia(t["ten"], t.get("phu", "Làm cá nhân."))
    if t.get("tinh_huong"): n += cv_hop("Tình huống", P_(E(t["tinh_huong"])))
    n += cv_h("Yêu cầu") + cv_ds(t["nhiem_vu"])
    if t.get("vi_du"): n += cv_h("Ví dụ") + cv_khoi(t["vi_du"])
    if t.get("muc_do"): n += cv_h("Chọn mức phù hợp") + cv_bang(["Mức", "Bạn làm gì"], [[f"<strong>{E(x['ten'])}</strong>", E(x["viec"])] for x in t["muc_do"]])
    if t.get("goi_y"): n += cv_hop("Gợi ý", cv_khoi(t["goi_y"]), "B45309", "FFFBEB")
    if t.get("tu_kiem"): n += cv_h("Tự kiểm tra trước khi nộp") + cv_khoi(t["tu_kiem"])
    if tep: n += cv_h("File cần dùng") + "<ul>" + "".join(f'<li><a href="$IMS-CC-FILEBASE$/{E(x)}">{E(c)}</a></li>' for x, c in tep) + "</ul>"
    return n + cv_h("Cách nộp") + cv_ds(t["cach_nop"]) + cv_h("Rubric") + cv_rubric(b)


NS = 'xmlns="http://canvas.instructure.com/xsd/cccv1p0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 https://canvas.instructure.com/xsd/cccv1p0.xsd"'
XM = '<?xml version="1.0" encoding="UTF-8"?>\n'


def qti(b, qid, ten, canvas):
    o = f'{XM}<questestinterop xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2"><assessment ident="{qid}" title="{E(ten)}"><section ident="root_section">'
    N = {k: [x for x in enumerate(b["quiz"], 1) if x[1].get("nhom") == k] for k in RUT}; rut = canvas and all(N[k] for k in RUT) and sum(map(len, N.values())) == len(b["quiz"]); cu = None
    for i, q in ([x for k in RUT for x in N[k]] if rut else enumerate(b["quiz"], 1)):
        if rut and q["nhom"] != cu:
            o += ("</section>" if cu else "") + f'<section ident="{qid}{q["nhom"]}" title="{TEN_NHOM[q["nhom"]]}"><selection_ordering><selection><selection_number>{min(RUT[q["nhom"]], len(N[q["nhom"]]))}</selection_number><selection_extension><points_per_item>1.0</points_per_item></selection_extension></selection></selection_ordering>'; cu = q["nhom"]
        if "so" in q:
            if canvas:
                v, e = float(q["so"]), float(q.get("sai_so", .01)); dk = f'<or><varequal respident="response1">{v}</varequal><and><vargte respident="response1">{v - e}</vargte><varlte respident="response1">{v + e}</varlte></and></or>'
                o += f'<item ident="{qid}q{i}" title="Câu {i} ({" ".join(q["ma"])})"><itemmetadata><qtimetadata><qtimetadatafield><fieldlabel>question_type</fieldlabel><fieldentry>numerical_question</fieldentry></qtimetadatafield><qtimetadatafield><fieldlabel>points_possible</fieldlabel><fieldentry>1.0</fieldentry></qtimetadatafield></qtimetadata></itemmetadata><presentation><material><mattext texttype="text/html">{E("<p>" + E(q["hoi"]) + " Nhập số, dùng dấu chấm cho phần thập phân (ví dụ 5.5).</p>")}</mattext></material><response_str ident="response1" rcardinality="Single"><render_fib fibtype="Decimal"><response_label ident="answer1"/></render_fib></response_str></presentation><resprocessing><outcomes><decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/></outcomes><respcondition continue="Yes"><conditionvar><other/></conditionvar><displayfeedback feedbacktype="Response" linkrefid="general_fb"/></respcondition><respcondition continue="No"><conditionvar>{dk}</conditionvar><setvar action="Set" varname="SCORE">100</setvar></respcondition></resprocessing><itemfeedback ident="general_fb"><flow_mat><material><mattext texttype="text/html">{E("<p>" + E(q["giai"]) + "</p>")}</mattext></material></flow_mat></itemfeedback></item>'
            continue
        lc = xao(b, i, q); d = 1000 + lc.index(q["dung"])
        mt = [("question_type", "multiple_choice_question"), ("points_possible", "1.0")] if canvas else [("cc_profile", "cc.multiple_choice.v0p1")]
        o += f'<item ident="{qid}q{i}" title="Câu {i} ({" ".join(q["ma"])})"><itemmetadata><qtimetadata>' + "".join(f"<qtimetadatafield><fieldlabel>{a}</fieldlabel><fieldentry>{v}</fieldentry></qtimetadatafield>" for a, v in mt)
        o += f'</qtimetadata></itemmetadata><presentation><material><mattext texttype="text/html">{E("<p>" + E(q["hoi"]) + "</p>")}</mattext></material><response_lid ident="response1" rcardinality="Single"><render_choice>'
        o += "".join(f'<response_label ident="{1000 + j}"><material><mattext texttype="text/plain">{E(t)}</mattext></material></response_label>' for j, t in enumerate(lc))
        o += f'</render_choice></response_lid></presentation><resprocessing><outcomes><decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/></outcomes><respcondition continue="Yes"><conditionvar><other/></conditionvar><displayfeedback feedbacktype="Response" linkrefid="general_fb"/></respcondition><respcondition continue="No"><conditionvar><varequal respident="response1">{d}</varequal></conditionvar><setvar action="Set" varname="SCORE">100</setvar></respcondition></resprocessing>'
        o += f'<itemfeedback ident="general_fb"><flow_mat><material><mattext texttype="text/html">{E("<p>" + E(q["giai"]) + "</p>")}</mattext></material></flow_mat></itemfeedback></item>'
    return o + ("</section>" if cu else "") + "</section></assessment></questestinterop>"


def canvas(b, f, tep_hs, tep_gv, tep_bt=(), vid=None, lk={}, tep_on=()):
    """Gói nhập Canvas. Mọi thứ ở trạng thái CHƯA CÔNG BỐ; tài liệu giáo viên bị khóa."""
    g = lambda k: "g" + hashlib.md5(f"{b['ma']}|{b['ten']}|{k}".encode()).hexdigest(); ma = b["ma"]
    slug = lambda t: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", khong_dau(t).lower())).strip("-")
    T_MT, T_TT = f"{ma}_Mục tiêu và bản đồ bài học", f"{ma}_Tóm tắt kiến thức"; T_BT, T_QZ = f"{ma}_Bài cá nhân: {b['bai_tap']['ten']}", f"{ma}_Quiz: {b['ten']}"
    def link(h):
        return {"tom_tat": f"$WIKI_REFERENCE$/pages/{slug(T_TT)}", "bai_tap": f"$CANVAS_OBJECT_REFERENCE$/assignments/{g('bt')}", "quiz": f"$CANVAS_OBJECT_REFERENCE$/quizzes/{g('qz')}", "phieu": f"$IMS-CC-FILEBASE$/{os.path.basename(tep_hs)}"}.get(h["loai"], h.get("link"))
    Z, R, M = {}, [], []
    def trang(k, ten, nd):
        p = f"wiki_content/{slug(ten)}.html"; Z[p] = f'<html><head><meta http-equiv="Content-Type" content="text/html; charset=utf-8"/><title>{E(ten)}</title><meta name="identifier" content="{g(k)}"/><meta name="editing_roles" content="teachers"/><meta name="workflow_state" content="unpublished"/></head><body>{nd}</body></html>'
        R.append(f'<resource identifier="{g(k)}" type="webcontent" href="{p}"><file href="{p}"/></resource>')
    HD = {id(h): (g(f"hd{i}{j}"), f"{ma}_{h['ten']}") for i, x in enumerate(b["chang"]) for j, h in enumerate(x["hoat_dong"])}; yt = lk.get("video"); vid = None if yt else vid; TV = os.path.basename(vid) if vid else None; RIENG = ("thao_luan", "bai_tap", "quiz", "chung_chi", "tom_tat"); link0 = link
    TC = {i: f"{ma}_Chặng {i}. {x['ten']}" for i, x in enumerate(b["chang"], 1) if any(h["loai"] not in RIENG for h in x["hoat_dong"]) or x.get("kien_thuc")}; cua = {id(h): i for i, x in enumerate(b["chang"], 1) for h in x["hoat_dong"]}
    def link(h):
        if h["loai"] == "thao_luan": return f"$CANVAS_OBJECT_REFERENCE$/discussion_topics/{HD[id(h)][0]}"
        if h["loai"] == "chung_chi": return f"$CANVAS_OBJECT_REFERENCE$/assignments/{HD[id(h)][0]}"
        return link0(h)
    # bản đồ học sinh thấy: hoạt động nằm trong trang chặng thì trỏ về trang chặng
    lk_map = lambda h: link(h) if h["loai"] in RIENG else f"$WIKI_REFERENCE$/pages/{slug(TC[cua[id(h)]])}"
    NAV, dn = [("mt", "Mục tiêu", f"$WIKI_REFERENCE$/pages/{slug(T_MT)}")], 0
    for i, x in enumerate(b["chang"], 1):
        if i in TC: NAV.append((f"c{i}", f"Chặng {i}", f"$WIKI_REFERENCE$/pages/{slug(TC[i])}"))
        for h in x["hoat_dong"]:
            if h["loai"] == "thao_luan": dn += 1; h["_so"] = dn
            if h["loai"] in RIENG: NAV.append((id(h), h.get("nhan") or {"thao_luan": f"Nhóm {dn}", "bai_tap": "Bài cá nhân", "quiz": "Quiz", "chung_chi": "Thử thách cuối", "tom_tat": "Tóm tắt"}[h["loai"]], link(h)))
    tren = f"{b.get('nhan', ma)} · {b['ten']}"; phut_ = lambda x: f"{x} phút" if x else ""
    dau = lambda key, tieu, chip=(), phu="": cv_bia(tieu, phu, tren, chip) + cv_nav(NAV, key)
    xem = [trang_muc_tieu(b, lk_map, dau("mt", b["cau_hoi_lon"], [b.get("thoi_luong", ""), f"{len(b['chang'])} chặng", f"Hạn nộp: {b['bai_tap']['han_chu']}" if b["bai_tap"].get("han_chu") else ""], b["san_pham"]))]; trang("mt", T_MT, xem[0])
    for i, x in enumerate(b["chang"], 1):
        if i in TC: n_ = trang_chang(b, x, TV, yt, link, dau(f"c{i}", x.get("y_chinh") or x["ten"], [phut_(x.get("phut")), x.get("hinh_thuc", "")])); trang(f"c{i}", TC[i], n_); xem.append(n_)
        for h in x["hoat_dong"]:
            if h["loai"] == "thao_luan":
                h["_nd"] = trang_thao_luan(b, h, dau(id(h), h.get("tieu_de") or h["mo_ta"], [phut_(h.get("phut")), h.get("nhom", "Nhóm 2–3 bạn"), "Mỗi bạn tự Reply"])); xem.append(h["_nd"])
                if h.get("dap_an"): n_ = trang_dap_an(b, h, dau(id(h), "So cách làm của bạn với đáp án mẫu", ["Nộp bài nhóm rồi mới mở"])); trang(f"da{h['_so']}", f"{ma}_Đáp án: {h['ten']}", n_); xem.append(n_)
            if h["loai"] == "chung_chi": h["_nd"] = trang_chung_chi(b, h, dau(id(h), h["mo_ta"], ["10 câu, đúng 8 là đạt", "Nộp ảnh chứng chỉ"])); xem.append(h["_nd"])
    t = b["bai_tap"]; h_bt = next((h for x in b["chang"] for h in x["hoat_dong"] if h["loai"] == "bai_tap"), None); h_tt = next((h for x in b["chang"] for h in x["hoat_dong"] if h["loai"] == "tom_tat"), None)
    nd_bt = trang_bai_tap(b, [(os.path.basename(x), y) for x, y in tep_bt], dau(id(h_bt), t["ten"], [t.get("phu", "Làm cá nhân"), f"{t['diem']} điểm", f"Hạn: {t['han_chu']}" if t.get("han_chu") else ""])); xem.append(nd_bt)
    n_ = trang_tom_tat(b, dau(id(h_tt), "Tóm tắt kiến thức", ["Quên chỗ nào, mở lại chỗ đó"])); trang("tt", T_TT, n_); xem.append(n_)
    LAR = "associatedcontent/imscc_xmlv1p1/learning-application-resource"; t = b["bai_tap"]; a = g("bt"); p = f"{a}/{slug(T_BT)}.html"
    Z[p] = f'<html><head><meta http-equiv="Content-Type" content="text/html; charset=utf-8"/><title>Assignment: {E(T_BT)}</title></head><body>{nd_bt}</body></html>'
    han = f"<due_at>{t['han']}</due_at>" if t.get("han") else "<due_at/>"
    Z[f"{a}/assignment_settings.xml"] = f'{XM}<assignment identifier="{a}" {NS}><title>{E(T_BT)}</title>{han}<workflow_state>unpublished</workflow_state><points_possible>{float(t["diem"])}</points_possible><grading_type>points</grading_type><submission_types>{t.get("kieu_nop", "online_upload")}</submission_types><rubric_identifierref>{g("rb")}</rubric_identifierref><rubric_use_for_grading>true</rubric_use_for_grading><rubric_hide_points>false</rubric_hide_points></assignment>'
    Z["course_settings/rubrics.xml"] = xml_rubric(b, g("rb"))
    R.append(f'<resource identifier="{a}" type="{LAR}" href="{p}"><file href="{p}"/><file href="{a}/assignment_settings.xml"/></resource>')
    for h in [h for c in b["chang"] for h in c["hoat_dong"]]:
        x, n = HD[id(h)]
        if h["loai"] == "thao_luan":
            Z[f"{x}.xml"] = f'{XM}<topic xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imsdt_v1p1"><title>{E(n)}</title><text texttype="text/html">{E(h["_nd"])}</text></topic>'
            Z[f"{x}m.xml"] = f'{XM}<topicMeta identifier="{x}m" {NS}><topic_id>{x}</topic_id><title>{E(n)}</title><position/><type>topic</type><discussion_type>threaded</discussion_type><has_group_category>false</has_group_category><workflow_state>unpublished</workflow_state><module_locked>false</module_locked><allow_rating>false</allow_rating><locked>false</locked></topicMeta>'
            R.append(f'<resource identifier="{x}" type="imsdt_xmlv1p1"><file href="{x}.xml"/><dependency identifierref="{x}m"/></resource>'); R.append(f'<resource identifier="{x}m" type="{LAR}" href="{x}m.xml"><file href="{x}m.xml"/></resource>')
        if h["loai"] == "chung_chi":
            p = f"{x}/{slug(n)}.html"; Z[p] = f'<html><head><meta http-equiv="Content-Type" content="text/html; charset=utf-8"/><title>Assignment: {E(n)}</title></head><body>{h["_nd"]}</body></html>'
            Z[f"{x}/assignment_settings.xml"] = f'{XM}<assignment identifier="{x}" {NS}><title>{E(n)}</title>{han}<workflow_state>unpublished</workflow_state><points_possible>{float(h.get("diem", 0))}</points_possible><grading_type>{"points" if h.get("diem") else "pass_fail"}</grading_type><allowed_extensions>png,jpg,jpeg,pdf</allowed_extensions><submission_types>online_upload</submission_types></assignment>'
            R.append(f'<resource identifier="{x}" type="{LAR}" href="{p}"><file href="{p}"/><file href="{x}/assignment_settings.xml"/></resource>')
    q, qm = g("qz"), g("qzmeta"); Z[f"{q}/assessment_qti.xml"] = qti(b, q, T_QZ, False); Z[f"non_cc_assessments/{q}.xml.qti"] = qti(b, q, T_QZ, True)
    Z[f"{q}/assessment_meta.xml"] = f'{XM}<quiz identifier="{q}" {NS}><title>{E(T_QZ)}</title><description>{E("<p>Được làm 2 lần, lấy điểm cao nhất.</p>")}</description><shuffle_answers>true</shuffle_answers><scoring_policy>keep_highest</scoring_policy><quiz_type>assignment</quiz_type><points_possible>{float(sum(RUT.values()) if all(q.get("nhom") for q in b["quiz"]) else len(b["quiz"]))}</points_possible><show_correct_answers>false</show_correct_answers><allowed_attempts>2</allowed_attempts><available>false</available></quiz>'
    R.append(f'<resource identifier="{q}" type="imsqti_xmlv1p2/imscc_xmlv1p1/assessment"><file href="{q}/assessment_qti.xml"/><dependency identifierref="{qm}"/></resource>')
    R.append(f'<resource identifier="{qm}" type="{LAR}" href="{q}/assessment_meta.xml"><file href="{q}/assessment_meta.xml"/><file href="non_cc_assessments/{q}.xml.qti"/></resource>')
    khoa = ""
    for p_, ẩn in [(tep_hs, False)] + [(x, False) for x, _ in tep_bt] + [(x, False) for x, _ in tep_on] + ([(vid, False)] if vid else []) + [(k["_png"], False) for k in b["kien_thuc"] if k.get("_png")] + [(x, True) for x in tep_gv]:
        n = os.path.basename(p_); Z["web_resources/" + n] = open(p_, "rb").read(); R.append(f'<resource identifier="{g(n)}" type="webcontent" href="web_resources/{n}"><file href="web_resources/{n}"/></resource>')
        if ẩn: khoa += f'<file identifier="{g(n)}"><locked>true</locked></file>'
    def muc(loai, ten, ref=None, url=None, thut=0, k=""):
        M.append((loai, ten, ref, url, thut, k or ten))
    muc("WikiPage", T_MT, g("mt"))
    for i, x in enumerate(b["chang"], 1):
        muc("ContextModuleSubHeader", f"Chặng {i}: {x['ten']}" + (f" ({x['phut']} phút)" if x.get("phut") else ""))
        if i in TC: muc("WikiPage", TC[i], g(f"c{i}"), thut=1)
        for h in x["hoat_dong"]:
            y = {"tom_tat": ("WikiPage", T_TT, g("tt")), "bai_tap": ("Assignment", T_BT, a), "quiz": ("Quizzes::Quiz", T_QZ, q), "phieu": ("Attachment", f"{ma}_{h['ten']}", g(os.path.basename(tep_hs))), "thao_luan": ("DiscussionTopic", HD[id(h)][1], HD[id(h)][0]), "chung_chi": ("Assignment", HD[id(h)][1], HD[id(h)][0])}.get(h["loai"])
            if y: muc(*y, thut=1)
            if h["loai"] == "thao_luan" and h.get("dap_an"): muc("WikiPage", f"{ma}_Đáp án: {h['ten']}", g(f"da{h['_so']}"), thut=2)
            if h["loai"] == "bai_tap":
                for y, c_ in tep_bt: muc("Attachment", f"{ma}_{c_}", g(os.path.basename(y)), thut=2)
            if h["loai"] in ("web", "video") and h.get("link"): muc("ExternalUrl", f"{ma}_{h['ten']}", g("url" + h["ten"]), h["link"], 2)
    if tep_on:
        muc("ContextModuleSubHeader", "Ôn lại sau giờ học")
        for y, c_ in tep_on: muc("Attachment", f"{ma}_{c_}", g(os.path.basename(y)), thut=1)
    muc("ContextModuleSubHeader", "Tài liệu giáo viên")
    for x in tep_gv: muc("Attachment", os.path.splitext(os.path.basename(x))[0].replace("_", " "), g(os.path.basename(x)), thut=1)
    it = "".join(f'<item identifier="{g("item" + str(i))}"><content_type>{l}</content_type><workflow_state>unpublished</workflow_state><title>{E(n)}</title>' + (f"<identifierref>{r}</identifierref>" if r else "") + (f"<url>{E(u)}</url>" if u else "") + f"<position>{i}</position><new_tab>{'true' if u else 'false'}</new_tab><indent>{th}</indent></item>" for i, (l, n, r, u, th, _) in enumerate(M, 1))
    ten = f"{ma} - {b['ten']}"
    Z["course_settings/module_meta.xml"] = f'{XM}<modules {NS}><module identifier="{g("mod")}"><title>{E(ten)}</title><workflow_state>unpublished</workflow_state><position>1</position><require_sequential_progress>false</require_sequential_progress><items>{it}</items></module></modules>'
    Z["course_settings/files_meta.xml"] = f"{XM}<fileMeta {NS}><files>{khoa}</files></fileMeta>"; Z["course_settings/canvas_export.txt"] = "Q: What did the panda say when he was forced out of his natural habitat?\nA: This is un-BEAR-able\n"
    cs = ["course_settings/canvas_export.txt", "course_settings/module_meta.xml", "course_settings/files_meta.xml", "course_settings/rubrics.xml"]
    R.insert(0, f'<resource identifier="{g("cs")}" type="{LAR}" href="{cs[0]}">' + "".join(f'<file href="{c}"/>' for c in cs) + "</resource>")
    for l, n, r, u, *_ in M:
        if u: Z[f"{r}.xml"] = f'{XM}<webLink xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imswl_v1p1"><title>{E(n)}</title><url href="{E(u)}"/></webLink>'; R.append(f'<resource identifier="{r}" type="imswl_xmlv1p1"><file href="{r}.xml"/></resource>')
    org = "".join(f'<item identifier="{g("item" + str(i))}"' + (f' identifierref="{r}"' if r else "") + f"><title>{E(n)}</title></item>" for i, (l, n, r, *_) in enumerate(M, 1))
    Z["imsmanifest.xml"] = f'{XM}<manifest identifier="{g("man")}" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1" xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource" xmlns:lomimscc="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><metadata><schema>IMS Common Cartridge</schema><schemaversion>1.1.0</schemaversion><lomimscc:lom><lomimscc:general><lomimscc:title><lomimscc:string>{E(ten)}</lomimscc:string></lomimscc:title></lomimscc:general></lomimscc:lom></metadata><organizations><organization identifier="org_1" structure="rooted-hierarchy"><item identifier="LearningModules"><item identifier="{g("mod")}"><title>{E(ten)}</title>{org}</item></item></organization></organizations><resources>{"".join(R)}</resources></manifest>'
    with zipfile.ZipFile(f, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in sorted(Z.items(), key=lambda x: x[0] != "imsmanifest.xml"): z.writestr(k, v)
    # bản xem thử, mở bằng trình duyệt trước khi nhập Canvas
    xem = "".join(f"<section>{x}</section>" for x in xem)
    open(os.path.splitext(f)[0] + "_xem_thu.html", "w", encoding="utf-8").write(f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>Xem thử Canvas</title><body style="font:16px/1.5 Lato,Segoe UI,Arial;margin:0;padding:20px"><style>section{{max-width:1040px;margin:0 auto 60px}}</style>{xem.replace("$IMS-CC-FILEBASE$/", "")}')
    return kiem_canvas(f), len(M)


def kiem_canvas(f):
    loi = []
    with zipfile.ZipFile(f) as z:
        ten = set(z.namelist())
        for n in ten:
            if n.endswith((".xml", ".qti")):
                try: minidom.parseString(z.read(n))
                except Exception as e: loi.append(f"Canvas: {n} sai cú pháp XML ({e}).")
        mf = z.read("imsmanifest.xml").decode(); ids = set(re.findall(r'<resource identifier="(\w+)"', mf))
        loi += [f"Canvas: thiếu file {h}." for h in re.findall(r'<file href="([^"]+)"', mf) if html.unescape(h) not in ten]
        loi += [f"Canvas: mã {r} không trỏ tới đâu." for r in re.findall(r'identifierref="?(\w+)', mf) if r not in ids]
        loi += [f"Canvas: mục module {r} không trỏ tới đâu." for r in re.findall(r"<identifierref>(\w+)<", z.read("course_settings/module_meta.xml").decode()) if r not in ids]
        for n in [n for n in ten if n.endswith(".html")]:
            loi += [f"Canvas: link hỏng tới {r}." for r in re.findall(r"_REFERENCE\$/(?:assignments|quizzes|discussion_topics)/(\w+)", z.read(n).decode()) if r not in ids]
            loi += [f"Canvas: link tới file không có {r}." for r in re.findall(r"IMS-CC-FILEBASE\$/([^\"]+)", z.read(n).decode()) if "web_resources/" + html.unescape(r) not in ten]
            loi += [f"Canvas: link hỏng tới trang {r}." for r in re.findall(r"WIKI_REFERENCE\$/pages/([\w-]+)", z.read(n).decode()) if f"wiki_content/{r}.html" not in ten]
        rb = set(re.findall(r'<rubric identifier="(\w+)"', z.read("course_settings/rubrics.xml").decode()))
        for n in [n for n in ten if n.endswith("assignment_settings.xml")]:
            if not set(re.findall(r"<rubric_identifierref>(\w+)<", z.read(n).decode())) <= rb: loi.append("Canvas: bài tập trỏ tới rubric không có.")
        if ">active<" in z.read("course_settings/module_meta.xml").decode(): loi.append("Canvas: có mục đang ở trạng thái công bố.")
    return loi


def khong_dau(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t.replace("đ", "d").replace("Đ", "D")) if not unicodedata.combining(c))


# ---------------------------------------------------------------- chạy
def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    b = json.load(open(a[0], encoding="utf-8")); ra = a[1] if len(a) > 1 else os.path.join(os.path.dirname(os.path.abspath(a[0])), "San_pham"); os.makedirs(ra, exist_ok=True)
    t0 = time.time(); bao = lambda t: print(f"[{time.time() - t0:5.1f}s] {t}", flush=True)
    lk = os.path.join(os.path.dirname(os.path.abspath(a[0])), "lien_ket.json"); lk = json.load(open(lk, encoding="utf-8")) if os.path.exists(lk) else {}
    for h in [h for c in b["chang"] for h in c["hoat_dong"]]:
        if h["loai"] in ("web", "video", "chung_chi") and not h.get("link"): h["link"] = lk.get("video" if h["loai"] == "video" else "web")
    loi, nhac = kiem_tra(b)
    for x in loi: print("LỖI:", x)
    if loi: print(f"\nDừng: {len(loi)} lỗi trong file bài dạy. Sửa xong chạy lại."); sys.exit(1)
    bao(f"Nội dung hợp lệ: {len(ma_muc_tieu(b))} mục tiêu, mục tiêu nào cũng có hoạt động và đánh giá")
    n = lambda x: os.path.join(ra, f"{b['ma']}_{x}")
    ly, vid = [], None
    if "--video" in sys.argv and b.get("video"):
        import dung_video; vid = n("Video.mp4"); dl, nguon = dung_video.dung(b, vid, os.path.dirname(os.path.abspath(a[0]))); db = dung_video.do_tieng(vid)
        bao(f"Video: {dl:.0f} giây, lời đọc: {nguon}, phụ đề .srt và .vtt")
        if "dự phòng" in nguon: ly.append("Video đang dùng giọng dự phòng, đọc tiếng Anh chưa chuẩn. Chạy doc_loi.py --cai một lần rồi dựng lại.")
        if db < -50 or nguon == "KHÔNG CÓ LỜI": ly.append("Video chưa có đủ lời đọc. Thử chạy lại khi mạng ổn, hoặc tự thu âm từng cảnh vào thư mục loi_doc (01.mp3, 02.mp3...).")
        if os.path.getsize(vid) > 150e6: nhac.append("Video nặng hơn 150 MB, nên đăng YouTube rồi điền link.")
    elif b.get("video"): nhac.append("Chưa dựng video. Thêm --video khi chạy.")
    if not vid and not lk.get("video"):
        for h in [h for c in b["chang"] for h in c["hoat_dong"]]:
            if h["loai"] == "video" and not h.get("link"): nhac.append(f"'{h['ten']}' chưa có trong Canvas vì chưa dựng video.")
    ve_hinh(b, os.path.dirname(os.path.abspath(a[0])), ra)
    giao_an(b, n("Giao_an.docx")); bao("Giáo án")
    import dung_slide, dung_web; goc = os.path.dirname(os.path.abspath(a[0]))
    with tempfile.TemporaryDirectory() as tam: so = dung_slide.dung(b, n("Slide.pptx"), goc, tam, vid, lambda i, q: xao(b, i, q))
    bao(f"Slide: {so} trang, chữ sửa được trong PowerPoint" + (", có chèn video" if vid else ""))
    phieu(b, n("Phieu_hoc_tap.docx"), False); phieu(b, n("Phieu_dap_an.docx"), True); bao("Phiếu học tập và đáp án")
    rubric(b, n("Rubric.docx")); bao_cao(b, n("Phieu_bao_cao.docx")); bao(f"Rubric {len(b['bai_tap']['tieu_chi'])} tiêu chí và phiếu báo cáo cho học sinh")
    if b.get("so_tay"): so_tay(b, n("So_tay.docx")); bao(f"Sổ tay: {len(b['so_tay']['phan'])} phần")
    bao(f"Kahoot: {kahoot(b, n('Kahoot.xlsx'))} câu"); shutil.rmtree(os.path.join(ra, "Web"), ignore_errors=True)
    cw, qw = dung_web.dung(b, os.path.join(ra, "Web"), goc, vid, lk.get("video")); bao(f"Website: {cw} chặng, {qw} câu hỏi, chứng chỉ có mã đối chiếu")
    if "--pdf" in sys.argv:
        can = [n(x) for x in ("Giao_an.docx", "Slide.pptx", "Phieu_hoc_tap.docx", "Phieu_dap_an.docx", "Rubric.docx", "Phieu_bao_cao.docx", *(["So_tay.docx"] if b.get("so_tay") else []))]; xong = xuat_pdf(can); bao(f"PDF: {len(xong)}/{len(can)} file")
        if len(xong) < len(can): nhac.append("Chưa xuất đủ PDF. Cần LibreOffice hoặc Word và PowerPoint trên máy.")
    tep = lambda x: n(x[:-5] + ".pdf") if os.path.exists(n(x[:-5] + ".pdf")) else n(x)
    lc, m = canvas(b, n("Canvas.imscc"), n("Phieu_hoc_tap.docx"), [n("Giao_an.docx"), n("Slide.pptx"), n("Phieu_dap_an.docx"), n("Kahoot.xlsx")], [(n("Phieu_bao_cao.docx"), "Phiếu báo cáo (file Word để điền)"), (n("Rubric.docx"), "Rubric")] + ([(tep("So_tay.docx"), "Sổ tay")] if b.get("so_tay") else []), vid, lk, [(n("Slide.pdf"), "Slide cho học sinh (có đáp án tự kiểm tra)")] if os.path.exists(n("Slide.pdf")) else []); lc = ly + lc
    bao(f"Gói Canvas: {m} mục, có rubric chấm điểm, tất cả chưa công bố")
    bc = [f"# Kiểm tra {b['ma']}: {b['ten']}", "", f"- Lỗi: {len(lc)}", f"- Nhắc: {len(nhac)}", ""] + [f"- LỖI: {x}" for x in lc] + [f"- Nhắc: {x}" for x in nhac]
    bc += ["", "## Giáo viên cần tự duyệt", "", "- [ ] Kiến thức đúng và vừa sức lớp mình", "- [ ] Generalization đúng ý mình muốn học sinh hiểu", "- [ ] Rubric: đọc từng mức, chấm thử một bài", "- [ ] Tự làm quiz một lượt, đáp án đúng", "- [ ] Nghe hết video, lời đọc đúng thuật ngữ", "- [ ] Mở website trên điện thoại và máy tính", "- [ ] Nhập Canvas vào khóa thử, xem bằng View as Student, rồi mới Publish"]
    open(n("Bao_cao_kiem_tra.md"), "w", encoding="utf-8").write("\n".join(bc) + "\n")
    for x in lc: print("LỖI:", x)
    for x in nhac: print("Nhắc:", x)
    bao(f"Xong: {len(lc)} lỗi, {len(nhac)} nhắc → {ra}"); sys.exit(1 if lc else 0)


if __name__ == "__main__":
    sys.path.insert(0, HT); main()
