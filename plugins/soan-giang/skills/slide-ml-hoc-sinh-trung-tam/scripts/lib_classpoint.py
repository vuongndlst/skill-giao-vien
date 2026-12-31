# -*- coding: utf-8 -*-
"""Tu gan NUT CLASSPOINT vao slide cau hoi — theo mau thay gan tay o Bai 5 (27/09/2026).

Nut ClassPoint = hinh ten 'btnInknoeActivityCp2' (anh nut, kem lien ket toi anh trong thu muc cai ClassPoint)
+ the ACTIVITYMODEL (JSON: loai cau, dap an, thoi gian dem nguoc). ClassPoint doc the nay khi trinh chieu.

Cau hinh lay theo nut thay gan (Bai 5):
  Trac nghiem     — che do quiz, 1 diem, dem nguoc 20 s, dap an lay tu notes 'ĐÁP ÁN: X'
  Tra loi ngan    — 45 s          Ve tren slide — 90 s          Dien cho trong — 30 s, dap an tu 'KỲ VỌNG:'
Hai loai thay chua gan (lay tu deck vi du cua ClassPoint, them dem nguoc):
  Word Cloud      — 45 s, moi con gui toi da 3 lan              Tai anh len    — 120 s

Anh nut o _Chung/classpoint/*.png (chep tu C:\\Program Files\\Inknoe ClassPoint 2\\Images).
"""
import io
import json
import os
import re

from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.opc.package import Part
from pptx.opc.packuri import PackURI
from pptx.util import Inches

THU_MUC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "classpoint")
LINK = "file:///C:\\Program%20Files\\Inknoe%20ClassPoint%202\\Images\\"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
RONG, CAO = 2222048, 581015                                  # 2,43 x 0,64 in — dung co nut ClassPoint
TEN_NUT = "btnInknoeActivityCp2"
_LIST = "System.Collections.Generic.List`1[[System.String, mscorlib]], mscorlib"
_DTO = "ClassPoint2.Core.DTO.Activities.%s, ClassPoint2.Core"

# dang trong lib_slide -> (Name, ActivityType, lop DTO, activityType, anh, dem nguoc)
LOAI = {
    "mc": ("MultipleChoice", 0, "MultipleChoiceActivity", "Multiple Choice", "mc_blue_comp.png", 20),
    "poll": ("MultipleChoice", 0, "MultipleChoiceActivity", "Multiple Choice", "mc_blue.png", 20),
    "short": ("ShortAnswers", 1, "ShortAnswerActivity", "Short Answer", "sa_blue.png", 45),
    "word_cloud": ("WordCloud", 2, "WordCloudActivity", "Word Cloud", "wc_blue.png", 45),
    "draw": ("SlideDrawing", 3, "SlideDrawingActivity", "Slide Drawing", "sd_blue.png", 90),
    "upload": ("ImageUpload", 4, "ImageUploadActivity", "Image Upload", "iu_blue.png", 120),
    "fill": ("FillinBlanks", 7, "FillinBlanksActivity", "Fill in the Blanks", "fb_blue.png", 30),
}


def mo_hinh(dang, dap_an=None, so_pa=4, cho_trong=None, dem_nguoc=None):
    """JSON ACTIVITYMODEL dung thu tu khoa nhu ClassPoint ghi.
    mc: dap_an = 'B' · fill: cho_trong = [["3", "ba"], ...] (moi cho trong mot danh sach dap an chap nhan)."""
    ten, so, lop, kieu, _anh, dn = LOAI[dang]
    dn = dn if dem_nguoc is None else dem_nguoc
    quiz = dang == "mc"
    b = {"$type": _DTO % lop}
    if dang in ("mc", "poll"):
        b["mcChoices"] = {"$type": _LIST, "$values": [chr(65 + i) for i in range(so_pa)]}
        b["mcIsAllowSelectMultiple"] = False
        b["mcCorrectAnswers"] = {"$type": _LIST, "$values": [dap_an] if quiz else []}
        b["isQuizMode"] = quiz
        b["correctPoints"] = 1 if quiz else None
        b["correctSpeedBonus"] = None
        b["HasCorrectAnswers"] = quiz
    elif dang == "fill":
        b["fbNumOfBlanks"] = len(cho_trong)
        b["fbCorrectAnswers"] = {"$type": _LIST, "$values": [json.dumps(c, ensure_ascii=False, separators=(",", ":"))
                                                              for c in cho_trong]}
        b["isNamesHidden"] = False
    elif dang == "word_cloud":
        b["numOfSubmissionsAllowed"] = 3
    elif dang in ("short", "upload"):
        b["isMultipleSubmissionsAllowed"] = False
        b["isNamesHidden"] = False
        if dang == "upload":
            b["isCaptionRequired"] = False
        else:
            b["gradingInstructions"] = None
    else:                                                    # draw
        b["isNamesHidden"] = False
    b.update({"activityId": None, "activityType": kieu, "countdown": dn, "StartWithSlide": False,
              "CanMinimize": False, "CanCountDown": dn > 0})
    return {"$type": "ClassPoint2.Core.Model.Activity, ClassPoint2.Core", "Name": ten, "ActivityType": so,
            "Width": 0.0, "Height": 0.0, "Graphics": None, "ActivityBase": b,
            "IsMappedFromCp1": False, "IsQuizMode": quiz}


def _xml_the(mh):
    v = json.dumps(mh, ensure_ascii=False, separators=(",", ":"))
    v = v.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n<p:tagLst '
            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
            '<p:tag name="ACTIVITYMODEL" val="%s"/></p:tagLst>' % v).encode("utf-8")


