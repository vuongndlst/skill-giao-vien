# -*- coding: utf-8 -*-
"""Nhập gói .imscc vào khóa học Canvas qua API, chờ xong rồi tự đối chiếu.
    python len_canvas.py --kiem-tra LINK_KHOA                xem khóa và quyền, không đổi gì
    python len_canvas.py goi.imscc LINK_KHOA [--cong-bo]     nhập vào khóa
Mã truy cập do GIÁO VIÊN tự tạo và tự dán vào file  ~/.dong-bo-bai-day/canvas_token.txt
(Canvas > Account > Settings > New Access Token). Không dán mã vào khung chat.
Mọi mục ở trạng thái CHƯA công bố, trừ khi có --cong-bo (tài liệu giáo viên vẫn khóa)."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, uuid, zipfile

sys.stdout.reconfigure(encoding="utf-8")
MA = os.path.join(os.path.expanduser("~"), ".dong-bo-bai-day", "canvas_token.txt")
class KhongChuyen(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None
MO = urllib.request.build_opener(KhongChuyen)


def ma():
    t = os.environ.get("CANVAS_TOKEN") or (open(MA, encoding="utf-8-sig").read().strip() if os.path.exists(MA) else "")
    if not t: os.makedirs(os.path.dirname(MA), exist_ok=True); sys.exit(f"Chưa có mã truy cập Canvas. Thầy cô tạo mã rồi tự lưu vào file: {MA}\nKhông có mã thì nhập gói bằng Chrome theo references/len-canvas.md.")
    return t


def goi(cach, url, du=None):
    d = urllib.parse.urlencode(du, doseq=True).encode() if du else None; q = urllib.request.Request(url, d, {"Authorization": "Bearer " + ma()}, method=cach)
    for lan in range(4):
        try:
            with urllib.request.urlopen(q, timeout=60) as r: return json.load(r), r.headers
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503) and lan < 3: time.sleep(3 * (lan + 1)); continue
            sys.exit({401: "Canvas không nhận mã truy cập. Mã sai hoặc hết hạn.", 403: "Tài khoản không có quyền làm việc này trong khóa.", 404: "Không tìm thấy khóa học. Kiểm tra lại link."}.get(e.code, f"Canvas báo lỗi {e.code}: {e.read()[:300]!r}"))


def het(url):
    r = []
    while url: d, h = goi("GET", url); r += d; m = re.search(r'<([^>]+)>;\s*rel="next"', h.get("Link") or ""); url = m[1] if m else None
    return r


def tai(url, truong, tep):
    """Gửi file tới địa chỉ Canvas cấp. Không kèm mã truy cập."""
    v = uuid.uuid4().hex; o = b"".join(f'--{v}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{x}\r\n'.encode() for k, x in truong.items() if x is not None)
    o += f'--{v}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(tep)}"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode() + open(tep, "rb").read() + f"\r\n--{v}--\r\n".encode()
    q = urllib.request.Request(url, o, {"Content-Type": f"multipart/form-data; boundary={v}"})
    try:
        with MO.open(q, timeout=300) as r: return r.headers.get("Location")
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303, 307): return e.headers["Location"]
        sys.exit(f"Tải file lên Canvas bị lỗi {e.code}.")


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; m = re.match(r"(https?://[^/]+)/courses/(\d+)", a[-1]) if a else None
    if not m: sys.exit("Cần link khóa học dạng https://truong.instructure.com/courses/1234")
    G, K = m[1], f"{m[1]}/api/v1/courses/{m[2]}"
    if not G.startswith("https://") and not re.match(r"http://(127\.0\.0\.1|localhost)(:|$)", G): sys.exit("Link Canvas phải bắt đầu bằng https://")
    c, _ = goi("GET", K); print(f"Khóa: {c['name']} (đang {'công bố' if c.get('workflow_state') == 'available' else 'chưa công bố'})")
    if "--kiem-tra" in sys.argv: print(f"Có {len(het(K + '/modules?per_page=100'))} module. Mã truy cập dùng được."); return
    tep = a[0]; mm = zipfile.ZipFile(tep).read("course_settings/module_meta.xml").decode(); import html; ten = html.unescape(re.search(r"<title>([^<]+)</title>", mm)[1]); so = mm.count("<content_type>")
    d, _ = goi("POST", K + "/content_migrations", {"migration_type": "canvas_cartridge_importer", "pre_attachment[name]": os.path.basename(tep), "pre_attachment[size]": os.path.getsize(tep)})
    p = d.get("pre_attachment") or {}
    if not p.get("upload_url"): sys.exit(f"Canvas không nhận file: {p.get('message', 'không rõ lý do')}")
    vt = tai(p["upload_url"], p["upload_params"], tep)
    if vt: u = urllib.parse.urljoin(G, vt); u.startswith(G) and goi("GET", u)
    print("Đã tải gói lên, Canvas đang nhập...", flush=True); n = f"{K}/content_migrations/{d['id']}"
    for _ in range(150):
        s, _ = goi("GET", n)
        if s["workflow_state"] in ("completed", "failed"): break
        time.sleep(4)
    vd = [x["description"] for x in goi("GET", n + "/migration_issues")[0]]
    for x in vd: print("Canvas nhắc:", x)
    if s["workflow_state"] != "completed": sys.exit(f"Canvas chưa nhập xong (trạng thái: {s['workflow_state']}). Xem tại {G}/courses/{m[2]}/content_migrations")
    md = [x for x in het(K + "/modules?per_page=100") if x["name"] == ten]
    if not md: sys.exit("Nhập xong nhưng không thấy module. Mở khóa học để kiểm tra.")
    x = md[-1]; it = het(f"{K}/modules/{x['id']}/items?per_page=100"); print(f"Module '{ten}': {len(it)}/{so} mục"); ok = len(it) == so
    if len(md) > 1: print(f"CHÚ Ý: có {len(md)} module cùng tên.")
    if "--cong-bo" in sys.argv:
        gv = False
        for i in it:
            gv = gv or i["type"] == "SubHeader" and i["title"].startswith("Tài liệu giáo viên")
            if not gv: goi("PUT", f"{K}/modules/{x['id']}/items/{i['id']}", {"module_item[published]": "true"})
        goi("PUT", f"{K}/modules/{x['id']}", {"module[published]": "true"}); print("Đã công bố module. Phần tài liệu giáo viên vẫn khóa.")
    else: print("Mọi mục đang ở trạng thái chưa công bố. Thầy cô xem lại rồi bấm Publish.")
    print(f"Mở: {G}/courses/{m[2]}/modules#module_{x['id']}"); sys.exit(0 if ok and not vd else 2)


if __name__ == "__main__": main()
