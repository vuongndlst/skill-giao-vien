# -*- coding: utf-8 -*-
"""HINH VA SO LIEU LAY TU NOTEBOOK CHAY THAT (thay dan 27/09/2026).

Moi bai co _Scripts/hinh_notebook.py = NGUON cua notebook Colab/BaiNN_HinhVaSoLieu.ipynb.
Script nay:
  1. dung notebook tu hinh_notebook.py (chia o theo cac dong '# ====' / '# ----'),
  2. CHAY THAT bang Jupyter kernel (nbclient), luu lai notebook kem dau ra,
  3. trich moi hinh ('HINH: <ten>' + anh PNG ngay sau) vao Assets/<ten>.png
     va so lieu ('SO_LIEU: {...}') vao _Scripts/so_lieu.json.
Web, slide, quiz, README chi doc Assets/ va so_lieu.json -> moi hinh, moi con so deu la dau ra
cua notebook that. Notebook tu tai du lieu con thieu tu web khoa hoc nen chay duoc tren Colab.

Chay: python chay_hinh.py "<thu muc bai>"      (hoac import va goi chay_bai(thu_muc))
"""
import base64
import glob
import io
import json
import os
import re
import shutil
import sys
import tempfile

import asyncio
import nbformat
from nbclient import NotebookClient

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
CHUNG = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(CHUNG)
from khoa_hoc import K as KHOA  # noqa: E402
import bang_mau as BM  # noqa: E402
WEB_DL = KHOA["web"] + "du-lieu/"
MO_DAU = '''# Mau, font va ham hien hinh dung chung (thay cho lib_hinh cua may dung bai)
import io, json, os
import matplotlib.pyplot as plt
from IPython.display import Image, display

import matplotlib
from matplotlib import font_manager
# Bang mau theo chu de khoa (bang_mau.py, khoa_hoc.json "chu_de")
XANH = %(XANH)r; XANH_DAM = %(XANH_DAM)r; NAVY = %(NAVY)r; XANH_NHAT = %(XANH_NHAT)r; XANH_MO = %(XANH_MO)r
DO = %(DO)r; DO_NHAT = %(DO_NHAT)r; XAM = %(XAM)r; VANG = %(AMBER)r; TEAL = %(TEAL)r
VIEN = %(VIEN)r; CHAM = {"Fail": VANG, "Pass": XANH}
_ten_font = "DejaVu Sans"
for _f in ["BeVietnamPro-Regular.ttf", "BeVietnamPro-SemiBold.ttf", "BeVietnamPro-Bold.ttf"]:
    _p = os.path.join(%(FONTS)r, _f)
    if os.path.exists(_p):
        font_manager.fontManager.addfont(_p); _ten_font = "Be Vietnam Pro"
plt.rcParams.update({"font.family": [_ten_font, "DejaVu Sans"], "font.monospace": ["Consolas", "DejaVu Sans Mono"],
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#CBD5E1", "axes.labelcolor": NAVY, "text.color": NAVY, "xtick.color": "#475569",
    "ytick.color": "#475569", "axes.titleweight": "bold", "legend.frameon": False,
    "axes.prop_cycle": matplotlib.cycler(color=[XANH, VANG, TEAL, DO, "#7C3AED", XAM])})
HERE = BAI = V2 = "."
ASSETS = "Assets"


def _hien(fig, ten, **kw):
    """Ve hinh ra PNG va HIEN o dau ra cua o notebook (hinh tren web / slide duoc trich tu day)."""
    b = io.BytesIO()
    fig.savefig(b, format="png", **kw)
    plt.close(fig)
    print("HINH:", ten)
    display(Image(b.getvalue()))


def luu(fig, *a):
    _hien(fig, a[-1], dpi=150, facecolor="white", bbox_inches="tight", pad_inches=0.15)


def tieu_de(ax, text):
    ax.set_title(text, fontsize=12.5, fontweight="bold", color=NAVY, pad=10)


def _so_lieu(d):
    print("SO_LIEU:" + json.dumps(d, ensure_ascii=False))
''' % dict(FONTS=os.path.join(os.path.dirname(CHUNG), "fonts").replace("\\", "/"),
          **{k: getattr(BM, k) for k in ("XANH", "XANH_DAM", "NAVY", "XANH_NHAT", "XANH_MO", "DO", "DO_NHAT", "XAM",
                                         "AMBER", "TEAL", "VIEN")})


def _tai_du_lieu(files):
    return ("# Du lieu: dung file co san; neu chay tren Colab thi tai tu web khoa hoc\n"
            "import urllib.request\nos.makedirs('Colab', exist_ok=True)\n"
            "for f in %r:\n"
            "    if not os.path.exists(os.path.join('Colab', f)):\n"
            "        urllib.request.urlretrieve(%r + f, os.path.join('Colab', f))\n"
            "print('Du lieu:', sorted(os.listdir('Colab')))" % (sorted(files), WEB_DL))


