# -*- coding: utf-8 -*-
"""Sinh trang web bai hoc (GitHub Pages) cho chuong trinh v2.

Moi bai: _Scripts/build_web.py dung lop BaiWeb -> ghi _Web/baiNN/{index.html, data.js, img/}.
Khung chay chung: _Web/assets/app.js + style.css.

Quy tac cau hoi (kiem tra truoc khi ghi — sai thi KHONG ghi file):
  - mc: 4 phuong an khac nhau; dap an dung khong dai hon phuong an nhieu dai nhat qua 10
    ky tu; chenh lech dai-ngan <= 30 ky tu.
  - ma: ghi RO so dap an can chon ngay trong de ("Chọn 2 đáp án đúng").
  - sx: 3-6 buoc, khong trung.
  - dd: moi cho trong co >= 3 lua chon, dap an nam trong lua chon.
  - khong con chu "em" goi hoc sinh.
Dap an chi ghi dang bam cyrb53(muoi|id|tra_loi) — trung khop voi app.js.
"""
import csv
import json
import os
import re
import shutil
import unicodedata

from khoa_hoc import K as KHOA

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(V2, "_Web")
SEP = "\u0001"

# Chú giải ngắn cho bộ CSV học sinh dùng trong các bài web/Colab.
GIAI_THICH_CSV = {
    "khoi10_hocky2.csv": ("Dữ liệu học tập minh họa", "Mỗi dòng là một học sinh; mỗi cột là một thông tin về học sinh đó.", {
        "StudentID": "Mã học sinh", "HoTen": "Họ tên", "Lop": "Lớp", "GioiTinh": "Giới tính",
        "StudyHours": "Số giờ học", "SleepHours": "Số giờ ngủ", "PhutMangXH": "Phút dùng mạng xã hội",
        "SoLanNopTre": "Số lần nộp trễ", "Score": "Điểm số", "Result": "Kết quả đạt/không đạt"}),
    "students_ban.csv": ("Dữ liệu học sinh chưa làm sạch", "Mỗi dòng là một học sinh. Hãy để ý ô trống và cách viết chưa thống nhất.", {
        "StudentID": "Mã học sinh", "HoTen": "Họ tên", "Lop": "Lớp", "GioiTinh": "Giới tính",
        "StudyHours": "Số giờ học", "SleepHours": "Số giờ ngủ", "Score": "Điểm số", "Result": "Kết quả đạt/không đạt"}),
    "students_da_don.csv": ("Dữ liệu học sinh sau làm sạch", "Mỗi dòng là một học sinh; các cột là thông tin để chuẩn bị cho mô hình.", {
        "StudentID": "Mã học sinh", "HoTen": "Họ tên", "Lop": "Lớp", "GioiTinh": "Giới tính",
        "StudyHours": "Số giờ học", "SleepHours": "Số giờ ngủ", "Score": "Điểm số", "Result": "Kết quả đạt/không đạt"}),
    "dienthoai_cu.csv": ("Giá điện thoại cũ", "Mỗi dòng là một điện thoại; Gia là giá cần dự đoán theo đơn vị của bài học.", {
        "MaTin": "Mã tin đăng", "TuoiMay": "Tuổi máy", "DungLuong": "Dung lượng",
        "PinConLai": "Mức pin còn lại", "SoLanRoi": "Số lần rơi", "Gia": "Giá"}),
    "bui_min_ngay.csv": ("Bụi mịn theo ngày", "Mỗi dòng là một ngày; ô trống là dữ liệu còn thiếu.", {
        "ngay": "Ngày", "pm25": "Nồng độ PM2.5", "diem_suong": "Điểm sương",
        "nhiet_do": "Nhiệt độ", "ap_suat": "Áp suất", "gio_max": "Tốc độ gió lớn nhất"}),
}


