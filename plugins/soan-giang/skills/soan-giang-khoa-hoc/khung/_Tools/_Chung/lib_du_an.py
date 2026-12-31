# -*- coding: utf-8 -*-
"""NOTEBOOK DU AN (PBL, thay duyet 11/10/2026) — mot notebook nhom xuyen suot mot du an nhieu tuan.

Dua tren lib_thuc_hanh.SoTayTH (buoc 1 - 6, ban nhom + ban tham khao). Them:
  - mo_dau_du_an: cau hoi lon, de cua nhom, cac moc + han nop, vai (4 vai doi moi tuan), quy tac AI cua khung PBL;
  - tuan(k, ...): tieu de tuan, "hoc truoc bai thu vien nao", moc cua tuan;
  - moc(...): checklist nop moc (Canvas, 23:59 Thu 7);
  - cau_hoi_nhom(): o nhom tu dat cau hoi + gia thuyet (M1).
Khung chung: <goc khoa ML>/PBL_KHUNG_CHUNG.md. Ban tham khao phai chay 0 loi (chay_thu).
"""
from lib_thuc_hanh import SoTayTH, tao_hai_ban_th, chay_thu, _md   # noqa: F401
from khoa_hoc import K as KHOA

VAI_PBL = [("Lái code", "Gõ và chạy notebook; không ai gõ hộ hai tuần liền"),
           ("Nghiên cứu", "Đọc bài thư viện, hỏi Gemini “vì sao”, ghi Nhật ký AI"),
           ("Thư ký số liệu", "Ghi bảng thí nghiệm, kiểm tra con số trước khi báo cáo"),
           ("Trình bày", "Báo cáo 1 phút mỗi tuần, làm slide / poster")]
HAN = KHOA.get("han_nop", "23:59 Thứ 7")


class SoTayDuAn(SoTayTH):
    def __init__(self, so_du_an, ten_du_an, cau_hoi_lon, de, ten_de):
        super().__init__(so_du_an, "%s — Đề %s: %s" % (ten_du_an, de, ten_de), cau_hoi_lon,
                         nhan="Dự án %d" % so_du_an)
        self.so_du_an, self.de = so_du_an, de

    def mo_dau_du_an(self, boi_canh, nguon, mo_ta_cot, cac_moc, luu_y=None):
        """cac_moc = [(tuan/buoi, ten moc, nop gi), ...]"""
        T = "BẢN THAM KHẢO — GIÁO VIÊN GIỮ" if self.tham_khao else "BẢN CỦA NHÓM"
        d = ["# %s — %s" % (self.nhan, self.tieu_de), "## %s" % T, "", KHOA["dong_notebook"], "", "---", ""]
        d += list(boi_canh) + ["", "**Câu hỏi lớn của dự án:** *%s*" % self.cau_hoi, ""]
        d += ["**%s:** %s  " % (a, b) for a, b in nguon]
        if luu_y:
            d += ["", "> " + luu_y]
        d += ["", "### Các mốc (nộp trên Canvas trước %s của tuần đó)" % HAN, "", "| Tuần | Mốc | Nộp |", "|---|---|---|"]
        d += ["| %s | %s | %s |" % m for m in cac_moc]
        d += ["", "### Nhóm và vai — **đổi vai mỗi tuần**", "", "Nhóm: … · Lớp: …", "",
              "| Vai | Tuần 1 | Tuần 2 | Tuần 3 | Việc chính |", "|---|---|---|---|---|"]
        d += ["| %s | … | … | … | %s |" % v for v in VAI_PBL]
        d += ["", "### Quy tắc dùng AI", "",
              "- **Được:** hỏi Gemini (✨ trong Colab) một lệnh làm gì, bấm *Giải thích lỗi*, hỏi *vì sao* làm bước này, "
              "nhờ gợi ý cách tiếp cận.",
              "- **Không được:** nộp con số, biểu đồ, kết luận mà nhóm không tự chạy ra; để AI viết cả notebook.",
              "- Ô code do AI gợi ý ghi dòng đầu `# AI gợi ý — nhóm đã kiểm tra: ...`. Mỗi tuần ghi **Nhật ký AI** ở cuối.",
              "- Khi đi qua nhóm và ở mốc cuối, thầy gọi **một bạn bất kỳ** giải thích một dòng code hoặc một con số.",
              "", "### Dữ liệu", "", "| Cột | Ý nghĩa |", "|---|---|"]
        d += ["| `%s` | %s |" % c for c in mo_ta_cot]
        self.md(*d)

    def tuan(self, k, buoi, ten, moc, hoc_truoc):
        """hoc_truoc = [(ten bai thu vien, khoa web), ...] -> link bai tren web khoa hoc."""
        link = ", ".join("[%s](%s%s/)" % (t, KHOA["web"], m) for t, m in hoc_truoc)
        self.md("---", "# TUẦN %d (buổi %d) — %s" % (k, buoi, ten), "",
                "**Mốc của tuần:** %s  " % moc,
                "**Học trước (bài thư viện trên web, 3 chặng bắt buộc + checkpoint):** %s" % (link or "—"))

    def cau_hoi_nhom(self, goi_y, tk=None):
        """M1: nhom tu dat cau hoi, chon cot, du doan truoc."""
        self.md("### Câu hỏi của nhóm (M1)", "", "*Gợi ý câu hỏi:* " + " · ".join(goi_y), "",
                "| | Nhóm điền |", "|---|---|",
                "| Câu hỏi nhóm chọn | %s |" % (tk[0] if self.tham_khao and tk else "…"),
                "| Cột sẽ dùng | %s |" % (tk[1] if self.tham_khao and tk else "…"),
                "| Dự đoán trước (giả thuyết) | %s |" % (tk[2] if self.tham_khao and tk else "…"),
                "| Làm sao biết dự đoán đúng hay sai? | %s |" % (tk[3] if self.tham_khao and tk else "…"))

    def moc(self, ten, viec):
        self.md("### ✅ Nộp %s" % ten, "", *["- [ ] %s" % v for v in viec],
                "- [ ] *Runtime → Restart and run all* chạy hết không lỗi",
                "- [ ] Link notebook (*Chia sẻ → Bất kỳ ai có đường liên kết · Người xem*) nộp lên Canvas trước %s" % HAN)

    def slide_ket_qua(self, mau):
        """M4 cua du an ngan: 1 slide 'cau chuyen du lieu'."""
        d = ["### Slide kết quả (M4) — một slide, 4 ô", "", "| Ô | Nội dung |", "|---|---|"]
        d += ["| %s | %s |" % (a, b if self.tham_khao else "…") for a, b in mau]
        d += ["", "*Làm trên Canva hoặc Google Slides; dán link vào ô nộp Canvas cùng link notebook.*"]
        self.md(*d)


