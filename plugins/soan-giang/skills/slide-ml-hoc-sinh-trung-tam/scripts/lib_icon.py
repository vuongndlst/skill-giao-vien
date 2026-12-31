# -*- coding: utf-8 -*-
"""Icon thong nhat cho slide/hinh — bo Tabler Icons (MIT, assets/tabler/LICENSE), ve tu webfont ra PNG.

  icon_png("eye", "#2563EB")  -> duong dan PNG (cache trong assets/icons/)
Ten icon lay dung nhu tren https://tabler.io/icons (bo tien to "ti-").
Y NGHIA CO DINH cho ca khoa nam o bang Y_NGHIA — slide Tien trinh in chu giai tu bang nay.
"""
import os
import re

from PIL import Image, ImageDraw, ImageFont

CHUNG = os.path.dirname(os.path.abspath(__file__))
TABLER = os.path.join(CHUNG, "assets", "tabler")
CACHE = os.path.join(CHUNG, "assets", "icons")
_MA = None

# Mot hoat dong = mot icon, dung giong nhau o moi bai (slide, web, notebook).
Y_NGHIA = {
    "muc_tieu": ("target-arrow", "Mục tiêu"),
    "tien_trinh": ("route", "Tiến trình"),
    "doan_truoc": ("bulb", "Đoán trước"),
    "quan_sat": ("eye", "Quan sát"),
    "tu_hoc": ("device-laptop", "Tự học trên web"),
    "cap_doi": ("users", "Cặp đôi"),
    "nhom": ("users-group", "Nhóm"),
    "chia_se": ("messages", "Chia sẻ"),
    "doi_chieu": ("chart-dots-3", "Đối chiếu kết quả"),
    "chot": ("key", "Chốt kiến thức"),
    "ghi_bai": ("pencil", "Ghi vào vở"),
    "classpoint": ("hand-click", "ClassPoint"),
    "kahoot": ("device-gamepad-2", "Kahoot"),
    "nop_bai": ("upload", "Nộp bài"),
    "code": ("code", "Viết code"),
    "gemini": ("sparkles", "Hỏi Gemini"),
    "canh_bao": ("alert-triangle", "Lưu ý"),
    "thoi_gian": ("clock", "Thời gian"),
}
Y_NGHIA.update({
    "du_lieu": ("database", "Dữ liệu"),
    "tham_khao": ("book-2", "Tham khảo"),
    "rubric": ("clipboard-check", "Rubric"),
    "quy_dinh": ("shield-check", "Quy định"),
    "chon_de": ("list-search", "Chọn đề"),
    "san_pham": ("package", "Sản phẩm"),
    "nhac_lai": ("refresh", "Nhắc lại"),
    "nhan_xet_ban": ("message-circle-2", "Nhận xét bạn"),
    "poster": ("layout-board", "Poster"),
    "du_an": ("rocket", "Dự án"),
    "cach_chay": ("player-play", "Cách chạy"),
    "cac_buoc": ("stairs", "Các bước"),
})
Y_NGHIA["doi_chieu"] = ("report-analytics", "Đối chiếu kết quả")
# Nhan chu cu tren slide (nhan_chip) -> y nghia; nhan moi phai them vao day (khong doan)
NHAN = {"TỔNG KẾT": "chot", "ĐOÁN TRƯỚC": "doan_truoc", "ĐỐI CHIẾU": "doi_chieu", "NỘP BÀI": "nop_bai",
        "DỮ LIỆU": "du_lieu", "NHIỆM VỤ": "tien_trinh", "CẢ LỚP": "chia_se", "KAHOOT": "kahoot",
        "GHI BÀI": "ghi_bai", "CÁ NHÂN": "tu_hoc", "COLAB · CẶP": "cap_doi", "TIẾN TRÌNH": "tien_trinh",
        "THAM KHẢO": "tham_khao", "RUBRIC": "rubric", "QUY ĐỊNH": "quy_dinh", "MỤC TIÊU": "muc_tieu",
        "CHỌN ĐỀ": "chon_de", "SẢN PHẨM BUỔI 1": "san_pham", "NHẮC LẠI": "nhac_lai",
        "NHẬN XÉT BẠN": "nhan_xet_ban", "NHÓM 4 BẠN": "nhom", "NHÁP POSTER": "poster", "LỘ TRÌNH": "tien_trinh",
        "DỰ ÁN": "du_an", "CÁCH CHẠY": "cach_chay", "BƯỚC 4 – 5": "cac_buoc", "QUAN SÁT": "quan_sat",
        "CLASSPOINT": "classpoint"}


def y_nghia(nhan_hoac_khoa):
    """'ĐOÁN TRƯỚC' hoac 'doan_truoc' -> (ten icon Tabler, nhan tieng Viet)."""
    k = NHAN.get(nhan_hoac_khoa, nhan_hoac_khoa)
    assert k in Y_NGHIA, "Nhan '%s' chua co icon — them vao lib_icon.NHAN" % nhan_hoac_khoa
    return Y_NGHIA[k]


# Dang cau hoi ClassPoint -> icon + ten hien tren slide
DANG_CP = {
    "mc": ("list-letters", "Trắc nghiệm"),
    "word_cloud": ("cloud", "Word Cloud"),
    "short": ("message-2", "Trả lời ngắn"),
    "fill": ("forms", "Điền chỗ trống"),
    "draw": ("brush", "Vẽ trên slide"),
    "upload": ("photo-up", "Tải ảnh lên"),
    "poll": ("chart-bar", "Bình chọn nhanh"),
}


def _ma():
    global _MA
    if _MA is None:
        css = open(os.path.join(TABLER, "tabler-icons.css"), encoding="utf-8").read()
        _MA = {m.group(1): chr(int(m.group(2), 16))
               for m in re.finditer(r"\.ti-([a-z0-9-]+):before\s*\{\s*content:\s*\"\\([0-9a-f]+)\"", css)}
    return _MA


def icon_png(ten, mau=None, px=256, nen=None, bo_goc=0.28):
    """PNG vuong px x px. nen=None -> trong suot; nen='#EFF6FF' -> o bo goc co nen."""
    if mau is None:
        import bang_mau
        mau = bang_mau.XANH
    os.makedirs(CACHE, exist_ok=True)
    out = os.path.join(CACHE, "%s_%s_%s_%d.png" % (ten, mau.strip("#"), (nen or "tr").strip("#"), px))
    if os.path.exists(out):
        return out
    ky = _ma()[ten]
    im = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if nen:
        d.rounded_rectangle([0, 0, px - 1, px - 1], radius=int(px * bo_goc), fill=nen)
    co = int(px * (0.58 if nen else 0.86))
    f = ImageFont.truetype(os.path.join(TABLER, "tabler-icons.ttf"), co)
    l, t, r, b = d.textbbox((0, 0), ky, font=f)
    d.text(((px - (r - l)) / 2 - l, (px - (b - t)) / 2 - t), ky, font=f, fill=mau)
    im.save(out)
    return out


if __name__ == "__main__":
    for k, (t, _) in list(Y_NGHIA.items()) + list(DANG_CP.items()):
        assert t in _ma(), "khong co icon %s" % t
        icon_png(t, "#2563EB", nen="#EFF6FF")
    print("OK", len(Y_NGHIA) + len(DANG_CP), "icon")
