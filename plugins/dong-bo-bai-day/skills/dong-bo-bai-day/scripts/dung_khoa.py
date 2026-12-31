# -*- coding: utf-8 -*-
"""Quản lý một chương hoặc cả khóa: nhiều bài, mỗi bài một thư mục có bai_day.json riêng.

    python dung_khoa.py khoa.json                     kiểm bản đồ, xem bài nào tới đâu, ghi Ban_do_khoa.md
    python dung_khoa.py khoa.json --dung [--video --pdf] [--chi T21,T22]     dựng các bài đã soạn mà chưa dựng hoặc vừa sửa

Trạng thái đọc từ file trên máy nên dừng lúc nào cũng làm tiếp được. Cách soạn khoa.json: references/ca-khoa.md"""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HT = os.path.dirname(os.path.abspath(__file__))


def doc(f): return json.load(open(f, encoding="utf-8"))


def kiem(k, goc):
    """Lỗi ở mức cả khóa, thứ mà từng bài riêng lẻ không thấy được."""
    loi, nhac = [], []; bai = k.get("bai") or []; mt = {m["ma"]: m["noi"] for m in k.get("muc_tieu") or []}; thu_tu = {b.get("ma"): i for i, b in enumerate(bai)}
    for x in ("ten", "mon", "lop"):
        if not k.get(x): loi.append(f"Thiếu '{x}'.")
    if not k.get("generalization"): loi.append("Thiếu 'generalization': điều học sinh còn nhớ sau cả chương hoặc cả khóa.")
    if len(bai) < 2: loi.append("Cần ít nhất 2 bài. Chỉ một bài thì dùng thẳng dung_bo.py.")
    if len(thu_tu) < len(bai): loi.append("Có hai bài trùng 'ma'. Canvas sẽ ghi đè bài này lên bài kia.")
    if len({b.get("thu_muc") for b in bai}) < len(bai): loi.append("Có hai bài trùng 'thu_muc'.")
    dung = set()
    for i, b in enumerate(bai):
        t = b.get("ma") or f"bài thứ {i + 1}"
        for x in ("ma", "ten", "thu_muc", "cau_hoi"):
            if not b.get(x): loi.append(f"{t}: thiếu '{x}'.")
        if not b.get("muc_tieu"): loi.append(f"{t}: chưa gắn mục tiêu nào của khóa.")
        for m in b.get("muc_tieu") or []:
            dung.add(m)
            if m not in mt: loi.append(f"{t}: mục tiêu '{m}' không có trong khóa.")
        for c in b.get("can_truoc") or []:
            if c not in thu_tu: loi.append(f"{t}: cần học trước '{c}' nhưng khóa không có bài này.")
            elif thu_tu[c] >= i: loi.append(f"{t}: cần học trước {c} nhưng {c} lại nằm sau.")
        if not b.get("tai_lieu"): nhac.append(f"{t}: chưa ghi dùng phần tài liệu nào. Nội dung sẽ do Claude tự soạn, thầy cô cần đọc kỹ hơn.")
        for f in b.get("tai_lieu") or []:
            f = f.split("#")[0].strip()
            if not re.match(r"https?://", f) and not os.path.exists(os.path.join(goc, f)): loi.append(f"{t}: không thấy tài liệu '{f}'.")
    for m in mt:
        if m not in dung: loi.append(f"Mục tiêu {m} của khóa chưa có bài nào dạy: {mt[m]}")
    gen = {}
    for b in bai:
        f = os.path.join(goc, b.get("thu_muc") or "", "bai_day.json")
        if not os.path.exists(f): continue
        try: x = doc(f)
        except ValueError as e: loi.append(f"{b['ma']}: bai_day.json hỏng ({e})."); continue
        for a in ("ma", "ten"):
            if x.get(a) != b.get(a): loi.append(f"{b['ma']}: '{a}' trong bai_day.json là \"{x.get(a)}\", khác bản đồ khóa \"{b.get(a)}\".")
        for a in ("mon", "lop"):
            if str(x.get(a)) != str(k.get(a)): loi.append(f"{b['ma']}: '{a}' là \"{x.get(a)}\", khóa là \"{k.get(a)}\".")
        if k.get("giong") and x.get("giong", k["giong"]) != k["giong"]: nhac.append(f"{b['ma']}: giọng đọc khác các bài còn lại.")
        g = ((x.get("muc_tieu") or {}).get("U") or {}).get("generalization")
        if g:
            if g in gen: nhac.append(f"{b['ma']} và {gen[g]} dùng cùng một Generalization.")
            gen[g] = b["ma"]
    return loi, nhac