# ================================================================== SLIDE TUAN DU AN (~12 slide, 2 ClassPoint)
def _lm():
    import lib_mach
    return lib_mach


def bia_tuan(prs, du_an, ten_du_an, tuan, so_tuan, ten_tuan, cau_hoi_lon):
    M = _lm()
    sl = M.bia(prs, KHOA["bia"], "DỰ ÁN %d · TUẦN %d/%d — %s" % (du_an, tuan, so_tuan, ten_tuan.upper()),
               "%s · 80 phút · nhóm 3 – 4 bạn" % ten_du_an, cau_hoi_lon)
    M.them_notes(sl, "Không giảng. Mạch tuần: mở tuần 5' → học ngắn 15' → làm nhóm 45' → báo cáo 10' → tự kiểm tra 5'.")
    return sl


def moc_tuan(prs, moc, nop, han_text=None, ghi=""):
    M = _lm()
    sl = M.slide(prs, "Mốc của tuần", nhan_chip="DỰ ÁN")
    M.the(sl, M.Inches(0.75), sl._y_body + M.Inches(0.2), M.Inches(5.9), M.Inches(3.3), "Hết buổi, nhóm có", [moc],
          size_nd=19)
    M.the(sl, M.Inches(6.9), sl._y_body + M.Inches(0.2), M.Inches(5.68), M.Inches(3.3), "Nộp trên Canvas",
          nop + ["", "Trước " + (han_text or HAN)], size_nd=15.5)
    M.dai(sl, M.Inches(5.6), "Mỗi kết luận phải có một con số đi kèm.", size=18)
    M.them_notes(sl, "Đọc to mốc của tuần. " + ghi)
    return sl


def hoc_ngan(prs, ba_y, bai_thu_vien, ghi):
    M = _lm()
    sl = M.slide(prs, "Học ngắn — 15 phút", icon_khoa="tu_hoc")
    M.danh_sach_so(sl, sl._y_body + M.Inches(0.3), ba_y, size=19)
    M.dai(sl, M.Inches(5.7), "Web: " + bai_thu_vien + " — học 3 chặng bắt buộc + checkpoint.", size=16)
    M.them_notes(sl, "Thầy chốt 5', học sinh tự học 10' trên web. " + ghi)
    return sl


