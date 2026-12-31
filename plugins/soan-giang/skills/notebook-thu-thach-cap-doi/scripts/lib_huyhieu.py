# -*- coding: utf-8 -*-
"""Bo may HUY HIEU + CHUNG CHI cua chuong trinh v2 (Bai 5 -> Bai 31).

Moi bai ly thuyet ket thuc bang o kiem_tra(bai, {...}) hoi 3 cau ve chinh ket qua
hoc sinh vua chay. Dung ca 3 thi tao_huy_hieu() ve mot tam huy hieu mang ten con.

Hai bai cap CHUNG CHI thay cho huy hieu:
  Bai 10  — Chung chi Phan A "Nen tang du lieu"  : can ma huy hieu Bai 5, 6, 7, 8, 9
  Bai 25 — Chung chi Phan B "Hoc co giam sat"   : can ma huy hieu Bai 12 -> 19

Ma huy hieu = md5("HO TEN|LOP|BAI n|LSTS-ML1-V2")[:6] — khong can luu file gi giua
cac buoi, hoc sinh chi can giu 6 ky tu. Dap an duoc BAM truoc khi nhet vao notebook.

Sua file nay la tat ca notebook v2 doi theo khi dung lai — dung sua trong .ipynb.
"""
import base64
import datetime
import hashlib
import io
import re

import matplotlib
import matplotlib.pyplot as plt

XANH_DAM = "#146B3A"
XANH = "#1E7B45"
XANH_TUOI = "#21A366"
XANH_NHAT = "#E8F5EE"
XAM = "#6B7780"
VANG = "#C8A02C"

KHOA = "LSTS-ML1-V2"

HUY_HIEU = {
    4:  ("NGƯỜI ĐO DỮ LIỆU", "Tính được trung bình, độ lệch chuẩn và xác suất có điều kiện"),
    5:  ("NGƯỜI ĐO KHOẢNG CÁCH", "Biến một dòng dữ liệu thành vector và đo khoảng cách"),
    6:  ("NGƯỜI DỌN DỮ LIỆU", "Tìm và xử lý ô trống, dòng trùng và giá trị lạ"),
    7:  ("NGƯỜI CHUẨN BỊ FEATURE", "Đưa cột về cùng thang đo, tạo cột mới và chia dữ liệu"),
    8:  ("NGƯỜI ĐỌC BIỂU ĐỒ", "Chọn đúng biểu đồ và đọc được phân bố của một cột"),
    10: ("NGƯỜI ĐỌC ĐỀ BÀI", "Nhận ra bài toán thuộc loại nào và vì sao phải giấu tập kiểm tra"),
    11: ("NGƯỜI HÀNG XÓM TINH MẮT", "Xây được KNN và biết vì sao phải đưa cột về cùng thang đo"),
    12: ("NGƯỜI KẺ ĐƯỜNG", "Tìm được đường khớp nhất và đọc được sai số của model"),
    13: ("NGƯỜI ĐỌC XÁC SUẤT", "Đọc được xác suất model đưa ra và biết chọn ngưỡng"),
    14: ("NGƯỜI ĐỌC LUẬT", "Đọc được luật của cây quyết định và nhận ra cây học vẹt"),
    15: ("NGƯỜI ĐẾM XÁC SUẤT", "Đếm tần suất rồi nhân xác suất để phân loại"),
    16: ("NGƯỜI VẠCH RANH GIỚI", "Hiểu vì sao SVM chọn đường có lề rộng nhất"),
    17: ("NGƯỜI TRỒNG RỪNG", "Biết vì sao nhiều cây gộp lại thì ổn định hơn một cây"),
    18: ("NGƯỜI ĐO CÔNG BẰNG", "Đánh giá model bằng kiểm định chéo thay vì một lần chia"),
    20: ("NGƯỜI TÌM NHÓM", "Để máy tự chia nhóm khi dữ liệu không có nhãn"),
    21: ("NGƯỜI DẠY MÁY THỬ SAI", "Hiểu cách máy học qua phần thưởng và hình phạt"),
    22: ("NGƯỜI NHÌN TRƯỚC", "Dự báo tương lai từ dữ liệu theo thời gian"),
    23: ("NGƯỜI ĐÓNG GÓI MODEL", "Biến một model thành ứng dụng người khác dùng được"),
}