def trang_thai(b, goc):
    d = os.path.join(goc, b["thu_muc"]); n = os.path.join(d, "bai_day.json"); bc = os.path.join(d, "San_pham", f"{b['ma']}_Bao_cao_kiem_tra.md")
    if not os.path.exists(n): return "chưa soạn"
    if not os.path.exists(bc): return "đã soạn"
    if os.path.getmtime(bc) < os.path.getmtime(n): return "đã sửa, cần dựng lại"
    l = re.search(r"- Lỗi: (\d+)", open(bc, encoding="utf-8").read())
    if not l or l[1] != "0": return "dựng còn lỗi"
    lk = os.path.join(d, "lien_ket.json"); return "đã lên Canvas" if os.path.exists(lk) and doc(lk).get("canvas") else "đã dựng"


def ban_do(k, tt, f):
    o = [f"# {k['ten']}", "", f"{k['mon']} {k['lop']} · {len(k['bai'])} bài", "", f"**Generalization:** {k.get('generalization', '')}", "", "## Mục tiêu và bài dạy", "", "| Mã | Mục tiêu | Dạy ở |", "|---|---|---|"]
    o += [f"| {m['ma']} | {m['noi']} | {', '.join(b['ma'] for b in k['bai'] if m['ma'] in (b.get('muc_tieu') or []))} |" for m in k.get("muc_tieu", [])]
    o += ["", "## Các bài", "", "| Bài | Tên | Câu hỏi của bài | Cần học trước | Tài liệu | Trạng thái |", "|---|---|---|---|---|---|"]
    o += [f"| {b['ma']} | {b['ten']} | {b.get('cau_hoi', '')} | {', '.join(b.get('can_truoc') or []) or 'không'} | {'<br>'.join(b.get('tai_lieu') or []) or 'Claude tự soạn'} | {t} |" for b, t in zip(k["bai"], tt)]
    open(f, "w", encoding="utf-8").write("\n".join(o) + "\n")


def dung_bai(b, goc, co):
    d = os.path.join(goc, b["thu_muc"]); t = time.time()
    r = subprocess.run([sys.executable, os.path.join(HT, "dung_bo.py"), os.path.join(d, "bai_day.json"), os.path.join(d, "San_pham"), *co], capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    ra = r.stdout + r.stderr; open(os.path.join(d, "nhat_ky_dung.txt"), "w", encoding="utf-8").write(ra)
    return b["ma"], r.returncode, time.time() - t, [x for x in ra.splitlines() if x.startswith(("LỖI", "Dừng"))] or ([] if not r.returncode else ra.strip().splitlines()[-1:])


def main():
    sys.stdout.reconfigure(encoding="utf-8"); f = os.path.abspath(sys.argv[1]); goc = os.path.dirname(f); k = doc(f); loi, nhac = kiem(k, goc)
    for x in loi: print("LỖI:", x)
    for x in nhac: print("Nhắc:", x)
    if loi: print(f"\nDừng: {len(loi)} lỗi trong bản đồ khóa. Sửa xong chạy lại."); sys.exit(1)
    hong = 0
    if "--dung" in sys.argv:
        chi = set(sys.argv[sys.argv.index("--chi") + 1].split(",")) if "--chi" in sys.argv else None
        lam = [b for b in k["bai"] if (b["ma"] in chi if chi else True) and trang_thai(b, goc) in (("đã soạn", "đã sửa, cần dựng lại", "dựng còn lỗi") + (("đã dựng", "đã lên Canvas") if chi else ()))]
        co = [x for x in ("--video", "--pdf") if x in sys.argv]; print(f"Dựng {len(lam)} bài: {', '.join(b['ma'] for b in lam) or 'không có bài nào cần dựng'}")
        with ThreadPoolExecutor(1 if co else 3) as ex:       # video và PDF nặng máy nên làm lần lượt
            for ma, ma_loi, s, ds in ex.map(lambda b: dung_bai(b, goc, co), lam):
                print(f"  {ma}: {'xong' if not ma_loi else 'CÒN LỖI'}, {s:.0f} giây", flush=True); hong += bool(ma_loi)
                for x in ds[:6]: print("     ", x)
    tt = [trang_thai(b, goc) for b in k["bai"]]; ban_do(k, tt, os.path.join(goc, "Ban_do_khoa.md")); print(f"\n{k['ten']}: {len(tt)} bài")
    for b, t in zip(k["bai"], tt): print(f"  {b['ma']:<6}{t:<24}{b['ten']}")
    con = next((b["ma"] for b, t in zip(k["bai"], tt) if t == "chưa soạn"), None); print("Bài soạn tiếp theo: " + con if con else "Mọi bài đã được soạn."); sys.exit(1 if hong else 0)


if __name__ == "__main__": main()
