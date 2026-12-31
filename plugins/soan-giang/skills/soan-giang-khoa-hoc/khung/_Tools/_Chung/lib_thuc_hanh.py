# -*- coding: utf-8 -*-
"""Slide va notebook dung chung cho BUOI THUC HANH NHOM (Bài 11 - Bài 27), theo
_ThucHanh/KHUNG_THUC_HANH.md: 80 phut, 6 buoc, 4 vai, bao cao 5 phut tren Canva, rubric 10 diem.

Slide — moi buoi goi theo thu tu:
  bia_th · hook (tu viet) · CP1 (tu viet) · du_an · du_lieu (tu viet) · sau_buoc · vai_tro ·
  tien_trinh · ai_va_nop · rubric_th · bao_cao · ket_qua_th (x2-3) · CP2 (tu viet) ·
  ghi_bai (lib_mach) · dan_do_th
Notebook — SoTayTH: mot ham noi_dung(nb) chay HAI lan (ban nhom / ban tham khao).
"""
import io
import json
import os

from lib_mach import *   # noqa
from lib_notebook import _md, _code, chay_thu

GHI_TH = ("Mạch buổi thực hành: giới thiệu 8' → nhóm làm notebook 42' (người trình bày làm "
          "slide từ phút 30) → báo cáo 25' → kết quả tham khảo, nhận xét 5'.")

RUBRIC = [
    ("Quy trình dữ liệu", "3,0", "Khám phá, làm sạch, EDA đủ; mỗi bước ghi rõ vấn đề và cách xử lý",
     "Đủ bước nhưng làm sạch sơ sài hoặc thiếu số liệu trước/sau",
     "Thiếu một bước; biểu đồ không có nhận xét", "Chỉ chạy code mẫu, không có bước nào của nhóm"),
    ("Model và đánh giá", "2,5", "Chia train/test, có chỉ số, so với mốc đoán bừa, chỉ ra model sai ở đâu",
     "Có chỉ số và chia train/test, thiếu so sánh mốc", "Có model nhưng đo trên chính dữ liệu train",
     "Không có model hoặc kết quả không chạy được"),
    ("Trình bày", "2,0", "Đúng 5 phút, đủ các phần, biểu đồ đủ nhãn, kết luận trả lời câu hỏi",
     "Quá giờ ≤ 1 phút hoặc một biểu đồ thiếu nhãn", "Slide nhiều chữ, đọc slide, kết luận mơ hồ",
     "Không trả lời được câu hỏi của dự án"),
    ("Hiểu và vấn đáp", "1,5", "Thành viên được gọi ngẫu nhiên giải thích đúng code và kết quả",
     "Giải thích đúng nhưng cần gợi ý", "Chỉ một bạn giải thích được",
     "Không bạn nào giải thích được phần mình làm"),
    ("Hợp tác và nhật ký AI", "1,0", "Vai trò rõ; nhật ký AI ghi đủ hỏi gì, AI trả lời gì, nhóm kiểm chứng gì",
     "Có nhật ký nhưng thiếu phần kiểm chứng", "Nhật ký sơ sài hoặc chỉ một bạn làm",
     "Không có nhật ký AI / không rõ ai làm gì"),
]
RUBRIC_KHONG_MODEL = ("Kết luận từ dữ liệu", "2,5",
                      "Kết luận trả lời câu hỏi, có số và cỡ nhóm, nói “đi cùng” không nói “gây ra”, "
                      "nêu hạn chế", "Có số liệu nhưng thiếu cỡ nhóm hoặc thiếu hạn chế",
                      "Kết luận không có số, hoặc nói “gây ra”", "Không có kết luận")
