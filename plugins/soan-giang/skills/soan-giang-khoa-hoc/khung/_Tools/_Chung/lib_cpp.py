# -*- coding: utf-8 -*-
"""Thư viện riêng khoá C++ (khối 8) — MỌI kết quả chạy đều lấy từ g++ chạy thật trên máy thầy.

  chay(code, vao)          -> biên dịch (g++ -std=c++17) + chạy với dữ liệu vào -> {ok, loi, ra}
  loi_bien_dich(code)      -> thông báo lỗi thật của g++ (rút gọn còn dòng "error:"), dùng cho bảng "lỗi hay gặp"
  vet(code, vao)           -> dữ liệu khối web chay_tung_dong: gdb chạy từng dòng, ghi biến + màn hình (có dòng con gõ)
  ThuThach(...)            -> một bài OnlineGDB: đề, code khung (dòng khoá), test, đáp án; tự chạy đáp án để lấy kết quả
                              mong đợi và kiểm "bẫy" (code sai phải trượt ít nhất một test)
  ghi_dac_ta(bai, ds)      -> Word đặc tả cho thầy tạo bài trên OnlineGDB Classroom + file .cpp khung/đáp án
  ghi_canvas(bai, ...)     -> Word đăng Canvas hoạt động CODE: Phần 1 cặp đôi (Đồng → Vàng), Phần 2 cá nhân (Debug, Boss)
  cau_dan_trong_code(code) -> kiểm quy tắc "câu dẫn trước mọi cin" (thầy chốt 30/09/2026)
g++ lấy từ khoa_hoc.json "gpp" (WinLibs portable, C:/duong-dan-cua-ban\\tools\\mingw64\\bin).
"""
import hashlib
import json
import os
import re
import subprocess
import tempfile

from khoa_hoc import K as KHOA

GPP = KHOA.get("gpp", r"C:/duong-dan-cua-ban\tools\mingw64\bin")
TAM = os.path.join(tempfile.gettempdir(), "lib_cpp")
os.makedirs(TAM, exist_ok=True)
# Thầy chốt 30/09/2026: CODE = cặp đôi (Đồng → Vàng) + CÁ NHÂN làm trọn trên lớp (Debug + Boss).
MUC = ["Đồng", "Bạc", "Vàng", "Debug", "Boss", "KT1", "KT2", "KT3"]      # KT1–KT3: bài kiểm tra (Bài 6)
CA_NHAN = {"Debug", "Boss", "KT1", "KT2", "KT3"}
MA_MUC = {"Đồng": "Dong", "Bạc": "Bac", "Vàng": "Vang", "Debug": "Debug", "Boss": "Boss",
          "KT1": "KiemTra1", "KT2": "KiemTra2", "KT3": "KiemTra3"}
# Bảng biến gợi ý giảm dần: đủ tên + kiểu (Đồng, Bạc, Debug) → cho tên, con tự chọn kiểu (Vàng) → con tự lập (Boss).
GOI_Y_BIEN = {"Đồng": "du", "Bạc": "du", "Vàng": "ten", "Debug": "du", "Boss": "tu_lap",
              "KT1": "ten", "KT2": "du", "KT3": "tu_lap"}
CAMEL = re.compile(r"^[a-z][a-zA-Z0-9]*$")
# Thầy chốt 01/10/2026: gõ đúng y như đề; lúc nào kẹt cũng giơ tay được hỗ trợ (cả phần cá nhân); hỗ trợ đủ 3 lần +1 điểm.
GO_DUNG = ("câu dẫn, chữ in ra, dấu cách, dấu câu, chữ hoa/thường phải giống hệt đề — máy chấm theo từng chữ, "
           "sai một chữ là trượt test. Chép câu dẫn từ bảng biến cho chắc.")
GIO_TAY = ("bất cứ lúc nào (cả phần cá nhân) con kẹt quá 3 phút thì giơ tay để được hỗ trợ. Người hỗ trợ là thầy hoặc "
           "một bạn đã làm xong — chỉ lỗi bằng lời, không gõ hộ, không cho chép. Bạn nào hỗ trợ đủ 3 lần (thầy ghi "
           "nhận) được +1 điểm.")
UNITBUF = ('#include <iostream>\nstruct _TracUnitbuf { _TracUnitbuf() { std::cout << std::unitbuf; } } '
           '_trac_unitbuf;\n')


def _env():
    e = dict(os.environ)
    e["PATH"] = GPP + os.pathsep + e.get("PATH", "")
    return e


def _bien_dich(code, g=False, unitbuf=False):
    """-> (duong dan exe | None, stderr). Cache theo ma bam."""
    h = hashlib.md5((code + str(g) + str(unitbuf)).encode("utf-8")).hexdigest()[:12]
    src = os.path.join(TAM, "p_%s.cpp" % h)
    exe = os.path.join(TAM, "p_%s.exe" % h)
    if os.path.exists(exe):
        return exe, ""
    open(src, "w", encoding="utf-8", newline="\n").write(code)
    lenh = [os.path.join(GPP, "g++.exe"), "-std=c++17", "-O0", "-o", exe, src]
    if g:
        lenh[1:1] = ["-g"]
    if unitbuf:
        u = os.path.join(TAM, "unitbuf.h")
        open(u, "w", encoding="utf-8").write(UNITBUF)
        lenh[1:1] = ["-include", u]
    r = subprocess.run(lenh, capture_output=True, text=True, encoding="utf-8", errors="replace", env=_env())
    return (exe if r.returncode == 0 else None), r.stderr