CHUNG_CHI = {
    9:  ("PHẦN A — NỀN TẢNG DỮ LIỆU", [4, 5, 6, 7, 8],
         "Đo, dọn, chuẩn bị và đọc dữ liệu trước khi xây model"),
    19: ("PHẦN B — HỌC CÓ GIÁM SÁT", [10, 11, 12, 13, 14, 15, 16, 17, 18],
         "Xây, đánh giá và chọn model học có giám sát trên dữ liệu"),
}


def _ghi_chu_duoi(bai):
    if bai <= 8:
        return "Giữ mã này — Bài 10 hỏi lại mã Bài 5 → 9 để đổi chứng chỉ Phần A."
    if bai <= 18:
        return "Giữ mã này — Bài 25 hỏi lại mã Bài 12 → 19 để đổi chứng chỉ Phần B."
    return "Nộp ảnh huy hiệu và mã này lên Canvas."


DAP_AN = {}
_DAT = set()

_DAU = {}
for _ch, _dai in zip("aeiouyd",
                     ["áàảãạâấầẩẫậăắằẳẵặ", "éèẻẽẹêếềểễệ", "íìỉĩị",
                      "óòỏõọôốồổỗộơớờởỡợ", "úùủũụưứừửữự", "ýỳỷỹỵ", "đ"]):
    for _c in _dai:
        _DAU[_c] = _ch
        _DAU[_c.upper()] = _ch.upper()


def _khong_dau(s):
    return "".join(_DAU.get(c, c) for c in str(s))


def _chuan_hoa(s):
    return re.sub(r"\s+", "", _khong_dau(s)).lower()


def bam(kieu, so_le, gia_tri):
    """Bam mot dap an. Dung chung luc tao notebook va luc cham."""
    if kieu == "chu":
        chuoi = _chuan_hoa(gia_tri)
    else:
        chuoi = ("%." + str(so_le) + "f") % float(gia_tri)
    return hashlib.md5(("LSTS-V2|" + chuoi).encode("utf-8")).hexdigest()[:12]


def nap_dap_an(bang):
    DAP_AN.clear()
    DAP_AN.update(bang)


def _giong(dap, kieu, so_le, chuoi_bam):
    if dap is None or dap is Ellipsis:
        return False
    try:
        return bam(kieu, so_le, dap) == chuoi_bam
    except (TypeError, ValueError):
        return False


def _ten_bai(bai):
    if bai in HUY_HIEU:
        return HUY_HIEU[bai][0]
    return "CHUNG CHI " + CHUNG_CHI[bai][0]


def kiem_tra(bai, tra_loi):
    """Cham 3 cau cua mot bai. Dung het thi mo khoa huy hieu (hoac chung chi)."""
    if bai not in DAP_AN:
        print("Khong co bang dap an cho bai", bai)
        return
    print("=" * 64)
    print("KIEM TRA BAI %d — %s" % (bai, _khong_dau(_ten_bai(bai))))
    print("=" * 64)
    dung = 0
    for khoa, (kieu, so_le, chuoi_bam, goi_y) in DAP_AN[bai].items():
        dap = tra_loi.get(khoa, None) if isinstance(tra_loi, dict) else None
        ok = _giong(dap, kieu, so_le, chuoi_bam)
        dung += ok
        print(("  [DUNG] " if ok else "  [CHUA] ") + khoa + " = " + repr(dap))
        if not ok:
            print("          Goi y: " + goi_y)
    tong = len(DAP_AN[bai])
    print("-" * 64)
    if dung == tong:
        _DAT.add(bai)
        print("Dung %d/%d. Con da mo khoa. Chay o ke tiep de nhan." % (dung, tong))
    else:
        _DAT.discard(bai)
        print("Dung %d/%d. Sua lai cau con thieu roi chay lai chinh o nay." % (dung, tong))
        print("Chay lai bao nhieu lan cung KHONG bi tru diem.")
    print()


