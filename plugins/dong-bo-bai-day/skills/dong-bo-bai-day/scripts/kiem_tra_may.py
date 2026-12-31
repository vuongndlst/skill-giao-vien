# -*- coding: utf-8 -*-
"""Kiểm tra máy đã đủ công cụ chưa.
    python kiem_tra_may.py          chỉ kiểm tra
    python kiem_tra_may.py --cai    cài phần còn thiếu (cho riêng người dùng này)"""
import importlib.util, os, shutil, subprocess, sys

sys.stdout.reconfigure(encoding="utf-8")
CAN = [("docx", "python-docx", "tạo file Word"), ("pptx", "python-pptx", "tạo slide"), ("PIL", "pillow", "vẽ khung video"), ("edge_tts", "edge-tts", "giọng đọc tiếng Việt"), ("gtts", "gTTS", "giọng đọc dự phòng"), ("pypdf", "pypdf", "đọc file PDF"), ("openpyxl", "openpyxl", "đọc file Excel")]
co = lambda m: importlib.util.find_spec(m) is not None
co_ff = lambda: bool(shutil.which("ffmpeg")) or co("imageio_ffmpeg")
def thieu(): return [p for m, p, _ in CAN if not co(m)] + ([] if co_ff() else ["imageio-ffmpeg"])
if sys.version_info < (3, 9): sys.exit(f"Python {sys.version.split()[0]} quá cũ. Cần từ 3.9 trở lên: https://www.python.org/downloads/")
t = thieu()
if t and "--cai" in sys.argv: print("Đang cài:", ", ".join(t)); subprocess.run([sys.executable, "-m", "pip", "install", "--user", "-q", *t] if sys.prefix == sys.base_prefix else [sys.executable, "-m", "pip", "install", "-q", *t]); importlib.invalidate_caches(); t = thieu()
print(f"[ĐỦ] Python {sys.version.split()[0]}")
for m, p, d in CAN: print(f"[{'ĐỦ' if co(m) else 'THIẾU'}] {p}: {d}")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import doc_loi
if "--cai" in sys.argv: doc_loi.cai()
else: print(f"[{'ĐỦ' if doc_loi.san() else 'CHƯA CÓ'}] Giọng đọc VieNeu: đọc đúng tiếng Việt lẫn tiếng Anh (cài bằng --cai)")
print("[ĐỦ] Người que, bảng, sơ đồ cho video: có sẵn trong skill")
print(f"[{'ĐỦ' if co_ff() else 'THIẾU'}] ffmpeg: ghép video")
lo = shutil.which("soffice") or os.path.exists(r"C:\Program Files\LibreOffice\program\soffice.exe")
of = os.name == "nt" and any(os.path.exists(os.path.join(os.environ.get(k, ""), r"Microsoft Office\root\Office16\POWERPNT.EXE")) for k in ("ProgramFiles", "ProgramFiles(x86)"))
print(f"[{'ĐỦ' if lo or of else 'TÙY CHỌN'}] Word/PowerPoint hoặc LibreOffice: xuất PDF")
for x, d in (("git", "đăng website"), ("gh", "đăng website lên GitHub")): print(f"[{'ĐỦ' if shutil.which(x) else 'CHƯA CÓ'}] {x}: {d}")
if shutil.which("gh"): print(f"[{'ĐỦ' if not subprocess.run(['gh', 'auth', 'status'], capture_output=True).returncode else 'CHƯA'}] Đăng nhập GitHub (gh auth login)")
print(f"[{'ĐỦ' if os.environ.get('CANVAS_TOKEN') or os.path.exists(os.path.expanduser('~/.dong-bo-bai-day/canvas_token.txt')) else 'CHƯA CÓ'}] Mã truy cập Canvas (không có thì nhập bằng Chrome)")
print("\nMáy đã sẵn sàng." if not t else "\nCòn thiếu: " + ", ".join(t) + ". Chạy: python kiem_tra_may.py --cai"); sys.exit(1 if t else 0)
