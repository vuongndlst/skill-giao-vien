# -*- coding: utf-8 -*-
"""Website tự học theo chặng: mỗi mục "kien_thuc" là một chặng, có câu hỏi mở khóa, bài kiểm tra cuối rút đề ngẫu nhiên, chứng chỉ có mã."""
import base64, hashlib, html, json, os, re, shutil, unicodedata
HT = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.join(HT, "..", "assets", "web"); SEP = "\u0001"
CO_CAU = {"mc": 5, "ma": 2, "sx": 1, "dd": 1, "ds": 1}


def cyrb53(s):
    n = 0xFFFFFFFF; a, c = 0xDEADBEEF, 0x41C6CE57; b = unicodedata.normalize("NFC", s).encode("utf-16-le")
    for i in range(0, len(b), 2):
        ch = b[i] | b[i + 1] << 8; a = (a ^ ch) * 2654435761 & n; c = (c ^ ch) * 1597334677 & n
    a = (a ^ a >> 16) * 2246822507 & n; a ^= (c ^ c >> 13) * 3266489909 & n
    c = (c ^ c >> 16) * 2246822507 & n; c ^= (a ^ a >> 13) * 3266489909 & n
    return 4294967296 * (2097151 & c) + a


def b64(t): return base64.b64encode(t.encode()).decode()


def dap_an(q):
    """Đáp án dạng chữ của một câu, dùng để băm và in bảng đáp án cho giáo viên."""
    k = q.get("k", "mc")
    return q["dung"] if k == "mc" else SEP.join(sorted(q["dung"])) if k == "ma" else SEP.join(q["buoc"]) if k == "sx" else SEP.join(o[0] for o in q["o"]) if k == "dd" else ("Đúng" if q["dung"] else "Sai")


def kiem_cau(q, noi, can_goi_y):
    k = q.get("k", "mc"); loi = []; L = lambda t: loi.append(f"Web, {noi}: {t} ({q.get('hoi', '')[:50]}...)")
    try:
        if not q.get("giai"): L("thiếu lời giải 'giai'")
        if can_goi_y and not q.get("goi_y"): L("thiếu gợi ý 'goi_y' cho lần trả lời sai đầu tiên")
        if k == "mc":
            a = [q["dung"], *q["sai"]]
            if len(a) != 4 or len(set(a)) != 4: L("cần đúng 4 phương án khác nhau")
            if q.get("goi_y") and len(q["dung"]) > 3 and q["dung"].lower() in q["goi_y"].lower(): L("gợi ý lộ đáp án")
        elif k == "ma" and not (2 <= len(q["dung"]) and 4 <= len(q["dung"] + q["sai"]) <= 6): L("cần 4 đến 6 phương án, ít nhất 2 đúng")
        elif k == "sx" and not (3 <= len(q["buoc"]) <= 6 and len(set(q["buoc"])) == len(q["buoc"])): L("cần 3 đến 6 bước khác nhau")
        elif k == "dd" and (q["mau"].count("{") != len(q["o"]) or any(len(set(o)) < 3 for o in q["o"])): L("số chỗ trống không khớp, hoặc chỗ trống có dưới 3 lựa chọn")
        elif k == "ds" and not isinstance(q["dung"], bool): L("'dung' phải là true hoặc false")
    except KeyError as e: L(f"thiếu trường {e}")
    return loi


def kiem_tra(b):
    loi = []
    for i, k in enumerate(b["kien_thuc"], 1):
        qs = k.get("hoi") or []
        if len(qs) < 2: loi.append(f"Web, chặng {i}: cần ít nhất 2 câu hỏi mở khóa trong 'hoi'.")
        for q in qs: loi += kiem_cau(q, f"chặng {i}", True)
        if not (k.get("dinh_nghia") or k.get("vi_du_bang")): loi.append(f"Web, chặng {i}: cần 'dinh_nghia' hoặc 'vi_du_bang'.")
    ng = b.get("ngan_hang_web") or []
    for q in ng: loi += kiem_cau(q, "ngân hàng cuối", False)
    het = [q.get("hoi", "").strip().lower() for k in b["kien_thuc"] for q in k.get("hoi") or []] + [q.get("hoi", "").strip().lower() for q in ng if q.get("k") != "dd"]
    for h in sorted({h for h in het if het.count(h) > 1}): loi.append(f"Web: câu hỏi bị lặp lời: “{h}”. Viết lại một câu.")
    for k, n in CO_CAU.items():
        c = sum(q.get("k", "mc") == k for q in ng)
        if c < 2 * n: loi.append(f"Web, ngân hàng cuối: dạng {k} có {c} câu, cần ít nhất {2 * n} để mỗi lần rút một đề khác.")
    return loi


