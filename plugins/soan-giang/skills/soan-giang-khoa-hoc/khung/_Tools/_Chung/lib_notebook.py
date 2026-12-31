# -*- coding: utf-8 -*-
"""Thu vien dung notebook Colab cho chuong trinh v2.

Moi bai viet mot ham noi_dung(nb) roi goi:
    nb = SoTay(bai=..., ...)
    tao_hai_ban(nb, noi_dung, thu_muc, "Bai05_ThongKe")
Ham noi_dung chay HAI lan — mot lan nb.dap_an=False (ban hoc sinh), mot lan True.

Quy uoc giam tai (plan v2, nguyen tac 4): toi da 5 PHAN noi dung, toi da 2 O TRA LOI.
tao_hai_ban() dem va dung lai neu vuot.

chay_thu(duong_dan) chay tung o code cua ban dap an trong thu muc tam — ban dap an
phai chay 0 loi va mo khoa duoc huy hieu thi moi duoc giao.
"""
import base64
import io
import json
import os
import re
import shutil
import sys
import tempfile

CHUNG = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHUNG)
import lib_huyhieu as LH
from khoa_hoc import K as KHOA

LOGO_B64 = base64.b64encode(open(os.path.join(CHUNG, "assets", "logo_lsts.png"),
                                 "rb").read()).decode()
LIB_SRC = open(os.path.join(CHUNG, "lib_huyhieu.py"), encoding="utf-8").read()

TEN_MAU, LOP_MAU = "Nguyễn Minh Anh", "10A1"


def _md(*l):
    return {"cell_type": "markdown", "metadata": {}, "source": [x + "\n" for x in l]}


def _code(*l):
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": [x + "\n" for x in l]}


_KHOI = (re.findall(r"\d+", KHOA.get("khoi", "")) or ["10"])[0]


