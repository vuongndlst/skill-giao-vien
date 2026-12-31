---
name: slide-ml-hoc-sinh-trung-tam
description: Soạn slide PowerPoint cho bài học Machine Learning / Tin học theo mạch học sinh làm trung tâm (Trường THCS và THPT Đinh Thiện Lý) — hook, bảng nhiệm vụ, tự học trên web, thử thách cặp đôi, chia sẻ, slide Kết quả tham khảo, chốt có animation hé lộ đáp án, ClassPoint vận dụng không trùng web/Kahoot/Canvas, ghi bài, Kahoot, dặn dò. Kèm thư viện python-pptx (lib_slide), render kiểm tra, dò trùng câu hỏi, rà soát. Dùng khi dựng hoặc sửa slide một bài ML/Tin học, hoặc khi giáo viên nói slide "đang giảng quá".
---

## Chuẩn GỌN — C++ 8, thầy duyệt 18–19/10/2026 (ưu tiên cho khoá C++ 8, nên áp dụng cho bài mới)

- **Mỗi slide một ý**, chữ hiển thị ~25 chữ, cỡ ≥ 18–20. Phút, vai, mã khung, câu hỏi gợi mở → **notes**/giáo án. `_gon()` assert độ dài từng dòng.
- **Một slide mục tiêu chung cả bài** (`muc_tieu_kud`): 3 cột **BIẾT · HIỂU · LÀM ĐƯỢC**, mỗi cột 1–2 ý ≤ 30 ký tự, + **tiến trình 5 bước** dạng mũi tên: Khởi động → Chặng 1 → Chặng 2 → Checkpoint → Kahoot (không phút). Chiếu lại đầu tiết 2, tô sáng Chặng 2.
- **Bỏ dải tiến trình ở chân slide** (`dai_tien_trinh` không vẽ gì).
- **Slide web chặng** (`web_chang`): tên chặng + ô "🎯 Mục tiêu chặng" lấy thẳng từ `objectives` của web (`muc_tieu_web`) + đường vào + "Làm lần lượt 6 tab. Gặp ✋ thì dừng".
- **Chốt kiêm ghi vở** (`chot_gon`): code trái, **tối đa 3 ý** phải, hé lộ theo cú bấm; không còn slide "Ghi vào vở" riêng.
- **Thẻ nhiệm vụ** (`nhiem_vu`): chỉ Việc cần làm · Thử với (ô "Dưới/Đúng/Trên mốc: ?" hoặc n = 0/1) · Đạt khi · màn hình mẫu.
- **Trình bày** ≤ 2 câu; dặn dò ≤ 3 dòng; **tối đa 1 meme mỗi bài** (đầu tiết 2).
- Mạch tiết: Khởi động → Web → ClassPoint (1 MC + 1 short answer dẫn dắt, TRƯỚC chốt) → Chốt → Nhóm → Trình bày → Cá nhân; tiết 2: Checkpoint thay cá nhân, Kahoot cuối.
- **Làm mẫu 3–4 slide cho thầy duyệt trước** rồi mới áp dụng cả bài; mỗi lần chỉ đổi một thứ.
- Văn phong: chạy skill **van-phong-hoc-lieu** (`kiem_van_phong.py`) trước khi giao.

# Slide ML — mạch học sinh làm trung tâm

## Mạch 7 bước của một buổi 80 phút (≈ 60 phút hoạt động)

| # | Bước | Slide | Phút |
|---|---|---|---|
| 1 | Hook — dữ liệu/tình huống thật, **chỉ ra lệnh quan sát**, không lộ số | Hook + ClassPoint 1 (dự đoán, đọc hình) | 5 |
| 2–3 | Tự học trên web + checkpoint cuối (chứng chỉ) | Bảng 4 chặng, bảng các chặng web | 22 |
| 4 | Thử thách cặp đôi (notebook cơ bản + nâng cao) | Thẻ cặp đôi | 15 |
| 5 | Chia sẻ → **Kết quả tham khảo** → chốt → ClassPoint ôn → ghi bài | 1 + 1–2 + 2 + 5 + 1 | 12 |
| 6 | Kahoot | 1 | 6 |
| 7 | Dặn dò (nộp chứng chỉ, link notebook, quiz LMS; hạn 23:59 Thứ 7) | 1 | 1 |

