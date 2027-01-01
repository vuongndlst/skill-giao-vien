# -*- coding: utf-8 -*-
"""Cài trọn bộ skill cho giáo viên. Chạy một lần, chạy lại để cập nhật.
    python cai_dat.py            cài skill, thư viện, giọng đọc, rồi dựng một video thử
    python cai_dat.py --chi-skill   chỉ chép skill, không cài thư viện và giọng đọc
    python cai_dat.py --codex | --antigravity   đặt skill vào nơi Codex hoặc Antigravity đọc (chưa thử trọn quy trình)"""
import json, os, shutil, subprocess, sys, time

sys.stdout.reconfigure(encoding="utf-8")
if sys.version_info < (3, 10): sys.exit(f"Cần Python 3.10 trở lên, máy đang chạy {sys.version.split()[0]}. Tải ở https://www.python.org/downloads/")
if {"-h", "--help"} & set(sys.argv): print(__doc__); sys.exit()
G = os.path.dirname(os.path.abspath(__file__)); NHA = os.path.expanduser("~"); D = os.path.join(NHA, *((".agents", "skills") if "--codex" in sys.argv else (".gemini", "config", "skills") if "--antigravity" in sys.argv else (".claude", "skills"))); DAU = ".tu-kho-skill-giao-vien"
xong, thieu = [], []
os.makedirs(D, exist_ok=True)
for p in sorted(os.listdir(os.path.join(G, "plugins"))):
    for s in sorted(os.listdir(os.path.join(G, "plugins", p, "skills"))):
        den = os.path.join(D, s)
        if os.path.exists(den) and not os.path.exists(os.path.join(den, DAU)):          # skill cùng tên của người khác: không đụng vào
            thieu.append(f"Skill {s}: máy đã có một bản khác cùng tên, giữ nguyên bản đó ({den})"); continue
        shutil.rmtree(den, ignore_errors=True); shutil.copytree(os.path.join(G, "plugins", p, "skills", s), den); open(os.path.join(den, DAU), "w").write(time.strftime("%Y-%m-%d")); xong.append("Skill " + s)
print("\n".join("[ĐỦ] " + x for x in xong)); sys.stdout.flush()
if "--chi-skill" not in sys.argv:
    S = os.path.join(G, "plugins", "dong-bo-bai-day", "skills", "dong-bo-bai-day", "scripts"); py = lambda *a: subprocess.run([sys.executable, *a]).returncode
    print("\n--- Thư viện, công cụ video, giọng đọc ---"); sys.stdout.flush()
    if py(os.path.join(S, "kiem_tra_may.py"), "--cai"): thieu.append("Thư viện Python")
    kho = os.path.join(NHA, ".dong-bo-bai-day"); os.makedirs(kho, exist_ok=True); thu = os.path.join(kho, "Video_thu.mp4"); j = os.path.join(kho, "video_thu.json")
    json.dump({"ma": "THU", "mon": "Video thử", "lop": "", "ten": "Kiểm tra máy", "video": [
        {"tieu_de": "Chào thầy cô", "y": ["Video thử sau khi cài đặt"], "loi": "Chào thầy cô. Đây là video thử sau khi cài đặt."},
        {"tieu_de": "Nghe thử tiếng Anh", "buoc": ["Canvas, website, slide", "YouTube, GitHub", "Know, Understand, Do"], "loi": "Giọng này đọc được cả tiếng Anh. Ví dụ: Canvas, website, slide, YouTube, GitHub. Và <en>Know, Understand, Do</en>."}]}, open(j, "w", encoding="utf-8"), ensure_ascii=False)
    print("\n--- Dựng video thử ---"); sys.stdout.flush()
    r = subprocess.run([sys.executable, os.path.join(S, "dung_video.py"), j, thu], capture_output=True, text=True, encoding="utf-8", errors="ignore", env={**os.environ, "PYTHONIOENCODING": "utf-8"}); print(r.stdout.strip() or r.stderr.strip()[-600:])
    if r.returncode or not os.path.exists(thu): thieu.append("Video thử chưa dựng được")
    elif "VieNeu" not in r.stdout: thieu.append("Giọng đọc VieNeu (video thử đang dùng giọng dự phòng)")
    else: print("[ĐỦ] Video thử:", thu)
print("\n" + ("CÀI XONG. Mở phiên mới để dùng skill." if not thieu else "CÒN VIỆC CẦN XEM:\n- " + "\n- ".join(thieu))); sys.exit(1 if thieu else 0)
