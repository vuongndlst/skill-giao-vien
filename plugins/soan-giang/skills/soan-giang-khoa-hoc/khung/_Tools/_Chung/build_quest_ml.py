# -*- coding: utf-8 -*-
"""Dựng cổng 3D cho mọi bài đang có trong _Web/assets/khoa.js.

Chỉ tạo quest.html và thêm liên kết asset chung vào index.html của bài.
Không sửa data.js, nội dung chặng hay tiến độ học sinh.
Chạy lại sau khi build_web.py tái tạo trang bài học.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1] / "_Web"
raw = (ROOT / "assets/khoa.js").read_text(encoding="utf-8")
courses = json.loads(raw.partition("=")[2].strip().rstrip(";"))


def phien_ban(tep):
    return hashlib.sha256(tep.read_bytes()).hexdigest()[:8]


v = {ten: phien_ban(ROOT / "assets" / ten) for ten in (
    "quest3d.css", "quest3d.js", "the-gioi.js", "lesson-world.css",
    "app.js", "tuong_tac.js")}

for b in courses:
    folder = ROOT / b["ma"]
    if not folder.is_dir():
        raise SystemExit(f"Thiếu thư mục {folder}")
    v_data = phien_ban(folder / "data.js")
    title = f'{b["nhan"]} — Thế giới 3D · Machine Learning khối 10'
    page = f'''<!doctype html>
<html lang="vi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><link rel="icon" href="../assets/logo_lsts.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/quest3d.css?v={v['quest3d.css']}">
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js"}}}}</script>
</head><body><div id="quest"></div>
<noscript>Trang 3D cần bật JavaScript. <a href="index.html">Mở trang bài học dạng đọc</a>.</noscript>
<script src="data.js?v={v_data}"></script><script src="../assets/the-gioi.js?v={v['the-gioi.js']}"></script>
<script>window.QUEST = Object.assign({{dung_sau_chang:true}}, (window.THE_GIOI || {{}})[window.BAI.ma] || {{}}); document.title = window.BAI.nhan + " — " + window.QUEST.ten + " · Machine Learning khối 10";</script>
<script type="module" src="../assets/quest3d.js?v={v['quest3d.js']}"></script>
<script>setTimeout(function () {{ if (window.__questReady || document.querySelector('.q-loi')) return;
var d=document.createElement('div');d.className='q-loi';d.innerHTML='<div class="q-the" style="padding:24px;max-width:480px"><h2>Chưa tải được cảnh 3D</h2><p>Em vẫn học đủ chặng và lấy chứng chỉ ở trang đọc. Tiến độ được dùng chung.</p><a class="q-vao" style="display:inline-grid;place-items:center;text-decoration:none" href="index.html">Mở trang bài học dạng đọc</a></div>';document.body.appendChild(d);}},12000);</script>
</body></html>
'''
    (folder / "quest.html").write_text(page, encoding="utf-8")
    index = folder / "index.html"
    source = index.read_text(encoding="utf-8")
    if 'lesson-world.css' not in source:
        source = source.replace('</head>', f'<link rel="stylesheet" href="../assets/lesson-world.css?v={v["lesson-world.css"]}">\n</head>')
    if 'the-gioi.js' not in source:
        source = re.sub(r'(<script src="../assets/app\.js)', f'<script src="../assets/the-gioi.js?v={v["the-gioi.js"]}"></script>\n\\1', source)
    source = re.sub(r'(href="../assets/lesson-world\.css)\?v=[^"]+', rf'\g<1>?v={v["lesson-world.css"]}', source)
    source = re.sub(r'(src="../assets/the-gioi\.js)\?v=[^"]+', rf'\g<1>?v={v["the-gioi.js"]}', source)
    source = re.sub(r'(src="../assets/app\.js)\?v=[^"]+', rf'\g<1>?v={v["app.js"]}', source)
    source = re.sub(r'(src="../assets/tuong_tac\.js)\?v=[^"]+', rf'\g<1>?v={v["tuong_tac.js"]}', source)
    source = re.sub(r'(src="data\.js)(?:\?v=[^"]+)?', rf'\g<1>?v={v_data}', source)
    index.write_text(source, encoding="utf-8")

print(f"Built {len(courses)} lesson worlds and linked theme assets.")
