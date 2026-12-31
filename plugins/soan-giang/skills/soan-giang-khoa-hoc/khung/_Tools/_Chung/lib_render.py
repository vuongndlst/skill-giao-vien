# -*- coding: utf-8 -*-
"""Render slide ra PNG bang PowerPoint COM roi ghep thanh to tiep xuc de nhin bang mat.

Copy file .pptx ra thu muc tam NGOAI OneDrive truoc khi mo — PowerPoint tung xuat ban
cache cu khi mo thang file dang dong bo.

    python lib_render.py "<duong dan .pptx>" [so_slide_moi_to]
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

TAM = os.path.join(os.environ.get("TEMP", tempfile.gettempdir()), "render_v2")


def xuat(pptx, cac_slide=None, rong=1300, cao=731):
    ten = os.path.splitext(os.path.basename(pptx))[0]
    thu_muc = os.path.join(TAM, ten)
    shutil.rmtree(thu_muc, ignore_errors=True)
    os.makedirs(thu_muc, exist_ok=True)
    ban = os.path.join(thu_muc, "deck.pptx")
    shutil.copy(pptx, ban)
    chon = "1..$($p.Slides.Count)" if not cac_slide else ",".join(str(i) for i in cac_slide)
    ps = (
        "Get-Process POWERPNT -ErrorAction SilentlyContinue | Stop-Process -Force;"
        "Start-Sleep -Milliseconds 700;"
        "$a = New-Object -ComObject PowerPoint.Application;"
        "$p = $a.Presentations.Open('%s', $true, $false, $false);"
        "foreach ($i in @(%s)) { $p.Slides($i).Export(('%s\\s{0:d2}.png' -f $i), 'PNG', %d, %d) };"
        "$p.Close(); $a.Quit()"
    ) % (ban, chon, thu_muc, rong, cao)
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True,
                   capture_output=True)
    return sorted(glob.glob(os.path.join(thu_muc, "s*.png")))


def ghep(anh, moi_to=5, rong=680):
    to = []
    for k in range(0, len(anh), moi_to):
        lo = anh[k:k + moi_to]
        ims = [Image.open(f) for f in lo]
        h = int(ims[0].height * rong / ims[0].width)
        s = Image.new("RGB", (rong, h * len(ims)), "white")
        for j, im in enumerate(ims):
            s.paste(im.resize((rong, h)), (0, h * j))
        p = os.path.join(os.path.dirname(lo[0]), "to_%02d.png" % (k // moi_to + 1))
        s.save(p)
        to.append(p)
    return to


if __name__ == "__main__":
    f = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    chon = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
    a = xuat(f, chon)
    for t in ghep(a, n):
        print(t)