# Buoi gom nhom (K-Means, khong co nhan): co_model="gom_nhom" -> tieu chi 2 cham chon k, dien giai
RUBRIC_GOM_NHOM = ("Gom nhóm và diễn giải", "2,5",
                   "Đưa về cùng thang đo, chọn k có lý do (khuỷu tay + mục đích), đặt tên nhóm từ "
                   "tâm, nêu nhóm chưa ổn", "Chọn k có lý do nhưng tên nhóm chưa dựa vào tâm",
                   "Quên thang đo hoặc chọn k không giải thích", "Không chạy được K-Means")

VAI = [("Người lo dữ liệu", "Đọc mô tả dữ liệu, dẫn bước 1–2"),
       ("Người viết code", "Gõ notebook, giữ code chạy từ đầu tới cuối"),
       ("Người kiểm chứng", "Kiểm tra từng con số, đối chiếu phần AI viết, ghi nhật ký AI"),
       ("Người trình bày", "Làm slide Canva từ phút 30, trình bày 5 phút")]


# ================================================================== SLIDE
def bia_th(prs, so, ten, cau_hoi):
    sl = bia(prs, KHOA["bia"], "BÀI %d — THỰC HÀNH: %s"
             % (so, ten.upper()), "Tiết thực hành riêng · 80 phút · nhóm 4 bạn", cau_hoi)
    them_notes(sl, "Không giảng. Vào thẳng slide 2.\n" + GHI_TH)
    return sl


def du_an(prs, nguon, cau_hoi_du_an, san_pham, co_model):
    sl = slide(prs, "Dự án hôm nay", nhan_chip="DỰ ÁN")
    the(sl, Inches(0.75), sl._y_body + Inches(0.2), Inches(5.9), Inches(3.4), "Câu hỏi của dự án",
        [cau_hoi_du_an], size_nd=19)
    the(sl, Inches(6.9), sl._y_body + Inches(0.2), Inches(5.68), Inches(3.4), "Nguồn và sản phẩm",
        nguon + [""] + san_pham, size_nd=15.5)
    dai(sl, Inches(5.7), "Buổi này gom nhóm, không có nhãn — bước 4 là “Gom nhóm”." if
        co_model == "gom_nhom" else "Buổi này có model — làm đủ 6 bước." if co_model else
        "Buổi này chưa có model — bước 4 là “Kết luận từ dữ liệu”.", size=18)
    them_notes(sl, "Đọc câu hỏi dự án to cho cả lớp. Nói rõ: câu trả lời phải có SỐ LIỆU đi kèm.\n"
                   "Link dự án, dữ liệu, notebook đã có trên Canvas.")
    return sl


def sau_buoc(prs, viec, co_model):
    """viec = 6 dong 'nhom lam gi hom nay' cho buoc 1..6."""
    ten = ["1 · Khám phá", "2 · Làm sạch", "3 · EDA",
           "4 · Gom nhóm" if co_model == "gom_nhom" else "4 · Model" if co_model else
           "4 · Kết luận", "5 · Đánh giá", "6 · Nhật ký AI"]
    sl = slide(prs, "Sáu bước bắt buộc", nhan_chip="NHIỆM VỤ")
    bang(sl, sl._y_body + Inches(0.15), ["Bước", "Hôm nay nhóm làm gì"],
         [[t, v] for t, v in zip(ten, viec)], rong=[1.1, 4.6], size=15, cao_dong=Inches(0.62))
    dai(sl, Inches(6.35), "Notebook và slide báo cáo đi đúng thứ tự sáu bước này.", size=16,
        cao=Inches(0.7))
    them_notes(sl, "Các bước đã có thẻ nhiệm vụ trong notebook. Mỗi bước kết thúc bằng một ô "
                   "'Nhận xét của nhóm' có con số.")
    return sl