def _dong_ngoac(s, i):
    """Vi tri dau ')' dong ngoac mo tai s[i] == '('."""
    sau = 0
    for j in range(i, len(s)):
        sau += {"(": 1, ")": -1}.get(s[j], 0)
        if sau == 0:
            return j
    raise ValueError("ngoac khong dong")


def chuyen(src):
    """Nguon script -> nguon chay trong notebook (duong dan tuong doi, luu -> hien)."""
    src = re.sub(r'^"""[\s\S]*?"""\n', "", src.split("\n", 1)[1] if src.startswith("# -*-") else src)
    bo = [r"^import matplotlib\s*$", r"^matplotlib\.use\(.*\)\s*$", r"^sys\.path\.insert\(.*\)\s*$",
          r"^from lib_hinh import .*$", r"^from lib_slide import .*$", r"^plt\.rcParams\[\"font\.family\"\].*$"]
    for m in bo:
        src = re.sub(m, "", src, flags=re.M)
    src = src.replace("os.path.dirname(os.path.dirname(os.path.abspath(__file__)))", '"."')
    src = src.replace("os.path.dirname(os.path.abspath(__file__))", '"."')
    src = re.sub(r'^(HERE|BAI|V2|ASSETS)\s*=.*$', "", src, flags=re.M)
    src = re.sub(r'os\.path\.join\(thu_muc\("\d+"\), "Colab", "([^"]+)"\)', r'os.path.join("Colab", "\1")', src)
    src = re.sub(r'os\.path\.join\(V2, "_Web", "du-lieu", "([^"]+)"\)', r'os.path.join("Colab", "\1")', src)
    src = re.sub(r'os\.path\.join\(os\.path\.dirname\(os\.path\.dirname\(BAI\)\), "_Tools", "_Web", "du-lieu", "([^"]+)"\)',
                 r'os.path.join("Colab", "\1")', src)
    # luu rieng cua bai: fig.savefig(<duong dan>, ...) -> _hien(fig, ten, ...)
    src = re.sub(r'\n\s*p = os\.path\.join\(\w+, ten \+ "\.png"\)', "", src)
    src = re.sub(r'fig\.savefig\((?:p|os\.path\.join\(\w+, ten \+ "\.png"\)), ', "_hien(fig, ten, ", src)
    # json.dump(X, open(...so_lieu.json...)...) -> _so_lieu(X)
    while True:
        i = src.find("json.dump(")
        if i < 0:
            break
        j = _dong_ngoac(src, i + len("json.dump"))
        ten = re.match(r"json\.dump\((\w+)", src[i:]).group(1)
        src = src[:i] + "_so_lieu(%s)" % ten + src[j + 1:]
    return src


def chia_o(src):
    o, cur = [], []
    for dong in src.split("\n"):
        if re.match(r"# (={6,}|-{3,} )", dong) and "".join(cur).strip():
            o.append("\n".join(cur).strip("\n"))
            cur = []
        cur.append(dong)
    if "".join(cur).strip():
        o.append("\n".join(cur).strip("\n"))
    return o


def tao_notebook(thu_muc):
    sc = os.path.join(thu_muc, "_Scripts")
    src = open(os.path.join(sc, "hinh_notebook.py"), encoding="utf-8").read()
    ma = re.match(r"Lesson (\d+(?:-\d+)?)", os.path.basename(thu_muc)).group(1)
    ten_bai = os.path.basename(thu_muc).split(". ", 1)[-1]
    files = set(re.findall(r'"Colab", "([^"]+\.csv)"', chuyen(src)))
    nb = nbformat.v4.new_notebook()
    nb.cells.append(nbformat.v4.new_markdown_cell(
        "# Bài %s — Hình và số liệu của bài học\n\n**Bản giáo viên.** Mọi hình và con số trên trang web "
        "và slide của bài được lấy từ đầu ra của notebook này (chạy thật).\n\n*%s*" % (ma, ten_bai)))
    nb.cells.append(nbformat.v4.new_code_cell(MO_DAU))
    if files:
        nb.cells.append(nbformat.v4.new_code_cell(_tai_du_lieu(files)))
    # module phu tro cua bai (me_cung.py, du_bao.py, ma_tham_khao.py ...) -> %%writefile
    for f in sorted(glob.glob(os.path.join(sc, "*.py"))):
        b = os.path.basename(f)
        if b.startswith(("build_", "hinh_notebook", "tao_du_lieu")) or b == "__init__.py":
            continue
        if re.search(r"^(import %s|from %s import)" % ((b[:-3],) * 2), src, re.M):
            for ten, noi in _phu_tro(f):
                nb.cells.append(nbformat.v4.new_code_cell("%%%%writefile %s\n%s" % (ten, noi)))
    for o in chia_o(chuyen(src)):
        nb.cells.append(nbformat.v4.new_code_cell(o))
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    p = os.path.join(thu_muc, "Colab", "Bai%s_HinhVaSoLieu.ipynb" % ma)
    nbformat.write(nb, p)
    return p, files


