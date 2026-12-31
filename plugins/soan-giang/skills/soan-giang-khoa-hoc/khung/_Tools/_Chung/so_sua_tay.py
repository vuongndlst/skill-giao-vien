# -*- coding: utf-8 -*-
"""So ban deck thay sua tay (sao luu) voi ban deck hien tai cua script — in tung slide khac nhau:
chu, hinh, vi tri, notes, va NUT CLASSPOINT (hinh ten btnInknoe*, kem loai + dap an trong the ACTIVITYMODEL).
Chay: python so_sua_tay.py "<ban sao luu .pptx>" "<ban hien tai .pptx>"
"""
import json
import re
import sys

from pptx import Presentation


def nut_classpoint(s):
    ds = []
    for sh in s.shapes:
        if sh.shape_type == 13 and sh.name.startswith("btnInknoe"):
            loai = dap = "?"
            for tag in sh._element.xpath(".//p:custDataLst/p:tags"):
                rid = tag.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                x = s.part.related_part(rid).blob.decode("utf-8", "ignore")
                m = re.search(r'val="([^"]+)"', x)
                if m:
                    try:
                        j = json.loads(m.group(1).replace("&quot;", '"'))
                        loai = j.get("Name", "?")
                        dap = ",".join(j.get("ActivityBase", {}).get("mcCorrectAnswers", {}).get("$values", []) or [])
                    except ValueError:
                        pass
            ds.append("%s (%s%s)" % (sh.name, loai, (", đáp án " + dap) if dap else ""))
    return ds


def mo_ta(s):
    out = []
    for sh in s.shapes:
        if sh.shape_type == 13 and sh.name.startswith("btnInknoe"):
            continue
        t = sh.text_frame.text.strip() if sh.has_text_frame else ""
        out.append((str(sh.shape_type), t[:80], round((sh.left or 0) / 914400, 1), round((sh.top or 0) / 914400, 1)))
    return out


def so(a, b):
    A, B = Presentation(a), Presentation(b)
    print("Slide: sao luu %d · hien tai %d" % (len(A.slides), len(B.slides)))
    co = False
    for i, (sa, sb) in enumerate(zip(A.slides, B.slides), 1):
        na, nb = nut_classpoint(sa), nut_classpoint(sb)
        ma, mb = mo_ta(sa), mo_ta(sb)
        ta, tb = sa.notes_slide.notes_text_frame.text, sb.notes_slide.notes_text_frame.text
        if na or ma != mb or ta != tb:
            dong = []
            if na:
                dong.append("  NÚT CLASSPOINT (bản sao lưu): " + "; ".join(na) + ("" if nb else "  — bản hiện tại KHÔNG có"))
            for x in ma:
                if x not in mb and x[1]:
                    dong.append("  chỉ ở sao lưu : %s" % (x[1].replace("\n", " | ")))
            for x in mb:
                if x not in ma and x[1]:
                    dong.append("  chỉ ở hiện tại: %s" % (x[1].replace("\n", " | ")))
            if ta != tb:
                dong.append("  notes khác")
            if dong:
                co = True
                print("=== slide %d" % i)
                print("\n".join(dong))
    if not co:
        print("Không khác gì ngoài dữ liệu ẩn.")


if __name__ == "__main__":
    so(sys.argv[1], sys.argv[2])