def vai_tro(prs):
    sl = slide(prs, "Bốn vai trong nhóm", nhan_chip="NHÓM 4 BẠN")
    bang(sl, sl._y_body + Inches(0.25), ["Vai", "Việc chính"], [list(v) for v in VAI],
         rong=[1.4, 3.6], size=17, cao_dong=Inches(0.72))
    dai(sl, Inches(5.5), "Đổi vai mỗi buổi. Ai cũng phải giải thích được mọi đoạn code.", size=18)
    them_notes(sl, "Nhóm tự chia vai trong 2 phút, ghi tên vào ô đầu notebook.\nVai đổi giữa các "
                   "buổi — giáo viên ghi lại để lần sau không trùng.")
    return sl


def tien_trinh(prs):
    sl = slide(prs, "Tiến trình", phu_de="80 phút · nhóm 4 bạn", icon_khoa="tien_trinh")
    luong(sl, sl._y_body + Inches(0.5), ["Giới thiệu\n0 – 8", "Làm notebook\n8 – 50",
                                         "Báo cáo\n50 – 75", "Tham khảo\n75 – 80"],
          size=17, cao=Inches(1.3))
    hai_cot(sl, sl._y_body + Inches(2.1),
            ("Từ phút 30", ["Người trình bày mở template trên Canva", "Dán biểu đồ, số liệu khi "
                                                                       "có"], XANH_DAM),
            ("Báo cáo", ["5 phút mỗi nhóm", "1 phút vấn đáp: gọi ngẫu nhiên một bạn"], TEAL),
            cao=Inches(1.6))
    them_notes(sl, "Lớp đông, không đủ giờ: một nửa số nhóm báo cáo trong tiết, nửa còn lại báo "
                   "cáo đầu buổi sau.\nĐặt đồng hồ đếm ngược trên màn hình.")
    return sl


def ai_va_nop(prs, ma):
    sl = slide(prs, "Dùng AI và nộp bài", nhan_chip="QUY ĐỊNH")
    hai_cot(sl, sl._y_body + Inches(0.3),
            ("Dùng Gemini trong Colab", ["Được hỏi, gợi ý code, bấm “Giải thích lỗi”",
                         "Ghi nhật ký: hỏi gì, AI trả lời gì, nhóm kiểm chứng gì",
                         "Không hiểu thì không đưa vào"], XANH_DAM),
            ("Nộp trên Canvas — %s" % ma, ["Link Canva: Bất kỳ ai có liên kết · Xem",
                                           "Link Colab: Người xem",
                                           "Mỗi nhóm nộp một lần, đủ tên"], TEAL),
            cao=Inches(2.7))
    dai(sl, Inches(5.7), "Template: Template_BaoCao_ThucHanh — xem thêm báo cáo mẫu.", size=17)
    them_notes(sl, "Gemini (biểu tượng ✨ trong Colab) dùng tài khoản trường — kiểm tra trước là đã bật. Nhóm dùng AI "
                   "khác cũng được, vẫn ghi nhật ký.\n"
                   "Template và báo cáo mẫu nằm trong thư mục _ThucHanh, đã đưa lên Canvas.\n"
                   "Vấn đáp: bất kỳ thành viên nào cũng có thể được hỏi về bất kỳ đoạn code nào.")
    return sl


def rubric_th(prs, co_model):
    sl = slide(prs, "Rubric chấm — 10 điểm", nhan_chip="RUBRIC")
    r = [list(x) for x in RUBRIC]
    if not co_model:
        r[1] = list(RUBRIC_KHONG_MODEL)
    elif co_model == "gom_nhom":
        r[1] = list(RUBRIC_GOM_NHOM)
    bang(sl, sl._y_body + Inches(0.4), ["Tiêu chí", "Điểm", "Tốt (đủ điểm)", "Khá", "Cần cố gắng", "Chưa đạt"],
         r, rong=[1.25, 0.55, 2.3, 1.75, 1.75, 1.75], size=11.5, cao_dong=Inches(0.9))
    them_notes(sl, "Rubric dùng chung cho mọi buổi thực hành." +
               ("" if co_model else "\nBuổi chưa có model: tiêu chí 2 chấm 'Kết luận từ dữ liệu'.") +
               ("\nBuổi gom nhóm: tiêu chí 2 chấm 'Gom nhóm và diễn giải' (không có nhãn, không "
                "có mốc)." if co_model == "gom_nhom" else ""))
    return sl


