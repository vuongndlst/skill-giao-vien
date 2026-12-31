---
name: thuc-hanh-nhom-bao-cao
description: Thiết kế buổi thực hành nhóm dự án dữ liệu/Machine Learning cho học sinh phổ thông — dự án lấy từ Science Buddies/Kaggle kèm dataset, quy trình bắt buộc khám phá → làm sạch → EDA → model → đánh giá → nhật ký AI, vai trò nhóm, quy định dùng AI, rubric 10 điểm, báo cáo 5 phút trên Canva (nộp link Canva + link Colab); kèm template báo cáo PowerPoint, báo cáo mẫu làm đầy đủ, template notebook và notebook mẫu. Dùng khi soạn tiết thực hành nhóm, phiếu dự án, rubric chấm báo cáo, hoặc mẫu trình bày kết quả phân tích dữ liệu.
---

# Thực hành nhóm và báo cáo

Khung chuẩn đầy đủ: `references/KHUNG_THUC_HANH.md` (hai hình thức, tiến trình 80 phút, 6 bước,
vai trò, AI, nộp bài, rubric, nhận xét khách quan).

## File mẫu (assets/)

| File | Dùng để |
|---|---|
| `Template_BaoCao_ThucHanh.pptx` | 8 phần (mỗi phần 1–2 slide, **số slide tuỳ dự án**) + slide hướng dẫn + slide rubric. Học sinh nhập vào Canva |
| `BaoCao_Mau_ThucHanh.pptx` | Báo cáo hoàn chỉnh trên dữ liệu mô phỏng: KNN 94,4% so với mốc 54,2%, chỉ ra đúng chỗ model sai, nêu hạn chế |
| `Template_Notebook_ThucHanh.ipynb` | Khung notebook 6 bước, mỗi bước kết thúc bằng "Nhận xét của nhóm" |
| `Notebook_Mau_ThucHanh.ipynb` | Notebook đi kèm báo cáo mẫu, chạy 0 lỗi |

`scripts/build_mau.py` sinh lại toàn bộ (cần `lib_slide`, `lib_hinh`, `lib_notebook` từ các skill
slide/notebook trong cùng `_Chung/`).

## Soạn một buổi thực hành

1. Chọn dự án vừa sức (Science Buddies AI, Kaggle, `sklearn.datasets`) — **tải thử dataset**,
   đếm dòng/cột, ghi link. Trang có chống bot thì không vượt; hỏi giáo viên file gốc.
2. Viết trang nhiệm vụ (web hoặc notebook): bối cảnh 3 dòng, câu hỏi dự án, link video/trang
   gốc, dataset + mô tả cột, 6 bước bắt buộc, phần mở rộng, vai trò, quy định AI, nộp bài.
3. Chuẩn bị **kết quả tham khảo** của chính dự án (số liệu, 2 biểu đồ, nhận xét khách quan) để
   giáo viên đối chiếu sau khi các nhóm báo cáo.
4. Chấm bằng rubric 10 điểm (quy trình dữ liệu 3 · model và đánh giá 2,5 · trình bày 2 · hiểu và
   vấn đáp 1,5 · hợp tác và nhật ký AI 1). Buổi chưa có model: tiêu chí 2 → "Kết luận từ dữ liệu". Buổi gom nhóm (K-Means, không nhãn): truyền `co_model="gom_nhom"` → tiêu chí 2 "Gom nhóm và diễn giải", bước 4 "Gom nhóm".

## Dựng một buổi bằng script (`scripts/lib_thuc_hanh.py`)

Thư mục buổi: `Lesson v2/Lesson NN_Thực hành. <Tên>/` (NN = 10, 13, 16, 18, 22, 26) với `_Scripts/ma_tham_khao.py` (code tham khảo viết MỘT
lần, dạng chuỗi) → `hinh_notebook.py` exec chuỗi đó; `python _Chung/chay_hinh.py "<thư mục>"` chạy thật notebook hình, trích hình + `so_lieu.json` →
`build_notebook.py` (`SoTayTH`, `tao_hai_ban_th` → `Colab/BaiNN_..._Nhom.ipynb` và `_ThamKhao.ipynb`,
bản tham khảo phải `chay_thu` 0 lỗi) → `build_slide.py` → `build_readme.py` (`kieu="thuc_hanh"`).

Slide (16–17, `ket_thuc(..., kieu="thuc_hanh")`, cần ≥ 2 ClassPoint bối cảnh mới):
`bia_th` · đoán trước (tự viết) · CP1 · `du_an` · dữ liệu (tự viết) · `sau_buoc(viec, co_model)` ·
`vai_tro` · `tien_trinh` · `ai_va_nop` · `rubric_th(co_model)` · `bao_cao` · `ket_qua_th` ×2–3
(chỉ chiếu SAU khi các nhóm báo cáo) · CP2 · `ghi_bai` · `dan_do_th`.

Dữ liệu tải từ ngoài: kiểm tra giấy phép, đặt bản sao + README ghi công ở `_Web/du-lieu/` để
Colab đọc thẳng. Ví dụ đã làm: Bài 10 (khảo sát ODbL, chưa có model), Bài 13 (sklearn, KNN), Bài 22 (Water Potability CC0 — dữ liệu kém, dạy từ chối model), Bài 26 (Spotify TidyTuesday CC0, K-Means, `co_model="gom_nhom"`).
**Không render slide bằng `lib_render.py` khi giáo viên đang mở PowerPoint** — script đó tắt
cưỡng bức PowerPoint; dùng LibreOffice (`soffice --headless --convert-to pdf`) thay thế.

## Nhận xét khách quan, khoa học (dạy cho học sinh)

Mỗi nhận xét có con số và cỡ nhóm · chỉ nói "liên quan", không nói "gây ra" · luôn so với mốc
(đoán bừa / luôn đoán nhãn nhiều nhất / cả khối) · nêu hạn chế của dữ liệu.
