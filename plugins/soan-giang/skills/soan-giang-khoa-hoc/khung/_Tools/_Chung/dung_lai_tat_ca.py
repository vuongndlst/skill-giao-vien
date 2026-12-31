# -*- coding: utf-8 -*-
"""Dung lai cac bai (cau truc module): web, slide, notebook (chay that), quiz, poster, readme.
Chay: python dung_lai_tat_ca.py [loc ten ...] [--chi web,slide,...]"""
import glob, os, re, subprocess, sys, time

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAT_CA = ["build_web.py", "build_slide.py", "build_notebook.py", "build_quiz.py", "build_poster.py", "build_readme.py"]
arg = sys.argv[1:]
chi = TAT_CA
if "--chi" in arg:
    i = arg.index("--chi"); chi = ["build_%s.py" % s for s in arg[i + 1].split(",")]; arg = arg[:i] + arg[i + 2:]
env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONWARNINGS="ignore")
so = lambda d: int(re.match(r"Lesson (\d+)", os.path.basename(d)).group(1))
loi = 0
for d in sorted(glob.glob(os.path.join(GOC, "[0-9][0-9]. *", "Lesson *")), key=so):
    b = os.path.basename(d)
    if arg and not any(c in b for c in arg):
        continue
    for s in chi:
        p = os.path.join(d, "_Scripts", s)
        if not os.path.exists(p):
            continue
        t = time.time()
        r = subprocess.run([sys.executable, s], cwd=os.path.join(d, "_Scripts"), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env)
        ok = r.returncode == 0; loi += not ok
        dong = [l for l in (r.stdout + r.stderr).split("\n") if l.strip() and "Warning" not in l and "_get_loop" not in l]
        print("%-4s %-40s %-18s %4.0fs %s" % ("OK" if ok else "LOI", b[:40], s, time.time() - t,
              "" if ok else " | ".join(dong[-4:])[:700]), flush=True)
# file Word dang Canvas (hoat dong cap / nhom) doc tu notebook hoc sinh -> dung lai khi notebook doi
if "build_notebook.py" in chi or "build_canvas.py" in chi:
    r = subprocess.run([sys.executable, "canvas_hoat_dong.py"] + [str(so(d)) for d in sorted(glob.glob(
        os.path.join(GOC, "[0-9][0-9]. *", "Lesson *"))) if not arg or any(c in os.path.basename(d) for c in arg)],
        cwd=os.path.dirname(os.path.abspath(__file__)), capture_output=True, text=True, encoding="utf-8", env=env)
    loi += r.returncode != 0
    print("%-4s %-40s %-18s" % ("OK" if r.returncode == 0 else "LOI", "Canvas hoat dong cap/nhom", "canvas_hoat_dong"),
          "" if r.returncode == 0 else r.stderr[-500:])
print("SO BUOC LOI:", loi)
