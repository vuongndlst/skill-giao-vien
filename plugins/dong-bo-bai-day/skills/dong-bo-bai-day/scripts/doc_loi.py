# -*- coding: utf-8 -*-
"""Giọng đọc VieNeu chạy ngay trên máy: một giọng đọc cả tiếng Việt và tiếng Anh.

    python doc_loi.py --cai                    cài giọng đọc (một lần, khoảng 1,5 GB)
    python doc_loi.py --thu ra.wav             đọc thử một câu Việt - Anh
    python doc_loi.py --xem bai_day.json       in phiên âm của từng từ tiếng Anh trong lời video để soát trước khi dựng

Quy tắc viết lời ("loi" trong bai_day.json):
  - Viết từ tiếng Anh đúng chính tả: Canvas, slide, website. KHÔNG viết kiểu bồi (can vợt, sờ lai).
  - Từ hoặc cụm dễ bị đọc theo tiếng Việt thì bọc thẻ: <en>Do</en>, <en>Train</en>, <en>Know, Understand, Do</en>.
  - Thẻ <en> chỉ dùng cho giọng đọc, tự bỏ khỏi phụ đề.
Đổi giọng: biến môi trường GIONG_VIENEU, ví dụ "Hải Đăng"."""
import hashlib, json, os, re, subprocess, sys

KHO = os.path.join(os.path.expanduser("~"), ".dong-bo-bai-day")
GIONG = os.environ.get("GIONG_VIENEU", "Hải Đăng")
PY = os.environ.get("VIENEU_PY") or os.path.join(KHO, "giong", *(("Scripts", "python.exe") if os.name == "nt" else ("bin", "python")))
XONG = os.path.join(KHO, "giong", "xong.txt"); BAN = "2"
VIET_TAT = {"HS": "học sinh", "GV": "giáo viên", "THCS": "trung học cơ sở", "THPT": "trung học phổ thông", "KHTN": "khoa học tự nhiên", "KHXH": "khoa học xã hội", "SGK": "sách giáo khoa", "CNTT": "công nghệ thông tin", "GDCD": "giáo dục công dân", "TP": "thành phố", "VD": "ví dụ", "TV": "ti vi"}
DOC_LIEN = {"SWAP", "STEM", "STEAM", "LEGO", "PISA", "NASA", "UNESCO", "RAM", "ROM", "OK"}     # đọc như một từ, không đánh vần
BOI = re.compile(r"\b(can vợt|can vớt|xờ lai|sờ lai|xì lai|xkiu|sờ kiu|goép sai|quép sai|diu túp|ghít hắp|gít háp|crôm|clốt|mô đun|xtiu đần|pắp lít|đao loát|ích ten sần|plắc in)\b", re.I)


def san(): return os.path.exists(PY) and (bool(os.environ.get("VIENEU_PY")) or os.path.exists(XONG))
def bo_the(t): return re.sub(r"</?en>", "", t)


def chuan(t):
    """Lời để đọc: mở chữ viết tắt tiếng Việt, đánh vần chữ viết tắt tiếng Anh. Phần trong <en> giữ nguyên."""
    def ngoai(x):
        x = re.sub(r"\b(" + "|".join(VIET_TAT) + r")\b", lambda m: VIET_TAT[m[1]], x)
        x = re.sub(r"\b[A-Z]{2,6}\b", lambda m: "<en>" + (m[0].lower() if m[0] in DOC_LIEN else " ".join(m[0])) + "</en>", x)
        return re.sub(r"(?<=\w)\.(com|vn|org|net|io|ai|edu)\b", lambda m: " chấm " + (m[1] if m[1] == "com" else f"<en>{' '.join(m[1].upper())}</en>"), x)
    return "".join(p if p.startswith("<en>") else ngoai(p) for p in re.split(r"(<en>.*?</en>)", t))


def cau(t):
    """Tách câu. Một thẻ <en> chứa nhiều câu thì mỗi câu mang thẻ riêng, để số câu đọc luôn bằng số câu phụ đề."""
    t = re.sub(r"<en>(.*?)</en>", lambda m: " ".join(f"<en>{x}</en>" for x in re.split(r"(?<=[.!?])\s+", m[1].strip()) if x), t.strip())
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+|(?<=[.!?]</en>)\s+", t) if x.strip()]


def doc(ds, kho):
    """Đọc các đoạn lời. Trả về [(file wav, [số giây từng câu])], cả video một giọng. Không đọc được thì trả None."""
    if not san(): return None
    os.makedirs(kho, exist_ok=True); viec, ra = [], []
    for l in ds:
        f = os.path.join(kho, hashlib.md5(f"vieneu{BAN}|{GIONG}|{l}".encode()).hexdigest() + ".wav"); ra.append(f)
        if not (os.path.exists(f) and os.path.exists(f + ".json") and len(json.load(open(f + ".json", encoding="utf-8"))) == len(cau(l))): viec.append({"cau": [chuan(c) for c in cau(l)], "ra": f})
    if viec:
        v = os.path.join(kho, "viec.json"); json.dump({"giong": GIONG, "viec": viec}, open(v, "w", encoding="utf-8"), ensure_ascii=False)
        r = subprocess.run([PY, os.path.abspath(__file__), "--may-doc", v], capture_output=True, text=True, encoding="utf-8", errors="ignore", env={**os.environ, "PYTHONIOENCODING": "utf-8", "HF_HUB_DISABLE_SYMLINKS_WARNING": "1"})
        if r.returncode: print("Giọng VieNeu lỗi:", r.stderr.strip()[-400:]); return None
    return [(f, json.load(open(f + ".json", encoding="utf-8"))) for f in ra]