def chay(code, vao="", thoi_gian=10):
    exe, loi = _bien_dich(code)
    if not exe:
        return {"ok": False, "loi": loi, "ra": ""}
    r = subprocess.run([exe], input=vao, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=thoi_gian, env=_env())
    return {"ok": r.returncode == 0, "loi": r.stderr, "ra": r.stdout}


def loi_bien_dich(code):
    """Thông báo lỗi THẬT của g++ — chỉ giữ các dòng 'dòng:cột: error: …' (bỏ đường dẫn tệp tạm)."""
    exe, loi = _bien_dich(code)
    assert exe is None, "Code nay bien dich duoc — khong co loi de minh hoa"
    ds = []
    for d in loi.splitlines():
        m = re.search(r"p_\w+\.cpp:(\d+):(\d+): (error: .*)", d)
        if m:
            ds.append("main.cpp:%s:%s: %s" % m.groups())
    return ds


# ------------------------------------------------------------------ chạy từng dòng (gdb)
GDB_PY = r'''
import json, os, gdb
D = os.environ["VET_DIR"]
gdb.execute("set pagination off"); gdb.execute("set confirm off")
gdb.execute("skip -gfi */include/*"); gdb.execute("skip -gfi *\\include\\*")
gdb.execute("break main")
gdb.execute("run < %s > %s" % (os.path.join(D, "vao.txt").replace("\\", "/"), os.path.join(D, "ra.txt").replace("\\", "/")))
buoc = []
for _ in range(%(toi_da)d):
    try:
        f = gdb.selected_frame()
    except gdb.error:
        break
    sal = f.find_sal()
    if sal.symtab is None or not sal.symtab.filename.endswith(".cpp"):
        try:
            gdb.execute("finish", to_string=True)
        except gdb.error:
            break
        continue
    khung = []
    ff = f
    while ff is not None and ff.find_sal().symtab is not None and ff.find_sal().symtab.filename.endswith(".cpp"):
        bien = []
        b = ff.block()
        while b is not None:
            for s in b:
                if s.is_variable or s.is_argument:
                    try:
                        v = str(s.value(ff))
                    except Exception:
                        v = "?"
                    bien.append([s.name, v, str(s.type), s.line, s.is_argument])
            if b.function is not None:
                break
            b = b.superblock
        khung.append({"ham": ff.name(), "dong": ff.find_sal().line, "bien": bien})
        ff = ff.older()
    ra = open(os.path.join(D, "ra.txt"), encoding="utf-8", errors="replace").read()
    buoc.append({"dong": sal.line, "khung": khung, "ra": ra})
    try:
        gdb.execute("step", to_string=True)
    except gdb.error:
        break
    if gdb.selected_inferior().pid == 0:
        break
json.dump(buoc, open(os.path.join(D, "vet.json"), "w", encoding="utf-8"), ensure_ascii=False)
'''

KIEU = [(r"basic_string|std::string|^string", "string"), (r"^int$", "int"), (r"^double$", "double"),
        (r"^char$", "char"), (r"^bool$", "bool"), (r"^long long$", "long long"), (r"^float$", "float")]


def _kieu(t):
    for m, ten in KIEU:
        if re.search(m, t):
            return ten
    return t


def _gia_tri(v, kieu):
    if kieu == "char":
        m = re.search(r"'(.*)'$", v)
        return "'%s'" % m.group(1) if m else v
    if kieu == "bool":
        return v
    if kieu == "double":
        try:
            x = float(v)
            return ("%.6g" % x)
        except ValueError:
            return v
    return v


def vet(code, vao="", toi_da=400):
    """Chạy từng dòng bằng gdb -> {"code": [...], "buoc": [{"dong": i (0-based), "bien": {ten: [giá trị, kiểu]},
    "in": màn hình}]}. Biến chưa khai báo thì chưa hiện; khai báo chưa gán (int x;) hiện '?' cho tới khi được gán /
    cin. Màn hình ghép cả phần con gõ (dữ liệu vào) như trên OnlineGDB."""
    dong_code = code.rstrip("\n").split("\n")
    exe, loi = _bien_dich(code, g=True, unitbuf=True)
    assert exe, loi
    d = tempfile.mkdtemp(prefix="vet_", dir=TAM)
    open(os.path.join(d, "vao.txt"), "w", encoding="utf-8", newline="\n").write(vao)
    open(os.path.join(d, "vet.py"), "w", encoding="utf-8").write(GDB_PY.replace("%(toi_da)d", str(toi_da)))
    e = _env()
    e["VET_DIR"] = d
    subprocess.run([os.path.join(GPP, "gdb.exe"), "-batch", "-x", os.path.join(d, "vet.py"), exe],
                   capture_output=True, text=True, encoding="utf-8", errors="replace", env=e, timeout=120)
    tho = json.load(open(os.path.join(d, "vet.json"), encoding="utf-8"))
    token = vao.split()
    da_gan = set()                 # (ham, ten) da co gia tri
    da_chay = set()                # cac dong (so dong 1-based) may da chay xong o buoc truoc
    man, ra_truoc, buoc = "", "", []
    for k, b in enumerate(tho):
        # man hinh: phan in moi + (neu dong truoc co cin) phan con go
        if k > 0:
            truoc = dong_code[tho[k - 1]["dong"] - 1]
            if "cin" in truoc:
                n = truoc.count(">>")
                go, token = token[:n], token[n:]
                moi = b["ra"][len(ra_truoc):]
                # phan in truoc lenh cin (neu co) da nam trong ra_truoc; con go xuong dong ngay sau
                man += moi[:0] + " ".join(go) + "\n" + moi
            else:
                man += b["ra"][len(ra_truoc):]
            # dong vua chay gan bien nao?
            for ten in re.findall(r"\b([A-Za-z_]\w*)\s*(?:=(?!=)|\+=|-=|\*=|/=|%=|\+\+|--)", truoc):
                da_gan.add(ten)
            for ten in re.findall(r">>\s*([A-Za-z_]\w*)", truoc):
                da_gan.add(ten)
        else:
            man = b["ra"]
        ra_truoc = b["ra"]
        kh = b["khung"][0]                  # khung dang chay (ham hien tai)
        bien = {}
        for ten, v, t, dong_kb, la_tham_so in kh["bien"]:
            if ten in bien:
                continue
            # chua toi dong khai bao; dong khai bao chay lan dau cung chua co bien. Rieng dong for (int i = …) duoc chay
            # lai moi vong: lan thu hai tro di thi i da ton tai -> van hien.
            if not la_tham_so and (b["dong"] < dong_kb or (b["dong"] == dong_kb and dong_kb not in da_chay)):
                continue
            kieu = _kieu(t)
            dong_txt = dong_code[dong_kb - 1] if 0 < dong_kb <= len(dong_code) else ""
            khoi_tao = la_tham_so or kieu == "string" or re.search(r"\b%s\s*(=|\{|\()" % re.escape(ten), dong_txt)
            bien[ten] = [_gia_tri(v, kieu) if (khoi_tao or ten in da_gan) else "?", kieu]
        buoc.append({"dong": b["dong"] - 1, "bien": bien, "in": man, "ham": kh["ham"]})
        da_chay.add(b["dong"])
    return {"code": dong_code, "buoc": buoc}


