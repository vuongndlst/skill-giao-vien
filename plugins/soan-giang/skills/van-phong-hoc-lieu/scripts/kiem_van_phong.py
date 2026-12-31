# -*- coding: utf-8 -*-
"""Kiểm văn phong học liệu lập trình cho học sinh (web lesson.js, script slide .py, phiếu .md).

Bắt lỗi tự động trước khi giao: từ/mẫu câu "văn AI", xưng hô sai, thuật ngữ không thống nhất, câu quá dài,
lạm dụng dấu chấm than và gạch ngang. Chỉ xét chuỗi có chữ tiếng Việt (bỏ qua code C++ trong chuỗi).

Dùng:  python kiem_van_phong.py <file hoặc thư mục> [...]   (thư mục: quét *.js, *.py, *.md)
       --canh-bao   in cả cảnh báo (mặc định chỉ in LỖI và tổng số cảnh báo)
Thoát mã 1 nếu có LỖI.
"""
import os
import re
import sys

# ---------------------------------------------------------------- danh sách
# LỖI: không được có trong học liệu học sinh đọc.
TU_AI = [  # từ/cụm "văn AI" làm câu kêu, rỗng, giả thân mật
    "hãy cùng", "chúng ta hãy", "cùng nhau khám phá", "hành trình khám phá", "bí kíp", "bí quyết",
    "vô cùng", "cực kỳ", "siêu dễ", "siêu hay", "đỉnh cao", "xịn xò", "thần kỳ", "kỳ diệu",
    "đóng vai trò quan trọng", "đóng một vai trò", "một cách hiệu quả", "một cách dễ dàng", "nhằm mục đích",
    "trong thế giới", "thế giới lập trình", "hãy tưởng tượng", "bạn có biết", "đơn giản thôi",
    "không thể phủ nhận", "quan trọng nhất là", "điều tuyệt vời là", "nâng cao kỹ năng", "phát triển tư duy",
    "mở ra cánh cửa", "chìa khóa", "chìa khoá", "bước đệm", "nền tảng vững chắc", "tóm lại", "nói tóm lại",
]
MAU_AI = [  # mẫu câu AI hay lặp
    (r"không chỉ\b.{1,60}\bmà còn\b", "mẫu “không chỉ … mà còn …”"),
    (r"\b(điều này|việc này) (giúp|cho phép)\b", "câu mở bằng “Điều này giúp …” — nói thẳng ai làm gì"),
    (r"^(đây là|đó là) (một|những) .{0,30}(quan trọng|thú vị|hữu ích)", "câu khen chung chung"),
    (r"\b(thật|rất|vô cùng) (thú vị|tuyệt vời|hấp dẫn)\b", "tính từ khen rỗng"),
    (r"\b(hãy|cùng) (khám phá|tìm hiểu) (nhé|nào)\b", "lời mời rỗng — thay bằng việc cụ thể"),
]
MAU_AI += [  # bổ sung theo Signs of AI writing (Wikipedia) và checklist humanizer — xem references/dau-hieu-van-ai.md
    (r"\b(đóng vai trò (như|là)|được xem như là|mang đến cho bạn)\b", "né động từ “là” — viết thẳng “X là …”"),
    (r"\btừ (những )?(bạn|người) mới bắt đầu (đến|cho đến)\b", "khoảng giả “từ … đến …”"),
    (r"\b(chúc (bạn|các bạn|con) học tốt|hy vọng (bài|phần) (này|học)|chúc may mắn)\b", "câu chào kết thừa"),
    (r"\b(câu hỏi rất hay|bạn thật giỏi|bạn làm tuyệt vời)\b", "lời nịnh — thay bằng “Đúng.” + lý do"),
    (r"^(dưới đây là|sau đây (là|chúng ta sẽ)|trong phần này,? (chúng ta|bạn) sẽ)\b", "báo trước thay vì nói luôn"),
    (r"\b(thực tế là|nhìn chung|về cơ bản|có thể nói rằng|nói một cách đơn giản)\b", "cụm độn / rào đón"),
    (r"\bcó lẽ\b.{0,20}\bcó thể\b", "chồng từ rào đón"),
    (r"\[(tên|todo|placeholder)[^\]]*\]|\blorem\b|\btodo:", "chữ mẫu sót lại"),
]
XUNG_HO = [(r"\b(các em|mỗi em|cho em|em hãy|em có)\b", "gọi học sinh là “em” — Bit gọi “bạn”, thầy gọi “con”")]
THUAT_NGU = [  # dùng sai thuật ngữ đã thống nhất (VAN_PHONG.md)
    (r"(?<![-./\w])output(?![-/\w])", "dùng “màn hình”"), (r"(?<![-./\w])input(?![-/\w])", "dùng “dữ liệu nhập”"), (r"\bđầu ra\b", "dùng “màn hình”"),
    (r"\bbáo đỏ\b", "dùng “thông báo lỗi”"), (r"\bcâu code\b", "dùng “câu lệnh”"), (r"\bđoạn mã lệnh\b", "dùng “chương trình”"),
    (r"\bcất\b", "dùng “lưu vào biến tên …” (thầy góp ý 19/10/2026)"), (r"\bnhập số vào biến\b", "dùng “nhập dữ liệu vào biến”"),
]
# CẢNH BÁO: nên sửa.
TU_NHE = ["thú vị", "tuyệt vời", "dễ dàng", "chắc chắn rằng", "nói cách khác", "khám phá", "hành trình"]

