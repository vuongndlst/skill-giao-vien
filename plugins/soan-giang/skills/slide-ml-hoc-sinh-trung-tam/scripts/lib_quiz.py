# -*- coding: utf-8 -*-
"""Quiz Canvas (.docx, cu phap QTI text) va Kahoot (.xlsx) cho chuong trinh v2.

GIAM TAI v2: moi de rut 12 cau (3 nhom x 4 cau), 0,25 diem/cau = 3,0 diem.

Quy tac do dai — KHONG DAT THI KHONG GHI FILE:
  - trong mot cau, dap an dai nhat tru ngan nhat <= 22 ky tu
  - dap an dung khong dai hon phuong an nhieu dai nhat qua 8 ky tu
  -> sua bang cach KEO DAI phuong an nhieu, khong rut ngan dap an dung.

Tieu de va mo ta quiz tu sinh — NGAN (thay sua Bai 5, 28/09/2026):
  quiz title: Quiz Bai N — <ten bai>
  quiz description: Bai kiem tra su hieu biet cua con ve <ten bai> trong <linh vuc>   (khoa_hoc.json "linh_vuc")

CAU HOI DOC LAP VOI DU LIEU BAI HOC (thay yeu cau 28/09/2026): quiz Canvas va Kahoot KHONG hoi ve du lieu, con so, vi du,
hoat dong rieng cua bai ma hoc sinh phai nho moi tra loi duoc (bang khoi 10, "trong bai", "tren web", notebook, "240 ban"...).
Cau chu tu dat tinh huong va du lieu MOI. ClassPoint thi duoc gan voi du lieu bai. Vi pham -> khong ghi file.
CAU CO HINH van giu (thay chot lai cung ngay): hinh minh hoa khai niem, hoi y nghia truc / ky hieu, doc bieu do de suy
luan — mien tra loi duoc CHI tu hinh + cau hoi. Bo cau hoi vun ve con so ket qua cua bai. Cau "Nhin hinh..." phai co img.
File thay sua tay (docx, xlsx) duoc sao luu vao _Backup/Sua tay truoc khi ghi de (nhu slide).

CHUAN 3 (thay chot 05/10/2026, khoa ML — goi viet_quiz(..., chuan=3) / viet_kahoot(..., chuan=3)):
  Canvas: rut 25 cau x 0,4 = 10 diem (bai kiem tra giu cau truc rieng); ngan hang ~60-70 cau, 7 nhom.
    - moi cau >= 60 ky tu (khong tinh code / dong 'Nhap so...'), co boi canh + du kien + cau hoi ro
    - MOI cau co loi giai giai= (>= 30 ky tu), hien sau khi nop
    - cau co hinh / code: KHONG mo dau "Nhin hinh:" tron — phai mo ta hinh "... bên dưới ..." (>= 80 ky tu)
    - code >= 2 dong: truong code= -> anh code co so dong (Pygments), CHAY THAT: ra= (output mong doi) hoac
      loi= (ten loi mong doi); code mot dong viet don "if ...: ... else: ..." trong <code> bi chan (sai cu phap)
  Kahoot: dung 18-20 cau, sap de -> kho; cau 60-120 ky tu, dap an <= 75 ky tu (mau Kahoot moi 120/75).
"""
import hashlib
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

from docx import Document
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SK = os.environ.get("LSTS_QUIZ_TEMPLATE_DIR") or os.path.join(
    os.path.expanduser("~"), ".codex", "plugins", "cache", "claude-cowork",
    "anthropic-skills", "1.0.0", "skills", "ict-teacher-dinh-thien-ly")
NUM, LV_CAU, LV_DAP = 1, 0, 1

# Dau hieu cau hoi dua vao bai hoc (khong duoc co trong quiz Canvas / Kahoot)
GAN_BAI = [r"trong bài(?! toán)", r"của bài(?! toán)", r"theo bài(?! toán)", r"bài học", r"ở bài(?! toán)", r"trên web", r"ở web", r"notebook", r"\bô \d",
           r"thử thách",
           r"khối 10", r"cả khối", r"bảng khối", r"khoi10", r"dữ liệu mô phỏng của", r"phần tự thử", r"chặng",
           r"máy của thầy", r"trong lớp mình"]


