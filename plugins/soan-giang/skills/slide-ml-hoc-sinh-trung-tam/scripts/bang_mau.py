# -*- coding: utf-8 -*-
"""BANG MAU — nguon duy nhat cho web, slide, bieu do. Chon chu de bang khoa_hoc.json: "chu_de": "data_lab" | "cpp" | "deep_lab".

DATA LAB (thay duyet 27/09/2026, khoa ML): navy lam chu/tieu de, xanh duong la mau chinh, teal phu, amber nhan manh,
do chi cho sai/loi. Bieu do: cap Pass/Fail = xanh duong/amber (an toan cho nguoi mu mau do-xanh la).
CPP "CODE EDITOR" (khoa C++ khoi 8, 28/09/2026): nen bia/slide cau hoi toi nhu trinh soan code, xanh C++ (#00599C, mau
logo C++ chuan) la mau chinh, xanh la terminal thay teal, cam (mau chuoi ky tu trong trinh soan code) nhan manh, tim
cho tu khoa. Ten bien giu nguyen giua cac chu de de moi thu vien dung chung."""
from khoa_hoc import K as _K

CHU_DE = {
    "data_lab": dict(
        NAVY="#0F172A", NAVY_2="#1E293B", XANH_DAM="#1E3A8A", XANH_CHINH="#1D4ED8", XANH="#2563EB",
        XANH_MO="#93C5FD", XANH_NHAT="#DBEAFE", XANH_RAT_NHAT="#EFF6FF", SANG="#60A5FA",
        TEAL="#0D9488", TEAL_NHAT="#CCFBF1", TEAL_SANG="#5EEAD4",
        AMBER="#F59E0B", AMBER_DAM="#B45309", AMBER_NHAT="#FEF3C7", TIM="#7C3AED",
        DO="#DC2626", DO_NHAT="#FEE2E2", XAM="#64748B", XAM_NHAT="#94A3B8", VIEN="#E2E8F0", NEN="#F8FAFC",
        CHU_PHU="#475569", VANG_WEB="#D97706", NEN_NHAT_WEB="#F1F5F9"),
    "cpp": dict(
        NAVY="#0B1526", NAVY_2="#16233A", XANH_DAM="#004482", XANH_CHINH="#00599C", XANH="#0A74C4",
        XANH_MO="#8CC4EC", XANH_NHAT="#D6EAF8", XANH_RAT_NHAT="#EEF6FC", SANG="#5AB0F0",
        TEAL="#15803D", TEAL_NHAT="#DCFCE7", TEAL_SANG="#4ADE80",
        AMBER="#EA580C", AMBER_DAM="#C2410C", AMBER_NHAT="#FFEDD5", TIM="#7C3AED",
        DO="#DC2626", DO_NHAT="#FEE2E2", XAM="#5B6B7F", XAM_NHAT="#94A3B8", VIEN="#DCE4EE", NEN="#F5F8FB",
        CHU_PHU="#44546A", VANG_WEB="#C2410C", NEN_NHAT_WEB="#EEF3F8"),
    # DEEP LAB (khoa Deep Learning khoi 11, 11/10/2026): indigo dam lam chu/tieu de, indigo la mau chinh, cyan thay
    # teal (diem nhan "phat sang"), tim cho y phu; giu cap xanh/amber cho bieu do Pass/Fail (an toan mu mau).
    "deep_lab": dict(
        NAVY="#1E1B4B", NAVY_2="#312E81", XANH_DAM="#3730A3", XANH_CHINH="#4F46E5", XANH="#6366F1",
        XANH_MO="#A5B4FC", XANH_NHAT="#E0E7FF", XANH_RAT_NHAT="#EEF2FF", SANG="#818CF8",
        TEAL="#0891B2", TEAL_NHAT="#CFFAFE", TEAL_SANG="#22D3EE",
        AMBER="#F59E0B", AMBER_DAM="#B45309", AMBER_NHAT="#FEF3C7", TIM="#9333EA",
        DO="#DC2626", DO_NHAT="#FEE2E2", XAM="#64748B", XAM_NHAT="#94A3B8", VIEN="#E2E8F0", NEN="#F8FAFC",
        CHU_PHU="#475569", VANG_WEB="#D97706", NEN_NHAT_WEB="#EEF2FF"),
}
TEN_CHU_DE = _K.get("chu_de", "data_lab")
globals().update(CHU_DE[TEN_CHU_DE])
TRANG = "#FFFFFF"
FONT = "Be Vietnam Pro"
FONT_CODE_WEB = "JetBrains Mono"
FONT_CODE_SLIDE = "Consolas"


def css_bien():
    """:root cho web — lib_web ghi ra _Web/assets/chu_de.css (nap sau style.css)."""
    return (":root {\n  --xanh: %s;\n  --xanh-chinh: %s;\n  --xanh-tuoi: %s;\n  --xanh-nhat: %s;\n  --xanh-rat-nhat: %s;\n"
            "  --teal: %s;\n  --vang: %s;\n  --vang-nhat: %s;\n  --do: %s;\n  --do-nhat: %s;\n  --chu: %s;\n"
            "  --chu-phu: %s;\n  --vien: %s;\n  --nen: %s;\n}\n"
            % (NAVY, XANH_CHINH, XANH, XANH_NHAT, NEN_NHAT_WEB, TEAL, VANG_WEB, AMBER_NHAT, DO, DO_NHAT, NAVY,
               CHU_PHU, VIEN, NEN))


# Doi mau cu (xanh la LSTS) -> Data Lab, dung khi chuyen file cu
DOI = {"#146B3A": NAVY, "#1E7B45": XANH_CHINH, "#2FA35B": XANH, "#21A366": XANH, "#E1F1E8": XANH_NHAT,
       "#E8F5EE": XANH_NHAT, "#F3FAF6": "#F1F5F9", "#F4FBF7": NEN, "#178B8B": TEAL, "#C8A02C": "#D97706",
       "#FBF3DC": AMBER_NHAT, "#C0392B": DO, "#FBE3E0": DO_NHAT, "#1F2A33": NAVY, "#55636E": "#475569",
       "#6B7780": XAM, "#DDE3E7": VIEN, "#E3E8EC": VIEN, "#F6F8F7": NEN, "#7FD9A6": "#60A5FA",
       "#F4FBF6": "#F0F9FF", "#9DB5A7": XAM_NHAT, "#EFDFAE": "#FDE68A", "#8A6A10": "#92400E",
       "#C9E6E6": TEAL_NHAT, "#EEF7F7": "#F0FDFA", "#2B6A94": XANH_CHINH, "#F2F7FB": XANH_RAT_NHAT,
       "#D6E4EE": "#BFDBFE", "#FFF7F6": "#FEF2F2", "#A8D5BC": XANH_MO, "#8FC4A8": XAM_NHAT,
       "#9FC3AE": XANH_MO, "#E8F5EE": XANH_NHAT}