def _ten_the_moi(pkg):
    co = {str(p.partname) for p in pkg.iter_parts()}
    n = 1
    while "/ppt/tags/cp_tag%d.xml" % n in co:
        n += 1
    return "/ppt/tags/cp_tag%d.xml" % n


def gan_nut(sl, dang, x, y, **kw):
    """Them mot nut ClassPoint vao slide sl tai (x, y) EMU. kw -> mo_hinh (dap_an, cho_trong, dem_nguoc)."""
    from lxml import etree
    anh = LOAI[dang][4]
    _p, r_anh = sl.part.get_or_add_image_part(io.BytesIO(open(os.path.join(THU_MUC, anh), "rb").read()))
    r_link = sl.part.relate_to(LINK + anh, RT.IMAGE, is_external=True)
    pkg = sl.part.package
    the = Part(PackURI(_ten_the_moi(pkg)), "application/vnd.openxmlformats-officedocument.presentationml.tags+xml",
               pkg, _xml_the(mo_hinh(dang, **kw)))
    r_the = sl.part.relate_to(the, RT.TAGS)
    ids = [int(i) for i in sl.shapes._spTree.xpath(".//p:cNvPr/@id")]
    xml = ('<p:pic xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
           'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
           'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
           '<p:nvPicPr><p:cNvPr id="%d" name="%s"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>'
           '<p:nvPr><p:custDataLst><p:tags r:id="%s"/></p:custDataLst></p:nvPr></p:nvPicPr>'
           '<p:blipFill><a:blip r:embed="%s" r:link="%s"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
           '<p:spPr><a:xfrm><a:off x="%d" y="%d"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
           '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'
           % (max(ids + [1]) + 1, TEN_NUT, r_the, r_anh, r_link, int(x), int(y), RONG, CAO))
    sl.shapes._spTree.append(etree.fromstring(xml))


def co_nut(sl):
    return any(sh.name.startswith("btnInknoe") for sh in sl.shapes)


def cho_trong_tu_notes(notes, cau_hoi=""):
    """'KỲ VỌNG: 40 (20 mèo + 20 chó)' -> [["40"]]. Chap nhan them: 'KỲ VỌNG: a | b' hoac dong 'CHẤP NHẬN: a; b'."""
    m = re.search(r"CHẤP NHẬN:\s*(.+)", notes)
    if m:
        ds = [[x.strip() for x in cho.split("|") if x.strip()] for cho in m.group(1).split(";")]
    else:
        kv = re.search(r"KỲ VỌNG:\s*(.+)", notes).group(1)
        kv = re.split(r"\s+\(|\s+—\s+|\.\s", kv)[0].strip().rstrip(".")
        ds = [[x.strip() for x in kv.split("|") if x.strip()]]
    so = max(1, len(re.findall(r"_{3,}", cau_hoi)))
    assert len(ds) == so, "Dien cho trong: %d cho ___ nhung %d dap an (%s)" % (so, len(ds), ds)
    return ds


def _de_len(sl, x, y, W):
    """Cac khung chu / hinh (tru nen rong het trang) ma nut dat o (x, y) se de len — tinh theo khung, khong theo chu."""
    ds = []
    for sh in sl.shapes:
        if sh.width is None or sh.width >= W * 0.95 or sh.name.startswith("btnInknoe"):
            continue
        co_chu = sh.has_text_frame and sh.text_frame.text.strip()
        if not co_chu and sh.shape_type != 13:
            continue
        if co_chu:                                       # khung chu: chi tinh phan chu that (uoc luong so dong)
            cao = 0
            for p in sh.text_frame.paragraphs:
                co = max([r.font.size.pt for r in p.runs if r.font.size] or [18])
                rong_chu = len(p.text) * co / 72 * 0.52 * 914400
                cao += (int(rong_chu // max(sh.width - Inches(0.2), 1)) + 1) * co / 72 * 1.3 * 914400
            cao = int(cao) + Inches(0.1)
        else:
            cao = sh.height
        if x < sh.left + sh.width and sh.left < x + RONG and y < sh.top + cao and sh.top < y + CAO:
            ds.append((sh.text_frame.text.strip()[:30] if co_chu else sh.name))
    return ds


def gan_tat_ca(prs, W, H):
    """Gan nut cho moi slide ClassPoint (lib_slide.slide_classpoint danh dau sl._dang_cp) chua co nut.
    Tra ve danh sach 'slide N: loai'."""
    da = []
    for i, sl in enumerate(prs.slides, 1):
        dang = getattr(sl, "_dang_cp", None)
        if not dang or co_nut(sl):
            continue
        x, y = getattr(sl, "_cp_nut", (int((W - RONG) / 2), H - Inches(1.3)))
        notes = sl.notes_slide.notes_text_frame.text
        kw = {}
        if dang == "mc":
            m = re.match(r"ĐÁP ÁN:\s*([A-D])", notes)
            assert m, "slide %d: trac nghiem thieu 'ĐÁP ÁN: X' trong notes" % i
            kw["dap_an"] = m.group(1)
            kw["so_pa"] = getattr(sl, "_so_pa", 4)
        elif dang == "poll":
            kw["so_pa"] = getattr(sl, "_so_pa", 4)
        elif dang == "fill":
            cau = " ".join(sh.text_frame.text for sh in sl.shapes if sh.has_text_frame)
            kw["cho_trong"] = cho_trong_tu_notes(notes, cau)
        de = _de_len(sl, x, y, W)
        assert not de, "slide %d: nut ClassPoint de len chu: %s" % (i, de)
        gan_nut(sl, dang, x, y, **kw)
        da.append("%d:%s%s" % (i, dang, ("=" + kw["dap_an"]) if "dap_an" in kw else
                                ("=" + "/".join(kw["cho_trong"][0])) if "cho_trong" in kw else ""))
    return da