Thực hành nhóm dài: tiết riêng — skill `thuc-hanh-nhom-bao-cao`.

## Quy ước bắt buộc (học từ bản thầy sửa tay Bài 4)

- Bìa: `bia(prs, "MACHINE LEARNING LEVEL 1   ·  KHỐI 10", "BÀI N — …", "câu hỏi cả buổi")` —
  không tagline, tên trường **"Trường THCS và THPT Đinh Thiện Lý"** (không "&").
- **Không có số tuần.** Đánh số liên tục Bài 1 – 34 (lý thuyết, thực hành, dự án chung một dãy); thư mục `Lesson NN. English Name`, `Lesson NN_Thực hành. …`, `Lesson 32-34_Dự án. …`. Đường dẫn Canvas: "Canvas → Bài N → …". `lib_slide.thu_muc(so)` tìm thư mục theo số.
- **Animation hé lộ** chỉ ở slide chia sẻ / kết quả tham khảo / chốt: câu hỏi hiện sẵn, đáp án
  hiện theo cú bấm. Dùng:
  ```python
  n0 = moc(sl); bang(...) / hai_cot(...); o = moi(sl, n0)       # lấy các khung chữ vừa vẽ
  hien_khi_bam(sl, [[o[4]], [o[5]]], "fade")                     # mỗi phần tử = 1 cú bấm
  ```
  Kiểm bằng PowerPoint COM: `Slide.TimeLine.MainSequence` (Fade = 10, Appear = 1).
- **Kết quả tham khảo** (1–2 slide) sau phần chia sẻ: bảng/biểu đồ tính từ dữ liệu thật của
  bài + nhận xét **khách quan** (con số, cỡ nhóm, mốc so sánh, "liên quan ≠ gây ra"), hé lộ
  từng ý.
- ClassPoint ≥ 6 câu/buổi (1 dự đoán ở hook + 5 ôn), ≥ 2 câu đọc hình, đáp án ≥ 3 chữ cái,
  không 3 câu liền cùng đáp án. Đáp án + giải thích từng nhiễu ở **notes** dạng
  `ĐÁP ÁN: X — …`; không slide đáp án riêng.
- ClassPoint ôn = **vận dụng bối cảnh mới** (lương, thể thao, thời tiết, hình minh hoạ mới…),
  không chép câu web/Kahoot/Canvas. Chạy `do_trung.py "<thu muc bai>"` → phải 0 trùng.
- Mật độ: tiêu đề ≤ 46 ký tự, ≤ 560 ký tự/slide (trừ mục tiêu, bảng), notes mọi slide.
- Mọi con số đọc từ `so_lieu.json` / tính từ CSV. Dữ liệu mô phỏng ghi rõ "mô phỏng".
- **Sửa tay file .pptx thì phải đưa sửa đổi vào `build_slide.py`** (sao lưu bản gốc trước khi
  chạy lại), hoặc ghi cảnh báo "ĐỪNG CHẠY LẠI" trong README.

## Công cụ (scripts/)

| File | Việc |
|---|---|
| `lib_slide.py` | `bia`, `slide`, `slide_classpoint`, `hai_cot`, `ba_cot`, `bang`, `luong`, `dai`, `the`, `the_thoi_gian`, `H_`, `code_box`, `danh_sach_so`, `moc`/`moi`/`hien_khi_bam`, `ket_thuc` (lưu + tự kiểm quy ước) |
| `lib_render.py` | render PowerPoint → ảnh ghép để xem: `python lib_render.py "<pptx>" 10` |
| `do_trung.py` | dò trùng câu hỏi giữa web / ClassPoint / Kahoot / Canvas |
| `lib_quiz.py` | quiz Canvas (một đáp án, nhiều đáp án `[*]`, câu số `= x +- e`, phản hồi `...`) + Kahoot |
| `ra_soat_v2.py` | rà soát cả chương trình (file, slide, quiz, hình, notebook, web, trùng câu) |
| `lib_hinh.py` | vẽ hình matplotlib theo bảng màu trường |

