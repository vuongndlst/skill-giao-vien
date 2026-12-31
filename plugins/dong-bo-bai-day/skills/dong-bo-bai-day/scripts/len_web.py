# -*- coding: utf-8 -*-
"""Đăng website của bài lên GitHub Pages, rồi ghi link vào lien_ket.json cạnh bai_day.json.
    python len_web.py bai_day.json thu_muc_San_pham [--kho bai-hoc]
Cần: Git, GitHub CLI (gh) đã đăng nhập bằng tài khoản của giáo viên: gh auth login
Kho là công khai: ai có link cũng xem được. Không đăng tên hay điểm học sinh."""
import json, os, re, shutil, subprocess, sys, tempfile, time, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dung_bo import khong_dau


def chay(*a, cwd=None, loi=True):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode and loi: sys.exit(f"LỖI khi chạy {' '.join(a[:3])}: {(r.stderr or r.stdout).strip()[:400]}")
    return r


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; kho = sys.argv[sys.argv.index("--kho") + 1] if "--kho" in sys.argv else "bai-hoc"
    a = [x for x in a if x != kho or "--kho" not in sys.argv]; b = json.load(open(a[0], encoding="utf-8")); web = os.path.join(a[1], "Web")
    if not os.path.exists(os.path.join(web, "index.html")): sys.exit("Chưa có Web/index.html. Chạy dung_bo.py trước.")
    for x, l in (("git", "https://git-scm.com/downloads"), ("gh", "https://cli.github.com")):
        if not shutil.which(x): sys.exit(f"Máy chưa có {x}. Cài tại {l}")
    if chay("gh", "auth", "status", loi=False).returncode: sys.exit("Chưa đăng nhập GitHub. Thầy cô mở cửa sổ lệnh, chạy: gh auth login")
    user = chay("gh", "api", "user", "-q", ".login").stdout.strip(); slug = re.sub(r"[^a-z0-9]+", "-", khong_dau(f"{b['mon']} {b['lop']} {b['ma']}").lower()).strip("-")
    if chay("gh", "repo", "view", f"{user}/{kho}", loi=False).returncode: chay("gh", "repo", "create", f"{user}/{kho}", "--public", "--add-readme", "--description", "Website tự học cho học sinh"); print(f"Đã tạo kho công khai {user}/{kho}"); time.sleep(3)
    with tempfile.TemporaryDirectory() as t:
        g = os.path.join(t, "k"); chay("gh", "repo", "clone", f"{user}/{kho}", g, "--", "--depth", "1"); d = os.path.join(g, slug); os.makedirs(d, exist_ok=True); shutil.copytree(web, d, dirs_exist_ok=True); open(os.path.join(g, ".nojekyll"), "w").close()
        chay("git", "add", "-A", cwd=g)
        if chay("git", "status", "--porcelain", cwd=g).stdout.strip():
            nh = chay("git", "branch", "--show-current", cwd=g).stdout.strip() or "main"
            chay("git", "-c", f"user.name={user}", "-c", f"user.email={user}@users.noreply.github.com", "commit", "-q", "-m", f"Cap nhat {slug}", cwd=g); chay("git", "push", "-q", "-u", "origin", nh, cwd=g)
        else: nh = "main"; print("Website không đổi, không cần đăng lại.")
    if chay("gh", "api", f"repos/{user}/{kho}/pages", loi=False).returncode: chay("gh", "api", "-X", "POST", f"repos/{user}/{kho}/pages", "-f", f"source[branch]={nh}", "-f", "source[path]=/")
    url = f"https://{user.lower()}.github.io/{kho}/{slug}/"; moi = open(os.path.join(web, "index.html"), encoding="utf-8").read().strip(); xong = False
    for _ in range(24):
        try:
            if urllib.request.urlopen(f"{url}?t={time.time():.0f}", timeout=10).read().decode("utf-8").replace("\r\n", "\n").strip() == moi.replace("\r\n", "\n"): xong = True; break
        except Exception: pass
        time.sleep(5)
    f = os.path.join(os.path.dirname(os.path.abspath(a[0])), "lien_ket.json"); l = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}; l["web"] = url; json.dump(l, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(("Website đã mở được: " if xong else "Đã đăng, GitHub còn đang dựng trang, thử lại sau vài phút: ") + url)


if __name__ == "__main__": main()