class SoTay:
    """bai: so bai (int). loai: 'huy_hieu' | 'chung_chi' | 'khong' (buoi thuc hanh)."""

    def __init__(self, bai, tieu_de, cau_hoi, du_lieu=None, dap_an_that=None,
                 loai="huy_hieu", nhan_bai=None, cap=False):
        self.bai = bai
        self.nhan_bai = nhan_bai or ("Bài %s" % bai)
        self.tieu_de = tieu_de
        self.cau_hoi = cau_hoi
        self.du_lieu = du_lieu or {}
        self.dap_an_that = dap_an_that or {}
        self.loai = loai
        self.cap = cap          # notebook thu thach cap doi: 2 ban, co the khac lop
        self.dap_an = False
        self.cells = []
        self.so_phan = 0
        self.so_tra_loi = 0

    # ------------------------------------------------------------ o co ban
    def md(self, *l):
        self.cells.append(_md(*l))

    def code(self, *l):
        self.cells.append(_code(*l))

    def chi_dap_an(self, *l):
        """Ghi chu chi hien trong ban giao vien."""
        if self.dap_an:
            self.cells.append(_md("> **Ghi chú cho giáo viên.** " + l[0], *l[1:]))

    def tra_loi(self, phan, *cau):
        self.so_tra_loi += 1
        d = ["---", "### Ô TRẢ LỜI CỦA CON — Phần %s" % phan, "",
             "*Nhấn đúp vào ô này để gõ. Viết bằng lời của con, mỗi câu 1–2 dòng. "
             "Phần này thầy chấm theo rubric, không có máy chấm.*", ""]
        for i, c in enumerate(cau):
            d += ["**%s)** %s" % ("abcd"[i], c), "", "> *(con trả lời ở đây)*", ""]
        self.cells.append(_md(*d))

    def the_nhiem_vu(self, muc_tieu, yeu_cau, goi_y_lenh=None, dat_khi=None, san_pham=None, chay=None):
        """The nhiem vu cho mot thu thach: gan muc tieu bai, yeu cau tung buoc, goi y lenh,
        tieu chi 'dat khi'. Hoc sinh doc la biet phai lam gi."""
        d = ["> **🎯 Mục tiêu:** " + muc_tieu, ">", "> **📋 Nhiệm vụ:**"]
        d += ["> %d. %s" % (i + 1, y) for i, y in enumerate(yeu_cau)]
        if san_pham:
            d += [">", "> **📦 Sản phẩm:** " + san_pham]
        if chay:                 # khoa DL: thoi gian chay du kien cua o code (CPU / GPU Colab)
            d += [">", "> **⏱ Thời gian chạy:** " + chay]
        if goi_y_lenh:
            d += [">", "> **💡 Gợi ý lệnh:**"] + ["> - `%s` — %s" % g for g in goi_y_lenh]
        if dat_khi:
            d += [">", "> **✅ Đạt khi:** " + dat_khi]
        self.cells.append(_md(*d))

    # ------------------------------------------------------------ Gemini trong Colab (thay duyet 27/09/2026)
    def quy_tac_gemini(self):
        """Mot lan o dau notebook: dung Gemini de HIEU, khong de chep loi giai."""
        self.cells.append(_md(
            "> **✨ Dùng Gemini trong Colab — để hiểu, không để chép**",
            ">",
            "> Colab có trợ lý **Gemini** (biểu tượng ✨ trên thanh công cụ, và nút **Explain error / Giải thích lỗi** "
            "hiện dưới ô bị lỗi). Hai bạn được dùng Gemini để:",
            "> - hỏi **một dòng code làm gì**, một thuật ngữ nghĩa là gì;",
            "> - nhờ **giải thích thông báo lỗi** — rồi hai bạn **tự sửa**;",
            "> - hỏi **vì sao** làm bước này trong quy trình làm model.",
            ">",
            "> **Không** nhờ Gemini viết cả lời giải của thử thách. Gemini có thể sai — luôn chạy lại và kiểm tra. "
            "Mỗi lần hỏi, ghi một dòng vào **Nhật ký AI** ở cuối notebook: *hỏi gì — Gemini trả lời gì — "
            "mình kiểm tra thế nào*."))

    def hoi_gemini(self, *cau_hoi, muc_dich="hiểu rõ hơn bước vừa làm"):
        """Goi y cau hoi mau cho Gemini ngay tai cho hoc sinh can."""
        self.cells.append(_md("> **✨ Hỏi Gemini** — để %s. Gợi ý câu hỏi (chép vào khung Gemini):" % muc_dich, ">",
                              *["> - *%s*" % c for c in cau_hoi]))

    def vi_sao(self, *dong):
        """'Vi sao buoc nay?' — y nghia cua buoc trong quy trinh lam model, dat ngay sau buoc do."""
        self.cells.append(_md("> **🧭 Vì sao bước này?** " + dong[0], *[">" + ("" if not d else " " + d) for d in dong[1:]]))

    def nhat_ky_ai(self):
        """Bang Nhat ky AI cuoi notebook (hoc sinh tu dien)."""
        self.cells.append(_md("---", "## Nhật ký AI", "",
                              "Mỗi lần hai bạn hỏi Gemini, ghi một dòng. Không hỏi lần nào thì ghi “Không dùng”.", "",
                              "| # | Hai bạn hỏi gì | Gemini trả lời (tóm tắt) | Hai bạn kiểm tra thế nào |",
                              "|---|---|---|---|", "| 1 |  |  |  |", "| 2 |  |  |  |"))

    def phan(self, so, ten, phut, *mo_ta):
        self.so_phan += 1
        self.cells.append(_md("---", "# PHẦN %s — %s (%s phút)" % (so, ten, phut), "",
                              *mo_ta))

    # ------------------------------------------------------------ mo dau
    def mo_dau(self, gioi_thieu, bang_phan):
        T = "BẢN ĐÁP ÁN — GIÁO VIÊN GIỮ" if self.dap_an else "BẢN CỦA HỌC SINH"
        d = ["# %s — %s" % (self.nhan_bai, self.tieu_de), "## %s" % T, "",
             KHOA["dong_notebook"],
             "", "---", "", "**Câu hỏi cả buổi:** *%s*" % self.cau_hoi, ""]
        d += list(gioi_thieu) + ["", "| Phần | Con làm gì |", "|---|---|"]
        d += ["| %s | %s |" % (a, b) for a, b in bang_phan]
        if self.loai == "huy_hieu":
            d += ["", "Cuối bài có một ô máy chấm hỏi 3 câu về chính kết quả con vừa "
                  "chạy. Đúng cả 3 thì notebook vẽ **huy hiệu mang tên con**. Sai thì "
                  "máy chỉ chỗ sai — **chạy lại bao nhiêu lần cũng không bị trừ điểm**."]
        elif self.loai == "chung_chi":
            d += ["", "Cuối bài con trả lời 3 câu của bài hôm nay **và** gõ lại mã huy "
                  "hiệu các bài trước. Đủ cả hai thì notebook cấp **chứng chỉ mang tên "
                  "con**."]
        self.cells.append(_md(*d))

    def phan0(self, o4):
        """Phan 0: ten, du lieu, may cham (neu co), thu vien. o4 = list dong code."""
        if self.cap:
            self.cells.append(_md("---", "## PHẦN 0 — Khởi động (2 phút)", "",
                                  "Chạy lần lượt các ô dưới đây. **Ô đầu tiên hai bạn phải "
                                  "sửa:** họ tên và lớp của **cả hai bạn** — hai bạn có thể "
                                  "khác lớp. Gõ đúng như trong sổ điểm."))
            self.code('# O 1 - HAI BAN SUA O NAY',
                      'HO_TEN_1 = ""     # ban thu nhat, vi du: "Nguyen Minh Anh"',
                      'LOP_1 = ""        # vi du: "%sA1"' % _KHOI,
                      'HO_TEN_2 = ""     # ban thu hai, vi du: "Tran Bao Chau"',
                      'LOP_2 = ""        # vi du: "%sA5"' % _KHOI,
                      'print("Cap:", HO_TEN_1, "(" + LOP_1 + ")", "+", HO_TEN_2, "(" + LOP_2 + ")")')
        else:
            self.cells.append(_md("---", "## PHẦN 0 — Khởi động (3 phút)", "",
                                  "Chạy lần lượt các ô dưới đây. **Ô đầu tiên con phải sửa:** "
                                  "điền họ tên và lớp — gõ đúng như trong sổ điểm."))
            self.code('# O 1 - CON SUA O NAY',
                      'HO_TEN = ""      # vi du: "Nguyen Minh Anh"',
                      'LOP = ""         # vi du: "%sA1"' % _KHOI,
                      'print("Ten cua con:", HO_TEN, "- lop", LOP)')
        if self.du_lieu:
            dong = ['# O 2 - tao file du lieu']
            for ten, noi in self.du_lieu.items():
                bien = re.sub(r"\W", "_", ten)
                dong += ['%s = """%s"""' % (bien, noi.rstrip().replace('"""', "'''")),
                         'with open("%s", "w", encoding="utf-8") as f:' % ten,
                         '    f.write(%s)' % bien]
            dong.append('print("Da tao xong du lieu:", %s)' % ", ".join(
                repr(t) for t in self.du_lieu))
            self.code(*dong)
        if self.loai != "khong":
            bang_bam = {self.bai: {k: (kieu, sl, LH.bam(kieu, sl, gt), gy)
                                   for k, (kieu, sl, gt, gy) in self.dap_an_that.items()}}
            self.md("Ô tiếp theo là **bộ máy chấm**. Con chỉ cần chạy, không cần đọc. "
                    "(Mở ra xem cũng không thấy đáp án — đáp án đã được mã hoá.)")
            self.code('# O 3 - bo may cham + ve huy hieu. Chi can CHAY.',
                      'LOGO_B64 = "' + LOGO_B64 + '"', '', LIB_SRC.rstrip(), '',
                      'nap_dap_an(' + repr(bang_bam) + ')',
                      'print("Bo may cham da san sang.")')
        self.code(*o4)

    # ------------------------------------------------------------ ket bai
    def ket(self, goi_y_hs, mang_ve, buoi_sau, cho_nop="Bài tập 1"):
        """goi_y_hs: {khoa: 'chu thich cho hoc sinh'} theo dung thu tu dap_an_that."""
        if self.loai == "khong":
            self._mang_ve(mang_ve, buoi_sau)
            return
        ten = "huy hiệu" if self.loai == "huy_hieu" else "chứng chỉ"
        self.md("---", "# PHẦN CUỐI — Nhận %s" % ten, "",
                "Điền ba câu trả lời vào ô dưới rồi chạy. Cả ba đều lấy từ chính kết quả "
                "con vừa chạy ở trên.")
        dong = ['tra_loi = {']
        for k, (kieu, sl, gt, _g) in self.dap_an_that.items():
            if self.dap_an:
                dong.append('    "%s": %r,' % (k, gt))
            else:
                dong.append('    "%s": ...,   # %s' % (k, goi_y_hs.get(k, "")))
        dong += ['}', 'kiem_tra(%d, tra_loi)' % self.bai]
        self.code(*dong)
        if self.loai == "huy_hieu":
            self.code('tao_huy_hieu(%d, HO_TEN, LOP, logo_base64=LOGO_B64)' % self.bai)
            giu = LH._ghi_chu_duoi(self.bai)
        else:
            can = LH.CHUNG_CHI[self.bai][1]
            self.md("Giờ gõ lại **mã huy hiệu 6 ký tự** của các bài trước. Họ tên và lớp ở "
                    "Phần 0 phải gõ **y hệt** như lúc nhận huy hiệu, nếu không mã sẽ không "
                    "khớp.")
            if self.dap_an:
                self.code('# Ban giao vien: tu tinh ma cua ten mau de chay thu',
                          'ma_cac_bai = {b: ma_huy_hieu(HO_TEN, LOP, b) for b in %r}' % can,
                          'tao_chung_chi(%d, HO_TEN, LOP, ma_cac_bai, logo_base64=LOGO_B64)'
                          % self.bai)
            else:
                self.code('ma_cac_bai = {',
                          *['    %d: "",   # ma huy hieu Bai %d' % (b, b) for b in can],
                          '}',
                          'tao_chung_chi(%d, HO_TEN, LOP, ma_cac_bai, logo_base64=LOGO_B64)'
                          % self.bai)
            giu = "Giữ lại chứng chỉ này — đó là minh chứng cho cả một phần của khoá học."
        self.md("### Nộp bài", "",
                "Vào **Canvas → %s → %s**, nộp đủ ba thứ:" % (self.nhan_bai, cho_nop), "",
                "1. **Ảnh %s** vừa tải về." % ten,
                "2. **Link notebook này** — *Chia sẻ* → *Bất kỳ ai có đường liên kết → "
                "Người xem*, copy link rồi dán vào ô nộp.",
                "3. **Mã 6 ký tự** in trên %s." % ten, "", "⚠️ " + giu, "",
                "Các **Ô TRẢ LỜI CỦA CON** mới là phần thầy chấm điểm — máy chấm chỉ chứng "
                "minh con chạy đúng code.")
        self._mang_ve(mang_ve, buoi_sau)

    def _mang_ve(self, mang_ve, buoi_sau):
        self.md("---", "## Điều mang về", "", "```",
                *["%d. %s" % (i + 1, d) for i, d in enumerate(mang_ve)], "```", "",
                "**Buổi sau:** " + buoi_sau)

    def xuat(self):
        return {"cells": self.cells,
                "metadata": {"colab": {"provenance": [], "toc_visible": True},
                             "kernelspec": {"display_name": "Python 3", "name": "python3"},
                             "language_info": {"name": "python"}},
                "nbformat": 4, "nbformat_minor": 0}


