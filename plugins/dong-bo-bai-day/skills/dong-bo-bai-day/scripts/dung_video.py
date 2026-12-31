# -*- coding: utf-8 -*-
"""Video bài giảng có lời đọc, phụ đề và hình minh họa, dựng từ mục "video" trong bai_day.json.

    python dung_video.py bai_day.json ra.mp4
    python dung_video.py --loi bai_day.json video_rieng    chỉ tạo lời đọc (loi.wav) và mốc thời gian (moc.json)

Hình mặc định là bảng và người que. Muốn dùng hình của skill khác (bản đồ, 3D, giải phẫu...): chạy --loi, làm phim theo moc.json,
rồi khai "phim": "video_rieng/phim.mp4" trong bai_day.json. Bộ dựng ghép phim đó với đúng giọng đọc và phụ đề của bài.
Xem references/video-theo-mon.md.

Lời đọc lấy theo thứ tự:
  1. File thầy cô tự thu: thư mục loi_doc/ cạnh bai_day.json (01.mp3, 02.mp3... theo thứ tự cảnh; nhận wav, m4a)
  2. Giọng VieNeu chạy trên máy (doc_loi.py --cai): một giọng đọc đúng cả tiếng Việt và tiếng Anh.
  3. Dự phòng khi chưa cài VieNeu: giọng Microsoft, rồi giọng Google. Cần Internet, đọc tiếng Anh chưa chuẩn,
     và lời đọc được gửi tới dịch vụ đó nên không để thông tin riêng trong lời.
  4. Không có lời, chỉ có phụ đề. Bộ dựng sẽ báo rõ khi rơi vào trường hợp này.
Từ tiếng Anh viết đúng chính tả; từ dễ đọc nhầm bọc <en>...</en>. Xem doc_loi.py."""
from concurrent.futures import ThreadPoolExecutor
import asyncio, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile, textwrap, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_loi

GIONG = os.environ.get("GIONG", "vi-VN-NamMinhNeural")
if os.name == "nt": asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
NAVY, CHU, XAM, NHAN = "#1e3a5f", "#1f2937", "#64748b", "#0d9488"


def ff():
    x = shutil.which("ffmpeg")
    if x: return x
    try:
        import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError: raise SystemExit("Chưa có ffmpeg. Chạy: python kiem_tra_may.py --cai")


def dai(f):
    r = subprocess.run([ff(), "-hide_banner", "-i", f], capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
    g = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r); return int(g[1]) * 3600 + int(g[2]) * 60 + float(g[3])


def phong(c, dam=False):
    from PIL import ImageFont
    for f in (("segoeuib.ttf", "arialbd.ttf", "Arial Bold.ttf", "DejaVuSans-Bold.ttf") if dam else ("segoeui.ttf", "arial.ttf", "Arial.ttf", "DejaVuSans.ttf")):
        try: return ImageFont.truetype(f, c)
        except OSError: pass
    raise SystemExit("Không tìm thấy phông chữ có dấu tiếng Việt (Segoe UI hoặc Arial).")


def ngat(d, t, f, rong):
    """Xuống dòng theo bề rộng thật của chữ."""
    ds, l = [], ""
    for w in str(t).split():
        if l and d.textlength(l + " " + w, font=f) > rong: ds.append(l); l = w
        else: l = (l + " " + w).strip()
    return ds + [l] if l else ds