CO_DAU = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.I)
CHUOI = re.compile(r'"((?:[^"\\\n]|\\.)*)"|`((?:[^`\\]|\\.)*)`|\'((?:[^\'\\\n]|\\.)*)\'', re.S)


def chu_trong(s):
    s = re.sub(r"\$\{[^}]*\}", " ", s)
    s = re.sub(r"<code>.*?</code>", " X ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\\n", " ", s)


def quet(path):
    nd = open(path, encoding="utf-8").read()
    js = path.endswith(".js")
    md = path.endswith(".md")
    doan = [(m.start(), m.group(0)) for m in CHUOI.finditer(nd)] if not md else [(0, nd)]
    ra = []
    for vt, tho in doan:
        s = chu_trong(tho.strip("\"'`")) if not md else nd
        if not CO_DAU.search(s) or len(s) < 12:
            continue
        dong = nd.count("\n", 0, vt) + 1
        thap = s.lower()
        for t in TU_AI:
            if t in thap:
                ra.append(("LỖI", dong, "văn AI: “%s”" % t, s))
        for p, ly in MAU_AI + XUNG_HO:
            if re.search(p, thap, re.M):
                ra.append(("LỖI", dong, ly, s))
        for p, ly in THUAT_NGU:
            if re.search(p, thap):
                ra.append(("LỖI", dong, "thuật ngữ: " + ly, s))
        for t in TU_NHE:
            if re.search(r"\b%s\b" % t, thap):
                ra.append(("cảnh báo", dong, "từ nên tránh: “%s”" % t, s))
        if len(re.findall(r"<strong>|\*\*", tho)) >= 4:
            ra.append(("cảnh báo", dong, "lạm dụng in đậm (≥ 4 chỗ)", s))
        if len(re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", s)) >= 3:
            ra.append(("cảnh báo", dong, "lạm dụng emoji (≥ 3)", s))
        if re.search(r"\b(\w+), (\w+) và (\w+)\b", thap) and re.search(r"(nhanh|dễ|hiệu quả|thú vị|hấp dẫn|sáng tạo)", thap):
            ra.append(("cảnh báo", dong, "bộ ba tính từ theo thói quen", s))
        if s.count("!") >= 2:
            ra.append(("cảnh báo", dong, "nhiều dấu chấm than", s))
        if s.count("—") >= 3:
            ra.append(("cảnh báo", dong, "nhiều gạch ngang — tách câu", s))
        if js and "<td" not in tho and "<li" not in tho:
            for cau in re.split(r"(?<=[.!?:])\s+", s):
                if len(cau.split()) > 28:
                    ra.append(("cảnh báo", dong, "câu dài %d chữ (học sinh đọc: ≤ 20–25)" % len(cau.split()), cau))
    return ra


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    in_canh_bao = "--canh-bao" in sys.argv
    files = []
    for a in args:
        if os.path.isdir(a):
            for r, _, fs in os.walk(a):
                files += [os.path.join(r, f) for f in fs if f.endswith((".js", ".py", ".md")) and "node_modules" not in r]
        else:
            files.append(a)
    # Bỏ qua chính bộ quy tắc văn phong (có liệt kê từ cấm trong cột "Không dùng").
    files = [f for f in files if not re.search(r"(VAN_PHONG|SKILL|kiem_van_phong|lib_slide_chuan)", os.path.basename(f))]
    loi = canh = 0
    for f in files:
        for muc, dong, ly, s in quet(f):
            if muc == "LỖI":
                loi += 1
            else:
                canh += 1
            if muc == "LỖI" or in_canh_bao:
                print("%s:%d  [%s] %s\n      … %s" % (f, dong, muc, ly, s.strip()[:150]))
    print("== %d file · %d LỖI · %d cảnh báo" % (len(files), loi, canh))
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