# ------------------------------------------------------------------ bài OnlineGDB
def cau_dan_trong_code(code):
    """Quy tắc cả khoá (thầy chốt 30/09/2026): TRƯỚC MỖI lệnh cin là một dòng cout in câu dẫn, mỗi cin nhập MỘT biến.
    -> [(câu dẫn, tên biến)] theo thứ tự; vi phạm thì AssertionError."""
    dong = [l.strip() for l in code.split("\n")]
    ra = []
    for i, l in enumerate(dong):
        if not re.match(r"cin\s*>>", l):
            continue
        assert l.count(">>") == 1, "Moi lenh cin chi nhap MOT bien (kem mot cau dan): %s" % l
        truoc = next((dong[j] for j in range(i - 1, -1, -1) if dong[j] and not dong[j].startswith("//")), "")
        m = re.match(r'cout\s*<<\s*"((?:[^"\\]|\\.)*)"\s*;', truoc)
        assert m, "Thieu cau dan ngay truoc '%s' (can: cout << \"Moi ban nhap ...: \";)" % l
        ra.append((m.group(1), re.search(r">>\s*(\w+)", l).group(1)))
    return ra


def giong(ra, mong, khop="S"):
    """So như OnlineGDB: Strict = từng ký tự; Flexible = bỏ qua dấu cách. Mô phỏng Flexible DỄ DÃI NHẤT (bỏ mọi
    khoảng trắng) để chắc chắn code sai vẫn trượt dù OnlineGDB bỏ qua dấu cách theo cách nào."""
    if khop == "F":
        return re.sub(r"\s+", "", ra) == re.sub(r"\s+", "", mong)
    return ra.rstrip("\n") == mong.rstrip("\n")


def _that_bai(code, tests, khop="S"):
    """True nếu code không biên dịch được, hoặc trượt ít nhất một test."""
    r = chay(code, tests[0][0])
    if not r["ok"] and "error" in r["loi"]:
        return True
    return any(not giong(chay(code, v)["ra"], mong, khop) for v, mong in tests)


