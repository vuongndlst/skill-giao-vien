# Quy trình dựng MỘT bài (theo thứ tự, mỗi bước có kiểm tra)

Thư mục bài: `<gốc>/NN. Module/Lesson NN. Tên/` gồm `_Scripts/` (nguồn), `Assets/` (hình), `Colab/` (notebook, dữ liệu).
Mọi sản phẩm sinh từ script — **không sửa tay file đầu ra** (nếu thầy sửa tay: xem mục Sửa tay ở cuối).
Mẫu đầy đủ để chép: `mau_bai/ly_thuyet_Bai29/_Scripts/`, `mau_bai/thuc_hanh_Bai23/_Scripts/`.

## 0. Trước khi viết

- Câu hỏi cả buổi (một câu, học sinh trả lời được cuối giờ) + 3 mục tiêu Biết / Hiểu / Làm được.
- Dữ liệu: thật (ghi nguồn + giấy phép) hoặc mô phỏng (ghi rõ "mô phỏng"). Dữ liệu dùng chung cả khoá đặt ở
  `_Tools/_Web/du-lieu/` để notebook đọc thẳng từ web (`KHOA["web"] + "du-lieu/…"`).
- Kiến thức kiểm từ nguồn uy tín, hợp lứa tuổi; ghi vào `build_readme.py` (lib_nguon).

## 1. Hình và số liệu — `hinh_notebook.py` → `chay_hinh.py`

```
python _Tools/_Chung/chay_hinh.py "<thư mục bài>"
```
- `hinh_notebook.py` chia ô bằng dòng `# ====` / `# ---- `; mỗi hình in `HINH: <Tên hình>` rồi hiện; số liệu in
  `SO_LIEU:{json}`. Script tạo `Colab/BaiNN_HinhVaSoLieu.ipynb`, chạy bằng nbclient, trích `Assets/<Tên>.png` +
  `_Scripts/so_lieu.json`.
- Số thập phân kiểu Việt (dấu phẩy) trên hình; hình **không** mang ghi chú cho giáo viên ("đầu ra ô 6", "máy của thầy").
- Câu ClassPoint dạng Vẽ cần hình **trống** riêng (vd "Truc diem de ve") để không lộ đáp án.

## 2. Web — `build_web.py` (skill `web-bai-hoc-tuong-tac`)

- 5 chặng × ≈ 4 phút; mỗi chặng: định nghĩa, ví dụ dạng bảng, hình + chú giải, (video đã xác minh oEmbed), tự thử,
  checkpoint có `goi_y` 2 mức. Ít nhất một **khối tương tác** (`c.tuong_tac(...)`) với số tính sẵn từ notebook.
- Ngân hàng checkpoint cuối ≥ 2 × số câu rút mỗi dạng (mc 8, ma 4, sx 2, dd 4, ds 2 cho đề 10 câu); phương án dài tương
  đương (chênh ≤ 30 ký tự, đáp án đúng dài hơn nhiễu ≤ 10).
- Kiểm: `python _Tools/_Chung/xem_tt.py baiNN` (chụp mọi khối tương tác, chạy qua PowerShell).

## 3. Slide — `build_slide.py` (skill `slide-ml-hoc-sinh-trung-tam`)

Thứ tự bằng `lib_mach`: `bia_mach` · hook (tự viết, chỉ ra lệnh quan sát) · CP1 dự đoán đọc hình · `muc_tieu_mach` ·
`bon_chang` · `web_mach` · `cap_doi` · `chia_se` · `ket_qua` ×1–2 · chốt ×2 (`moc/moi/hien_khi_bam`) · CP2–6 bối cảnh
mới · `ghi_bai(..., minh_hoa=[2 hình])` · `kahoot` · `dan_do`. Cuối: `ket_thuc(prs, "Slide_…_BaiNN.pptx")`.
- `slide_classpoint(prs, so, cau, phuong_an | dang=..., anh=..., huong_dan=...)`; trắc nghiệm: notes `ĐÁP ÁN: X — …`;
  dạng khác: `them_notes_cp(sl, ky_vong, giai_thich, chap_nhan=[...])` (Điền chỗ trống: `chap_nhan` = các cách viết đúng).
- `ket_thuc` tự: sao lưu bản sửa tay, giữ nút ClassPoint thầy đã gắn, **gắn nút cho câu chưa có**, kiểm quy ước
  (notes, số câu, đọc hình, 3 đáp án liền, mật độ chữ, "em"). Lỗi → dừng, không ghi.
- Xem: `python _Tools/_Chung/xem_slide.py "<pptx>" 4` (LibreOffice). Dò trùng: `python _Tools/_Chung/do_trung.py "<bài>"`.

## 4. Notebook cặp đôi — `build_notebook.py` (skill `notebook-thu-thach-cap-doi`)

- `SoTay(so, tieu_de, cau_hoi, du_lieu={...}, loai="khong", cap=True)`; `mo_dau(gioi_thieu, bang_phan)` — bảng
  "Phần | Con làm gì" (0 · 1 Cơ bản · 2 Cơ bản · 3 Nâng cao · Cuối) là nguồn cho file Canvas.
- Mỗi phần: `phan` → `the_nhiem_vu` (mục tiêu, bước, gợi ý lệnh, đạt khi) → code → `vi_sao` → `hoi_gemini` →
  `tra_loi` (câu a, b) → `chi_dap_an`. Đầu: `quy_tac_gemini()`; cuối: Ba câu chia sẻ, `nhat_ky_ai()`, `ket(...)`.
- `tao_hai_ban(nb, noi_dung, BAI, "BaiNN_ThuThachCap")` + `chay_thu(ban["DapAn"])` — bản đáp án phải chạy 0 lỗi.

## 5. Thực hành nhóm (tiết riêng) — skill `thuc-hanh-nhom-bao-cao`

`lib_thuc_hanh`: `SoTayTH` 6 bước (Khám phá → Làm sạch → EDA → Model/Kết luận → Đánh giá → Nhật ký AI) + Mở rộng;
slide: bìa, tiến trình 80', vai trò, AI và nộp, rubric 10 điểm, báo cáo 5', kết quả tham khảo (chỉ chiếu sau báo cáo).

## 6. Quiz — `build_quiz.py`

`lib_quiz.viet_quiz` (Canvas: một / nhiều đáp án, câu số, phản hồi) + `viet_kahoot` (xlsx). Câu **không trùng**
web, ClassPoint (do_trung). Độ dài phương án: chênh ≤ 22, đáp án đúng dài hơn nhiễu dài nhất ≤ 8.

## 7. README + Canvas + rà soát

```
python build_readme.py                                   # nguồn hình (hình mới phải khai nguồn), cách dạy
python _Tools/_Chung/canvas_hoat_dong.py NN              # Word đăng Canvas hoạt động cặp/nhóm
python _Tools/_Chung/ra_soat_v2.py                       # TONG SO LOI: 0
python _Tools/_Chung/dang_web.py "Bai NN ..."            # đăng web (sau mỗi module)
```

## Sửa tay

`ket_thuc` / `canvas_hoat_dong` thấy file khác mã băm lần ghi trước → sao lưu vào `<gốc>/_Backup/Sửa tay/<bài>/`.
So: `python _Tools/_Chung/so_sua_tay.py "<sao lưu>" "<hiện tại>"` (chữ, vị trí, notes, nút ClassPoint). Mở bằng PowerPoint
qua OneDrive cũng đổi mã băm (customXml) — so trước khi kết luận thầy đã sửa. Đưa sửa đổi vào script / thư viện rồi mới
dựng lại. File đang mở trong PowerPoint → script dừng, không ghi đè.