def de_nhom(prs, de, tuan):
    M = _lm()
    sl = M.slide(prs, "Đề của nhóm" if tuan == 1 else "Tiếp tục đề của nhóm", nhan_chip="DỰ ÁN")
    M.bang(sl, sl._y_body + M.Inches(0.25), ["Đề", "Tên", "Dữ liệu"], [list(d[:3]) for d in de],
           rong=[0.6, 2.6, 3.3], size=15, cao_dong=M.Inches(0.68))
    M.dai(sl, M.Inches(5.75), "Tuần 1 chọn một đề, giữ tới hết dự án. Mở notebook từ trang dự án trên web." if tuan == 1
          else "Mở lại notebook của nhóm (bản trong Drive), làm tiếp từ tuần trước.", size=16)
    M.them_notes(sl, "Nhóm chọn đề trong 3 phút. Đề có hướng dẫn dành cho nhóm cần nhiều khung hơn.")
    return sl


def lich_tuan(prs):
    M = _lm()
    sl = M.slide(prs, "Trong buổi", phu_de="80 phút", icon_khoa="tien_trinh")
    M.luong(sl, sl._y_body + M.Inches(0.5), ["Mở tuần\n0 – 5", "Học ngắn\n5 – 20", "Làm nhóm\n20 – 65",
                                             "Báo cáo\n65 – 75", "Tự kiểm tra\n75 – 80"], size=15, cao=M.Inches(1.3))
    M.hai_cot(sl, sl._y_body + M.Inches(2.1),
              ("Thầy đi từng nhóm", ["Hỏi: con số này nghĩa là gì?", "Gọi một bạn bất kỳ giải thích một dòng code"],
               M.XANH_DAM),
              ("Báo cáo 1 phút", ["Được gì · vướng gì · một con số"], M.TEAL), cao=M.Inches(1.6))
    M.them_notes(sl, "Đặt đồng hồ đếm ngược. Nhóm vướng quá 5 phút: hỏi bài thư viện, hỏi Gemini, rồi mới hỏi thầy.")
    return sl


def vai_tuan(prs):
    M = _lm()
    sl = M.slide(prs, "Bốn vai — đổi vai mỗi tuần", nhan_chip="NHÓM 4 BẠN")
    M.bang(sl, sl._y_body + M.Inches(0.25), ["Vai", "Việc chính"], [list(v) for v in VAI_PBL],
           rong=[1.5, 4.2], size=16, cao_dong=M.Inches(0.72))
    M.dai(sl, M.Inches(5.5), "Ai cũng phải giải thích được mọi con số của nhóm.", size=18)
    M.them_notes(sl, "Nhóm 3 bạn: Nghiên cứu kiêm Trình bày. Ghi tên vai vào bảng đầu notebook.")
    return sl


def ai_rubric(prs, rubric):
    M = _lm()
    sl = M.slide(prs, "AI minh bạch · thầy chấm thế nào", nhan_chip="QUY ĐỊNH")
    M.bang(sl, sl._y_body + M.Inches(0.2), ["Tiêu chí", "Đạt khi"], [list(r) for r in rubric],
           rong=[1.4, 4.6], size=14, cao_dong=M.Inches(0.6))
    M.dai(sl, M.Inches(5.75), "AI được dùng để hiểu. Ô AI gợi ý ghi “# AI gợi ý — nhóm đã kiểm tra”.", size=15)
    M.them_notes(sl, "Điểm dự án: mốc 40% · sản phẩm 25% · vấn đáp cá nhân 20% · Nhật ký AI và hợp tác 15%.")
    return sl


def bao_cao_tuan(prs, cau_hoi):
    M = _lm()
    sl = M.slide(prs, "Báo cáo nhanh — 1 phút mỗi nhóm", nhan_chip="CẢ LỚP")
    M.hai_cot(sl, sl._y_body + M.Inches(0.4),
              ("Nhóm nói", ["Tuần này được gì", "Vướng ở đâu", "Một con số"], M.XANH_DAM),
              ("Lớp hỏi", cau_hoi, M.TEAL), cao=M.Inches(2.6))
    M.dai(sl, M.Inches(5.6), "Hỏi để giúp nhau, không để bắt lỗi.", size=18)
    M.them_notes(sl, "Lớp đông: một nửa số nhóm báo cáo tuần này, nửa còn lại tuần sau.")
    return sl


def dan_do_tuan(prs, nop, tuan_sau):
    M = _lm()
    sl = M.slide(prs, "Dặn dò", nhan_chip="NỘP BÀI")
    M.the(sl, M.Inches(0.75), M.Inches(1.4), M.Inches(12.03), M.Inches(3.2), "Nộp trên Canvas trước " + HAN,
          nop + ["", "Mỗi nhóm nộp một lần, ghi đủ tên và vai."], size_nd=16)
    M.dai(sl, M.Inches(5.1), tuan_sau, size=17)
    M.them_notes(sl, "Nhắc: notebook để chế độ Người xem. Tự kiểm tra trên trang dự án của tuần.")
    return sl