def du_lieu_cua_bai(thu_muc_bai):
    """Chỉ giới thiệu CSV có trong Colab của bài và đã đặt tại _Web/du-lieu."""
    thu_muc = os.path.join(thu_muc_bai, "Colab")
    if not os.path.isdir(thu_muc):
        return []
    ket_qua = []
    for ten in sorted(os.listdir(thu_muc)):
        if not ten.lower().endswith(".csv"):
            continue
        nguon = os.path.join(thu_muc, ten)
        dich = os.path.join(WEB, "du-lieu", ten)
        if not os.path.isfile(dich):
            raise FileNotFoundError("Chưa có CSV để tải trên web: " + dich)
        with open(nguon, encoding="utf-8-sig", newline="") as f:
            bang = csv.reader(f)
            cot = next(bang)
            mau = []
            so_dong = 0
            for dong in bang:
                so_dong += 1
                if len(mau) < 3:
                    mau.append(dong)
        ten_hien, mo_ta, giai_thich = GIAI_THICH_CSV.get(ten, (ten, "Mỗi dòng là một bản ghi; mỗi cột là một đặc điểm.", {}))
        ket_qua.append({"ten": ten_hien, "tep": ten, "url": "../du-lieu/" + ten,
                        "mo_ta": mo_ta, "so_dong": so_dong, "cot": cot,
                        "giai_thich": [giai_thich.get(c, "") for c in cot], "mau": mau})
    return ket_qua


# ---------------------------------------------------------------- bam (khop app.js)
def _imul(a, b):
    return (a * b) & 0xFFFFFFFF


def cyrb53(s, seed=0):
    h1 = (0xDEADBEEF ^ seed) & 0xFFFFFFFF
    h2 = (0x41C6CE57 ^ seed) & 0xFFFFFFFF
    b = s.encode("utf-16-le")
    for i in range(0, len(b), 2):
        ch = b[i] | (b[i + 1] << 8)
        h1 = _imul(h1 ^ ch, 2654435761)
        h2 = _imul(h2 ^ ch, 1597334677)
    h1 = _imul(h1 ^ (h1 >> 16), 2246822507)
    h1 ^= _imul(h2 ^ (h2 >> 13), 3266489909)
    h2 = _imul(h2 ^ (h2 >> 16), 2246822507)
    h2 ^= _imul(h1 ^ (h1 >> 13), 3266489909)
    return 4294967296 * (2097151 & h2) + (h1 & 0xFFFFFFFF)


def bam(s):
    return format(cyrb53(unicodedata.normalize("NFC", s)), "x")


