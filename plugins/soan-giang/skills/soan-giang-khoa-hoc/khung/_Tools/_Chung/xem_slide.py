# -*- coding: utf-8 -*-
"""Render deck ra to tiep xuc PNG bang LibreOffice (KHONG dong PowerPoint dang mo cua thay).
Chay: python xem_slide.py "<duong dan .pptx>" [so_cot]  -> in duong dan PNG."""
import os
import shutil
import subprocess
import sys
import tempfile

import fitz
from PIL import Image

SO = r"C:\Program Files\LibreOffice\program\soffice.exe"
src = sys.argv[1]
cot = int(sys.argv[2]) if len(sys.argv) > 2 else 4
tam = os.path.join(tempfile.gettempdir(), "xem_slide")
shutil.rmtree(tam, ignore_errors=True)
os.makedirs(tam)
ban = os.path.join(tam, "deck.pptx")
shutil.copy(src, ban)
subprocess.run([SO, "--headless", "--convert-to", "pdf", "--outdir", tam, ban], capture_output=True, timeout=240)
d = fitz.open(os.path.join(tam, "deck.pdf"))
ims = []
for p in d:
    pix = p.get_pixmap(dpi=45)
    ims.append(Image.frombytes("RGB", [pix.width, pix.height], pix.samples))
w, h = ims[0].size
hang = (len(ims) + cot - 1) // cot
to = Image.new("RGB", (cot * w, hang * h), "white")
for i, im in enumerate(ims):
    to.paste(im, ((i % cot) * w, (i // cot) * h))
out = os.path.join(tempfile.gettempdir(), os.path.splitext(os.path.basename(src))[0] + "_xem.png")
to.save(out)
print(out)