def may_doc(v):                                                # chạy bằng Python của bộ giọng
    import numpy as np, soundfile as sf
    from vieneu import Vieneu
    b = json.load(open(v, encoding="utf-8")); may = Vieneu(); sr = int(getattr(may, "sample_rate", 48000)); nghi = np.zeros(int(sr * .3), dtype="float32")
    for w in b["viec"]:
        nhom = []                                              # câu quá ngắn đọc chung với câu sau cho tự nhiên
        for i, c in enumerate(w["cau"]):
            if nhom and sum(len(w["cau"][k].split()) for k in nhom[-1]) < 5: nhom[-1].append(i)
            else: nhom.append([i])
        dai, am = [0.0] * len(w["cau"]), []
        for j, n in enumerate(nhom):
            t = " ".join(w["cau"][k] for k in n); x = np.asarray(may.infer(t, voice=b["giong"], temperature=.65, apply_watermark=False), dtype="float32").reshape(-1)
            to = np.flatnonzero(np.abs(x) > .01); x = x[max(0, to[0] - int(sr * .04)):to[-1] + int(sr * .12)] if len(to) else x
            if j < len(nhom) - 1: x = np.concatenate([x, nghi])
            am.append(x); tong = sum(len(w["cau"][k]) for k in n)
            for k in n: dai[k] = len(x) / sr * len(w["cau"][k]) / tong
        x = np.concatenate(am); sf.write(w["ra"], x, sr); json.dump(dai, open(w["ra"] + ".json", "w"))


VAN = re.compile(r"(ngh|ng|nh|ph|th|tr|ch|gh|gi|kh|qu|[bcdghklmnprstvx])?((oa|oe|ua|ue|uy|ie|ye|uo|uye|[aeiouy])(ch|ng|nh|[cmnpt])|[aeiouy]|ai|ao|au|ay|eo|eu|ia|iu|oa|oe|oi|ua|ue|ui|uu|uy|oai|oay|oao|uoi|uou|ieu|yeu|uay|uya)", re.I)


def phien_am(ds):                                              # chạy bằng Python của bộ giọng
    from sea_g2p import SEAPipeline
    p = SEAPipeline(lang="vi"); da = set()
    for l in ds:
        for c in cau(chuan(l)):
            for m in re.finditer(r"<en>(.*?)</en>|(?<![\w<])[A-Za-z][A-Za-z'-]+(?!\w)", c):
                w = m[1] or m[0]
                if w in da: continue
                anh, thuong = p.run(f"<en>{w}</en>"), " ".join(p.run(f"thì {w} thì").split()[1:-1]); viet = VAN.fullmatch(w)
                if m[1]: da.add(w); print(f"  {w:<28} {anh}   (đã gắn <en>)")
                elif viet and w[0].isupper() and m.start() and thuong != anh: da.add(w); print(f"  {w:<28} {thuong}   ← đang đọc kiểu Việt. Nếu là tiếng Anh, viết <en>{w}</en> để đọc: {anh}")
                elif not viet: da.add(w); print(f"  {w:<28} {thuong}")


def cai():
    if san(): print("[ĐỦ] Giọng đọc VieNeu"); return True
    if sys.version_info < (3, 10): print(f"Giọng đọc cần Python 3.10 trở lên, máy đang chạy {sys.version.split()[0]}."); return False
    d = os.path.join(KHO, "giong"); print("Đang cài giọng đọc VieNeu, khoảng 5 đến 15 phút tùy mạng. Chỉ làm một lần."); sys.stdout.flush()
    for lenh in ([sys.executable, "-m", "venv", d], [PY, "-m", "pip", "install", "-q", "--disable-pip-version-check", "vieneu>=3.8", "soundfile", "numpy"]):
        if subprocess.run(lenh).returncode: print("Cài chưa được. Kiểm tra mạng rồi chạy lại lệnh này."); return False
    thu = os.path.join(KHO, "doc_thu.wav"); v = os.path.join(KHO, "viec.json"); json.dump({"giong": GIONG, "viec": [{"cau": [THU], "ra": thu}]}, open(v, "w", encoding="utf-8"), ensure_ascii=False)
    if subprocess.run([PY, os.path.abspath(__file__), "--may-doc", v]).returncode: print("Đã cài nhưng chưa đọc thử được."); return False
    open(XONG, "w").write(BAN); print("[ĐỦ] Giọng đọc VieNeu. Nghe thử:", thu); return True


THU = "Chào thầy cô. Mình cùng mở Canvas, xem slide, website và video trên YouTube."
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv[1:] or [""]
    if a[0] == "--may-doc": may_doc(a[1])
    elif a[0] == "--cai": sys.exit(0 if cai() else 1)
    elif a[0] == "--thu":
        k = doc([THU], KHO)
        if not k: sys.exit("Chưa có giọng đọc. Chạy: python doc_loi.py --cai")
        __import__("shutil").copy(k[0][0], a[1]); print("Đã đọc thử:", a[1])
    elif a[0] == "--xem":
        ds = [c["loi"] for c in json.load(open(a[1], encoding="utf-8"))["video"]]
        try: import sea_g2p
        except ImportError: sys.exit(subprocess.run([PY, os.path.abspath(__file__), *a], env={**os.environ, "PYTHONIOENCODING": "utf-8"}).returncode if san() else "Chưa có giọng đọc. Chạy: python doc_loi.py --cai")
        for l in ds:
            for m in BOI.findall(bo_the(l)): print(f"  SAI CÁCH VIẾT: '{m}'. Viết đúng chính tả tiếng Anh.")
        phien_am(ds)
    else: print(__doc__)