def hinh(im, d, h, hop, goc):
    """Hình minh họa: ảnh có sẵn, sơ đồ mũi tên, hoặc đồ thị điểm và đường thẳng."""
    from PIL import Image
    x0, y0, x1, y1 = hop; W, H = x1 - x0, y1 - y0
    if h["loai"] == "anh":
        a = Image.open(os.path.join(goc, h["tep"])).convert("RGB"); a.thumbnail((W, H)); im.paste(a, (x0 + (W - a.width) // 2, y0 + (H - a.height) // 2))
    elif h["loai"] == "so_do":
        n = len(h["o"]); k = 46; cao = min(150, (H - k * (n - 1)) // n); y = y0 + (H - cao * n - k * (n - 1)) // 2
        for i, t in enumerate(h["o"][:h.get("_den", 99)]):
            f = phong(38, True); d.rounded_rectangle((x0, y, x1, y + cao), 14, fill=NAVY if i % 2 == 0 else NHAN); ds = ngat(d, t, f, W - 50)
            for j, l in enumerate(ds): d.text(((x0 + x1) / 2, y + cao / 2 + (j - (len(ds) - 1) / 2) * 46), l, font=f, fill="white", anchor="mm")
            if i < min(n, h.get("_den", 99)) - 1:
                m = (x0 + x1) // 2; d.line((m, y + cao + 6, m, y + cao + k - 14), fill=XAM, width=6); d.polygon([(m - 14, y + cao + k - 20), (m + 14, y + cao + k - 20), (m, y + cao + k - 4)], fill=XAM)
            y += cao + k
    elif h["loai"] == "do_thi":
        D = h["diem"]; mx, my = max(p[0] for p in D) + 1, max(p[1] for p in D) + 1; X = lambda v: x0 + 60 + v / mx * (W - 80); Y = lambda v: y1 - 60 - v / my * (H - 80); f = phong(28)
        for i in range(int(my) + 1): d.line((X(0), Y(i), X(mx), Y(i)), fill="#e2e8f0", width=2); d.text((X(0) - 14, Y(i)), str(i), font=f, fill=XAM, anchor="rm")
        for i in range(int(mx) + 1): d.text((X(i), Y(0) + 26), str(i), font=f, fill=XAM, anchor="mm")
        for k, (a, b_) in enumerate(h.get("duong", [])):
            if h.get("lech", True):
                for x, y in D: d.line((X(x), Y(y), X(x), Y(a * x + b_)), fill="#dc2626", width=6)
            x2 = min(mx, (my - b_) / a) if a > 0 else mx; d.line((X(0), Y(b_), X(x2), Y(a * x2 + b_)), fill=["#2563eb", "#d97706", "#0d9488"][k % 3], width=8)
        for x, y in D: d.ellipse((X(x) - 14, Y(y) - 14, X(x) + 14, Y(y) + 14), fill=NAVY)
        t = h.get("truc", ["x", "y"]); d.text((X(mx), Y(0) - 22), t[0], font=f, fill=CHU, anchor="rm"); d.text((X(0) + 12, Y(my) - 6), t[1], font=f, fill=CHU, anchor="lb")
    else: raise SystemExit(f"Hình minh họa loại '{h['loai']}' chưa được hỗ trợ (dùng anh, so_do hoặc do_thi).")


def but(c, dam=False):
    """Chữ viết tay cho video kiểu bảng trắng, không có thì dùng chữ thường."""
    from PIL import ImageFont
    try: return ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts", "Mali-Bold.ttf" if dam else "Mali-Medium.ttf"), c)
    except OSError: return phong(c, dam)


def vua_chu(d, t, rong, cao, lon, dam=False, nho=24):
    """Cỡ chữ lớn nhất để đoạn chữ nằm gọn trong khung. Trả về (phông, các dòng, cao mỗi dòng)."""
    for c in range(lon, nho - 1, -2):
        f = but(c, dam); ds = ngat(d, t, f, rong); hd = int(c * 1.5)
        if len(ds) * hd <= cao and all(d.textlength(l, font=f) <= rong for l in ds): return f, ds, hd
    return f, ds, hd


def nguoi(d, x, y, dang, mieng, nhip):
    """Nhân vật que tự vẽ. dang: vay, chi, nghi, vui. mieng: đang nói hay không."""
    m, w = "#1f2937", 7; y += 3 * nhip; dx, dy = x, y - 300
    d.line((dx - 12, dy - 58, dx - 26, dy - 88), fill=m, width=6); d.line((dx, dy - 60, dx + 2, dy - 94), fill=m, width=6); d.line((dx + 12, dy - 58, dx + 30, dy - 84), fill=m, width=6)
    d.ellipse((dx - 58, dy - 58, dx + 58, dy + 58), fill="white", outline=m, width=w)
    for s_ in (-1, 1): d.ellipse((dx + s_ * 22 - 7, dy - 16, dx + s_ * 22 + 7, dy + 2), fill=m)
    if dang == "nghi": d.line((dx - 34, dy - 34, dx - 10, dy - 28), fill=m, width=5); d.line((dx + 10, dy - 34, dx + 34, dy - 40), fill=m, width=5)
    if mieng: d.ellipse((dx - 12, dy + 16, dx + 12, dy + 38), fill="#dc2626", outline=m, width=4)
    else: d.arc((dx - 22, dy + 2, dx + 22, dy + 34), 20, 160, fill=m, width=5)
    v = dy + 58; d.line((dx, v, dx, y - 95), fill=m, width=w); d.polygon([(dx - 22, v + 4), (dx + 22, v + 4), (dx, v + 24)], fill=NHAN); d.line((dx + 6, v + 18, dx + 20, v + 52 + 4 * nhip), fill=NHAN, width=10)
    d.line((dx, y - 95, dx - 34, y), fill=m, width=w); d.line((dx, y - 95, dx + 34, y), fill=m, width=w); d.line((dx - 34, y, dx - 54, y), fill=m, width=w); d.line((dx + 34, y, dx + 54, y), fill=m, width=w); t = v + 38
    if dang == "vay": A, B = ((dx - 46, t + 40), (dx - 40, t + 86)), ((dx + 56, t - 6), (dx + 84, t - 70 - 10 * nhip))
    elif dang == "chi": A, B = ((dx - 60, t - 4), (dx - 124, t - 22 - 5 * nhip)), ((dx + 46, t + 36), (dx + 20, t + 66))
    elif dang == "vui": A, B = ((dx - 58, t - 30), (dx - 66, t - 104 - 8 * nhip)), ((dx + 58, t - 30), (dx + 66, t - 104 - 8 * nhip))
    else: A, B = ((dx - 46, t + 34), (dx + 12, t + 44)), ((dx + 52, t + 26), (dx + 34, dy + 50))
    for p, q in (A, B): d.line((dx, t, *p), fill=m, width=w); d.line((*p, *q), fill=m, width=w); d.ellipse((q[0] - 9, q[1] - 9, q[0] + 9, q[1] + 9), fill=m)


def phan_tu(c, goc, bia):
    """Đổi một cảnh thành danh sách phần tử hiện dần. Mỗi phần tử là một hàm vẽ (im, d)."""
    from PIL import Image, ImageDraw
    r = []; h = c.get("hinh"); con = [k for k in ("y", "the", "bang", "cong_thuc", "buoc", "so_sanh", "thu") if c.get(k)]; y0, y1 = 210, 880; xp = 1590
    x0, x1 = (1040, xp) if h and con else (110, xp)
    if h:
        hop = (110, y0, 990 if con else xp - 20, y1)
        if h["loai"] == "anh":
            def ve(im, d):
                a = Image.open(os.path.join(goc, h["tep"])).convert("RGB"); a.thumbnail((hop[2] - hop[0] - 60, hop[3] - hop[1] - 90)); k = Image.new("RGBA", (a.width + 36, a.height + 66), "white"); k.paste(a, (18, 18)); e = ImageDraw.Draw(k); e.rectangle((0, 0, k.width - 1, k.height - 1), outline="#94a3b8", width=3)
                if h.get("nguon"): e.text((k.width / 2, k.height - 24), h["nguon"], font=but(22), fill=XAM, anchor="mm")
                k = k.rotate(1.5, expand=True, resample=Image.BICUBIC); x = hop[0] + (hop[2] - hop[0] - k.width) // 2; im.paste(k, (x, hop[1]), k); d.rectangle((x + k.width // 2 - 70, hop[1] - 10, x + k.width // 2 + 70, hop[1] + 26), fill="#fcd34d")
            r.append(ve)
        elif h["loai"] == "so_do":
            for i in range(len(h["o"])): r.append(lambda im, d, i=i: hinh(im, d, {**h, "_den": i + 1}, hop, goc))
        else:
            r.append(lambda im, d: hinh(im, d, {**h, "duong": []}, hop, goc))
            for i in range(len(h.get("duong", []))): r.append(lambda im, d, i=i: (d.rectangle(hop, fill=NEN), hinh(im, d, {**h, "duong": h["duong"][i:i + 1]}, hop, goc)))
    W = x1 - x0; Y = [y0]
    def chu(t, cao, lon, mau, dam=False, tren=0):
        y = Y[0]
        def ve(im, d):
            f, ds, hd = vua_chu(d, t, W, cao, lon, dam)
            for j, l in enumerate(ds): d.text((x0, y + tren + j * hd), l, font=f, fill=mau)
        im = Image.new("RGB", (9, 9)); f, ds, hd = vua_chu(ImageDraw.Draw(im), t, W, cao, lon, dam); Y[0] += len(ds) * hd + 22; return ve
    if c.get("cong_thuc"):
        t = c["cong_thuc"]; y = Y[0]; ch = 150
        def ve(im, d, t=t, y=y): d.rounded_rectangle((x0, y, x1, y + ch), 20, fill="#dcfce7", outline="#16a34a", width=5); f, ds, hd = vua_chu(d, t, W - 50, ch - 20, 72, True); [d.text(((x0 + x1) / 2, y + ch / 2 + (j - (len(ds) - 1) / 2) * hd), l, font=f, fill="#166534", anchor="mm") for j, l in enumerate(ds)]
        r.append(ve); Y[0] += ch + 34
    for t in c.get("y", []): r.append(chu(t, 260, 54, CHU))
    B = c.get("buoc", []); g = 24; cao = min(190, (y1 - Y[0] - g * (len(B) - 1)) // max(1, len(B))); Y[0] += 20 if B and not h else 0
    for i, t in enumerate(B):
        def ve(im, d, t=t, y=Y[0], i=i, cao=cao):
            d.rounded_rectangle((x0, y, x1, y + cao), 18, fill="white", outline="#cbd5e1", width=4); m = min(43, cao // 2 - 12); q = y + cao / 2; d.ellipse((x0 + 26, q - m, x0 + 26 + 2 * m, q + m), fill="#d97706"); d.text((x0 + 26 + m, q), str(i + 1), font=phong(int(m * 1.1), True), fill="white", anchor="mm")
            f, ds, hd = vua_chu(d, t, W - 2 * m - 90, cao - 16, 58); [d.text((x0 + 54 + 2 * m, q + (j - (len(ds) - 1) / 2) * hd), l, font=f, fill=CHU, anchor="lm") for j, l in enumerate(ds)]
        r.append(ve); Y[0] += cao + g
    if c.get("the"):
        n = len(c["the"]); doc = bool(h) or n > 3; g = 26; w = W if doc else (W - g * (n - 1)) // n; cao = min(300, (y1 - Y[0] - g * (n - 1)) // n) if doc else min(430, y1 - Y[0])
        for i, t in enumerate(c["the"]):
            x, y = (x0, Y[0] + i * (cao + g)) if doc else (x0 + i * (w + g), Y[0]); m, nen = [("#0d9488", "#f0fdfa"), ("#d97706", "#fffbeb"), ("#1e3a8a", "#eff6ff"), ("#dc2626", "#fef2f2")][i % 4]
            def ve(im, d, t=t, x=x, y=y, m=m, nen=nen, w=w, cao=cao):
                d.rounded_rectangle((x, y, x + w, y + cao), 18, fill=nen, outline=m, width=5); f, ds, hd = vua_chu(d, t["ten"], w - 50, cao * .45, 48, True); [d.text((x + w / 2, y + 22 + hd / 2 + j * hd), l, font=f, fill=m, anchor="mm") for j, l in enumerate(ds)]; q = y + 30 + len(ds) * hd
                f, ds, hd = vua_chu(d, t["noi"], w - 50, y + cao - q - 14, 48); [d.text((x + w / 2, q + hd / 2 + j * hd), l, font=f, fill=CHU, anchor="mm") for j, l in enumerate(ds)]
            r.append(ve)
        Y[0] += (cao + g) * (n if doc else 1)
    if c.get("so_sanh"):
        w = (W - 40) // 2; cao = y1 - Y[0] - 10
        for i, t in enumerate(c["so_sanh"]):
            x = x0 + i * (w + 40); y = Y[0]; m, nen = ("#16a34a", "#f0fdf4") if i == 0 else ("#dc2626", "#fef2f2")
            def ve(im, d, t=t, x=x, m=m, nen=nen, w=w, cao=cao, y=y):
                d.rounded_rectangle((x, y, x + w, y + cao), 18, fill=nen, outline=m, width=5); f, ds, hd = vua_chu(d, t["ten"], w - 60, 130, 50, True); [d.text((x + 34, y + 18 + j * hd), l, font=f, fill=m) for j, l in enumerate(ds)]; q = y + 40 + len(ds) * hd
                for z in t["y"]: f, ds, hd = vua_chu(d, "– " + z, w - 60, 200, 52); [d.text((x + 34, q + j * hd), l, font=f, fill=CHU) for j, l in enumerate(ds)]; q += len(ds) * hd + 12
            r.append(ve)
    if c.get("bang"):
        B = [c["bang"]["cot"]] + c["bang"]["dong"]; n = len(B[0]); hd = min(96, (y1 - Y[0]) // len(B)); w = W // n; y = Y[0]
        for i, dg in enumerate(B):
            def ve(im, d, dg=dg, i=i, y=y, hd=hd, w=w):
                Yi = y + i * hd; d.rectangle((x0, Yi, x0 + w * n, Yi + hd), fill=NAVY if i == 0 else "#f1f5f9" if i % 2 else "white", outline="#cbd5e1", width=2)
                for j, v in enumerate(dg): f, ds, h_ = vua_chu(d, str(v), w - 24, hd - 8, 38, i == 0, 20); [d.text((x0 + w * (j + .5), Yi + hd / 2 + (q - (len(ds) - 1) / 2) * h_), l, font=f, fill="white" if i == 0 else CHU, anchor="mm") for q, l in enumerate(ds)]
            r.append(ve)
        if len(r) > 1 and not h: r[0:2] = [lambda im, d, a=r[0], z=r[1]: (a(im, d), z(im, d))]
    if c.get("thu"):
        t = c["thu"]; y = max(Y[0] + 20, 400); cao = min(y1 - y + 20, 420)
        def ve(im, d, t=t, y=y, cao=cao): d.rounded_rectangle((x0, y, x1, y + cao), 18, fill="#eff6ff", outline="#2563eb", width=5); d.text((x0 + 30, y + 14), "Đến lượt bạn", font=but(36, True), fill="#2563eb"); f, ds, hd = vua_chu(d, t, W - 60, cao - 90, 62); [d.text((x0 + 30, y + 82 + j * hd), l, font=f, fill=CHU) for j, l in enumerate(ds)]
        r.append(ve)
    if Y[0] > 930: raise SystemExit(f"Cảnh '{c['tieu_de']}' quá nhiều chữ, hãy tách thành hai cảnh.")
    return r


NEN = "#fcfcfd"


def nen_canh(b, c, i, n, pt, hien, goc):
    """Khung tĩnh của cảnh khi đã hiện `hien` phần tử (chưa có nhân vật và phụ đề)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (1920, 1080), NEN); d = ImageDraw.Draw(im); bia = i == 0; m = [NHAN, NAVY][i % 2]
    if bia:
        f, ds, hd = vua_chu(d, c["tieu_de"], 1400, 330, 104, True); y = 250
        for l in ds: d.text((110, y), l, font=f, fill=NAVY); y += hd
        d.line((116, y + 16, 116 + min(900, d.textlength(ds[-1], font=f)), y + 10), fill="#f59e0b", width=10); y += 50
        for j, t in enumerate(c.get("y", [])[:hien]): f, ds, hd = vua_chu(d, t, 1300, 160, 52); [d.text((116, y + k * hd), l, font=f, fill=XAM) for k, l in enumerate(ds)]; y += len(ds) * hd + 16
    else:
        f, ds, hd = vua_chu(d, c["tieu_de"], 1420, 90, 62, True, 40); d.text((110, 70), " ".join(ds), font=f, fill=m)
        if c.get("nhan"): f = phong(32, True); w = d.textlength(c["nhan"], font=f); d.rounded_rectangle((1780 - w, 70, 1830, 130), 12, fill=NAVY); d.text((1805 - w, 100), c["nhan"], font=f, fill="white", anchor="lm")
        for p in pt[:hien]: p(im, d)
    d.rectangle((0, 1070, 1920 * (i + 1) // n, 1080), fill=NHAN); return im


def phu_de_ve(d, t):
    f, ds, hd = vua_chu(d, t, 1500, 120, 42, False, 30); y = 1048 - len(ds) * hd
    for j, l in enumerate(ds): d.text((900, y + hd / 2 + j * hd), l, font=f, fill="#334155", anchor="mm", stroke_width=6, stroke_fill=NEN)


def doc_edge(giong):
    def f(loi, tep):
        import edge_tts
        for lan in range(2 if giong == GIONG else 1):
            try: asyncio.run(asyncio.wait_for(edge_tts.Communicate(loi, giong).save(tep), 12)); return os.path.getsize(tep) > 2000
            except Exception: time.sleep(1.5)
        return False
    return f


def doc_google(loi, tep):
    from gtts import gTTS
    gTTS(loi, lang="vi", timeout=20).save(tep); return os.path.getsize(tep) > 2000


def lay_loi(ds, goc, tam):
    """Lấy lời cho mọi cảnh, cả video dùng chung một giọng. Lời đã đọc được giữ lại để lần sau khỏi đọc lại."""
    thu = [[x for x in glob.glob(os.path.join(goc, "loi_doc", f"{i:02d}.*")) if x.lower().endswith((".mp3", ".wav", ".m4a"))] for i in range(1, len(ds) + 1)]
    if all(thu): return [x[0] for x in thu], "file âm thanh trong thư mục loi_doc", None
    kho = os.path.join(goc, "_bo_dem_loi"); os.makedirs(kho, exist_ok=True)
    kq = doc_loi.doc(ds, kho)
    if kq: return [f for f, _ in kq], "giọng VieNeu " + doc_loi.GIONG, [d for _, d in kq]
    ds = [doc_loi.bo_the(l) for l in ds]; khac = "vi-VN-HoaiMyNeural" if "NamMinh" in GIONG else "vi-VN-NamMinhNeural"
    for ten, may in ((GIONG, doc_edge(GIONG)), (khac, doc_edge(khac)), ("Google", doc_google)):
        def mot(l):
            f = os.path.join(kho, hashlib.md5(f"{ten}|{l}".encode()).hexdigest() + ".mp3")
            try: ok = os.path.exists(f) or may(l, f)
            except Exception: ok = False
            if not ok and os.path.exists(f): os.remove(f)
            return f if ok else None
        dau = mot(ds[0])                                       # thử một cảnh trước, hỏng thì đổi giọng ngay
        if not dau: continue
        with ThreadPoolExecutor(3) as ex: ra = [dau, *ex.map(mot, ds[1:])]
        ra = [f or mot(l) for f, l in zip(ra, ds)]
        if all(ra): return ra, "giọng dự phòng " + ten, None
    return [None] * len(ds), "KHÔNG CÓ LỜI", None


def cau(t): return [x.strip() for x in re.split(r"(?<=[.!?])\s+", t.strip()) if x.strip()]


def mo_dau(b):
    if not b.get("video"): raise SystemExit("bai_day.json chưa có mục 'video'.")
    if b.get("giong") and not os.environ.get("GIONG_VIENEU"): doc_loi.GIONG = b["giong"]
    return [c["loi"] for c in b["video"]], {**b, "video": [{**c, "loi": doc_loi.bo_the(c["loi"])} for c in b["video"]]}


def chay(*a): subprocess.run([ff(), "-v", "error", "-y", *a], check=True)


def am_thanh(b, loi, goc, t):
    """Đọc lời từng cảnh. Trả về: file tiếng từng cảnh (đã kèm khoảng nghỉ), nguồn giọng, độ dài lời, khoảng nghỉ, độ dài từng câu."""
    n = len(loi); ams, nguon, tung = lay_loi(loi, goc, t); tieng = [os.path.join(t, f"{i}.wav") for i in range(n)]; nghis = [1.0 + c.get("dung_lai", 0) for c in b["video"]]
    with ThreadPoolExecutor(6) as ex:
        dais = list(ex.map(lambda i: dai(ams[i]) if ams[i] else len(b["video"][i]["loi"].split()) / 2.6, range(n)))
        list(ex.map(lambda i: chay(*(["-i", ams[i]] if ams[i] else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono"]), "-af", "apad", "-t", f"{dais[i] + nghis[i]:.3f}", "-ar", "48000", "-ac", "1", tieng[i]), range(n)))
    gcs = []
    for i in range(n):
        cs = cau(b["video"][i]["loi"]); tong = sum(map(len, cs))
        gcs.append([x * dais[i] / sum(tung[i]) for x in tung[i]] if tung else [dais[i] * len(l) / tong for l in cs])
    return tieng, nguon, dais, nghis, gcs


def noi_tieng(tieng, t):
    lt = os.path.join(t, "t.txt"); open(lt, "w", encoding="utf-8").write("".join("file '" + p.replace("\\", "/") + "'\n" for p in tieng)); return ["-f", "concat", "-safe", "0", "-i", lt]


def moc(b, dais, nghis, gcs):
    """Mốc giây của từng cảnh và từng câu, để làm hình khớp lời."""
    r, luc = [], 0.0
    for c, dl, ng, gc in zip(b["video"], dais, nghis, gcs):
        x, cs = luc, []
        for l, g in zip(cau(c["loi"]), gc): cs.append({"tu": round(x, 3), "den": round(x + g, 3), "chu": l}); x += g
        r.append({"tu": round(luc, 3), "den": round(luc + dl + ng, 3), "tieu_de": c["tieu_de"], "cau": cs}); luc += dl + ng
    return {"dai": round(luc, 3), "canh": r}


def ghi_phu_de(g, m):
    gio = lambda s, p=",": f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d}{p}{int(s % 1 * 1000):03d}"
    cue = [(c["tu"], c["den"], c["chu"]) for x in m["canh"] for c in x["cau"]]
    open(g + ".srt", "w", encoding="utf-8").write("\n".join(f"{k}\n{gio(x)} --> {gio(y)}\n{l}\n" for k, (x, y, l) in enumerate(cue, 1)))
    open(g + ".vtt", "w", encoding="utf-8").write("WEBVTT\n\n" + "\n".join(f"{gio(x, '.')} --> {gio(y, '.')}\n{l}\n" for x, y, l in cue))


def chi_loi(b, tm, goc="."):
    """Tạo loi.wav và moc.json để skill khác làm hình theo."""
    loi, b = mo_dau(b); os.makedirs(tm, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tieng, nguon, dais, nghis, gcs = am_thanh(b, loi, goc, t); m = moc(b, dais, nghis, gcs)
        chay(*noi_tieng(tieng, t), "-c", "copy", os.path.join(tm, "loi.wav"))
    json.dump(m, open(os.path.join(tm, "moc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for x in ("Mali-Medium.ttf", "Mali-Bold.ttf"): shutil.copy(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "fonts", x), tm)
    return m["dai"], nguon


def ghep_phim(b, loi, phim, ra, goc):
    """Ghép hình làm bằng skill khác với giọng đọc của bài. Nhạc nền của phim, nếu có, được hạ nhỏ."""
    if not os.path.exists(phim): raise SystemExit(f"Không thấy phim '{phim}' khai trong bai_day.json.")
    tt = subprocess.run([ff(), "-hide_banner", "-i", phim], capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
    with tempfile.TemporaryDirectory() as t:
        tieng, nguon, dais, nghis, gcs = am_thanh(b, loi, goc, t); m = moc(b, dais, nghis, gcs); lech = dai(phim) - m["dai"]
        if abs(lech) > 1: raise SystemExit(f"Phim dài {dai(phim):.1f} giây nhưng lời dài {m['dai']:.1f} giây. Lời đã đổi sau khi làm phim: chạy lại --loi rồi dựng lại phim theo moc.json mới.")
        am = "[1:a]loudnorm=I=-16:TP=-1.5[v];[0:a]volume=0.35[n];[v][n]amix=inputs=2:duration=first:normalize=0[a]" if "Audio:" in tt else "[1:a]loudnorm=I=-16:TP=-1.5[a]"
        chay("-i", phim, *noi_tieng(tieng, t), "-filter_complex", "[0:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,tpad=stop_mode=clone:stop_duration=1[h];" + am,
             "-map", "[h]", "-map", "[a]", "-t", f"{m['dai']:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", ra)
    g = os.path.splitext(ra)[0]; ghi_phu_de(g, m); chay("-ss", str(b.get("phim_bia", 2)), "-i", ra, "-frames:v", "1", g + ".png"); return dai(ra), nguon


def dung(b, ra, goc="."):
    loi, b = mo_dau(b)
    if b.get("phim"): return ghep_phim(b, loi, os.path.join(goc, b["phim"]), ra, goc)
    from PIL import Image, ImageDraw
    n = len(b["video"]); V = (1710, 960)
    with tempfile.TemporaryDirectory() as t:
        anh = []; tieng, nguon, dais, nghis, gcs = am_thanh(b, loi, goc, t); m = moc(b, dais, nghis, gcs); luc = m["dai"]
        def canh(i):
            """Vẽ mọi khung của một cảnh: phần tử hiện dần theo câu nói, nhân vật cử động khi nói."""
            c = b["video"][i]; cs = cau(c["loi"]); pt = phan_tu(c, goc, i == 0) if i else [0] * max(1, len(c.get("y", []))); gc = gcs[i]; r, dang = [], c.get("nhan_vat") or ("vay" if i == 0 else "vui" if i == n - 1 else ["chi", "nghi"][c.get("thu") is not None]); so = 0; cu = None; k = 0
            def luu(im, x):
                nonlocal so; p = os.path.join(t, f"k{i:02d}_{so:04d}.jpg"); so += 1; im.save(p, quality=92); r.append((p, x))
            for j, l in enumerate(cs):
                dl = gc[j]; hien = -(-len(pt) * (j + 1) // len(cs)); nen = nen_canh(b, c, i, n, pt, hien, goc); con = dl; d = ImageDraw.Draw(nen); phu_de_ve(d, l)
                if cu is not None:
                    for q in (.25, .5, .75):                         # chuyển mềm khi có phần tử mới
                        x = Image.blend(cu, nen, q); nguoi(ImageDraw.Draw(x), *V, dang, False, 0); luu(x, .05); con -= .05
                cu = nen
                while con > 1e-6:
                    x = nen.copy(); nguoi(ImageDraw.Draw(x), *V, dang, k % 2 == 0, [0, 1, 0, -1][k % 4]); b_ = con if con < .4 else .2; luu(x, b_); con -= b_; k += 1
            x = cu.copy(); nguoi(ImageDraw.Draw(x), *V, dang, False, 0)
            if c.get("dung_lai"): d = ImageDraw.Draw(x); d.rounded_rectangle((1560, 180, 1860, 330), 20, fill="#fef3c7", outline="#d97706", width=5); d.text((1710, 255), "Tạm dừng,\nthử làm nhé", font=but(36, True), fill="#92400e", anchor="mm", align="center")
            luu(x, nghis[i]); return r
        with ThreadPoolExecutor(min(8, os.cpu_count() or 4)) as ex: kq = list(ex.map(canh, range(n)))
        for r in kq: anh += r
        q = lambda p: p.replace("\\", "/"); la = os.path.join(t, "a.txt")
        open(la, "w", encoding="utf-8").write("".join(f"file '{q(p)}'\nduration {x:.3f}\n" for p, x in anh) + f"file '{q(anh[-1][0])}'\n")
        chay("-f", "concat", "-safe", "0", "-i", la, *noi_tieng(tieng, t), "-t", f"{luc:.3f}", "-r", "25", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", ra)
        im = nen_canh(b, b["video"][0], 0, n, [], 99, goc); nguoi(ImageDraw.Draw(im), *V, "vay", False, 0); im.save(os.path.splitext(ra)[0] + ".png")
    ghi_phu_de(os.path.splitext(ra)[0], m)
    return dai(ra), nguon


def do_tieng(f):
    """Mức âm trung bình (dB). Dưới -50 coi như không có lời."""
    r = subprocess.run([ff(), "-hide_banner", "-i", f, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
    g = re.search(r"mean_volume: (-?[\d.]+|-inf) dB", r); return -99.0 if not g or g[1] == "-inf" else float(g[1])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); a = [x for x in sys.argv[1:] if x != "--loi"]; goc = os.path.dirname(os.path.abspath(a[0]))
    s, n = (chi_loi if "--loi" in sys.argv else dung)(json.load(open(a[0], encoding="utf-8")), a[1], goc)
    print(f"{s:.0f} giây, lời đọc: {n}")
