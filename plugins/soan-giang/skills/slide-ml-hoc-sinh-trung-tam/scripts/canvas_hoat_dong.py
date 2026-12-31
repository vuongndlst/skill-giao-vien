# -*- coding: utf-8 -*-
"""File Word ĐĂNG CANVAS cho hoạt động cặp đôi / nhóm của từng bài — ngắn gọn, chỉ nội dung đăng.

Nội dung lấy thẳng từ notebook học sinh (không gõ tay), nên luôn khớp notebook:
  - Bài lý thuyết (…_ThuThachCap_HocSinh.ipynb): bảng "Phần | Con làm gì" ở ô đầu + thẻ nhiệm vụ từng phần
    (bỏ các bước "Chạy ô …") -> Yêu cầu 1, 2, … · Nâng cao (nếu xong sớm).
  - Bài thực hành (…_Nhom.ipynb): mục tiêu từng "Bước N" -> Yêu cầu; Mở rộng; báo cáo Canva.
  - Dự án (Bài 32 – 34): mỗi buổi một file, theo "(buổi N)" trong tiêu đề từng bước.
Quy tắc đặt tên + Nộp bài: share link notebook, nộp link lên Canvas (thực hành / dự án thêm link Canva).

Chạy:  python canvas_hoat_dong.py            (mọi bài)
       python canvas_hoat_dong.py 5 11       (chỉ Bài 5 và 11)
Ghi: <thư mục bài>/Canvas_HoatDongCap_BaiNN.docx | Canvas_HoatDongNhom_BaiNN.docx
File đã bị thầy sửa tay (mã băm khác lần ghi trước) -> sao lưu vào _Backup/Sửa tay/ trước khi ghi đè.
"""
import glob
import json
import os
import re
import sys

from docx import Document
from docx.shared import Pt, RGBColor

CHUNG = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(CHUNG))
sys.path.insert(0, CHUNG)
import lib_slide  # noqa: E402  (bao_ve_sua_tay, _ghi_dau)

from khoa_hoc import K as KHOA  # noqa: E402
HAN = KHOA["han_nop"]
FONT = "Arial"


# ------------------------------------------------------------------ đọc notebook
def _o(nb):
    return [("".join(c["source"]), c["cell_type"]) for c in nb["cells"]]


def _sach(t):
    """Bỏ ký hiệu markdown: **, *, `, > ở đầu dòng."""
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"\1", t)
    return t.replace("`", "").strip()


def _buoc_the(md):
    """Các bước trong một thẻ nhiệm vụ ('> 1. …')."""
    return [_sach(m) for m in re.findall(r"^> \d+\. (.+)$", md, re.M)]


def _muc_tieu(md):
    m = re.search(r"🎯 Mục tiêu:\*\*\s*(.+)", md)
    return _sach(m.group(1)) if m else ""


def _cau_hoi(md, nhan):
    m = re.search(r"\*\*%s:\*\*\s*\*(.+?)\*" % nhan, md)
    return _sach(m.group(1)) if m else ""


def doc_cap(f):
    """Notebook thử thách cặp đôi -> dict nội dung."""
    o = _o(json.load(open(f, encoding="utf-8")))
    dau = o[0][0]
    ten = dau.split("\n")[0].split(" — ")[-1].strip()
    bang = {k.strip(): v.strip() for k, v in re.findall(r"^\| *([^|]+?) *\| *([^|]+?) *\|$", dau, re.M)
            if k.strip() not in ("Phần", "---")}
    phan, hien = {}, None
    for md, loai in o:
        if loai != "markdown":
            continue
        m = re.search(r"^# PHẦN (\d+) — (.+?) \((\d+) phút\)", md, re.M)
        if m:
            hien = m.group(1)
            phan[hien] = {"phut": int(m.group(3)), "buoc": [], "o_tra_loi": False}
            continue
        if hien and "Ô TRẢ LỜI CỦA CON" in md:
            phan[hien]["o_tra_loi"] = True
        if hien and "📋 Nhiệm vụ" in md:
            phan[hien]["buoc"] += [b for b in _buoc_the(md) if not b.lower().startswith("chạy")]
        if re.search(r"^## (Ba câu|Nhật ký AI|Điều mang về)", md, re.M):
            hien = None
    return dict(ten=ten, cau_hoi=_cau_hoi(dau, "Câu hỏi cả buổi"), bang=bang, phan=phan)