def _phu_tro(f):
    """[(ten file, noi dung)] can %%writefile cho module phu tro f."""
    t = open(f, encoding="utf-8").read()
    ra = []
    # ma_tham_khao cua bai 17 dung lai phan lam sach cua bai 11 -> ghi kem file cua bai 11
    if "_V2 = os.path.dirname" in t and "Lesson 11_" in t:
        goc = glob.glob(os.path.join(os.path.dirname(V2), "*", "Lesson 11_*", "_Scripts", "ma_tham_khao.py"))[0]
        ra.append(("ma_tham_khao_bai11.py", open(goc, encoding="utf-8").read()))
        t = re.sub(r"_V2 = .*\n_P = .*\n", '_P = "ma_tham_khao_bai11.py"\n', t)
    ra.append((os.path.basename(f), t))
    return ra


def chay(p, thu_muc, files, kernel="python3", timeout=1200):
    tmp = tempfile.mkdtemp(prefix="hinh_")
    os.makedirs(os.path.join(tmp, "Colab"))
    os.makedirs(os.path.join(tmp, "Assets"))
    for f in files:
        nguon = [os.path.join(thu_muc, "Colab", f), os.path.join(V2, "_Web", "du-lieu", f)]
        nguon = [x for x in nguon if os.path.exists(x)]
        if nguon:
            shutil.copy(nguon[0], os.path.join(tmp, "Colab", f))
    nb = nbformat.read(p, as_version=4)
    try:
        NotebookClient(nb, timeout=timeout, kernel_name=kernel,
                       resources={"metadata": {"path": tmp}}).execute()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    nbformat.write(nb, p)
    return nb


def trich(nb, thu_muc):
    assets = os.path.join(thu_muc, "Assets")
    hinh, so, van, tat_ca = [], None, "", ""   # van: chu in ra tu anh truoc (mot dong co the bi chia manh)
    for c in nb.cells:
        for o in c.get("outputs", []):
            if o.get("output_type") == "stream":
                if o.get("name") == "stderr":       # canh bao (UserWarning) khong duoc chen vao giua "HINH: <ten>"
                    continue
                van += o.get("text", "")
                tat_ca += o.get("text", "")
            elif o.get("output_type") in ("display_data", "execute_result") and "image/png" in o.get("data", {}):
                ten = re.findall(r"^HINH: (.+)$", van, re.M)
                if ten:
                    open(os.path.join(assets, ten[-1].strip() + ".png"), "wb").write(
                        base64.b64decode(o["data"]["image/png"]))
                    hinh.append(ten[-1].strip())
                van = ""
    m = re.findall(r"^SO_LIEU:(.+)$", tat_ca, re.M)
    if m:
        so = json.loads(m[-1])
    if so is not None:
        json.dump(so, open(os.path.join(thu_muc, "_Scripts", "so_lieu.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
    return hinh, so


def chay_bai(thu_muc, kernel=None):
    p, files = tao_notebook(thu_muc)
    if kernel is None:
        nguon = open(os.path.join(thu_muc, "_Scripts", "hinh_notebook.py"), encoding="utf-8").read()
        # py_dl: venv rieng co scikit-learn + PyTorch + TensorFlow (Bai 29); py_gradio: venv co Gradio (Bai 31).
        # Chi xet dong IMPORT that (Bai 4 chi nhac chu "TensorFlow" tren so do -> van dung python3).
        dung = lambda m: re.search(r"^\s*(import %s\b|from %s\b)" % (m, m), nguon, re.M)
        kernel = KHOA.get("kernel") or ("py_dl" if dung("tensorflow") else "py_gradio" if dung("gradio") else
                                        "python3")      # khoa DL: khoa_hoc.json "kernel": "py_dl"
    nb = chay(p, thu_muc, files, kernel)
    hinh, so = trich(nb, thu_muc)
    loi = [o for c in nb.cells for o in c.get("outputs", []) if o.get("output_type") == "error"]
    print("%s: %d hinh, so lieu %s, loi %d -> %s" % (os.path.basename(thu_muc)[:40], len(hinh),
          "co" if so else "KHONG", len(loi), os.path.basename(p)))
    return hinh, so


if __name__ == "__main__":
    for d in sys.argv[1:]:
        chay_bai(os.path.abspath(d))