def tao_hai_ban(nb, noi_dung, thu_muc, ten_goc, max_phan=5, max_tra_loi=2):
    """Dung ban hoc sinh + ban dap an, kiem tra quy uoc giam tai va lo dap an."""
    colab = os.path.join(thu_muc, "Colab")
    os.makedirs(colab, exist_ok=True)
    ket = {}
    for da, hau_to in [(False, "HocSinh"), (True, "DapAn")]:
        nb.dap_an = da
        nb.cells, nb.so_phan, nb.so_tra_loi = [], 0, 0
        noi_dung(nb)
        p = os.path.join(colab, "%s_%s.ipynb" % (ten_goc, hau_to))
        with io.open(p, "w", encoding="utf-8") as f:
            json.dump(nb.xuat(), f, ensure_ascii=False, indent=1)
        n_code = sum(1 for c in nb.cells if c["cell_type"] == "code")
        print("OK %-44s %2d o (%d code) | %d phan | %d o tra loi"
              % (os.path.basename(p), len(nb.cells), n_code, nb.so_phan, nb.so_tra_loi))
        ket[hau_to] = p
    assert nb.so_phan <= max_phan, "Qua %d phan noi dung (giam tai v2)" % max_phan
    assert nb.so_tra_loi <= max_tra_loi, "Qua %d o tra loi (giam tai v2)" % max_tra_loi
    hs = open(ket["HocSinh"], encoding="utf-8").read()
    lo = [k for k, (kieu, sl, gt, _g) in nb.dap_an_that.items()
          if ('"%s": %r' % (k, gt)) in hs]
    assert not lo, "LO DAP AN trong ban hoc sinh: %s" % lo
    print("Kiem tra lo dap an: OK")
    return ket