def _kiem_doc_lap(cac_cau):
    """cac_cau: [(nhan, text)]. Tra ve so loi (cau gan voi bai hoc)."""
    loi = 0
    for nhan, q in cac_cau:
        m = re.search("|".join(GAN_BAI), q, re.I)
        if m:
            print("%s: cau gan voi bai hoc (%r) — viet lai bang tinh huong moi: %s" % (nhan, m.group(0), q[:90]))
            loi += 1
    return loi


GHI_SO = " Nhập số, dùng DẤU CHẤM cho phần thập phân (ví dụ 5.5)."


def _chu(q):
    """Phan chu cua cau hoi: bo the HTML va dong nhac nhap so."""
    return re.sub(r"<[^>]+>", "", q).replace(GHI_SO.strip(), "").strip()


def ten_anh_code(code):
    return "Quiz/code_" + hashlib.md5(code.encode("utf-8")).hexdigest()[:10]


def anh_code(code, out, co=30):
    """Anh khung code Python nen sang, co so dong, to mau theo Pygments (cau doc code cua quiz Canvas)."""
    from PIL import Image, ImageDraw, ImageFont
    from pygments.lexers import PythonLexer
    from pygments.token import Token
    MAU = [(Token.Comment, "#64748B"), (Token.Literal.String, "#B45309"), (Token.Literal.Number, "#0F766E"),
           (Token.Keyword, "#7C3AED"), (Token.Operator.Word, "#7C3AED"), (Token.Name.Builtin, "#1D4ED8"),
           (Token.Name.Function, "#1D4ED8")]
    fc = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", co)
    dong = code.rstrip("\n").split("\n")
    lh = int(co * 1.55)
    w = max(int(fc.getlength(l)) for l in dong) + 120
    h = len(dong) * lh + 40
    im = Image.new("RGB", (max(w, 520), h), "white")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([1, 1, im.width - 2, h - 2], radius=14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.rectangle([2, 14, 64, h - 14], fill="#EEF2F7")
    for i in range(len(dong)):
        d.text((54, 20 + i * lh), str(i + 1), font=fc, fill="#94A3B8", anchor="ra")
    x, y = 84, 20
    for tok, val in PythonLexer(stripnl=False, ensurenl=False).get_tokens(code.rstrip("\n")):
        mau = next((m for t, m in MAU if tok in t), "#0F172A")
        for k, phan in enumerate(val.split("\n")):
            if k:
                x, y = 84, y + lh
            if phan:
                d.text((x, y), phan, font=fc, fill=mau)
                x += fc.getlength(phan)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    im.save(out)
    return im.width


def chay_code(code, timeout=180):
    """Chay that doan code Python -> (stdout, ten loi hoac None)."""
    with tempfile.TemporaryDirectory() as tm:
        f = os.path.join(tm, "q.py")
        open(f, "w", encoding="utf-8").write(code)
        env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg", PYTHONWARNINGS="ignore")
        r = subprocess.run([sys.executable, f], cwd=tm, capture_output=True, text=True, encoding="utf-8",
                           timeout=timeout, env=env)
    loi = None
    if r.returncode:
        loi = "Loi"
        for l in reversed(r.stderr.strip().split("\n")):     # thong bao loi co the dai nhieu dong (sklearn, pandas)
            m = re.match(r"([A-Za-z_][\w.]*(?:Error|Exception|Interrupt|Exit))(:|$)", l)
            if m:
                loi = m.group(1).split(".")[-1]
                break
    return r.stdout, loi


def _kiem_code(nhom, assets):
    """Ve anh + chay that moi cau co code=. Tra ve so loi."""
    loi = 0
    for ten, ds, _pk in nhom:
        for c in ds:
            if "code" not in c:
                continue
            anh_code(c["code"], os.path.join(assets, ten_anh_code(c["code"]) + ".png"))
            if c.get("chay", True) is False:
                continue
            ra, err = chay_code(c["code"])
            if "loi" in c:
                if err != c["loi"]:
                    print("%s: code phai bao %s nhung ra %s: %s" % (ten[:14], c["loi"], err, c["q"][:60]))
                    loi += 1
            elif err:
                print("%s: code bi loi %s: %s" % (ten[:14], err, c["q"][:60]))
                loi += 1
            elif "ra" not in c:
                print("%s: cau code thieu ra= (output mong doi): %s" % (ten[:14], c["q"][:60]))
                loi += 1
            elif ra.rstrip() != str(c["ra"]).rstrip():
                print("%s: output that %r khac ra=%r: %s" % (ten[:14], ra.rstrip()[:80], str(c["ra"])[:80], c["q"][:50]))
                loi += 1
    return loi


def _kiem_chuan3(nhom, diem, hien_dap_an):
    loi = 0
    for ten, ds, _pk in nhom:
        for i, c in enumerate(ds, 1):
            s = _chu(c["q"])
            nhan = "%s#%d" % (ten[:16], i)
            tat_ca = " ".join([s, c.get("giai", ""), c.get("d", "")] + list(c.get("s", [])) + list(c.get("dung_ds", []))
                              + list(c.get("sai_ds", [])))
            if re.search(r"\bem\b", tat_ca):
                print("%s: con chu 'em' (khoa goi hoc sinh la 'con'): %s" % (nhan, s[:60])); loi += 1
            if len(s) < 60:
                print("%s: cau cut (%d ky tu < 60): %s" % (nhan, len(s), s)); loi += 1
            if len(c.get("giai", "")) < 30:
                print("%s: thieu loi giai >= 30 ky tu: %s" % (nhan, s[:60])); loi += 1
            if c.get("img") or c.get("code"):
                if re.match(r"Nhìn (hình|biểu đồ|bảng|sơ đồ|đoạn code)\s*:", s) or "bên dưới" not in s or len(s) < 80:
                    print("%s: cau co hinh/code phai mo ta '... bên dưới ...' (>= 80 ky tu): %s" % (nhan, s[:70])); loi += 1
            for cs in re.findall(r"<code>(.*?)</code>", c["q"]):
                if re.search(r"\b(for|if|while|def|else|elif)\b[^:]*:\s*\S", cs):
                    print("%s: code nhieu lenh viet don mot dong (sai cu phap) — dung code=: %s" % (nhan, cs)); loi += 1
    if hien_dap_an:
        tong = sum(pk for _t, _d, pk in nhom) * diem
        if abs(tong - 10) > 1e-9 or sum(pk for _t, _d, pk in nhom) != 25:
            print("Chuan 3: quiz bai phai rut 25 cau x 0,4 = 10 diem (dang %g diem)" % tong); loi += 1
    return loi


def _bao_ve(thu_muc, out):
    import lib_slide
    lib_slide.BAI_DIR = thu_muc
    lib_slide.bao_ve_sua_tay(out)


def _ghi_dau(thu_muc, out):
    import lib_slide
    lib_slide.BAI_DIR = thu_muc
    lib_slide._ghi_dau(out)


def _kiem_do_dai(nhom, assets):
    loi = 0
    for ten, ds, _pick in nhom:
        for i, c in enumerate(ds, 1):
            if "dung" in c or "so" in c:
                continue
            if "dung_ds" in c:
                pa = list(c["dung_ds"]) + list(c["sai_ds"])
                if not (4 <= len(pa) <= 6 and len(set(pa)) == len(pa) and len(c["dung_ds"]) >= 2):
                    print("%s#%d: cau nhieu dap an can 4-6 phuong an, >= 2 dung" % (ten[:14], i))
                    loi += 1
                if "Chọn %d" % len(c["dung_ds"]) not in c["q"]:
                    print("%s#%d: de phai ghi 'Chọn %d ...'" % (ten[:14], i, len(c["dung_ds"])))
                    loi += 1
                continue
            pa = [c["d"]] + list(c["s"])
            if len(pa) != 4 or len(set(pa)) != 4:
                print("%s#%d: can dung 4 phuong an khac nhau" % (ten[:14], i))
                loi += 1
                continue
            khoang = max(map(len, pa)) - min(map(len, pa))
            du, ms = len(c["d"]), max(len(a) for a in c["s"])
            if khoang > 22:
                print("%s#%d: chenh lech do dai %d (>22): %s" % (ten[:14], i, khoang, c["q"][:50]))
                for a in pa:
                    print("      %2d  %s" % (len(a), a))
                loi += 1
            if du - ms > 8:
                print("%s#%d: dap an dung dai hon %d (>8): %s" % (ten[:14], i, du - ms, c["q"][:50]))
                loi += 1
            if c.get("img") and not os.path.exists(os.path.join(assets, c["img"] + ".png")):
                print("%s#%d: khong tim thay anh %s" % (ten[:14], i, c["img"]))
                loi += 1
    return loi


def viet_quiz(thu_muc, ten_file, nhan_bai, ten_bai, nhom, seed=2026, diem=0.25,
              mo_ta_them="", hien_dap_an=True, chuan=2):
    # hien_dap_an=False cho bai KIEM TRA (KTTX, giua ky...): hoc sinh khong thay dap an sau khi nop
    """nhom = [(tieu de nhom, [cau...], pick), ...]. Cau Dung/Sai: dict(q=, dung=True/False).
    Cau doc code: them code="..." (anh tu ve) + ra="output" hoac loi="NameError"."""
    assets = os.path.join(thu_muc, "Assets")
    loi = _kiem_do_dai(nhom, assets)
    loi += _kiem_code(nhom, assets)
    dung = {os.path.basename(ten_anh_code(c["code"])) + ".png" for _t, ds, _p in nhom for c in ds if "code" in c}
    tm = os.path.join(assets, "Quiz")
    for f in (os.listdir(tm) if os.path.isdir(tm) else []):
        if f.startswith("code_") and f not in dung:      # anh code cu (code da sua) — xoa cho gon
            os.remove(os.path.join(tm, f))
    if chuan >= 3:
        loi += _kiem_chuan3(nhom, diem, hien_dap_an)
    loi += _kiem_doc_lap([(ten[:14], c["q"] + " " + c.get("d", "")) for ten, ds, _pk in nhom for c in ds])
    for ten, ds, _pk in nhom:
        for c in ds:
            if re.search(r"nhìn (hình|biểu đồ|bảng|sơ đồ|đồ thị)", c["q"], re.I) and not c.get("img"):
                print("%s: cau 'Nhin hinh' ma khong kem hinh: %s" % (ten[:14], c["q"][:70]))
                loi += 1
    assert loi == 0, "Con %d loi trong ngan hang cau hoi — chua ghi file" % loi

    doc = Document(os.path.join(SK, "assets", "mau_canvas_quiz.docx"))
    body = doc.element.body
    for el in list(body):
        if el.tag != qn("w:sectPr"):
            body.remove(el)
    num_el = doc.part.numbering_part.element
    aid = next(n.find(qn("w:abstractNumId")).get(qn("w:val"))
               for n in num_el.findall(qn("w:num")) if n.get(qn("w:numId")) == str(NUM))
    for an in num_el.findall(qn("w:abstractNum")):
        if an.get(qn("w:abstractNumId")) == aid:
            for lvl in an.findall(qn("w:lvl")):
                if lvl.get(qn("w:ilvl")) == str(LV_DAP):
                    lvl.find(qn("w:numFmt")).set(qn("w:val"), "upperLetter")
                    lvl.find(qn("w:lvlText")).set(qn("w:val"), "%2)")

    def _p(text=""):
        p = doc.add_paragraph(style="Normal")
        p.paragraph_format.space_after = Pt(2)
        if text:
            p.add_run(text)

    def _list(text, ilvl):
        p = doc.add_paragraph(style="List Paragraph")
        p.paragraph_format.space_after = Pt(1)
        pPr = p._p.get_or_add_pPr()
        numPr = OxmlElement("w:numPr")
        e = OxmlElement("w:ilvl"); e.set(qn("w:val"), str(ilvl)); numPr.append(e)
        e = OxmlElement("w:numId"); e.set(qn("w:val"), str(NUM)); numPr.append(e)
        pPr.append(numPr)
        p.add_run(text)

    def _hinh(ten, rong=4.8):
        p = doc.add_paragraph(style="Normal")
        p.paragraph_format.space_after = Pt(2)
        p.add_run().add_picture(os.path.join(assets, ten + ".png"), width=Inches(rong))

    def _code(code):
        from PIL import Image
        ten = ten_anh_code(code)
        w = Image.open(os.path.join(assets, ten + ".png")).width
        _hinh(ten, min(6.0, w / 190.0))       # co chu code ~ 11pt du anh dai hay ngan

    tong = sum(len(ds) for _t, ds, _p2 in nhom)
    rut = sum(pk for _t, _d, pk in nhom)
    co_hinh = sum(1 for _t, ds, _p2 in nhom for c in ds if c.get("img"))
    _p("quiz title: Quiz %s — %s" % (nhan_bai, ten_bai))
    _p()
    from khoa_hoc import K as KHOA
    _p("quiz description: Bài kiểm tra sự hiểu biết của con về %s trong %s"
       % (ten_bai, KHOA.get("linh_vuc", "Machine Learning")))
    _p()
    for dong in ["shuffle answers: true", "show correct answers: %s" % ("true" if hien_dap_an else "false"),
                 "one question at a time: true"]:
        _p(dong)
        _p()
    random.seed(seed + sum(map(ord, ten_file)))   # moi bai mot kieu xao
    for ten, ds, pick in nhom:
        assert pick <= len(ds), "Nhom %s rut %d > %d cau" % (ten, pick, len(ds))
        _p("GROUP"); _p()
        _p("Group title: %s — %s" % (nhan_bai, ten)); _p()
        _p("pick: %d" % pick); _p()
        _p("points per question: %g" % diem); _p()
        for c in ds:
            _list(c["q"], LV_CAU)
            if c.get("code"):
                _code(c["code"])
            if c.get("img"):
                _hinh(c["img"])
            if c.get("giai") and hien_dap_an:      # de kiem tra (an dap an): khong ghi loi giai — tranh lo dap an
                _p("... " + c["giai"])
            if "dung_ds" in c:
                for a in c["dung_ds"]:
                    _p("[*] " + a)
                sai = list(c["sai_ds"])
                random.shuffle(sai)
                for a in sai:
                    _p("[] " + a)
            elif "so" in c:
                _p("= %s +- %s" % (repr(c["so"]), repr(c.get("sai_so", 0.01))))
            elif "dung" in c:
                _list(("!" if c["dung"] else "") + "Đúng", LV_DAP)
                _list(("" if c["dung"] else "!") + "Sai", LV_DAP)
            else:
                pa = ["!" + c["d"]] + list(c["s"])
                random.shuffle(pa)
                for a in pa:
                    _list(a, LV_DAP)
            _p()
        _p("END_GROUP"); _p()
    out = os.path.join(thu_muc, ten_file)
    _bao_ve(thu_muc, out)
    doc.save(out)
    _ghi_dau(thu_muc, out)

    # ---------------- kiem tra file da ghi
    ps = Document(out).paragraphs

    def numinfo(p):
        pPr = p._p.find(qn("w:pPr"))
        n = None if pPr is None else pPr.find(qn("w:numPr"))
        if n is None:
            return None
        return (n.find(qn("w:numId")).get(qn("w:val")), n.find(qn("w:ilvl")).get(qn("w:val")))

    def co_anh(p):
        return bool(p._p.findall(".//" + qn("a:blip")))

    loi = 0
    for i, p in enumerate(ps):
        if co_anh(p) and ((numinfo(ps[i - 1]) != ("1", "0") and not co_anh(ps[i - 1])) or numinfo(p) is not None):
            loi += 1
    n_cau = sum(1 for p in ps if numinfo(p) == ("1", "0"))
    n_dung, dang = 0, False
    for p in ps:
        if numinfo(p) == ("1", "0"):
            dang = True
        elif dang and ((numinfo(p) == ("1", "1") and p.text.startswith("!"))
                       or p.text.startswith("[*] ") or p.text.startswith("= ")):
            n_dung += 1
            dang = False
    n_anh = sum(1 for p in ps if co_anh(p))
    n_g = sum(1 for p in ps if p.text.strip() == "GROUP")
    n_e = sum(1 for p in ps if p.text.strip() == "END_GROUP")
    em = sum(len(re.findall(r"\bem\b", p.text)) for p in ps)
    print("Quiz: %d cau | %d dau ! | %d anh | loi vi tri anh %d | %d GROUP -> rut %d cau "
          "= %.2f diem | 'em': %d" % (n_cau, n_dung, n_anh, loi, n_g, rut, rut * diem, em))
    assert n_cau == n_dung == tong and loi == 0 and n_g == n_e == len(nhom) and em == 0
    return dict(tong=tong, anh=[c["img"] for _t, ds, _p2 in nhom for c in ds if c.get("img")])


def viet_kahoot(thu_muc, ten_file, cau_hoi, seed=2026, chuan=2):
    """cau_hoi = [(cau, [dung, nhieu1, nhieu2, nhieu3], giay), ...] — dap an dung dat DAU.
    chuan=3: 18-20 cau, cau 60-120 ky tu, dap an <= 75 (mau Kahoot moi); chuan 2: 50-95 / 60."""
    import openpyxl
    q_min, q_max, a_max = (60, 120, 75) if chuan >= 3 else (50, 95, 60)
    loi = 0
    if chuan >= 3 and not 18 <= len(cau_hoi) <= 20:
        print("Kahoot can 18-20 cau (dang %d)" % len(cau_hoi)); loi += 1
    for i, (q, ans, t) in enumerate(cau_hoi, 1):
        if len(q) > q_max:
            print("K%d: cau hoi %d ky tu (>%d): %s" % (i, len(q), q_max, q)); loi += 1
        if len(q) < q_min:   # thay 28/09/2026: cau Kahoot phai co boi canh cu the, tuong minh — khong cut ngun
            print("K%d: cau hoi qua cut (%d ky tu < %d) — dat boi canh cu the: %s" % (i, len(q), q_min, q)); loi += 1
        if chuan >= 3 and len(q) > 90 and t < 20:
            print("K%d: cau dai %d ky tu can >= 20 giay" % (i, len(q))); loi += 1
        for a in ans:
            if len(a) > a_max:
                print("K%d: dap an %d ky tu (>%d): %s" % (i, len(a), a_max, a)); loi += 1
        if t not in (5, 10, 20, 30, 60, 90, 120):
            print("K%d: time limit sai" % i); loi += 1
        if len(ans) != 4 or len(set(ans)) != 4:
            print("K%d: can 4 dap an khac nhau" % i); loi += 1
            continue
        if max(map(len, ans)) - min(map(len, ans)) > 22:
            print("K%d: chenh do dai >22: %s" % (i, ans)); loi += 1
        if len(ans[0]) - max(len(a) for a in ans[1:]) > 8:
            print("K%d: dap an dung qua dai" % i); loi += 1
    loi += _kiem_doc_lap([("K%d" % (i + 1), q) for i, (q, _a, _t) in enumerate(cau_hoi)])
    assert loi == 0, "Con %d loi Kahoot — chua ghi file" % loi
    goc = seed + sum(map(ord, ten_file))           # moi bai mot kieu xao
    tran = -(-len(cau_hoi) // 4) + 1               # khong vi tri nao qua ceil(n/4)+1 dap an dung (vd 10 cau -> <= 4)
    for them in range(500):                        # xao lai toi khi ca 4 vi tri deu co dap an dung, khong don mot cho
        random.seed(goc + them)
        xao = []
        for q, ans, t in cau_hoi:
            moi = ans[:]
            random.shuffle(moi)
            xao.append((q, moi, moi.index(ans[0]) + 1, t))
        dem = [sum(1 for x in xao if x[2] == k) for k in (1, 2, 3, 4)]
        if min(dem) >= 1 and max(dem) <= tran:
            break
    out = os.path.join(thu_muc, ten_file)
    _bao_ve(thu_muc, out)
    shutil.copy(os.path.join(SK, "assets", "mau_kahoot_quiz.xlsx"), out)
    wb = openpyxl.load_workbook(out)
    ws = wb["Sheet1"]
    for i, (q, ans, dung, t) in enumerate(xao):
        r = 9 + i
        ws.cell(row=r, column=1, value=i + 1)
        ws.cell(row=r, column=2, value=q)
        for j, a in enumerate(ans):
            ws.cell(row=r, column=3 + j, value=a)
        ws.cell(row=r, column=7, value=t)
        ws.cell(row=r, column=8, value=str(dung))
    for r in range(9 + len(xao), 60):
        for c in range(1, 9):
            ws.cell(row=r, column=c).value = None
    if chuan >= 3:      # mau Kahoot moi: cau 120, dap an 75 ky tu — sua chu huong dan + to do khi vuot
        from openpyxl.formatting.rule import FormulaRule
        from openpyxl.formatting.formatting import ConditionalFormattingList
        from openpyxl.styles import Font
        ws["B4"] = ("Remember: questions have a limit of 120 characters and answers can have 75 characters max. "
                    "Text will turn red in Excel or Google Docs if you exceed this limit. If several answers are "
                    "correct, separate them with a comma.")
        ws["B8"] = "Question - max 120 characters"
        for c in "CDEF":
            ws[c + "8"] = "Answer %d - max 75 characters" % (ord(c) - 66)
        ws.conditional_formatting = ConditionalFormattingList()
        do = Font(color="FFFF0000")
        ws.conditional_formatting.add("B9:B1001", FormulaRule(formula=["LEN(B9)>120"], font=do))
        ws.conditional_formatting.add("C9:F1001", FormulaRule(formula=["LEN(C9)>75"], font=do))
    wb.save(out)
    _ghi_dau(thu_muc, out)
    vt = {k: sum(1 for x in xao if x[2] == k) for k in (1, 2, 3, 4)}
    print("Kahoot: %d cau | vi tri dap an %s" % (len(xao), vt))
    assert min(vt.values()) >= 1
    return vt