def doc_nhom(f):
    """Notebook thực hành / dự án -> các bước, mở rộng."""
    o = _o(json.load(open(f, encoding="utf-8")))
    dau = o[0][0]
    ten = dau.split("\n")[0].split(" — ", 1)[-1].replace("Thực hành — ", "").strip()
    buoc, mo_rong, co_vai_tro = [], [], False
    for md, loai in o:
        if loai != "markdown":
            continue
        m = re.search(r"^## Bước (\d+) — (.+?)(?: \(buổi (\d)\))?$", md, re.M)
        if m and m.group(1) != "0":
            buoc.append(dict(so=int(m.group(1)), ten=m.group(2).strip(), buoi=int(m.group(3) or 0),
                             muc_tieu=_muc_tieu(md)))
        if md.lstrip("-\n ").startswith("## Mở rộng"):
            mo_rong = [_sach(x) for x in re.findall(r"^\d+\. (.+)$", md, re.M)]
        if "vai trò" in md.lower():
            co_vai_tro = True
    return dict(ten=ten, cau_hoi=_cau_hoi(dau, "Câu hỏi của dự án"), buoc=buoc, mo_rong=mo_rong,
                co_vai_tro=co_vai_tro)


# ------------------------------------------------------------------ viết Word
class Tep:
    def __init__(self):
        self.d = Document()
        st = self.d.styles["Normal"]
        st.font.name = FONT
        st.font.size = Pt(12)
        st.paragraph_format.space_after = Pt(4)

    def dong(self, *manh, dam=False, co=12, mau=None, sau=4):
        """manh: chuỗi, hoặc (chuỗi, True) để in đậm đoạn đó."""
        p = self.d.add_paragraph()
        p.paragraph_format.space_after = Pt(sau)
        for m in manh:
            t, b = (m, dam) if isinstance(m, str) else m
            r = p.add_run(t)
            r.bold = b
            r.font.size = Pt(co)
            r.font.name = FONT
            if mau:
                r.font.color.rgb = RGBColor.from_string(mau)
        return p

    def muc(self, t):
        p = self.dong("– " + t, sau=2)
        p.paragraph_format.left_indent = Pt(18)
        return p

    def luu(self, out):
        thu_muc = os.path.dirname(out)
        lib_slide.BAI_DIR = thu_muc                      # bao_ve_sua_tay / _ghi_dau đọc thư mục bài
        lib_slide.bao_ve_sua_tay(out)
        self.d.save(out)
        lib_slide._ghi_dau(out)
        print("Da ghi:", os.path.relpath(out, GOC))


def _ten_mau(so, nhom):
    ma = "Bai%02d" % so if isinstance(so, int) else "Bai" + so
    if nhom:
        return ma + "_Lop_NhomX", ma + "_10A1_Nhom3"
    return ma + "_LopBan1_HoTenBan1_LopBan2_HoTenBan2", ma + "_10A1_NguyenMinhAnh_10A5_TranBaoChau"


def _cham(s):
    return s if s.endswith((".", "?", "!")) else s + "."