Ví dụ đầy đủ: `references/vi_du_build_slide_bai04.py`.

## Quy trình

1. Viết `build_slide.py` theo mạch trên → chạy (`ket_thuc` tự báo lỗi quy ước).
2. `xem_slide.py` (LibreOffice, không đụng PowerPoint thầy đang mở) → xem ảnh ghép, sửa chữ tràn / hình đè.
3. Kiểm animation qua COM; `do_trung.py` = 0; `ra_soat_v2.py` OK.

## Hình và số liệu: CHỤP TỪ NOTEBOOK CHẠY THẬT (quy ước từ 27/09/2026)

Không vẽ “bản dựng” trong script build. Mỗi buổi có `_Scripts/hinh_notebook.py` là **nguồn** của notebook
`Colab/BaiNN_HinhVaSoLieu.ipynb`: chia ô ở dòng `# ====` / `# ---- `, mỗi hình in `HINH: <tên>` trước khi hiện,
số liệu in `SO_LIEU:{json}`. Chạy:

```bash
python _Chung/chay_hinh.py "Lesson NN. …"
```

→ tạo notebook, chạy thật bằng nbclient (kernel `python3`, hoặc `py_gradio` nếu có gradio), lưu kết quả,
trích hình vào `Assets/<tên>.png` và số liệu vào `_Scripts/so_lieu.json`. Web, slide, notebook cặp,
quiz CHỈ đọc từ đó. `chay_thu` chạy thật bản DapAn/ThamKhao và ghi kết quả vào file.
Có thể thêm chú thích, mũi tên lên hình — nhưng hình, biểu đồ, kết quả phải là đầu ra notebook thật.

## Thư viện slide lặp lại: `scripts/lib_mach.py`

Các slide giống nhau giữa mọi bài theo mạch mới đã gom thành hàm (khuôn Bài 4 bản 2, có sẵn sửa tay của thầy):
`bia_mach` · `muc_tieu_mach(biet, hieu, lam)` · `bon_chang(bai)` · `web_mach(5 chặng, ghi chú)` ·
`cap_doi(co_ban, nang_cao, ghi chú)` · `chia_se(2 câu hỏi)` · `ket_qua(so, ve_trai, nhan_xet, ghi chú)` (hé lộ từng ý) ·
`ghi_bai(4 dòng, câu chốt)` · `kahoot(file, bài sau)` · `dan_do(bai)`.
Mỗi bài chỉ còn tự viết: hook, ClassPoint 1 (đọc hình, dự đoán), hai slide chốt (dùng `moc/moi/hien_khi_bam`), ClassPoint 2–6 bối cảnh mới.
Ví dụ đầy đủ: `Lesson v2/Lesson 07 … 11/_Scripts/build_slide.py`.

## Giao diện DATA LAB (thầy duyệt 27/09/2026 — thí điểm Bài 1–4)

