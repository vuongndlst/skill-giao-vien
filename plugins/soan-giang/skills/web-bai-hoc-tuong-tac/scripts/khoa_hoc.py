# -*- coding: utf-8 -*-
"""CẤU HÌNH KHOÁ HỌC — mọi thư viện (slide, web, notebook, huy hiệu, Canvas, đăng web) đọc tên khoá, khối, trường,
khoá chứng chỉ, repo web… từ đây, nên bộ công cụ _Tools dùng lại được cho khoá khác.

File cấu hình: <thư mục gốc khoá>/khoa_hoc.json (cạnh thư mục _Tools). Thiếu file hoặc thiếu khoá nào -> dùng giá
trị mặc định của khoá Machine Learning Level 1 (khối 10) bên dưới. Khoá mới: chạy tao_khoa_moi.py (skill
soan-giang-khoa-hoc) — script tự viết file này.
"""
import json
import os

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # <goc>/_Tools/_Chung

MAC_DINH = {
    "ten_khoa": "Machine Learning Level 1",       # hiện ở bìa slide, web, notebook, chứng chỉ
    "ten_ngan": "ML Level 1",                     # tiêu đề tab trình duyệt
    "khoi": "Khối 10",
    "truong": "Trường THCS và THPT Đinh Thiện Lý",
    "khoa_cc": "LSTS-ML1-CC",                     # chuỗi bí mật tính mã chứng chỉ — MỖI KHOÁ MỘT CHUỖI
    "tien_to_luu": "ml1_",                        # tiền tố localStorage trên web — mỗi khoá một tiền tố
    "repo": "tai-khoan-github/ml-level1",               # GitHub Pages: https://<chủ>.github.io/<tên repo>/
    "ngon_ngu": "python",                         # python | cpp  (notebook Colab; cpp: %%writefile + !g++)
    "han_nop": "23:59 Thứ 7",
    "so_phut_buoi": 80,
    "linh_vuc": "Machine Learning",               # mô tả quiz: "...hiểu biết của con về <bài> trong <lĩnh vực>"
}


def _doc():
    k = dict(MAC_DINH)
    p = os.path.join(GOC, "khoa_hoc.json")
    if os.path.exists(p):
        k.update(json.load(open(p, encoding="utf-8-sig")))
    chu, ten = k["repo"].split("/")
    k["web"] = "https://%s.github.io/%s/" % (chu, ten)
    k["bia"] = "%s   ·  %s" % (k["ten_khoa"].upper(), k["khoi"].upper())      # dòng nhỏ trên bìa slide
    k["dong_notebook"] = "**%s — %s — %s**" % (k["truong"], k["ten_khoa"], k["khoi"])
    return k


K = _doc()
