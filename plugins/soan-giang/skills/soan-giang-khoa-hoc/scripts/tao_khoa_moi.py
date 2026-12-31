# -*- coding: utf-8 -*-
"""Dựng KHUNG một khoá học mới từ bộ công cụ đã dùng cho Machine Learning Level 1.

  python tao_khoa_moi.py "<thư mục gốc khoá mới>" khoa_hoc.json [ke_hoach.json]

- Chép khung/_Tools (thư viện slide · web · notebook · quiz · ClassPoint · Canvas · rà soát, font, template thực hành)
  vào <gốc>/_Tools; web chỉ còn phần chạy chung, danh sách bài (khoa.js) để trống.
- Ghi <gốc>/khoa_hoc.json (mọi thư viện đọc tên khoá, khối, trường, khoá chứng chỉ, repo web từ file này).
- Sửa _Web/index.html, kiem-tra.html theo tên khoá, tiền tố lưu, khoá chứng chỉ.
- ke_hoach.json (tuỳ chọn) -> tạo thư mục module / bài (_Scripts, Assets, Colab) và TIEN_DO.md.
Không ghi đè: dừng nếu <gốc>/_Tools đã có.

khoa_hoc.json (xem references/lap-ke-hoach-khoa.md):
  {"ten_khoa": "Python cơ bản", "ten_ngan": "Python 10", "khoi": "Khối 10", "khoa_cc": "LSTS-PY10-CC",
   "tien_to_luu": "py10_", "repo": "tai-khoan-github/python-10", "ngon_ngu": "python", "ds_lop": ["10A1", ...]}
ke_hoach.json:
  {"module": [{"so": 1, "ten": "Getting Started", "bai": [
      {"so": 1, "ten": "Hello Python", "loai": "ly_thuyet"},
      {"so": 4, "ten": "Mini Games", "loai": "thuc_hanh"},
      {"so": 14, "den": 15, "ten": "Final Project", "loai": "du_an"},
      {"so": 6, "ten": "Review and Test", "loai": "on_tap"}]}]}
"""
import json
import os
import shutil
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KHUNG = os.path.join(SKILL, "khung", "_Tools")
BAT_BUOC = ("ten_khoa", "ten_ngan", "khoi", "khoa_cc", "tien_to_luu", "repo")
NHAN = {"ly_thuyet": "", "thuc_hanh": "_Thực hành", "du_an": "_Dự án", "on_tap": "_Ôn tập", "kiem_tra": "_Kiểm tra"}


def thu_muc_bai(b):
    so = ("%02d-%02d" % (b["so"], b["den"])) if b.get("den") else "%02d" % b["so"]
    return "Lesson %s%s. %s" % (so, NHAN[b.get("loai", "ly_thuyet")], b["ten"])


def main(goc, f_khoa, f_kh=None):
    k = json.load(open(f_khoa, encoding="utf-8-sig"))
    thieu = [x for x in BAT_BUOC if x not in k]
    assert not thieu, "khoa_hoc.json thieu: %s" % thieu
    assert k["khoa_cc"] != "LSTS-ML1-CC" and k["tien_to_luu"] != "ml1_", \
        "Moi khoa phai co khoa_cc va tien_to_luu RIENG (khong dung lai cua ML Level 1)"
    dich = os.path.join(goc, "_Tools")
    if os.path.exists(dich):
        raise SystemExit("DUNG: %s da ton tai — khong ghi de." % dich)
    os.makedirs(goc, exist_ok=True)
    shutil.copytree(KHUNG, dich, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "bai[0-9]*", "du-lieu"))
    open(os.path.join(dich, "_Web", "assets", "khoa.js"), "w", encoding="utf-8").write("window.KHOA = [];\n")
    json.dump(k, open(os.path.join(goc, "khoa_hoc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    truong = k.get("truong", "Trường THCS và THPT Đinh Thiện Lý")
    tieu = "%s · %s" % (k["ten_khoa"], k["khoi"])
    for ten, thay in (("index.html", [("Machine Learning Level 1 · Khối 10", tieu),
                                      ("Trường THCS và THPT Đinh Thiện Lý", truong),
                                      ('"ml1_"', '"%s"' % k["tien_to_luu"])]),
                      ("kiem-tra.html", [("ML Level 1", k["ten_ngan"]), ('"LSTS-ML1-CC"', '"%s"' % k["khoa_cc"])])):
        p = os.path.join(dich, "_Web", ten)
        t = open(p, encoding="utf-8").read()
        for a, b in thay:
            if a not in t:          # trang cu da doi mau
                print("  (bo qua thay '%s' trong %s)" % (a, ten))
            t = t.replace(a, b)
        open(p, "w", encoding="utf-8").write(t)
    print("Da dung _Tools + khoa_hoc.json tai", goc)

    if f_kh:
        kh = json.load(open(f_kh, encoding="utf-8-sig"))
        dong = ["# TIẾN ĐỘ — %s" % tieu, "", "| Bài | Module | Loại | Web | Slide | Notebook | Quiz · Kahoot | "
                "Canvas | Tên bài |", "|---|---|---|---|---|---|---|---|---|"]
        for m in kh["module"]:
            tm = "%02d. %s" % (m["so"], m["ten"])
            for b in m["bai"]:
                d = os.path.join(goc, tm, thu_muc_bai(b))
                for con in ("_Scripts", "Assets", "Colab"):
                    os.makedirs(os.path.join(d, con), exist_ok=True)
                so = "%d – %d" % (b["so"], b["den"]) if b.get("den") else str(b["so"])
                dong.append("| %s | %s | %s | ☐ | ☐ | ☐ | ☐ | ☐ | %s |" % (so, tm, b.get("loai", "ly_thuyet"), b["ten"]))
        open(os.path.join(goc, "TIEN_DO.md"), "w", encoding="utf-8").write("\n".join(dong) + "\n")
        print("Da tao %d module, %d bai + TIEN_DO.md" % (len(kh["module"]), sum(len(m["bai"]) for m in kh["module"])))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:4])