def viet_cap(thu_muc, so, f):
    n = doc_cap(f)
    t = Tep()
    t.dong("Bài %d — %s" % (so, n["ten"]), dam=True, co=15, mau="0F172A")
    t.dong("Hoạt động cặp đôi trên notebook", dam=True, co=13, mau="2563EB", sau=8)
    t.dong("Làm theo cặp (2 bạn). Một bạn tải notebook ", (os.path.basename(f), True),
           " về, sau đó upload lên Google Colab (colab.research.google.com → File → Upload notebook) và share cho "
           "bạn cùng cặp (quyền Người chỉnh sửa). Dữ liệu đã có sẵn trong notebook. Sau đó 2 bạn thực hiện các "
           "yêu cầu sau trên notebook:", sau=8)
    if n["bang"].get("0"):
        t.dong(("Bắt đầu: ", True), n["bang"]["0"][0].upper() + n["bang"]["0"][1:] + ".")
    k = 0
    for so_phan in sorted(n["phan"], key=int):
        nhan = n["bang"].get(so_phan, "")
        if nhan.startswith("Nâng cao"):
            continue
        k += 1
        t.dong(("Yêu cầu %d: " % k, True), nhan.replace("Cơ bản — ", ""))
        buoc = n["phan"][so_phan]["buoc"]
        for b in buoc:
            t.muc(b)
        if n["phan"][so_phan]["o_tra_loi"] and not any("trả lời" in b.lower() for b in buoc):
            t.muc("Trả lời các câu hỏi ở Ô trả lời Phần %s." % so_phan)
    if n["bang"].get("Cuối"):
        k += 1
        t.dong(("Yêu cầu %d: " % k, True), "Hoàn thành " + n["bang"]["Cuối"].replace(" · ", " và ") +
               " ở cuối notebook.")
    nc = [v for kk, v in n["bang"].items() if v.startswith("Nâng cao")]
    if nc:
        t.dong(("Nâng cao — nếu xong sớm (không bắt buộc): ", True), _cham(nc[0].replace("Nâng cao — ", "")))
    t.dong("Mỗi lúc chỉ một bạn gõ, bạn kia đọc thẻ nhiệm vụ và kiểm tra kết quả; sang yêu cầu sau thì đổi vai.",
           sau=8)
    mau, vd = _ten_mau(so, False)
    t.dong(("Quy tắc đặt tên: ", True), "%s (viết liền, không dấu; ghi lớp của từng bạn vì hai bạn có thể khác lớp). Ví dụ: %s. "
           "Đổi tên trong Colab: File → Rename."
           % (mau, vd))
    t.dong(("Nộp bài: ", True), "Share link notebook (Share → Anyone with the link → Viewer) và nộp "
           "link lên Canvas. Mỗi bạn đều nộp link.")
    t.dong(("Hạn nộp: ", True), HAN + ".")
    t.luu(os.path.join(thu_muc, "Canvas_HoatDongCap_Bai%02d.docx" % so))


def _mo_dau_nhom(t, f, n):
    t.dong("Làm theo nhóm (4 bạn). Một bạn tải notebook ", (os.path.basename(f), True),
           " về, sau đó upload lên Google Colab (colab.research.google.com → File → Upload notebook) và share cho "
           "các bạn trong nhóm (quyền Người chỉnh sửa). Dữ liệu được nạp sẵn ở Bước 0, chỉ cần chạy. Sau đó nhóm "
           "thực hiện các yêu cầu sau trên notebook:", sau=6)
    if n["cau_hoi"]:
        t.dong(("Câu hỏi của dự án: ", True), n["cau_hoi"], sau=6)


def _cuoi_nhom(t, so, nop, du_an=False):
    mau, vd = _ten_mau(so, True)
    t.dong(("Quy tắc đặt tên: ", True), ("%s (viết liền, không dấu) — dùng cho cả notebook và " + ("poster" if du_an else "slide") + " Canva. "
           "Ví dụ: %s.") % (mau, vd))
    t.dong(("Nộp bài: ", True), nop + " Mỗi nhóm nộp một lần, ghi đủ tên thành viên.")
    t.dong(("Hạn nộp: ", True), HAN + ".")


def viet_thuc_hanh(thu_muc, so, f):
    n = doc_nhom(f)
    t = Tep()
    t.dong("Bài %d — Thực hành: %s" % (so, n["ten"]), dam=True, co=15, mau="0F172A")
    t.dong("Hoạt động nhóm trên notebook", dam=True, co=13, mau="2563EB", sau=8)
    _mo_dau_nhom(t, f, n)
    k = 0
    for b in n["buoc"]:
        k += 1
        if "Nhật ký AI" in b["ten"]:
            t.dong(("Yêu cầu %d: " % k, True), "Điền Nhật ký AI" + (" và bảng vai trò" if n["co_vai_tro"] else "") +
                   " trong notebook.")
        else:
            t.dong(("Yêu cầu %d: " % k, True), b["ten"] + (" — " + b["muc_tieu"] if b["muc_tieu"] else ""))
    k += 1
    t.dong(("Yêu cầu %d: " % k, True), "Làm slide báo cáo trên Canva theo template Template_BaoCao_ThucHanh; "
           "trình bày 5 phút trước lớp.")
    if n["mo_rong"]:
        t.dong(("Mở rộng — nếu xong sớm (không bắt buộc):", True))
        for m in n["mo_rong"]:
            t.muc(m)
    t.dong("Trước khi nộp: Runtime → Restart and run all, chạy hết không lỗi.", sau=8)
    _cuoi_nhom(t, so, "Share link notebook (Share → Anyone with the link → Viewer) và link slide Canva (Share → Anyone with the link → Can view), nộp cả "
                      "hai link lên Canvas.")
    t.luu(os.path.join(thu_muc, "Canvas_HoatDongNhom_Bai%02d.docx" % so))