def bao_cao(prs, cau_hoi):
    sl = slide(prs, "Báo cáo: 5 phút mỗi nhóm", nhan_chip="CẢ LỚP")
    the_thoi_gian(sl, Inches(0.75), sl._y_body + Inches(0.1), "Báo cáo: 25 phút")
    n0 = moc(sl)
    hai_cot(sl, sl._y_body + Inches(0.7),
            ("Nhóm trình bày", ["5 phút theo 8 phần của template", "1 phút vấn đáp"], XANH_DAM),
            ("Câu hỏi của lớp", cau_hoi, TEAL), cao=Inches(2.2))
    o = moi(sl, n0)
    dai(sl, Inches(5.5), "Lắng nghe để hỏi — không để chấm điểm bạn.", size=18)
    hien_khi_bam(sl, [[o[3]]], "fade")
    them_notes(sl, "Vấn đáp: gọi ngẫu nhiên MỘT thành viên, chỉ vào một đoạn code, hỏi 'Dòng "
                   "này làm gì? Nếu bỏ đi thì sao?'.\nBẤM để hiện câu hỏi gợi ý cho lớp.")
    return sl


def ket_qua_th(prs, tieu, ve_trai, nhan_xet, ghi_chu, co=14.5):
    """Nhu lib_mach.ket_qua nhung tieu de tu dat. Chi chieu SAU khi cac nhom da bao cao."""
    sl = slide(prs, tieu, nhan_chip="THAM KHẢO")
    ve_trai(sl)
    hs = [hop(sl, Inches(7.95), sl._y_body + Inches(0.15 + 1.02 * i), Inches(4.65),
              Inches(0.95), "•  " + t, size=co, line=1.15, bold=(i == len(nhan_xet) - 1),
              color=DO if i == len(nhan_xet) - 1 else CHU) for i, t in enumerate(nhan_xet)]
    hien_khi_bam(sl, [[t] for t in hs], "fade")
    them_notes(sl, "CHỈ CHIẾU SAU KHI CÁC NHÓM ĐÃ BÁO CÁO.\n" + ghi_chu +
               "\nHỏi lớp trước mỗi cú bấm: 'Nhóm nào ra số giống / khác? Vì sao?'.")
    return sl


def dan_do_th(prs, ma, buoi_sau):
    sl = slide(prs, "Dặn dò", nhan_chip="NỘP BÀI")
    the(sl, Inches(0.75), Inches(1.4), Inches(12.03), Inches(3.3),
        "Nộp trên Canvas trước 23:59 Thứ 7 — %s" % ma,
        ["1. Link slide Canva (Bất kỳ ai có liên kết · Xem)", "",
         "2. Link notebook Colab (Người xem)", "", "Mỗi nhóm nộp một lần, ghi đủ tên thành viên."],
        size_nd=16)
    dai(sl, Inches(5.2), buoi_sau, size=17)
    them_notes(sl, "Chấm theo rubric 10 điểm. Nhóm chưa báo cáo: báo cáo đầu buổi sau.")
    return sl