def chay_thu(duong_dan, phai_mo_khoa=True, kernel=None, timeout=1200, tep_kem=None):
    """CHAY THAT ban dap an / tham khao bang Jupyter kernel (nbclient) trong thu muc tam, roi GHI
    dau ra (bang, bieu do, ket qua) vao chinh file do — giao vien mo ra la thay ket qua that.
    Du lieu doc dung nhu hoc sinh (o tao file, hoac link web khoa hoc). O '!pip install' khong
    chay lai (may da cai san). Sau o '# O 1' chen tam mot o dien ten mau de thu huy hieu."""
    import asyncio
    import nbformat
    from nbclient import NotebookClient
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    goc = nbformat.read(duong_dan, as_version=4)
    if kernel is None and KHOA.get("kernel"):
        kernel = KHOA["kernel"]
    if kernel is None:
        kernel = ("py_dl" if any("import tensorflow" in c.source or "import keras" in c.source for c in goc.cells) else
                  "py_gradio" if any("import gradio" in c.source for c in goc.cells) else "python3")
    chay, vi_tri = nbformat.v4.new_notebook(), []
    for i, c in enumerate(goc.cells):
        c2 = nbformat.from_dict(dict(c))
        if c.cell_type == "code" and ("pip install" in c.source or c.source.lstrip().startswith("!")):
            c2.source = "# (chay thu: bo qua o cai dat — may da cai san)"
        chay.cells.append(c2)
        vi_tri.append(i)
        if c.cell_type == "code" and c.source.startswith("# O 1"):
            chay.cells.append(nbformat.v4.new_code_cell(
                'HO_TEN, LOP = %r, %r\nHO_TEN_1, LOP_1, HO_TEN_2, LOP_2 = %r, %r, "Trần Bảo Châu", "10A5"'
                % (TEN_MAU, LOP_MAU, TEN_MAU, LOP_MAU)))
            vi_tri.append(None)
    tmp = tempfile.mkdtemp(prefix="nbv2_")
    for f in tep_kem or []:          # du lieu chua dang len web (du an moi): chep vao thu muc chay thu
        shutil.copy(f, tmp)
    try:
        NotebookClient(chay, timeout=timeout, kernel_name=kernel, allow_errors=True,
                       resources={"metadata": {"path": tmp}}).execute()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    so, loi, out = 0, 0, []
    for c, i in zip(chay.cells, vi_tri):
        if c.cell_type != "code" or i is None:
            continue
        so += 1
        for o in c.outputs:
            if o.output_type == "error":
                loi += 1
                print("   LOI o %d: %s: %s" % (i, o.ename, o.evalue[:200]))
            elif o.output_type == "stream":
                out.append(o.text)
        if "(chay thu: bo qua" not in c.source:
            goc.cells[i].outputs = c.outputs
            goc.cells[i].execution_count = c.execution_count
    out = "".join(out)
    mo = ("Da tao: HuyHieu" in out) or ("Da tao: ChungChi" in out)
    nbformat.write(goc, duong_dan)
    print("Chay that %s (kernel %s): %d o code, %d loi%s" % (os.path.basename(duong_dan), kernel, so, loi,
          "" if not phai_mo_khoa else (" | mo khoa: %s" % ("CO" if mo else "KHONG"))))
    assert loi == 0, "Ban dap an chay loi"
    if phai_mo_khoa:
        assert mo, "Ban dap an khong mo khoa duoc huy hieu/chung chi"
    return so, loi, out
