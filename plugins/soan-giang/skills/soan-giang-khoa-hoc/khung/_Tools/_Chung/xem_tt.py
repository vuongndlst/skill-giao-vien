# -*- coding: utf-8 -*-
"""Chup anh cac KHOI TUONG TAC (tuong_tac.js) cua mot bai web bang Edge chay ngam — kiem tra hinh
khi khong mo duoc trinh duyet. Ghi PNG vao thu muc tam, in duong dan.

Chay: python xem_tt.py bai05 [--cao 3200] [--rong 820]
"""
import os
import subprocess
import sys
import tempfile
import urllib.parse

WEB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_Web")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def url(p):
    return "file:///" + urllib.parse.quote(p.replace("\\", "/"), safe="/:")


def chup(ma, cao=3200, rong=820):
    A = os.path.join(WEB, "assets")
    html = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link rel="stylesheet" href="%s"><link rel="stylesheet" href="%s"><style>body{padding:16px;background:#F8FAFC} .demo{margin-bottom:18px}</style></head>
<body><main id="m"></main>
<script src="%s"></script><script src="%s"></script>
<script>
function el(tag, attrs, con) {
  var e = document.createElement(tag);
  if (attrs) for (var k in attrs) { if (attrs[k] == null) continue;
    if (k === "html") e.innerHTML = attrs[k]; else if (k === "text") e.textContent = attrs[k];
    else if (k.slice(0, 2) === "on") e.addEventListener(k.slice(2), attrs[k]); else e.setAttribute(k, attrs[k]); }
  (con || []).forEach(function (c) { if (c) e.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
  return e;
}
ML1_TT.init(el);
var m = document.getElementById("m");
(function tim(o) {
  if (Array.isArray(o)) return o.forEach(tim);
  if (o && typeof o === "object") {
    if (o.t === "p" && /<pre/.test(o.html || "")) { m.appendChild(el("div", {class: "demo", html: o.html})); return; }
    if (o.t && ML1_TT[o.t] && o.t !== "init") { try { m.appendChild(ML1_TT[o.t](o)); } catch (e) { m.appendChild(el("pre", {text: o.t + ": " + e})); } return; }
    Object.keys(o).forEach(function (k) { tim(o[k]); });
  }
})(window.BAI);
</script></body></html>""" % (url(os.path.join(A, "style.css")), url(os.path.join(A, "chu_de.css")), url(os.path.join(WEB, ma, "data.js")),
                               url(os.path.join(A, "tuong_tac.js")))
    d = tempfile.mkdtemp(prefix="xem_tt_")
    p = os.path.join(d, "trang.html")
    open(p, "w", encoding="utf-8").write(html)
    png = os.path.join(d, ma + "_tuong_tac.png")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--virtual-time-budget=6000", "--user-data-dir=" + os.path.join(d, "hs"), "--window-size=%d,%d" % (rong, cao), "--screenshot=" + png, url(p)],
                   capture_output=True, timeout=120)
    import time
    for _ in range(30):                    # Edge co the tra ve truoc khi ghi xong file
        if os.path.exists(png):
            break
        time.sleep(0.5)
    print(png if os.path.exists(png) else "KHONG CHUP DUOC")
    return png


if __name__ == "__main__":
    a = sys.argv[1:]
    cao = int(a[a.index("--cao") + 1]) if "--cao" in a else 3200
    rong = int(a[a.index("--rong") + 1]) if "--rong" in a else 820
    chup(a[0], cao, rong)