# Dự án: việc riêng từng buổi (khớp slide nộp bài của Bài 32 – 34)
DU_AN = {
    1: dict(dau=["Chọn một đề trong Ngân hàng đề ở đầu notebook.",
                 "Điền Phiếu đề xuất (câu hỏi dự án, dữ liệu, loại bài toán)."],
            nop="Share link notebook (Share → Anyone with the link → Viewer) và nộp link lên Canvas; ghi tên đề và câu hỏi dự án trong ô "
                "bình luận."),
    2: dict(cuoi=["Làm bản nháp poster một trang trên Canva theo Template_Poster_DuAn."],
            nop="Share link notebook đủ 6 bước (Share → Anyone with the link → Viewer) và link poster nháp (Canva: Anyone with the link → Can view), nộp cả hai link lên Canvas."),
    3: dict(dau=["Hoàn thiện poster (ô Kết luận có số, so với mốc, nêu giới hạn sử dụng).",
                 "Trình bày poster theo kiểu triển lãm; xem poster nhóm bạn và viết phiếu nhận xét."],
            nop="Share link poster hoàn chỉnh (Canva: Anyone with the link → Can view), link notebook cuối "
                "cùng (Viewer) và nộp lên Canvas cùng ảnh chụp các phiếu nhận xét nhóm nhận được."),
}


def viet_du_an(thu_muc, f):
    n = doc_nhom(f)
    for buoi, cf in DU_AN.items():
        so = 31 + buoi
        t = Tep()
        t.dong("Bài %d — Dự án cuối khoá (buổi %d/3)" % (so, buoi), dam=True, co=15, mau="0F172A")
        t.dong("Hoạt động nhóm trên notebook", dam=True, co=13, mau="2563EB", sau=8)
        if buoi == 1:
            _mo_dau_nhom(t, f, n)
        else:
            t.dong("Làm tiếp trên notebook dự án ", (os.path.basename(f), True), " mà nhóm đã share ở buổi trước. "
                   "Nhóm thực hiện các yêu cầu sau:", sau=6)
        viec = list(cf.get("dau", []))
        for b in n["buoc"]:
            if "Nhật ký AI" in b["ten"]:
                if buoi == 2:
                    viec.append("Điền Nhật ký AI" + (" và bảng vai trò" if n["co_vai_tro"] else "") + ".")
            elif b["buoi"] == buoi:
                viec.append("Bước %d — %s: %s" % (b["so"], b["ten"], b["muc_tieu"]))
        viec += cf.get("cuoi", [])
        for k, v in enumerate(viec, 1):
            t.dong(("Yêu cầu %d: " % k, True), v)
        if buoi == 2 and n["mo_rong"]:
            t.dong(("Mở rộng — nếu xong sớm (không bắt buộc):", True))
            for m in n["mo_rong"]:
                t.muc(m)
        t.dong("Trước khi nộp: Runtime → Restart and run all, chạy hết không lỗi.", sau=8)
        _cuoi_nhom(t, "32-34", cf["nop"], du_an=True)
        t.luu(os.path.join(thu_muc, "Canvas_HoatDongNhom_Bai%02d.docx" % so))


# ------------------------------------------------------------------ chạy
def lam_bai(thu_muc):
    ten = os.path.basename(thu_muc)
    so = int(re.match(r"Lesson (\d+)", ten).group(1))
    colab = os.path.join(thu_muc, "Colab")
    cap = glob.glob(os.path.join(colab, "*_ThuThachCap_HocSinh.ipynb"))
    nhom = glob.glob(os.path.join(colab, "*_Nhom.ipynb"))
    if "Dự án" in ten and nhom:
        viet_du_an(thu_muc, nhom[0])
    elif cap:
        viet_cap(thu_muc, so, cap[0])
    elif nhom:
        viet_thuc_hanh(thu_muc, so, nhom[0])
    else:
        print("Bo qua (khong co notebook cap/nhom):", ten)


if __name__ == "__main__":
    chon = {int(x) for x in sys.argv[1:]}
    for d in sorted(glob.glob(os.path.join(GOC, "[01][0-9]. *", "Lesson *"))):
        so = int(re.match(r"Lesson (\d+)", os.path.basename(d)).group(1))
        if not chon or so in chon:
            lam_bai(d)
