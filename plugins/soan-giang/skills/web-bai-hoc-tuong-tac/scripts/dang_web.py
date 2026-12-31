# -*- coding: utf-8 -*-
"""Dang _Web/ len GitHub Pages (repo lay tu khoa_hoc.json, mac dinh tai-khoan-github/ml-level1).

Repo nam NGOAI OneDrive (C:/duong-dan-cua-ban/git/ml-level1) de .git khong bi OneDrive dong bo.
Script chep _Web sang do, commit, push. Lan dau: tao repo cong khai + bat Pages.

Chay: python dang_web.py "noi dung commit"
"""
import os
import shutil
import subprocess
import sys

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NGUON = os.path.join(V2, "_Web")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from khoa_hoc import K as KHOA  # noqa: E402
TEN = KHOA["repo"]
REPO = os.path.expanduser("~/git/" + TEN.split("/")[1])


def chay(*lenh, kiem=True):
    print("$", " ".join(lenh))
    r = subprocess.run(lenh, cwd=REPO, capture_output=True, text=True, encoding="utf-8")
    if r.stdout.strip():
        print(r.stdout.strip()[-800:])
    if r.returncode and kiem:
        print(r.stderr.strip()[-800:])
        raise SystemExit("Loi khi chay: " + " ".join(lenh))
    return r


def _dong_bo_thu_muc(nguon, dich):
    """Chep de nguon -> dich; xoa file o dich khong con trong nguon. Khong xoa thu muc
    (Windows hay khoa thu muc vua xoa file -> PermissionError)."""
    import filecmp
    co = set()
    for goc, _dirs, files in os.walk(nguon):
        rel = os.path.relpath(goc, nguon)
        os.makedirs(os.path.join(dich, rel), exist_ok=True)
        for f in files:
            a = os.path.join(goc, f)
            b = os.path.join(dich, rel, f)
            co.add(os.path.normpath(os.path.join(rel, f)))
            if not os.path.exists(b) or not filecmp.cmp(a, b, shallow=False):
                shutil.copy2(a, b)
    for goc, dirs, files in os.walk(dich):
        if ".git" in dirs:
            dirs.remove(".git")
        rel = os.path.relpath(goc, dich)
        for f in files:
            r = os.path.normpath(os.path.join(rel, f))
            if r not in co and r != ".nojekyll":
                os.remove(os.path.join(goc, f))
    open(os.path.join(dich, ".nojekyll"), "w").close()


def dong_bo():
    os.makedirs(REPO, exist_ok=True)
    _dong_bo_thu_muc(NGUON, REPO)


if __name__ == "__main__":
    tin = sys.argv[1] if len(sys.argv) > 1 else "Cap nhat web bai hoc"
    moi = not os.path.isdir(os.path.join(REPO, ".git"))
    dong_bo()
    if moi:
        chay("git", "init", "-b", "main")
    chay("git", "add", "-A")
    if chay("git", "status", "--porcelain").stdout.strip():
        chay("git", "commit", "-m", tin)
    if moi:
        chay("gh", "repo", "create", TEN, "--public", "--source", ".", "--push",
             "--description", "%s — bài học tự học trên web, %s" % (KHOA["ten_khoa"], KHOA["truong"]))
        chay("gh", "api", "-X", "POST", "repos/%s/pages" % TEN, "-f", "source[branch]=main",
             "-f", "source[path]=/", kiem=False)
    else:
        chay("git", "push")
    print("\nXong. Link: " + KHOA["web"])