def ma_huy_hieu(ho_ten, lop, bai):
    chuoi = "|".join([re.sub(r"\s+", " ", str(ho_ten)).strip().upper(),
                      re.sub(r"\s+", "", str(lop)).strip().upper(),
                      "BAI %d" % bai, KHOA])
    return hashlib.md5(chuoi.encode("utf-8")).hexdigest()[:6].upper()


def _ve_logo(fig, logo_base64, vi_tri):
    if not logo_base64:
        return
    try:
        import matplotlib.image as mpimg
        img = mpimg.imread(io.BytesIO(base64.b64decode(logo_base64)), format="png")
        axl = fig.add_axes(vi_tri)
        axl.imshow(img)
        axl.axis("off")
        axl.set_zorder(5)
    except Exception:
        pass


def _luu(fig, ten_file, tai_ve):
    fig.savefig(ten_file, dpi=150, facecolor="white")
    try:
        plt.show()
    except Exception:
        pass
    plt.close(fig)
    print("Da tao:", ten_file)
    if tai_ve:
        try:
            from google.colab import files
            files.download(ten_file)
        except Exception:
            print("(May nay khong phai Colab nen khong tu tai ve - file da luu canh notebook.)")


def _hop_le(bai, ho_ten, lop):
    if bai not in _DAT:
        print("Con chua mo khoa bai %d." % bai)
        print("Quay lai o kiem_tra() phia tren, sua cau tra loi roi chay lai.")
        return False
    if not str(ho_ten).strip() or not str(lop).strip():
        print("Con chua dien HO_TEN va LOP o Phan 0.")
        return False
    return True


def tao_huy_hieu(bai, ho_ten, lop, logo_base64=None, tai_ve=True):
    """Ve tam huy hieu PNG cua mot bai. Chi chay duoc khi da qua o kiem_tra."""
    if not _hop_le(bai, ho_ten, lop):
        return None
    ho_ten = re.sub(r"\s+", " ", str(ho_ten)).strip()
    lop = str(lop).strip().upper()
    ma = ma_huy_hieu(ho_ten, lop, bai)
    ten_hh, mo_ta = HUY_HIEU[bai]
    ngay = datetime.date.today().strftime("%d/%m/%Y")

    plt.rcParams["font.family"] = "DejaVu Sans"
    fig = plt.figure(figsize=(8.2, 4.6), dpi=150, facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 100, 100, color="#FBFDFC", zorder=0))
    ax.add_patch(plt.Rectangle((2.5, 3), 95, 94, fill=False, ec=XANH_DAM, lw=3.5, zorder=1))
    ax.add_patch(plt.Rectangle((4, 4.6), 92, 90.8, fill=False, ec=XANH_TUOI, lw=1.1, zorder=1))
    ax.add_patch(plt.Rectangle((2.5, 84), 95, 13, color=XANH_DAM, zorder=2))
    T = dict(ha="center", va="center", zorder=6)
    ax.text(50, 90.5, "MACHINE LEARNING LEVEL 1  ·  BÀI %d" % bai, fontsize=11,
            color="white", fontweight="bold", **T)
    _ve_logo(fig, logo_base64, [0.055, 0.60, 0.115, 0.115 * 8.2 / 4.6 * 0.7])
    ax.text(58, 75, "HUY HIỆU", fontsize=12.5, color=XAM, **T)
    ax.text(58, 65.5, ten_hh, fontsize=20, color=XANH_DAM, fontweight="bold", **T)
    ax.plot([24, 92], [57.5, 57.5], color=VANG, lw=1.5, zorder=6)
    ax.text(50, 50, mo_ta, fontsize=10.5, color="#1F2A33", style="italic", **T)
    ax.text(50, 40, ho_ten.upper(), fontsize=19, color=XANH, fontweight="bold", **T)
    ax.text(50, 32.5, "Lớp %s  ·  %s" % (lop, ngay), fontsize=11, color=XAM, **T)
    ax.add_patch(plt.Rectangle((33, 11), 34, 12, color=XANH_DAM, zorder=3))
    ax.text(50, 19.5, "MÃ HUY HIỆU", fontsize=8.5, color="#A8D5BC", fontweight="bold", **T)
    ax.text(50, 15, ma, fontsize=16, color="white", fontweight="bold", **T)
    ax.text(50, 7, _ghi_chu_duoi(bai), fontsize=9, color=XAM, **T)
    ten_file = "HuyHieu_Bai%d_%s_%s.png" % (bai, _khong_dau(ho_ten).replace(" ", ""), lop)
    _luu(fig, ten_file, tai_ve)
    print("Ma huy hieu bai %d cua con: %s" % (bai, ma))
    return ten_file