class ThuThach:
    """Một bài trên OnlineGDB Classroom.
    khung: code khung; dòng kết thúc bằng '// 🔒' là dòng thầy bấm Freeze (không sửa được).
    tests: [dữ liệu vào, ...] — kết quả mong đợi lấy bằng cách CHẠY dap_an (có cả câu dẫn: OnlineGDB chấm cả phần này).
    bien: bảng biến [(tênCamelCase, kiểu, ý nghĩa, câu dẫn | None)] — tên phải là camelCase và khai báo đúng kiểu trong
          dap_an; câu dẫn phải khớp NGUYÊN VĂN các dòng cout đứng trước cin trong dap_an.
    loi (chỉ mức Debug): [(đoạn đúng trong dap_an, đoạn sai, mô tả)] — khung = dap_an đã cài hết lỗi; MỖI lỗi riêng lẻ
          phải làm code trượt (không biên dịch hoặc sai test), để lỗi nào cũng tìm được bằng cách chạy thử.
    sai_mau: [(code sai, 'giải thích')] — mỗi code sai phải trượt ít nhất một test (bộ test đủ bắt lỗi).
    Có cin -> so khớp Flexible (bỏ qua dấu cách, con không trượt vì thiếu một dấu cách cuối câu dẫn); không có cin
    (in hình) -> Strict."""

    def __init__(self, bai, muc, ten, de, dinh_dang_vao, dinh_dang_ra, khung, dap_an, tests, sai_mau=(),
                 goi_y=None, vi_du=None, de_ngan=None, bien=(), loi=()):
        assert muc in MUC, muc
        self.bai, self.muc, self.ten, self.de = bai, muc, ten, de
        self.de_ngan = de_ngan or de
        self.vao, self.ra_mt = dinh_dang_vao, dinh_dang_ra
        self.dap_an, self.goi_y = dap_an, goi_y or []
        self.ca_nhan = muc in CA_NHAN
        self.bien = [tuple(b) for b in bien]
        # --- bảng biến: camelCase, khai báo đúng kiểu
        for ten_b, kieu, _y, _c in self.bien:
            assert CAMEL.match(ten_b), "Ten bien phai camelCase (vd chieuDai): %s" % ten_b
            assert re.search(r"\b%s\b[^;]*\b%s\b" % (re.escape(kieu), ten_b), dap_an), \
                "Dap an khong khai bao %s %s" % (kieu, ten_b)
        # --- câu dẫn trước mọi cin, khớp bảng biến
        self.cau_dan = cau_dan_trong_code(dap_an)
        # một biến có thể có nhiều câu dẫn (vd nhập lại mật khẩu trong vòng lặp) -> câu dẫn là list, đúng thứ tự trong code
        cd_bang = [(cc, t) for t, _k, _y, c in self.bien for cc in ([c] if isinstance(c, str) else list(c or []))]
        if self.bien:
            assert cd_bang == self.cau_dan, "Cau dan trong bang bien %s khac dap an %s" % (cd_bang, self.cau_dan)
        for c, _t in self.cau_dan:
            assert c.endswith(": ") and not re.search(r"[^\x00-\x7f]", c), "Cau dan dang 'Moi ban nhap ...: ' khong dau: %r" % c
        self.khop = "F" if self.cau_dan else "S"
        # --- chạy đáp án lấy kết quả mong đợi
        r0 = chay(dap_an, tests[0] if tests else "")
        assert r0["ok"], "Dap an khong chay: %s" % r0["loi"]
        self.tests = []
        for t in tests:
            r = chay(dap_an, t)
            assert r["ok"], r["loi"]
            self.tests.append((t, r["ra"]))
        # --- Debug: cài lỗi vào đáp án
        self.loi = [tuple(x) for x in loi]
        assert muc != "Debug" or self.loi, "Bai Debug phai co 'loi'"
        if self.loi:
            assert len(self.loi) >= 3, "Bai Debug can it nhat 3 loi (bien dich / kieu / logic)"
            khung = dap_an
            for dung, sai, mo_ta in self.loi:
                assert dap_an.count(dung) == 1, "Doan dung phai xuat hien dung 1 lan: %r" % dung
                assert _that_bai(dap_an.replace(dung, sai), self.tests, self.khop), "Loi '%s' dung rieng KHONG bi test bat" % mo_ta
                khung = khung.replace(dung, sai)
            assert _that_bai(khung, self.tests, self.khop)
            dau = ["// BAI DEBUG: chuong trinh nay co %d loi. Tim va sua het." % len(self.loi),
                   "// Sua xong moi loi, ghi chu ngay tren dong do:  // Loi 1: ... -> da sua ..."]
            khung = "\n".join(dau + [l + ("  // 🔒" if re.match(r"(#include|using namespace|int main|\s*return 0;|\}$)", l)
                                           else "") for l in khung.split("\n")])
        self.khung = khung
        for code_sai, ly_do in sai_mau:
            truot = [i + 1 for i, (t, mong) in enumerate(self.tests) if not giong(chay(code_sai, t)["ra"], mong, self.khop)]
            assert truot, "Bo test KHONG bat duoc loi: %s" % ly_do
        self.sai_mau = sai_mau
        kk = chay(self.khung_sach(), tests[0] if tests else "")
        self.khung_bien_dich = kk["ok"] or "error" not in kk["loi"]
        self.vi_du = vi_du if vi_du is not None else self.tests[:1]

    def khung_sach(self):
        return "\n".join(l.replace("  // 🔒", "").replace(" // 🔒", "") for l in self.khung.split("\n"))

    def bang_bien(self):
        """Bảng biến cho học sinh theo mức gợi ý -> (tiêu đề cột, các hàng). Rỗng nếu bài không có biến."""
        if not self.bien:
            return [], []
        muc = GOI_Y_BIEN[self.muc]
        hang = []
        for ten_b, kieu, y, c in self.bien:
            hang.append([ten_b if muc != "tu_lap" else "con tự đặt (camelCase)",
                         kieu if muc == "du" else "con tự chọn", y,
                         " / ".join('"%s"' % x for x in ([c] if isinstance(c, str) else c)) if c else "— (không nhập)"])
        return ["Tên biến", "Kiểu", "Ý nghĩa", "Câu dẫn (in nguyên văn trước cin)"], hang

    @property
    def ma(self):
        return "Bai%02d_%s" % (self.bai, MA_MUC[self.muc])