# ================================================================== WORD DANG CANVAS (moi du an mot file)
def viet_word_du_an(thu_muc, ten_file, du_an, ten_du_an, cau_hoi_lon, de, cac_tuan, rubric_cuoi):
    """de = [(ma, ten, du lieu)]; cac_tuan = [(tuan, buoi, moc, [nop...], [hoc truoc...])]; rubric_cuoi = [(phan, %, tieu chi)].
    File thay da sua tay -> sao luu truoc khi ghi de (lib_slide.bao_ve_sua_tay)."""
    import os
    from docx import Document
    from docx.shared import Pt
    import lib_slide
    lib_slide.BAI_DIR = thu_muc
    out = os.path.join(thu_muc, ten_file)
    lib_slide.bao_ve_sua_tay(out)
    d = Document()
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Arial", Pt(11)

    def bang(cot, dong):
        t = d.add_table(rows=1, cols=len(cot))
        t.style = "Table Grid"
        for i, c in enumerate(cot):
            t.rows[0].cells[i].text = c
            t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
        for r in dong:
            cs = t.add_row().cells
            for i, x in enumerate(r):
                cs[i].text = str(x)
        d.add_paragraph()

    d.add_heading("Dự án %d — %s" % (du_an, ten_du_an), level=1)
    d.add_paragraph().add_run("Câu hỏi lớn: " + cau_hoi_lon).italic = True
    d.add_paragraph("Làm theo nhóm 3 – 4 bạn. Mỗi tuần nộp một mốc trên Canvas trước %s. Mỗi nhóm nộp một lần, ghi đủ "
                    "tên và vai." % HAN)
    d.add_heading("Đề — nhóm chọn một đề ở tuần 1", level=2)
    bang(["Đề", "Tên", "Dữ liệu"], de)
    d.add_paragraph("Mở notebook của đề từ trang dự án trên web khoá học (%s), chọn File → Lưu bản sao vào Drive. Dùng "
                    "một notebook xuyên suốt cả dự án." % KHOA["web"])
    d.add_heading("Các mốc", level=2)
    bang(["Tuần", "Buổi", "Mốc", "Nộp", "Học trước trên web"],
         [[str(t), str(b), m, "; ".join(n), "; ".join(h)] for t, b, m, n, h in cac_tuan])
    d.add_heading("Vai — đổi vai mỗi tuần", level=2)
    bang(["Vai", "Việc"], [list(v) for v in VAI_PBL])
    d.add_heading("Dùng AI — được dùng, phải minh bạch", level=2)
    for s in ["Được: hỏi Gemini một lệnh làm gì, bấm Giải thích lỗi, hỏi vì sao làm bước này, nhờ gợi ý cách tiếp cận.",
              "Không được: nộp con số, biểu đồ, kết luận mà nhóm không tự chạy ra; để AI viết cả notebook.",
              "Ô code do AI gợi ý ghi dòng đầu: # AI gợi ý — nhóm đã kiểm tra: … Mỗi tuần ghi Nhật ký AI.",
              "Thầy có thể gọi một bạn bất kỳ giải thích một dòng code hoặc một con số."]:
        d.add_paragraph(s, style="List Bullet")
    d.add_heading("Chấm điểm dự án (thang 10)", level=2)
    bang(["Phần", "Trọng số", "Tiêu chí"], rubric_cuoi)
    d.add_heading("Cách nộp mỗi mốc", level=2)
    for s in ["Colab: Chia sẻ → Bất kỳ ai có đường liên kết · Người xem → sao chép link.",
              "Dán link notebook (và link slide ở mốc cuối) vào ô nộp bài của nhóm trên Canvas.",
              "Đặt tên notebook: DuAn%d_De<A/B/C>_Nhom<số nhóm>_<lớp>, ví dụ DuAn%d_DeA_Nhom3_10A2." % (du_an, du_an)]:
        d.add_paragraph(s, style="List Number")
    d.save(out)
    lib_slide._ghi_dau(out)
    print("WORD:", out)
    return out


RUBRIC_DU_AN = [("Các mốc giữa chừng", "40%", "Nộp đúng hạn; có mốc đơn giản; số liệu đúng, kiểm tra được"),
                ("Sản phẩm cuối", "25%", "Trả lời được câu hỏi; hình rõ; nêu giới hạn"),
                ("Vấn đáp cá nhân", "20%", "Giải thích được code, con số, lựa chọn của nhóm"),
                ("Nhật ký AI + hợp tác", "15%", "Nhật ký đủ, trung thực; đổi vai đúng; tự đánh giá đồng đẳng")]