def tao_chung_chi(bai, ho_ten, lop, ma_cac_bai, logo_base64=None, tai_ve=True):
    """Ve chung chi A4 ngang. Can qua o kiem_tra cua bai nay VA du ma huy hieu dung."""
    if not _hop_le(bai, ho_ten, lop):
        return None
    ten_cc, can, mo_ta = CHUNG_CHI[bai]
    ho_ten = re.sub(r"\s+", " ", str(ho_ten)).strip()
    lop = str(lop).strip().upper()
    sai = []
    for b in can:
        go = str(ma_cac_bai.get(b, "")).strip().upper()
        if go != ma_huy_hieu(ho_ten, lop, b):
            sai.append(b)
    if sai:
        print("Ma huy hieu chua dung o bai: %s" % ", ".join(str(b) for b in sai))
        print("Kiem tra lai: ho ten va lop phai GO Y HET nhu luc nhan huy hieu.")
        return None

    ngay = datetime.date.today().strftime("%d/%m/%Y")
    ma_cc = ma_huy_hieu(ho_ten, lop, bai)
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig = plt.figure(figsize=(11.69, 8.27), dpi=130, facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((2, 2.5), 96, 95, fill=False, ec=XANH_DAM, lw=5))
    ax.add_patch(plt.Rectangle((3.4, 4.2), 93.2, 91.6, fill=False, ec=VANG, lw=1.4))
    _ve_logo(fig, logo_base64, [0.44, 0.78, 0.12, 0.12])
    T = dict(ha="center", va="center")
    ax.text(50, 73, "CHỨNG CHỈ", fontsize=36, color=XANH_DAM, fontweight="bold", **T)
    ax.text(50, 65.5, "MACHINE LEARNING LEVEL 1  ·  " + ten_cc, fontsize=15,
            color=XANH, fontweight="bold", **T)
    ax.text(50, 57, "Chứng nhận", fontsize=14, color=XAM, **T)
    ax.text(50, 49, ho_ten.upper(), fontsize=30, color=XANH_DAM, fontweight="bold", **T)
    ax.plot([25, 75], [44.5, 44.5], color=VANG, lw=1.6)
    ax.text(50, 39.5, "Lớp %s" % lop, fontsize=14, color="#1F2A33", **T)
    ax.text(50, 32, mo_ta, fontsize=13, color="#1F2A33", style="italic", **T)
    ax.text(50, 25, "Đã hoàn thành %d huy hiệu: Bài %s" % (len(can),
            ", ".join(str(b) for b in can)), fontsize=11.5, color=XAM, **T)
    ax.add_patch(plt.Rectangle((38, 9), 24, 9, color=XANH_DAM))
    ax.text(50, 15.5, "MÃ XÁC THỰC", fontsize=9, color="#A8D5BC", fontweight="bold", **T)
    ax.text(50, 11.8, ma_cc, fontsize=17, color="white", fontweight="bold", **T)
    ax.text(12, 8, "Ngày cấp: %s" % ngay, fontsize=10.5, color=XAM, ha="left", va="center")
    ax.text(88, 8, "Trường THCS và THPT Đinh Thiện Lý", fontsize=10.5, color=XAM,
            ha="right", va="center")
    ten_file = "ChungChi_Bai%d_%s_%s.png" % (bai, _khong_dau(ho_ten).replace(" ", ""), lop)
    _luu(fig, ten_file, tai_ve)
    print("Ma xac thuc chung chi cua con: %s" % ma_cc)
    return ten_file