def ghi_dac_ta(thu_muc_bai, bai, ten_bai, ds, kiem_tra=False):
    """Word cho thầy + thư mục OnlineGDB/ (khung .cpp, đáp án .cpp, test .txt)."""
    from docx import Document
    from docx.shared import Pt
    od = os.path.join(thu_muc_bai, "OnlineGDB")
    os.makedirs(od, exist_ok=True)
    doc = Document()
    doc.styles["Normal"].font.name = "Arial"
    doc.styles["Normal"].font.size = Pt(11)
    doc.add_heading("Đặc tả bài tập OnlineGDB — Bài %d. %s" % (bai, ten_bai), 1)
    doc.add_paragraph("Dành cho giáo viên. CÁCH NHẬP NHANH: trên OnlineGDB Classroom, vào một lớp → Import Assignment → "
                      "From JSON → chọn file BaiNN_Muc.json trong thư mục OnlineGDB của bài (đề, code khung có dòng khoá, "
                      "test Strict, 1 điểm/test đã có sẵn). Sau khi nhập: đặt Due date (%s), rồi dùng Import → From "
                      "Classroom cho các lớp %s – %s. Mọi kết quả mong đợi dưới đây do chính đáp án mẫu chạy thật "
                      "bằng g++ (C++17) sinh ra." % (KHOA["han_nop"], KHOA["ds_lop"][0], KHOA["ds_lop"][-1]))
    doc.add_paragraph("Quy tắc cả khoá: trước mỗi lệnh cin, chương trình in một câu dẫn (ví dụ \"Moi ban nhap chieu dai "
                      "HCN: \"). Đề cho câu dẫn NGUYÊN VĂN nên kết quả mong đợi của test có cả câu dẫn. Bài có nhập dữ "
                      "liệu dùng Output Matching: Flexible (bỏ qua dấu cách — con không trượt vì thiếu một dấu cách); "
                      "bài in hình (không nhập) dùng Strict. Sau khi Import, mở một test để chắc chắn đúng Flexible/Strict.")
    if kiem_tra:
        doc.add_paragraph("BÀI KIỂM TRA: làm cá nhân, tự chấm theo test. Sau khi Import, bật Access code (mã phát lúc "
                          "bắt đầu), đặt Due date = giờ hết tiết, tắt cho nộp muộn. Thầy chỉ giải thích đề, không chỉ lỗi.")
    else:
        doc.add_paragraph("Phần CẶP ĐÔI: Đồng, Bạc, Vàng — hạn %s. Phần CÁ NHÂN: Debug, Boss — làm trọn trên lớp (kẹt "
                          "thì giơ tay được hỗ trợ); đặt Due date là giờ kết thúc tiết học." % KHOA["han_nop"])
    for t in ds:
        doc.add_heading("%s · %s — %s (%s)" % (t.ma, t.muc, t.ten, "cá nhân" if t.ca_nhan else "cặp đôi"), 2)
        bang = doc.add_table(rows=0, cols=2)
        bang.style = "Table Grid"
        for a, b in [("Assignment name", "%s – %s" % (t.ma, t.ten)), ("Language", "C++ (C++17)"),
                     ("File nhập", "OnlineGDB/%s.json (Import Assignment → From JSON)" % t.ma),
                     ("Sample Code", "Có — dòng có dấu 🔒 đã khoá sẵn trong JSON" +
                      (" (code có lỗi cài sẵn — KHÔNG khoá phần thân)" if t.muc == "Debug" else "")),
                     ("Input/Output testing", "Bật — %d bộ test, Output Matching: %s" % (
                         len(t.tests), "Flexible" if t.khop == "F" else "Strict")),
                     ("Grading", "Tự chấm, chia đều cho các test"), ("Multiple submissions", "Cho phép"),
                     ("Due date", "giờ kết thúc tiết học" if t.ca_nhan else KHOA["han_nop"])]:
            r = bang.add_row().cells
            r[0].text, r[1].text = a, b
        doc.add_paragraph().add_run("Đề (dán vào Description)").bold = True
        doc.add_paragraph(t.de)
        _bang_docx(doc, *t.bang_bien())
        doc.add_paragraph("Dữ liệu vào: " + t.vao)
        doc.add_paragraph("Kết quả: " + t.ra_mt)
        if t.loi:
            doc.add_paragraph().add_run("Các lỗi đã cài (đáp án cho thầy)").bold = True
            for k, (dung, sai, mo_ta) in enumerate(t.loi, 1):
                doc.add_paragraph("Lỗi %d — %s: %s  →  %s" % (k, mo_ta, sai.strip(), dung.strip()), style="List Number")
        doc.add_paragraph().add_run("Code khung (dòng 🔒 bấm Freeze)").bold = True
        p = doc.add_paragraph(t.khung)
        p.runs[0].font.name = "Consolas"
        doc.add_paragraph().add_run("Bộ test").bold = True
        bt = doc.add_table(rows=1, cols=3)
        bt.style = "Table Grid"
        bt.rows[0].cells[0].text, bt.rows[0].cells[1].text, bt.rows[0].cells[2].text = "#", "Input", "Expected output"
        for i, (v, r_) in enumerate(t.tests, 1):
            c = bt.add_row().cells
            c[0].text, c[1].text, c[2].text = str(i), v.rstrip("\n"), r_.rstrip("\n")
        if t.sai_mau:
            doc.add_paragraph().add_run("Test bắt lỗi thường gặp").bold = True
            for _code, ly_do in t.sai_mau:
                doc.add_paragraph(ly_do, style="List Bullet")
        doc.add_paragraph().add_run("Đáp án mẫu (chạy thử trên OnlineGDB trước khi giao)").bold = True
        p = doc.add_paragraph(t.dap_an)
        p.runs[0].font.name = "Consolas"
        open(os.path.join(od, t.ma + "_khung.cpp"), "w", encoding="utf-8", newline="\n").write(t.khung_sach() + "\n")
        open(os.path.join(od, t.ma + "_dap_an.cpp"), "w", encoding="utf-8", newline="\n").write(t.dap_an + "\n")
        with open(os.path.join(od, t.ma + "_test.txt"), "w", encoding="utf-8", newline="\n") as f:
            for i, (v, r_) in enumerate(t.tests, 1):
                f.write("=== Test %d\n--- input\n%s--- expected\n%s\n" % (i, v, r_))
    out = os.path.join(thu_muc_bai, "DacTa_OnlineGDB_Bai%02d.docx" % bai)
    _luu_docx(doc, thu_muc_bai, out)
    return out