def logo(ra, b, goc):
    """Dùng logo của trường nếu có (trường 'logo' trong bai_day.json), không thì tạo huy hiệu chữ."""
    from PIL import Image, ImageDraw
    import dung_video
    for ten, nen, chu in (("logo_lsts.png", "#1D4ED8", "white"), ("logo_lsts_trang.png", None, "white")):
        f = os.path.join(ra, ten); g = b.get("logo_trang" if "trang" in ten else "logo") or b.get("logo")
        if g and os.path.exists(os.path.join(goc, g)): Image.open(os.path.join(goc, g)).save(f); continue
        im = Image.new("RGBA", (240, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        if nen: d.rounded_rectangle((8, 8, 232, 232), 44, fill=nen)
        else: d.rounded_rectangle((12, 12, 228, 228), 44, outline="white", width=12)
        d.text((120, 122), "".join(w[0] for w in b["mon"].split()[:2]).upper(), font=dung_video.phong(96, True), fill=chu, anchor="mm"); im.save(f)


def dung(b, ra, goc, vid=None, yt=None):
    """Ghi ra: index.html (chuyển vào bài), <ma>/, assets/, kiem-tra.html, video.mp4"""
    ma = re.sub(r"[^a-z0-9]+", "-", b["ma"].lower()); th = os.path.join(ra, ma); muoi = f"DBBD|{b.get('khoa', b['mon'])}|{ma}"; so = [0]; anh = os.path.join(th, "img")
    for d in (os.path.join(ra, "assets"), anh): os.makedirs(d, exist_ok=True)
    for f in ("app.js", "style.css", "khoi_moi.js", "chu_de.css"): shutil.copy(os.path.join(GOC, f), os.path.join(ra, "assets", f))
    open(os.path.join(ra, "assets", "style.css"), "a", encoding="utf-8").write("\n.video-rieng{width:100%;border-radius:12px;background:#0f172a;display:block}\n"); logo(os.path.join(ra, "assets"), b, goc)
    def hinh(p):
        n = os.path.basename(p); shutil.copy(p, os.path.join(anh, n)); return "img/" + n
    def cau(q):
        so[0] += 1; k = q.get("k", "mc"); d = {"k": k, "id": f"{ma}-q{so[0]}", "q": q["hoi"]}
        if k in ("mc", "ma"): d["a"] = sorted(([q["dung"]] if k == "mc" else q["dung"]) + q["sai"], key=lambda x: hashlib.md5((d["id"] + x).encode()).hexdigest())
        if k == "ma": d["q"] += f" <b>(Chọn {len(q['dung'])} đáp án đúng.)</b>"
        if k == "sx": d["a"] = sorted(q["buoc"], key=lambda x: hashlib.md5(x.encode()).hexdigest())
        if k == "dd": d["mau"] = q["mau"]; d["o"] = [sorted(o, key=lambda x: hashlib.md5(x.encode()).hexdigest()) for o in q["o"]]
        d["h"] = format(cyrb53(f"{muoi}|{d['id']}|{dap_an(q)}"), "x"); d["g1"] = b64(q["giai"])
        if q.get("goi_y"): d["g2"] = b64(q["goi_y"])
        return d
    def khoi(i, k):
        r = [{"t": "p", "html": t} for t in k.get("dan", [])]; 
        if i == 0 and yt and re.search(r"([\w-]{11})(?:$|[?&])", yt): r.append({"t": "video", "yt": re.search(r"([\w-]{11})(?:$|[?&])", yt)[1], "ten": b["video"][0]["tieu_de"] if b.get("video") else b["ten"], "ghi_chu": "Có phụ đề tiếng Việt"})
        elif i == 0 and vid: r.append({"t": "p", "html": f'<video class="video-rieng" controls preload="metadata" poster="../video.png" src="../video.mp4"><track kind="captions" srclang="vi" label="Tiếng Việt" src="../video.vtt"></video>'})
        r += [{"t": "dinh_nghia", "ten": x["ten"], "html": x["html"], "ky_hieu": x.get("ky_hieu")} for x in k.get("dinh_nghia", [])]
        if k.get("y"): r += [{"t": "h", "text": "Ý chính"}, {"t": "ds", "muc": k["y"]}]
        if k.get("nhan_manh"): r.append({"t": "cong_thuc", "html": k["nhan_manh"]})
        if k.get("_png"): r.append({"t": "anh", "cap": k["hinh"].get("chu_thich") or k["hinh"].get("mo_ta", k["ten"]), "alt": k["hinh"].get("mo_ta", k["ten"]), "src": hinh(k["_png"])})
        v = k.get("vi_du_bang")
        if v: r.append({"t": "vi_du", "tieu_de": v["tieu_de"], "de": v["de"], "cot": v["cot"], "dong": v["dong"], "ket_luan": v.get("ket_luan"), "nhan_manh": v.get("nhan_manh", [])})
        for t in k.get("thu", []):
            if t["loai"] == "xep_loai": r.append({"t": "xep_loai", "tieu_de": "Tự thử: " + t["ten"], "huong_dan": t["huong_dan"], "nhom": t["nhom"], "goi": t.get("goi_y", ""), "muc": [{"t": m["cau"], "d": t["nhom"].index(m["nhom"]), "vi": m["vi_sao"], **({"goi": m["goi_y"]} if m.get("goi_y") else {})} for m in t["muc"]]})
            if t["loai"] == "duong_thang":
                D = t["diem"]; n = len(D); sx = sum(p[0] for p in D); sy = sum(p[1] for p in D); a = (n * sum(x * y for x, y in D) - sx * sy) / (n * sum(x * x for x, _ in D) - sx * sx); c = (sy - a * sx) / n; mx = lambda j: max(p[j] for p in D) + 1; T = lambda q: {"min": q[0], "max": q[1], "dau": q[2], "buoc": t.get("buoc", .1), "so_le": 1}
                r.append({"t": "demo_ke_duong", "id": f"kd{i}", "tieu_de": t["ten"], "huong_dan": t["huong_dan"], "diem": D, "mien": {"x": [0, mx(0)], "y": [0, mx(1)]}, "a": T(t["a"]), "b": T(t["b"]), "tot": {"a": round(a, 4), "b": round(c, 4), "sse": round(sum((y - a * x - c) ** 2 for x, y in D), 4)}, "nhan_x": t["truc"][0], "nhan_y": t["truc"][1], "vach_x": list(range(int(mx(0)) + 1)), "vach_y": list(range(int(mx(1)))), "nhan_a": None, "nhan_b": None, "nhan_tot": None, "nhan": None})
            if t["loai"] == "tung_buoc": r.append({"t": "demo_tung_buoc", "tieu_de": t["ten"], "huong_dan": t["huong_dan"], "nhan_chon": t.get("nhan_chon", "Chọn"), "cot": t["cot"], "mac_dinh": 0, "lua_chon": [{"nhan": x["nhan"], "dong": x["dong"]} for x in t["lua_chon"]]})
        if k.get("vi_du"): r.append({"t": "hop", "kieu": "vi-du", "tieu_de": "Ví dụ", "html": k["vi_du"]})
        if k.get("loi_hay_gap"): r.append({"t": "loi_hay_gap", "muc": k["loi_hay_gap"]})
        if k.get("tom_tat"): r.append({"t": "tom_tat", "html": k["tom_tat"]})
        return r
    m = b["muc_tieu"]; khoa = b.get("khoa") or f"{b['mon']} {b['lop']}"; kcc = "DBBD-" + hashlib.md5(khoa.encode()).hexdigest()[:8]
    D = {"bai": b["ma"], "ma": ma, "nhan": b.get("nhan", b["ma"]), "tieu_de": b["ten"], "phan": f"{b['mon']} {b['lop']}", "cau_hoi": b["cau_hoi_lon"], "gioi_thieu": [b["san_pham"], "Mỗi chặng có vài câu hỏi. Trả lời đúng hết thì chặng sau mở ra."], "loi_dan": b["san_pham"], "thoi_gian": f"khoảng {sum(k.get('phut', 7) for k in b['kien_thuc']) + 8} phút", "muoi": muoi, "muc_tieu": m["K"] + m["D"], "khoa": khoa, "truong": b.get("truong", ""), "khoi": f"Lớp {b['lop']}", "ds_lop": [*b.get("ds_lop", []), "Khác"], "khoa_cc": kcc, "tien_to_luu": kcc.lower().replace("-", "_") + "_", "chan_trang": b.get("chan_trang", "Tiến độ chỉ lưu trên trình duyệt này."),
         "chang": [{"ten": k["ten"], "ten_ngan": k.get("ten_ngan", k["ten"]), "phut": k.get("phut", 7), "muc_tieu": k.get("muc_tieu", k["y"][0]), "khoi_dong": k.get("khoi_dong"), "khoi": khoi(i, k), "checkpoint": [cau(q) for q in k["hoi"]]} for i, k in enumerate(b["kien_thuc"])],
         "cuoi": {"so_cau": 10, "dat": 8, "co_cau": CO_CAU, "ngan_hang": [cau(q) for q in b["ngan_hang_web"]]}}
    js = "window.BAI = " + json.dumps(D, ensure_ascii=False, indent=1) + ";\n"; open(os.path.join(th, "data.js"), "w", encoding="utf-8").write(js)
    p = lambda f: hashlib.md5(open(os.path.join(ra, "assets", f), "rb").read()).hexdigest()[:8]; E = html.escape
    open(os.path.join(th, "index.html"), "w", encoding="utf-8").write(f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(b["ten"])} · {E(khoa)}</title><meta name="description" content="{E(b["san_pham"])}">
<link rel="icon" href="../assets/logo_lsts.png"><link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<link rel="stylesheet" href="../assets/style.css?v={p("style.css")}"><link rel="stylesheet" href="../assets/chu_de.css"></head>
<body><div id="app"></div><noscript>Trang này cần bật JavaScript.</noscript><script src="data.js?v={hashlib.md5(js.encode()).hexdigest()[:8]}"></script><script src="../assets/khoi_moi.js?v={p("khoi_moi.js")}"></script><script src="../assets/app.js?v={p("app.js")}"></script></body></html>''')
    # trang chủ của tuần chuyển thẳng vào bài; trang đối chiếu mã chứng chỉ dành cho giáo viên
    open(os.path.join(ra, "index.html"), "w", encoding="utf-8").write(f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>{E(b["ten"])}</title><meta http-equiv="refresh" content="0;url={ma}/"><a href="{ma}/">Vào bài học</a></html>')
    t = open(os.path.join(GOC, "kiem-tra.html"), encoding="utf-8").read().replace("LSTS-ML1-CC", kcc).replace("· ML Level 1", "· " + E(khoa)); open(os.path.join(ra, "kiem-tra.html"), "w", encoding="utf-8").write(t)
    open(os.path.join(ra, "assets", "khoa.js"), "w", encoding="utf-8").write("window.KHOA = " + json.dumps([{"ma": ma, "bai": b["ma"], "nhan": b["ma"], "tieu_de": b["ten"]}], ensure_ascii=False) + ";\n")
    if vid and not yt:
        g = os.path.splitext(vid)[0]
        for a in (".mp4", ".png", ".vtt"): shutil.copy(g + a, os.path.join(ra, "video" + a))
    return len(D["chang"]), so[0]