- Màu lấy từ `scripts/bang_mau.py` (navy #0F172A, xanh #2563EB, teal #0D9488, amber #F59E0B); font **Be Vietnam Pro**
  (file ở `_Tools/fonts/`, cài cho người dùng; máy trình chiếu cũng phải cài). Biểu đồ: `lib_hinh.dat_kieu()` — cùng bảng
  màu, phông dự phòng DejaVu Sans (mũi tên) và Consolas (code có dấu).
- **Icon thay nhãn chữ:** `slide(prs, "Tiêu đề", icon_khoa="chot")` — icon Tabler (MIT) trước tiêu đề. Ý nghĩa cố định ở
  `lib_icon.Y_NGHIA`; nhãn cũ `nhan_chip="TỔNG KẾT"` tự đổi sang icon qua `lib_icon.NHAN`. Slide Tiến trình có chú giải icon.
- Heading "Mục tiêu bài học", "Tiến trình" — không nhãn nhỏ. Ghi bài có hình: `ghi_bai(..., minh_hoa=["Hinh A", "Hinh B"])`.
- **ClassPoint đa dạng:** `slide_classpoint(..., dang="word_cloud|short|fill|draw|upload|poll|mc", huong_dan="...")`;
  dạng khác trắc nghiệm dùng `them_notes_cp(sl, ky_vong, giai_thich)` (notes bắt đầu "CLASSPOINT · …"). Mỗi bài ≥ 2 dạng
  khác trắc nghiệm; câu đọc hình ghi "ĐỌC HÌNH" trong notes.
- Bài không có notebook (Bài 1–2): `bon_chang(prs, bai, cap_tren="web")`, `cap_doi(..., cap_tren="web")`,
  `dan_do(..., co_notebook=False)`.
- Hình không mang ghi chú cho giáo viên ("đầu ra ô 6", "máy của thầy") — ghi chú đưa vào teacher notes.
- `ket_thuc` tự sao lưu file bị sửa tay vào `_Backup/Sửa tay/` và dừng nếu file đang mở trong PowerPoint.
- **Nút ClassPoint thầy gắn** (hình `btnInknoe*` + thẻ `ACTIVITYMODEL`: loại câu, đáp án, thời gian) được
  `_giu_nut_classpoint` chép sang deck mới khi câu hỏi không đổi (trắc nghiệm: đáp án cũng phải khớp); câu đã đổi thì
  nút bị bỏ và in cảnh báo để thầy gắn lại. So bản sửa tay với bản script: `python scripts/so_sua_tay.py <sao lưu> <hiện
  tại>`. Mở deck bằng PowerPoint + OneDrive cũng làm đổi mã băm (thêm customXml) — xem `so_sua_tay` trước khi kết luận
  thầy đã sửa.
- Slide Tiến trình ghi "Canvas → Bài học trên web", "Canvas → Notebook cặp đôi" (thầy bỏ "Bài N →", 27/09).
  Thẻ cặp đôi: "Cơ bản — mọi cặp" | "Nâng cao — nếu xong sớm" (thầy sửa Bài 5).
- **NÚT CLASSPOINT TỰ GẮN (28/09/2026)** — `scripts/lib_classpoint.py`, gọi trong `ket_thuc` sau khi giữ nút cũ: mọi slide
  `slide_classpoint` chưa có nút được gắn nút đúng loại, JSON giống từng byte nút thầy gắn ở Bài 5 (Trắc nghiệm 20 s quiz
  1 điểm, đáp án từ `ĐÁP ÁN: X`; Trả lời ngắn 45 s; Vẽ 90 s; Điền chỗ trống 30 s, đáp án từ KỲ VỌNG hoặc
  `them_notes_cp(..., chap_nhan=[...])`; Word Cloud 45 s; Tải ảnh 120 s). Vị trí theo chỗ thầy đặt; nút đè chữ → dừng;
  còn slide ClassPoint không nút → `ket_thuc` báo lỗi. Chi tiết: skill `soan-giang-khoa-hoc`, `classpoint-va-canvas.md`.
- Tên khoá, khối, trường trên bìa đọc từ `khoa_hoc.json` (`scripts/khoa_hoc.py`) — dùng lại cho khoá khác.
- Mỗi bài lý thuyết: ≥ 3 dạng ClassPoint khác trắc nghiệm; câu Vẽ trên slide dùng hình **trống** riêng (không lộ đáp
  án), lib tự đặt hình to cả bề ngang; ghi "ĐỌC HÌNH" trong notes để được tính câu đọc hình.