def khong_dau(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("đ", "d").replace("Đ", "D").lower()
    return re.sub(r"\s+", " ", s).strip()


def ma_xac_nhan(bai, ten, lop):
    h = cyrb53("|".join(["LSTS-ML1-CC", str(bai), khong_dau(ten),
                         khong_dau(lop).replace(" ", "")]))
    return format(h % 16777216, "06X")


def _slug(ten):
    return re.sub(r"[^a-z0-9]+", "-", khong_dau(ten)).strip("-")


# ---------------------------------------------------------------- bai
class Chang:
    def __init__(self, web, ten, ten_ngan, phut, muc_tieu, khoi_dong=None):
        self.web, self.ten, self.ten_ngan, self.phut, self.muc_tieu = web, ten, ten_ngan, phut, muc_tieu
        self.khoi_dong = khoi_dong
        self.khoi, self.checkpoint = [], []

    def dinh_nghia(self, ten, html, ky_hieu=None):
        """The dinh nghia chuan: ten khai niem, dinh nghia bang loi, ky hieu (neu co)."""
        self.khoi.append({"t": "dinh_nghia", "ten": ten, "html": html, "ky_hieu": ky_hieu})

    def vi_du(self, tieu_de, de, cot, dong, ket_luan=None, nhan_manh=None):
        """Vi du mau trinh bay DANG BANG tung buoc. nhan_manh = chi so dong to dam."""
        self.khoi.append({"t": "vi_du", "tieu_de": tieu_de, "de": de, "cot": cot, "dong": dong,
                          "ket_luan": ket_luan, "nhan_manh": nhan_manh or []})

    def loi_hay_gap(self, *muc):
        self.khoi.append({"t": "loi_hay_gap", "muc": list(muc)})

    def tom_tat(self, html):
        self.khoi.append({"t": "tom_tat", "html": html})

    def p(self, *html):
        for h in html:
            self.khoi.append({"t": "p", "html": h})

    def h(self, text):
        self.khoi.append({"t": "h", "text": text})

    def ds(self, *muc):
        self.khoi.append({"t": "ds", "muc": list(muc)})

    def cong_thuc(self, html):
        self.khoi.append({"t": "cong_thuc", "html": html})

    def hop(self, kieu, tieu_de, html):
        """kieu: vi-du | chu-y | ml | thu"""
        self.khoi.append({"t": "hop", "kieu": kieu, "tieu_de": tieu_de, "html": html})

    def bang(self, cot, dong):
        self.khoi.append({"t": "bang", "cot": cot, "dong": dong})

    def anh(self, ten, cap, alt=None, chu_giai=None):
        """chu_giai = [(thuat ngu tieng Anh trong hinh, nghia tieng Viet), ...] — BAT BUOC voi
        hinh nguon ngoai co chu tieng Anh."""
        d = dict({"t": "anh", "cap": cap, "alt": alt or cap}, **self.web.anh(ten))
        if chu_giai:
            d["chu_giai"] = [list(c) for c in chu_giai]
        self.web.hinh_ngoai_chu_giai[ten] = bool(chu_giai)
        self.khoi.append(d)

    def video(self, yt, ten, ghi_chu=None, bat_dau=None, ket_thuc=None):
        self.web.video.append(yt)
        self.khoi.append({"t": "video", "yt": yt, "ten": ten, "ghi_chu": ghi_chu,
                          "bat_dau": bat_dau, "ket_thuc": ket_thuc})

    def doc_them(self, *link):
        """link = (ten, url) hoac (ten, url, ghi_chu)"""
        self.khoi.append({"t": "doc_them", "link": [
            {"ten": l[0], "url": l[1], "ghi_chu": l[2] if len(l) > 2 else None} for l in link]})

    def demo_tb_tv(self, tieu_de, huong_dan, gia_tri, sua):
        self.khoi.append({"t": "demo_tb_tv", "tieu_de": tieu_de, "huong_dan": huong_dan,
                          "gia_tri": gia_tri, "sua": sua})

    def demo_truot(self, tieu_de, huong_dan, dieu_kien, moc, nhan_n, nhan_p, so_le_x=1,
                   bat_dau=0):
        self.khoi.append({"t": "demo_truot", "tieu_de": tieu_de, "huong_dan": huong_dan,
                          "dieu_kien": dieu_kien, "moc": moc, "nhan_n": nhan_n,
                          "nhan_p": nhan_p, "so_le_x": so_le_x, "bat_dau": bat_dau})

    def demo_khoang_cach(self, tieu_de, huong_dan, cot, diem, mien=None, nhan_thang_do=None):
        """Khoang cach Euclid giua 2 diem, hien tung buoc. diem = {"A": [..], "B": [..]} (sua
        duoc tren web). mien = [[min, max], ...] tung cot -> hien o chon 'dua ve 0 - 1'."""
        assert len(diem) == 2 and all(len(v) == len(cot) for v in diem.values())
        self.khoi.append({"t": "demo_khoang_cach", "tieu_de": tieu_de, "huong_dan": huong_dan,
                          "cot": cot, "diem": diem, "mien": mien, "nhan_thang_do": nhan_thang_do})

    def demo_tung_buoc(self, tieu_de, huong_dan, nhan_chon, cot, lua_chon, mac_dinh=0):
        """Thuat toan lap: lua_chon = [(nhan, [[o, o, ...], ...]), ...] — dong dau la buoc 0.
        Hoc sinh chon phuong an, bam 'Buoc tiep' de hien them tung dong."""
        self.khoi.append({"t": "demo_tung_buoc", "tieu_de": tieu_de, "huong_dan": huong_dan,
                          "nhan_chon": nhan_chon, "cot": cot, "mac_dinh": mac_dinh,
                          "lua_chon": [{"nhan": n, "dong": d} for n, d in lua_chon]})

    def demo_truc(self, tieu_de, huong_dan, nhan, gia_tri, so_le=2, tran=None):
        """Bieu do cot + thanh truot doi diem bat dau cua truc dung (bieu do 'noi doi')."""
        self.khoi.append({"t": "demo_truc", "tieu_de": tieu_de, "huong_dan": huong_dan,
                          "nhan": nhan, "gia_tri": gia_tri, "so_le": so_le, "tran": tran})

    def demo_phan_tan(self, tieu_de, huong_dan, bo, bat_dau=0):
        """bo = [{"r": "0,9", "doc": "...", "x": [0..1], "y": [0..1]}, ...] — thanh truot doi bo diem."""
        self.khoi.append({"t": "demo_phan_tan", "tieu_de": tieu_de, "huong_dan": huong_dan,
                          "bo": bo, "bat_dau": bat_dau})

    def demo_ke_duong(self, tieu_de, huong_dan, diem, mien, a, b, tot, nhan_x, nhan_y,
                      vach_x=None, vach_y=None, nhan_a=None, nhan_b=None, nhan_tot=None,
                      nhan=None):
        """Tu ke duong y = a*x + b: diem = [[x, y]...]; mien = {"x": [lo, hi], "y": [lo, hi]};
        a, b = {"min", "max", "buoc", "dau", "so_le"}; tot = {"a", "b", "sse"} (duong cua may).
        nhan = [0/1 ...] -> che do PHAN LOAI: dem diem sai phia, do le; tot = {"a", "b", "le"}."""
        self.khoi.append({"t": "demo_ke_duong", "id": "kd%d" % len(self.khoi), "tieu_de": tieu_de,
                          "huong_dan": huong_dan, "diem": diem, "mien": mien, "a": a, "b": b,
                          "tot": tot, "nhan_x": nhan_x, "nhan_y": nhan_y, "vach_x": vach_x or [],
                          "vach_y": vach_y or [], "nhan_a": nhan_a, "nhan_b": nhan_b,
                          "nhan_tot": nhan_tot, "nhan": nhan})

    def tuong_tac(self, loai, tieu_de, huong_dan, **du_lieu):
        """Khoi tuong tac trong assets/tuong_tac.js: tra_bang, du_doan_tu, phan_tan_3d, loc_bang,
        histogram, chay_tung_dong. Moi so lieu phai do notebook/script chay that tinh san."""
        assert loai in ("tra_bang", "du_doan_tu", "phan_tan_3d", "loc_bang", "histogram", "chay_tung_dong",
                        "keo_diem", "duong_thang", "mat_3d", "cong_tac", "chia_du_lieu", "bieu_do_hop", "phan_tan_2d", "knn", "mat_phang", "nguong_nham_lan", "chia_nhanh", "nhan_bayes", "kiem_dinh_cheo", "can_tieu_chi", "kmeans_buoc", "me_cung", "chuoi_du_bao", "app_thu", "no_ron",
                        "pixel", "xac_suat"), loai
        self.khoi.append(dict(t=loai, tieu_de=tieu_de, huong_dan=huong_dan, **du_lieu))

    def cau(self, *qs):
        self.checkpoint.extend(qs)


class BaiWeb:
    def __init__(self, bai, tieu_de, phan, cau_hoi, gioi_thieu, thu_muc_bai, thoi_gian="≈ 22 phút",
                 muc_tieu=None, khoa=None, truong=None, khoi=None, ds_lop=None,
                 khoa_cc=None, tien_to_luu=None):
        khoa, truong, khoi = khoa or KHOA["ten_khoa"], truong or KHOA["truong"], khoi or KHOA["khoi"]
        khoa_cc, tien_to_luu = khoa_cc or KHOA["khoa_cc"], tien_to_luu or KHOA["tien_to_luu"]
        self.bai, self.tieu_de, self.phan, self.cau_hoi = bai, tieu_de, phan, cau_hoi
        m = re.match(r"(\d\d)\. (.+)", os.path.basename(os.path.dirname(os.path.abspath(thu_muc_bai))))
        if m:  # nhan phan lay theo thu muc module, vd "Module 03 · Introduction to AI"
            self.phan = "Module %s · %s" % (m.group(1), m.group(2))
        self.gioi_thieu = gioi_thieu
        self.muc_tieu = muc_tieu or []
        self.khoa, self.truong, self.khoi = khoa, truong, khoi
        self.ds_lop = ds_lop or KHOA.get("ds_lop") or ["10A%d" % i for i in range(1, 9)]
        self.khoa_cc, self.tien_to_luu = khoa_cc, tien_to_luu
        self.hinh_ngoai_chu_giai = {}
        self.ma = "bai%02d" % bai if isinstance(bai, int) else str(bai).lower()
        self.nhan = "Bài %s" % bai
        self.thu_muc_bai = thu_muc_bai
        self.thoi_gian = thoi_gian
        self.muoi = "LSTS-ML1-WEB|" + self.ma
        self.chang_ds, self.ngan_hang, self.video = [], [], []
        self.anh_dung = {}
        p = os.path.join(thu_muc_bai, "Assets", "URL_GOC.json")
        self.url_goc = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
        self._n = 0

    # ------------------------------------------------ anh
    def anh(self, ten):
        p = os.path.join(self.thu_muc_bai, "Assets", ten + ".png")
        assert os.path.exists(p), "Khong co hinh: " + ten
        local = "img/%s.png" % _slug(ten)
        self.anh_dung[ten] = local
        if ten in self.url_goc:
            g = self.url_goc[ten]
            ten_trang = g.get("ten_trang") or _ten_trang(g["trang"])
            return {"src": g["url"], "du_phong": local,
                    "nguon": {"ten": "GeeksforGeeks — " + ten_trang, "url": g["trang"]}}
        return {"src": local}

    def chang(self, ten, ten_ngan, phut, muc_tieu, khoi_dong=None):
        c = Chang(self, ten, ten_ngan, phut, muc_tieu, khoi_dong)
        self.chang_ds.append(c)
        return c

    # ------------------------------------------------ cau hoi
    def _id(self):
        self._n += 1
        return "%s-q%d" % (self.ma, self._n)

    def _goc(self, k, q, giai, img, goi_y=None):
        d = {"k": k, "id": self._id(), "q": q, "giai": giai}
        if goi_y:
            d["goi_y"] = goi_y
        if img:
            d["img"] = self.anh(img)
        return d

    def mc(self, q, dung, nhieu, giai, img=None, goi_y=None):
        d = self._goc("mc", q, giai, img, goi_y)
        d["a"] = [dung] + list(nhieu)
        d["_dung"] = dung
        d["h"] = bam("%s|%s|%s" % (self.muoi, d["id"], dung))
        return d

    def ma_(self, q, dung, nhieu, giai, img=None, goi_y=None):
        n = len(dung)
        de = "%s <b>(Chọn %d đáp án đúng.)</b>" % (q, n)
        d = self._goc("ma", de, giai, img, goi_y)
        d["a"] = list(dung) + list(nhieu)
        d["_dung"] = list(dung)
        d["h"] = bam("%s|%s|%s" % (self.muoi, d["id"], SEP.join(sorted(dung))))
        return d

    def sx(self, q, thu_tu, giai, img=None, goi_y=None):
        d = self._goc("sx", q, giai, img, goi_y)
        d["a"] = list(thu_tu)
        d["_dung"] = list(thu_tu)
        d["h"] = bam("%s|%s|%s" % (self.muoi, d["id"], SEP.join(thu_tu)))
        return d

    def dd(self, q, mau, cho_trong, giai, img=None, goi_y=None):
        """mau co {0}, {1}...; cho_trong = [(dung, [nhieu...]), ...]"""
        d = self._goc("dd", q, giai, img, goi_y)
        d["mau"] = mau
        d["o"] = [[a] + list(b) for a, b in cho_trong]
        d["_dung"] = [a for a, _ in cho_trong]
        d["h"] = bam("%s|%s|%s" % (self.muoi, d["id"], SEP.join(a for a, _ in cho_trong)))
        return d

    def ds(self, q, dung, giai, img=None, goi_y=None):
        d = self._goc("ds", q, giai, img, goi_y)
        d["_dung"] = "Đúng" if dung else "Sai"
        d["h"] = bam("%s|%s|%s" % (self.muoi, d["id"], d["_dung"]))
        return d

    def cuoi(self, *qs):
        self.ngan_hang.extend(qs)

    # ------------------------------------------------ kiem tra
    def _kiem(self, qs, noi, can_goi_y=False):
        loi = []
        MO_HO = ("cả ba", "tất cả các", "tất cả đều", "không câu nào", "cả a", "cả b", "a và b")
        for q in qs:
            ten = "%s %s" % (noi, q["id"])
            if can_goi_y and not q.get("goi_y"):
                loi.append(ten + ": checkpoint chang can goi_y (goi y lan sai dau, khong lo dap an)")
            if q.get("goi_y"):
                for dg in (q["_dung"] if isinstance(q["_dung"], list) else [q["_dung"]]):
                    if len(dg) > 3 and dg in q["goi_y"]:
                        loi.append(ten + ": goi_y lo dap an '%s'" % dg)
            for pa in q.get("a", []) + [x for o in q.get("o", []) for x in o]:
                t = re.sub("<[^>]+>", "", pa).strip().lower()
                if any(t.startswith(m) for m in MO_HO) or re.fullmatch(r"[a-d]", t):
                    loi.append(ten + ": phuong an mo ho '%s'" % pa)
            if re.search(r"\b(các em|mỗi em|em hãy|em có)\b", q["q"] + q.get("giai", "")):
                loi.append(ten + ": goi 'em'")
            if not q.get("giai"):
                loi.append(ten + ": thieu loi giai thich")
            if q["k"] in ("mc", "ma"):
                a = q["a"]
                if len(set(a)) != len(a):
                    loi.append(ten + ": phuong an trung")
                if q["k"] == "mc" and len(a) != 4:
                    loi.append(ten + ": mc can 4 phuong an")
                if q["k"] == "ma" and not (4 <= len(a) <= 6 and 2 <= len(q["_dung"]) < len(a)):
                    loi.append(ten + ": ma can 4-6 phuong an, >= 2 dung")
                dai = [len(re.sub("<[^>]+>", "", x)) for x in a]
                if max(dai) - min(dai) > 30:
                    loi.append(ten + ": chenh do dai %d > 30 %s" % (max(dai) - min(dai), a))
                if q["k"] == "mc" and dai[0] - max(dai[1:]) > 10:
                    loi.append(ten + ": dap an dung dai hon nhieu qua 10: " + a[0])
            if q["k"] == "sx" and not (3 <= len(q["a"]) <= 6 and len(set(q["a"])) == len(q["a"])):
                loi.append(ten + ": sx can 3-6 buoc khac nhau")
            if q["k"] == "dd":
                if q["mau"].count("{") != len(q["o"]):
                    loi.append(ten + ": so cho trong khong khop")
                for o in q["o"]:
                    if len(o) < 3 or len(set(o)) != len(o):
                        loi.append(ten + ": cho trong can >= 3 lua chon khac nhau")
        return loi

    # ------------------------------------------------ ghi
    def ghi(self, so_cau=10, dat=8, co_cau=None, chan_trang=None):
        co_cau = co_cau or {"mc": 4, "ma": 2, "sx": 1, "dd": 2, "ds": 1}
        assert sum(co_cau.values()) == so_cau
        loi = []
        for i, c in enumerate(self.chang_ds, 1):
            if not c.checkpoint:
                loi.append("chang %d: thieu checkpoint" % i)
            loi += self._kiem(c.checkpoint, "chang %d" % i, can_goi_y=True)
        loi += self._kiem(self.ngan_hang, "cuoi")
        for k, n in co_cau.items():
            co = sum(1 for q in self.ngan_hang if q["k"] == k)
            if co < 2 * n:
                loi.append("ngan hang cuoi: dang %s chi co %d cau, can >= %d" % (k, co, 2 * n))
        for ten, co in self.hinh_ngoai_chu_giai.items():
            if ten in self.url_goc and not co:
                loi.append("hinh ngoai '%s' thieu chu giai thuat ngu tieng Anh" % ten)
        for l in loi:
            print("  LOI:", l)
        assert not loi, "%d loi — chua ghi web" % len(loi)

        ra = os.path.join(WEB, self.ma)
        os.makedirs(os.path.join(ra, "img"), exist_ok=True)
        for f in os.listdir(os.path.join(ra, "img")):
            os.remove(os.path.join(ra, "img", f))
        for ten, local in self.anh_dung.items():
            shutil.copy(os.path.join(self.thu_muc_bai, "Assets", ten + ".png"),
                        os.path.join(ra, local))

        def sach(q):
            return {k: v for k, v in q.items() if not k.startswith("_")}
        data = {
            "bai": self.bai, "ma": self.ma, "nhan": self.nhan, "tieu_de": self.tieu_de,
            "phan": self.phan, "cau_hoi": self.cau_hoi, "gioi_thieu": self.gioi_thieu,
            "thoi_gian": self.thoi_gian, "muoi": self.muoi, "muc_tieu": self.muc_tieu,
            "du_lieu": du_lieu_cua_bai(self.thu_muc_bai),
            "khoa": self.khoa, "truong": self.truong, "khoi": self.khoi, "ds_lop": self.ds_lop,
            "khoa_cc": self.khoa_cc, "tien_to_luu": self.tien_to_luu,
            "chang": [{"ten": c.ten, "ten_ngan": c.ten_ngan, "phut": c.phut,
                       "muc_tieu": c.muc_tieu, "khoi_dong": c.khoi_dong, "khoi": c.khoi,
                       "checkpoint": [sach(q) for q in c.checkpoint]} for c in self.chang_ds],
            "cuoi": {"so_cau": so_cau, "dat": dat, "co_cau": co_cau,
                     "ngan_hang": [sach(q) for q in self.ngan_hang]},
            "chan_trang": chan_trang or CHAN_TRANG,
        }
        from chuan_hoa_ky_hieu import chuan_hoa_bai
        data = chuan_hoa_bai(data, bam)
        js = "window.BAI = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"
        open(os.path.join(ra, "data.js"), "w", encoding="utf-8").write(js)
        import bang_mau as _BM                       # mau theo chu de khoa (khoa_hoc.json "chu_de")
        open(os.path.join(WEB, "assets", "chu_de.css"), "w", encoding="utf-8").write(_BM.css_bien())
        open(os.path.join(ra, "index.html"), "w", encoding="utf-8").write(gan_phien_ban(HTML % {
            "tieu_de": "%s — %s" % (self.nhan, self.tieu_de), "ten_ngan": KHOA["ten_ngan"]}))
        _cap_nhat_khoa(self)
        n_cp = sum(len(c.checkpoint) for c in self.chang_ds)
        print("WEB %s: %d chang | %d cau checkpoint | ngan hang cuoi %d cau %s | %d hinh "
              "(%d nhung tu GfG) | %d video" % (
                  self.ma, len(self.chang_ds), n_cp, len(self.ngan_hang),
                  {k: sum(1 for q in self.ngan_hang if q["k"] == k) for k in co_cau},
                  len(self.anh_dung), sum(1 for t in self.anh_dung if t in self.url_goc),
                  len(self.video)))
        return ra

    def dap_an_giao_vien(self):
        """Bang dap an cho README giao vien (khong dua len web)."""
        d = []
        for i, c in enumerate(self.chang_ds, 1):
            for q in c.checkpoint:
                d.append(("Chặng %d" % i, q))
        for q in self.ngan_hang:
            d.append(("Cuối bài", q))
        return d


def gan_phien_ban(html):
    """Them ?v=<bam noi dung> vao style.css / app.js / tuong_tac.js / khoa.js — trinh duyet hoc sinh
    tai ban moi ngay sau moi lan cap nhat, khong dung ban cu trong bo nho dem."""
    import hashlib
    import re as _re

    def thay(m):
        p = os.path.join(WEB, "assets", m.group(2))
        v = hashlib.md5(open(p, "rb").read()).hexdigest()[:8] if os.path.exists(p) else "0"
        return "%sassets/%s?v=%s" % (m.group(1), m.group(2), v)
    return _re.sub(r'(\.\./|)assets/(style\.css|chu_de\.css|app\.js|tuong_tac\.js|khoa\.js)(\?v=\w+)?', thay, html)


def _ten_trang(url):
    s = url.rstrip("/").split("/")[-1].replace("-", " ")
    return s[:1].upper() + s[1:]


CHAN_TRANG = ("%s · %s. " % (KHOA["truong"], KHOA["ten_khoa"]) +
              
              "Hình ảnh và video từ nguồn ngoài được nhúng trực tiếp từ trang gốc, ghi nguồn "
              "ngay dưới hình, <b>chỉ dùng cho mục đích học tập</b>; bản quyền thuộc tác giả "
              "gốc. Hình không ghi nguồn do giáo viên tự vẽ từ dữ liệu của lớp.")

HTML = """<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(tieu_de)s · %(ten_ngan)s</title>
<link rel="icon" href="../assets/logo_lsts.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/style.css">
<link rel="stylesheet" href="../assets/chu_de.css">
</head>
<body>
<div id="app"></div>
<noscript>Trang này cần bật JavaScript.</noscript>
<script src="data.js"></script>
<script src="../assets/tuong_tac.js"></script>
<script src="../assets/app.js"></script>
</body>
</html>
"""


def _cap_nhat_khoa(b):
    """_Web/assets/khoa.js: danh sach bai da co trang — trang chu va trang kiem tra doc."""
    p = os.path.join(WEB, "assets", "khoa.js")
    ds = {}
    if os.path.exists(p):
        txt = open(p, encoding="utf-8").read()
        ds = {d["ma"]: d for d in json.loads(txt[txt.index("["):txt.rindex("]") + 1])}
    ds[b.ma] = {"ma": b.ma, "bai": b.bai, "nhan": b.nhan, "tieu_de": b.tieu_de, "phan": b.phan}
    thu = sorted(ds.values(), key=lambda d: str(d["ma"]))
    open(p, "w", encoding="utf-8").write("window.KHOA = " + json.dumps(thu, ensure_ascii=False,
                                                                         indent=1) + ";\n")