def ghi_nguon_anh(thu_muc_bai, nhan_bai, mo_ta):
    """Assets/NGUON_ANH.md cho bài C++: mọi hình do script chay_that.py vẽ hoặc chụp từ chương trình chạy thật.
    mo_ta: {tên file không đuôi: nội dung}. Hình có trong Assets mà thiếu mô tả -> AssertionError."""
    a = os.path.join(thu_muc_bai, "Assets")
    co = sorted(f[:-4] for f in os.listdir(a) if f.endswith(".png") and not f.startswith(("logo_", "_")))
    thieu = [f for f in co if f not in mo_ta]
    assert not thieu, "Hinh chua co mo ta nguon: %s" % thieu
    d = ["# NGUỒN HÌNH ẢNH — %s" % nhan_bai, "",
         "Mọi hình do `_Scripts/chay_that.py` tự vẽ (Pillow, sơ đồ khối `so_do_khoi.py`) hoặc lấy từ chương trình C++ "
         "chạy thật bằng g++ — không lấy hình từ nguồn ngoài. Chỉ dùng cho giảng dạy nội bộ tại %s." % KHOA["truong"],
         "", "| Tên file (.png) | Nội dung |", "|---|---|"]
    d += ["| %s | %s |" % (f, mo_ta[f]) for f in co]
    open(os.path.join(a, "NGUON_ANH.md"), "w", encoding="utf-8").write("\n".join(d) + "\n")


def _bang_docx(doc, tieu_de, hang):
    """Bảng biến trong Word (bỏ qua nếu bài không có biến)."""
    if not hang:
        return
    doc.add_paragraph().add_run("Bảng biến").bold = True
    b = doc.add_table(rows=1, cols=len(tieu_de))
    b.style = "Table Grid"
    for c, t in zip(b.rows[0].cells, tieu_de):
        c.text = ""
        c.paragraphs[0].add_run(t).bold = True
    for h in hang:
        for c, t in zip(b.add_row().cells, h):
            c.text = t


def _luu_docx(doc, thu_muc_bai, out):
    import lib_slide
    lib_slide.BAI_DIR = thu_muc_bai
    lib_slide.bao_ve_sua_tay(out)
    doc.save(out)
    lib_slide._ghi_dau(out)
    print("Da ghi:", os.path.basename(out))