# ================================================================== NOTEBOOK
class SoTayTH:
    """Notebook cua nhom. tham_khao=True -> ban giao vien (code day du, nhan xet mau)."""

    def __init__(self, so, tieu_de, cau_hoi, nhan=None):
        """nhan: ten buoi o tieu de notebook (mac dinh 'Bài <so> — Thực hành'; du an cuoi khoa tu dat)."""
        self.so, self.tieu_de, self.cau_hoi = so, tieu_de, cau_hoi
        self.nhan = nhan or "Bài %d — Thực hành" % so
        self.tham_khao = False
        self.cells = []

    def md(self, *l):
        self.cells.append(_md(*l))

    def code(self, *l):
        self.cells.append(_code(*l))

    def mo_dau(self, boi_canh, nguon, co_model, mo_ta_cot, luu_y=None):
        T = "BẢN THAM KHẢO — GIÁO VIÊN GIỮ" if self.tham_khao else "BẢN CỦA NHÓM"
        d = ["# %s — %s" % (self.nhan, self.tieu_de), "## %s" % T, "",
             KHOA["dong_notebook"], "",
             "---", ""] + list(boi_canh) + ["", "**Câu hỏi của dự án:** *%s*" % self.cau_hoi, ""]
        d += ["**%s:** %s  " % (a, b) for a, b in nguon]
        d += ["", "Buổi này **gom nhóm, không có nhãn** — bước 4 là *Gom nhóm*." if
              co_model == "gom_nhom" else "Buổi này **có model** — làm đủ 6 bước." if co_model else
              "Buổi này **chưa có model** — bước 4 là *Kết luận từ dữ liệu*."]
        if luu_y:
            d += ["", "> " + luu_y]
        d += ["", "### Nhóm và vai trò", "", "Nhóm: … · Lớp: …", "", "| Vai | Tên | Việc chính |",
              "|---|---|---|"] + ["| %s | … | %s |" % (v, c) for v, c in VAI]
        d += ["", "### Quy định", "",
              "- **Dùng Gemini trong Colab (✨) được phép** — hỏi một lệnh làm gì, bấm *Giải thích lỗi*, hỏi *vì sao* "
              "làm bước này. Ghi vào nhật ký AI ở bước 6. Không hiểu thì không đưa vào; Gemini có thể sai — luôn chạy "
              "lại và kiểm tra số.",
              "- Khi báo cáo, giáo viên gọi **ngẫu nhiên một bạn** giải thích một đoạn code.",
              "- **Nộp Canvas:** link slide Canva (*Bất kỳ ai có liên kết · Xem*) và link notebook "
              "này (*Chia sẻ → Bất kỳ ai có đường liên kết · Người xem*). Mỗi nhóm nộp một lần.",
              "", "### Dữ liệu", "", "| Cột | Ý nghĩa |", "|---|---|"]
        d += ["| `%s` | %s |" % c for c in mo_ta_cot]
        self.md(*d)

    def buoc0(self, *code):
        self.md("---", "## Bước 0 — Nạp dữ liệu (đã viết sẵn, chỉ cần chạy)")
        self.code(*code)

    VI_SAO = {"1": "Chưa hiểu mỗi dòng, mỗi cột là gì thì không biết hỏi dữ liệu câu gì, cũng không biết cột nào là "
                   "đáp án (nhãn) và cột nào dùng để đoán (feature).",
              "2": "Rác vào, rác ra: lỗi trong bảng đi thẳng vào mọi con số và vào model. Làm sạch trước khi tính "
                   "hay huấn luyện bất cứ thứ gì.",
              "3": "Nhìn dữ liệu bằng biểu đồ để thấy xu hướng, nhóm lệch, giá trị lạ — và chọn cột nào đáng đưa cho "
                   "máy học.",
              "4": "Đây là bước trả lời câu hỏi dự án: bằng số liệu, hoặc bằng model học từ tập huấn luyện rồi đoán "
                   "trên dữ liệu chưa thấy.",
              "5": "Con số đẹp chưa chắc đúng: kiểm tra model / kết luận sai ở đâu, cỡ nhóm, và dữ liệu cho phép nói "
                   "tới mức nào (đi cùng hay gây ra)."}

    def buoc(self, so, ten, muc_tieu, nhiem_vu, goi_y, dat_khi, code_nhom, code_tk,
             nhan_xet_tk, code_san=None, vi_sao=None):
        """code_san: code phat san cho CA HAI ban (dat truoc o code cua nhom).
        vi_sao: y nghia buoc trong quy trinh (mac dinh theo so buoc)."""
        d = ["---", "## Bước %s — %s" % (so, ten), "", "> **🎯 Mục tiêu:** " + muc_tieu, ">"]
        vs = vi_sao or self.VI_SAO.get(str(so)[:1])
        if vs:
            d += ["> **🧭 Vì sao bước này?** " + vs, ">"]
        d += ["> **📋 Nhiệm vụ:**"] + ["> %d. %s" % (i + 1, y) for i, y in enumerate(nhiem_vu)]
        if goi_y:
            d += [">", "> **💡 Gợi ý lệnh:**"] + ["> - `%s` — %s" % x for x in goi_y]
        d += [">", "> **✅ Đạt khi:** " + dat_khi]
        self.md(*d)
        if code_san:
            self.code(*code_san)
        if self.tham_khao:
            if code_tk:
                self.code(code_tk)
            self.md("**Nhận xét tham khảo:** " + nhan_xet_tk)
        else:
            self.code("# Buoc %s - code cua nhom" % so, *code_nhom)
            self.md("**Nhận xét của nhóm:** …")

    def nhat_ky(self, mau):
        d = ["---", "## Bước 6 — Nhật ký AI", "",
             "Không dùng AI thì ghi *Không dùng*. Kiểm chứng = nhóm tự chạy lại, đối chiếu số, "
             "sửa chỗ AI sai.", "", "| Nhóm hỏi AI | AI trả lời / viết | Nhóm kiểm chứng và sửa |",
             "|---|---|---|"]
        d += ["| %s | %s | %s |" % r for r in mau] if self.tham_khao else ["| … | … | … |"] * 3
        self.md(*d)

    def mo_rong(self, y, code_tk=None):
        self.md("---", "## Mở rộng — nhóm xong sớm (không bắt buộc)", "",
                *["%d. %s" % (i + 1, t) for i, t in enumerate(y)])
        if self.tham_khao and code_tk:
            self.code(code_tk)
        elif not self.tham_khao:
            self.code("# Mo rong - code cua nhom", "")

    def truoc_khi_nop(self):
        self.md("---", "## Trước khi nộp", "",
                "- [ ] *Runtime → Restart and run all* chạy hết không lỗi",
                "- [ ] Mỗi bước có một ô nhận xét **có số và cỡ nhóm**",
                "- [ ] Không có câu “… **gây ra** …” khi dữ liệu chỉ cho thấy đi cùng nhau",
                "- [ ] Bảng vai trò và nhật ký AI đã điền",
                "- [ ] Link notebook ở chế độ *Người xem*, dán lên Canvas cùng link Canva")

    def xuat(self):
        return {"cells": self.cells,
                "metadata": {"colab": {"provenance": [], "toc_visible": True},
                             "kernelspec": {"display_name": "Python 3", "name": "python3"},
                             "language_info": {"name": "python"}},
                "nbformat": 4, "nbformat_minor": 0}


def tao_hai_ban_th(nb, noi_dung, thu_muc, ten_goc):
    """Ban nhom + ban tham khao; ban tham khao phai chay 0 loi."""
    colab = os.path.join(thu_muc, "Colab")
    os.makedirs(colab, exist_ok=True)
    ket = {}
    for tk, hau_to in [(False, "Nhom"), (True, "ThamKhao")]:
        nb.tham_khao = tk
        nb.cells = []
        noi_dung(nb)
        p = os.path.join(colab, "%s_%s.ipynb" % (ten_goc, hau_to))
        with io.open(p, "w", encoding="utf-8") as f:
            json.dump(nb.xuat(), f, ensure_ascii=False, indent=1)
        nc = sum(1 for c in nb.cells if c["cell_type"] == "code")
        print("OK %-40s %2d o (%d code)" % (os.path.basename(p), len(nb.cells), nc))
        ket[hau_to] = p
    return ket
