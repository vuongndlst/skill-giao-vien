"""Quy ước hiển thị ML: dấu chấm thập phân, dấu phẩy giữa tọa độ.

Chạy sau khi dựng web/slide. Chỉ sửa sản phẩm đang dùng, không đụng bản lưu.
"""

from __future__ import annotations

import itertools
import json
import re
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "_Tools" / "_Web"
SEP = "\u0001"


def chuan_hoa(text: str) -> str:
    text = text.replace("gõ 2.6 thay vì 2.6", "viết sai số thập phân; Python dùng 2.6")
    text = text.replace("gia_ve = 12.5 để lưu giá vé 12.5", "gia_ve = 12, 5 để lưu giá vé 12.5")
    for entity in ("lt", "gt", "amp", "quot", "apos"):
        text = text.replace(f"&{entity}, ", f"&{entity}; ")
    # Bỏ qua chuỗi giống danh sách/CSV như 1,2,3.
    text = re.sub(r"(?<![\d,])(\d+),(\d+)(?!\d|,\d)", r"\1.\2", text)

    def doi_toa_do(match: re.Match[str]) -> str:
        inside = match.group(1)
        if ";" not in inside or not re.match(r"\s*[−-]?\d", inside):
            return match.group(0)
        # HTML entities also end in ';'; preserve them while converting
        # coordinate separators, including coordinates written with units.
        inside = re.sub(
            r"(&(?:[A-Za-z][A-Za-z0-9]+|#[0-9]+|#x[0-9A-Fa-f]+);)|\s*;\s*",
            lambda m: m.group(1) if m.group(1) else ", ", inside,
        )
        return "(" + inside + ")"

    return re.sub(r"\(([^()]*)\)", doi_toa_do, text)


def chuan_hoa_cay(value):
    if isinstance(value, str):
        return chuan_hoa(value)
    if isinstance(value, list):
        return [chuan_hoa_cay(v) for v in value]
    if isinstance(value, dict):
        return {k: (v if k in {"h", "src", "du_phong", "url", "yt", "id"}
                    else chuan_hoa_cay(v)) for k, v in value.items()}
    return value


def _hash_check(q, salt, bam):
    prefix = f"{salt}|{q['id']}|"
    if q["k"] == "mc":
        values = q["a"]
        good = [i for i, v in enumerate(values) if bam(prefix + v) == q["h"]]
        assert len(good) == 1, q["id"]
        return ("mc", good[0])
    if q["k"] == "ma":
        values = q["a"]
        good = [ids for n in range(2, len(values))
                for ids in itertools.combinations(range(len(values)), n)
                if bam(prefix + SEP.join(sorted(values[i] for i in ids))) == q["h"]]
        assert len(good) == 1, q["id"]
        return ("ma", good[0])
    if q["k"] == "sx":
        # Trong data.js thứ tự gốc là thứ tự đúng; giao diện mới xáo trộn khi hiện.
        assert bam(prefix + SEP.join(q["a"])) == q["h"], q["id"]
        return ("sx", None)
    if q["k"] == "dd":
        original = [o[0] for o in q["o"]]
        assert bam(prefix + SEP.join(original)) == q["h"], q["id"]
        return ("dd", None)
    if q["k"] == "ds":
        good = [v for v in ("Đúng", "Sai") if bam(prefix + v) == q["h"]]
        assert len(good) == 1, q["id"]
        return ("ds", good[0])
    raise ValueError(q["k"])


def chuan_hoa_bai(data, bam):
    salt = data["muoi"]
    questions = [q for stage in data["chang"] for q in stage["checkpoint"]]
    questions += data["cuoi"]["ngan_hang"]
    answers = [_hash_check(q, salt, bam) for q in questions]
    result = chuan_hoa_cay(data)
    revised = [q for stage in result["chang"] for q in stage["checkpoint"]]
    revised += result["cuoi"]["ngan_hang"]
    for q, (kind, correct) in zip(revised, answers):
        if kind in ("mc", "ma"):
            assert len(set(q["a"])) == len(q["a"]), f"Trùng phương án sau chuẩn hóa: {q['id']}"
        prefix = f"{salt}|{q['id']}|"
        if kind == "mc":
            answer = q["a"][correct]
        elif kind == "ma":
            answer = SEP.join(sorted(q["a"][i] for i in correct))
        elif kind == "sx":
            answer = SEP.join(q["a"])
        elif kind == "dd":
            answer = SEP.join(o[0] for o in q["o"])
        else:
            answer = correct
        q["h"] = bam(prefix + answer)
    return result


def sua_web():
    from lib_web import bam

    changed = 0
    for path in sorted(WEB.glob("bai*/data.js")):
        source = path.read_text(encoding="utf-8")
        data = json.loads(source.partition("=")[2].strip().rstrip(";"))
        result = "window.BAI = " + json.dumps(chuan_hoa_bai(data, bam), ensure_ascii=False, indent=1) + ";\n"
        if source != result:
            path.write_text(result, encoding="utf-8")
            changed += 1
    return changed


def sua_slide():
    # Thay trong từng a:t, giữ nguyên định dạng và mọi phần khác của PowerPoint.
    # Không sửa slide tài liệu tham khảo, bản lưu hoặc bộ template.
    count = 0
    for path in ROOT.rglob("*.pptx"):
        rel = path.relative_to(ROOT)
        if any(part.startswith("_") for part in rel.parts):
            continue
        if not path.name.startswith("Slide_"):
            continue
        with zipfile.ZipFile(path) as zin:
            entries = [(i, zin.read(i.filename)) for i in zin.infolist()]
        edits = 0
        updated = []
        for info, raw in entries:
            if re.fullmatch(r"ppt/slides/slide\d+\.xml", info.filename) or re.fullmatch(
                r"ppt/notesSlides/notesSlide\d+\.xml", info.filename
            ):
                xml = raw.decode("utf-8")

                def sub_text(m):
                    nonlocal edits
                    old = m.group(2)
                    new = chuan_hoa(old)
                    if new != old:
                        edits += 1
                    return m.group(1) + new + m.group(3)

                xml = re.sub(r"(<a:t(?: [^>]*)?>)(.*?)(</a:t>)", sub_text, xml)
                raw = xml.encode("utf-8")
            updated.append((info, raw))
        if edits:
            tmp = path.with_suffix(".normalizing.pptx")
            with zipfile.ZipFile(tmp, "w") as zout:
                for info, raw in updated:
                    zout.writestr(info, raw)
            with zipfile.ZipFile(tmp) as check:
                assert check.testzip() is None, path
            tmp.replace(path)
            count += 1
    return count


if __name__ == "__main__":
    print("Web:", sua_web(), "bài; slide:", sua_slide(), "file")