def ghi_canvas(thu_muc_bai, bai, ten_bai, ds, bat_dau, sau_code=None):
    """Word đăng Canvas cho phần CODE: Phần 1 cặp đôi (chỉ lỗi bằng lời), Phần 2 cá nhân làm trọn trên lớp; mỗi yêu cầu
    kèm bảng biến (tên camelCase, kiểu, câu dẫn nguyên văn)."""
    from docx import Document
    from docx.shared import Pt, RGBColor
    import bang_mau as BM
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name, st.font.size = "Arial", Pt(12)

    def dong(*manh, dam=False, co=12, mau=None, sau=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(sau)
        for m in manh:
            t, b = (m, dam) if isinstance(m, str) else m
            r = p.add_run(t)
            r.bold, r.font.size = b, Pt(co)
            if mau:
                r.font.color.rgb = RGBColor.from_string(mau.strip("#"))
        return p
    dong("Bài %d — %s" % (bai, ten_bai), dam=True, co=15, mau=BM.NAVY)
    dong("Hoạt động lập trình trên OnlineGDB", dam=True, co=13, mau=BM.XANH_CHINH, sau=8)
    dong("Vào Canvas → OnlineGDB Classroom của lớp. Trước khi gõ code, viết kế hoạch Nhập – Xử lý – Xuất. "
         "Không dùng AI để viết code.", sau=6)
    dong(("Bắt đầu: ", True), bat_dau)
    dong(("Gõ đúng y như đề: ", True), GO_DUNG)
    dong(("Quy tắc viết code của khoá: ", True), "đặt tên biến viết liền, chữ đầu thường, mỗi từ sau viết hoa chữ đầu "
         "(chieuDai, chuVi). Trước mỗi lệnh cin, in một câu dẫn đúng nguyên văn trong bảng biến, ví dụ:")
    p = dong('double chieuDai;\ncout << "Moi ban nhap chieu dai HCN: ";\ncin >> chieuDai;', sau=6)
    for r in p.runs:
        r.font.name = "Consolas"
    dong(("Kẹt thì giơ tay: ", True), GIO_TAY, sau=6)
    cap = [t for t in ds if not t.ca_nhan]
    rieng = [t for t in ds if t.ca_nhan]
    so = 0
    for tieu_de, mo_ta, nhom in [
            ("PHẦN 1 — CẶP ĐÔI", "Mỗi bạn code trên máy mình, ngồi cạnh bạn cùng cặp. 5–7 phút đầu tự code; sau đó "
             "được chỉ lỗi cho nhau bằng lời, không chạm bàn phím của bạn. Hạn %s." % KHOA["han_nop"], cap),
            ("PHẦN 2 — CÁ NHÂN (làm trọn trên lớp)", "Mỗi con tự code bài của mình và tự nộp — điểm là của riêng con. "
             "Kẹt thì vẫn được hỗ trợ: giơ tay, thầy hoặc một bạn hỗ trợ tới chỉ lỗi bằng lời. Submit trước khi hết giờ "
             "học.", rieng)]:
        if not nhom:
            continue
        dong(tieu_de, dam=True, co=13, mau=BM.XANH_CHINH, sau=2)
        dong(mo_ta, sau=4)
        for t in nhom:
            so += 1
            dong(("Yêu cầu %d (%s — %s): " % (so, t.muc, t.ten), True), t.de)
            _bang_docx(doc, *t.bang_bien())
    dong("Mỗi bài: bấm Run để thử với dữ liệu của con, so kết quả mong đợi với kết quả thực tế, sai thì sửa rồi chạy "
         "lại. Câu dẫn và dòng kết quả in đúng như đề — máy chấm cả hai.", sau=8)
    if sau_code:
        dong(("Sau khi code: ", True), sau_code)
    dong(("Quy tắc đặt tên: ", True), "Bai%02d_Lop_HoTen (viết liền, không dấu). Ví dụ: Bai%02d_8A1_NguyenMinhAnh — "
         "dùng khi lưu hoặc chia sẻ code trên OnlineGDB." % (bai, bai))
    dong(("Nộp bài: ", True), "Bấm Submit từng bài trên OnlineGDB Classroom (máy tự chấm theo test). Sau đó bấm Share "
         "để lấy link và nộp lên Canvas: link bài cặp đôi cao nhất con làm được" +
         (", link bài %s" % " và link bài ".join(t.muc for t in rieng) if rieng else "") + ".")
    dong(("Hạn nộp: ", True), "phần cá nhân — trước khi hết giờ học; phần cặp đôi — %s." % KHOA["han_nop"]
         if rieng else KHOA["han_nop"] + ".")
    out = os.path.join(thu_muc_bai, "Canvas_HoatDongCode_Bai%02d.docx" % bai)
    _luu_docx(doc, thu_muc_bai, out)
    return out


# ------------------------------------------------------------------ HTML cho web
TU_KHOA = {"int", "double", "char", "string", "bool", "return", "using", "namespace", "if", "else", "for", "while",
           "void", "true", "false", "const", "long", "float", "do", "break", "continue"}


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def html_code(code, so_dong=True, sang=()):
    """Khối <pre class="ma"> tô màu cú pháp (từ khoá, chuỗi, số, chú thích, #include)."""
    ra = []
    ds = code.rstrip("\n").split("\n")
    w = len(str(len(ds)))
    for i, d in enumerate(ds):
        if d.strip().startswith("#"):
            h = '<span class="p">%s</span>' % _esc(d)
        else:
            h, j = "", 0
            for m in re.finditer(r'(//.*$)|("(?:[^"\\]|\\.)*")|(\'(?:[^\'\\]|\\.)\')|(\b\d+(?:\.\d+)?\b)|'
                                 r'(\b[A-Za-z_]\w*\b)', d):
                h += _esc(d[j:m.start()])
                t = _esc(m.group(0))
                if m.group(1):
                    h += '<span class="c">%s</span>' % t
                elif m.group(2) or m.group(3):
                    h += '<span class="s">%s</span>' % t
                elif m.group(4):
                    h += '<span class="n">%s</span>' % t
                elif m.group(0) in TU_KHOA:
                    h += '<span class="k">%s</span>' % t
                else:
                    h += t
                j = m.end()
            h += _esc(d[j:])
        if so_dong:
            h = '<span class="ln">%*d  </span>' % (w, i + 1) + h
        if i in sang:
            h = '<span class="sang">%s</span>' % h
        ra.append(h)
    return '<pre class="ma">%s</pre>' % "\n".join(ra)


def html_man_hinh(text, loi=False):
    return '<pre class="man-hinh%s">%s</pre>' % (" loi" if loi else "", _esc(text.rstrip("\n")))


def man_hinh_co_go(code, vao):
    """Màn hình như trên OnlineGDB: phần máy in + phần con gõ (lấy từ vết chạy thật)."""
    return vet(code, vao)["buoc"][-1]["in"]


# ------------------------------------------------------------------ JSON nhập vào OnlineGDB Classroom
# Cấu trúc theo đúng file thầy Export từ OnlineGDB (Bai01_Vang, 28/09/2026 — _Tools/OnlineGDB_mau/). Import:
# Assignment → Import Assignment → From JSON. Ngày hạn (due date) KHÔNG có trong JSON — đặt sau khi nhập.
def _html_de(t):
    """Đề -> HTML: dòng đầu là đoạn văn; các dòng sau (mẫu kết quả, hình cây thông…) giữ nguyên trong <pre>."""
    ds = t.de.split("\n")
    h = "<p>%s</p>" % _esc(ds[0])
    if len(ds) > 1:
        h += "\n<pre>%s</pre>" % _esc("\n".join(ds[1:]))
    td, hang = t.bang_bien()
    if hang:
        h += "\n<p><b>Bảng biến</b></p>\n<table border=\"1\" cellpadding=\"4\"><tr>%s</tr>%s</table>" % (
            "".join("<th>%s</th>" % _esc(x) for x in td),
            "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % _esc(x) for x in r) for r in hang))
    h += "\n<p>Dữ liệu vào: %s</p>\n<p>Kết quả: %s</p>" % (_esc(t.vao), _esc(t.ra_mt))
    h += "\n<p><b>Gõ đúng y như đề:</b> %s</p>" % _esc(GO_DUNG)
    if t.cau_dan:
        h += ("\n<p>Trước mỗi lệnh cin, in câu dẫn đúng nguyên văn trong bảng biến. Tên biến viết kiểu chieuDai "
              "(chữ đầu thường, mỗi từ sau viết hoa chữ đầu).</p>")
    if t.muc == "Debug":
        h += ("\n<p>Chương trình có %d lỗi. Sửa từng lỗi và ghi chú ngay trên dòng đó: // Loi 1: ... -&gt; da sua ..."
              "</p>" % len(t.loi))
    return h


def _vung_khoa(khung):
    """Dòng '// 🔒' -> readonly_ranges của OnlineGDB (hàng, cột tính từ 0). Các dòng khoá liền nhau (xen dòng trống)
    gộp một vùng: bắt đầu ở cột thụt lề của dòng đầu, kết thúc ở cuối dòng cuối."""
    dong = khung.split("\n")
    sach = [l.replace("  // 🔒", "").replace(" // 🔒", "") for l in dong]
    khoa = [i for i, l in enumerate(dong) if "🔒" in l]
    vung, dau, cuoi = [], None, None
    for i in khoa:
        if dau is not None and all(not sach[j].strip() for j in range(cuoi + 1, i)):
            cuoi = i
            continue
        if dau is not None:
            vung.append((dau, cuoi))
        dau = cuoi = i
    if dau is not None:
        vung.append((dau, cuoi))
    return [{"start": {"row": a, "col": len(sach[a]) - len(sach[a].lstrip())}, "end": {"row": b, "col": len(sach[b])}}
            for a, b in vung]


def json_onlinegdb(t, diem_moi_test=1):
    tep = [{"name": "main.cpp", "content": t.khung_sach() + "\n", "readonly_ranges": _vung_khoa(t.khung)}]
    return {"version": 1, "assignment": {
        "title": "%s – %s" % (t.ma, t.ten), "content": _html_de(t), "language": "c++17",
        "code_template": json.dumps(tep, ensure_ascii=False, separators=(",", ":")),
        "modal_solution": "", "eval_method": "auto", "enable_grade": 1, "enable_late_submission": 0 if t.muc.startswith("KT") else 1,
        "enable_auto_mark_complete": None, "editor_copy_paste": 1, "editor_file_upload": 1, "autolock": 0,
        "testcase_visible": 0, "code_template_readonly_ranges": None,
        "testcases": [{"input": v.rstrip("\n"), "output": r.rstrip("\n"), "name": "Test %d" % (i + 1),
                       "match_type": t.khop, "grade_point": diem_moi_test, "visibility": 0}
                      for i, (v, r) in enumerate(t.tests)],
        "seb_enabled": 0}}


def ghi_json(thu_muc_bai, ds):
    od = os.path.join(thu_muc_bai, "OnlineGDB")
    os.makedirs(od, exist_ok=True)
    for t in ds:
        p = os.path.join(od, t.ma + ".json")
        json.dump(json_onlinegdb(t), open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("Da ghi %d file JSON OnlineGDB vao %s" % (len(ds), od))


# ------------------------------------------------------------------ ảnh dùng chung (câu ClassPoint đọc code / vẽ)
def anh_code(code, out, co=30, nhan=None):
    """Ảnh khung code nền tối (có số dòng) — cho câu ClassPoint ĐỌC HÌNH đọc code. nhan={chỉ số dòng: chú thích}."""
    from PIL import Image, ImageDraw, ImageFont
    import bang_mau as BM
    fonts = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")
    ds = code.split("\n")
    fc = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", co)
    fn = ImageFont.truetype(os.path.join(fonts, "BeVietnamPro-SemiBold.ttf"), int(co * 0.85))
    w = max(int(fc.getlength(l)) for l in ds) + 150
    h = len(ds) * int(co * 1.5) + 90
    rong_nhan = max([int(fn.getlength(v)) for v in (nhan or {}).values()] or [0]) + 70 if nhan else 0
    im = Image.new("RGB", (w + rong_nhan, h), "white")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], radius=18, fill=BM.NAVY)
    for k, m in enumerate(("#F87171", "#FBBF24", "#4ADE80")):
        d.ellipse([22 + 30 * k, 18, 40 + 30 * k, 36], fill=m)
    for i, l in enumerate(ds):
        y = 60 + i * int(co * 1.5)
        d.text((24, y), "%d" % (i + 1), font=fc, fill="#5B6B7F")
        x = 90
        for m in re.finditer(r'(//.*$)|("(?:[^"\\]|\\.)*")|(\'(?:[^\'\\]|\\.)\')|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*\b)|(.)', l):
            t = m.group(0)
            mau = ("#7C8DA6" if m.group(1) else "#FDBA74" if m.group(2) or m.group(3) else "#86EFAC" if m.group(4)
                   else "#C4B5FD" if t in TU_KHOA else "#F9A8D4" if l.strip().startswith("#") else "#E2E8F0")
            d.text((x, y), t, font=fc, fill=mau)
            x += fc.getlength(t)
        if nhan and nhan.get(i):
            d.line([(w - 10, y + co * 0.6), (w + 30, y + co * 0.6)], fill=BM.AMBER, width=4)
            d.text((w + 40, y), nhan[i], font=fn, fill=BM.AMBER_DAM)
    im.save(out)


def khung_ve_trong(out):
    """Khung trống chỉ có Bắt đầu / Kết thúc — cho câu ClassPoint Vẽ sơ đồ khối (không lộ đáp án)."""
    from PIL import Image, ImageDraw
    import bang_mau as BM
    import so_do_khoi as SD
    p1, p2 = os.path.join(TAM, "k_bd.png"), os.path.join(TAM, "k_kt.png")
    SD.ve_mau_khoi("batdau", "Bắt đầu", p1)
    SD.ve_mau_khoi("ketthuc", "Kết thúc", p2)
    a, b = Image.open(p1), Image.open(p2)
    to = Image.new("RGB", (1500, 820), "white")
    dt = ImageDraw.Draw(to)
    to.paste(a, (750 - a.width // 2, 10))
    to.paste(b, (750 - b.width // 2, 820 - b.height - 10))
    for yy in range(10 + a.height + 20, 820 - b.height - 30, 26):
        dt.line([(750, yy), (750, yy + 12)], fill=BM.XAM_NHAT, width=3)
    to.save(out)
