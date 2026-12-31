# Nút ClassPoint tự gắn + file Word đăng Canvas

## Nút ClassPoint (`_Tools/_Chung/lib_classpoint.py`, gọi trong `lib_slide.ket_thuc`)

Học từ các nút thầy gắn tay ở Bài 5 (27/09/2026). Một nút = hình tên `btnInknoeActivityCp2` (2,43 × 0,64 in; ảnh nút
nhúng + liên kết tới `C:\Program Files\Inknoe ClassPoint 2\Images\*.png`) + thẻ `ACTIVITYMODEL` (JSON). JSON sinh ra
**giống từng byte** nút thầy gắn (đã so).

| `dang` (lib_slide) | ClassPoint | Đếm ngược | Cấu hình |
|---|---|---|---|
| `mc` | MultipleChoice (ảnh mc_blue_comp) | 20 s | quiz mode, 1 điểm, đáp án từ notes `ĐÁP ÁN: X`, số phương án theo slide |
| `short` | ShortAnswers | 45 s | 1 lần gửi, hiện tên |
| `fill` | FillinBlanks | 30 s | mỗi chỗ `___` một danh sách đáp án chấp nhận: KỲ VỌNG (phần trước ngoặc) hoặc `chap_nhan=[...]` |
| `draw` | SlideDrawing | 90 s | — |
| `word_cloud` | WordCloud | 45 s | tối đa 3 lần gửi (lấy từ deck ví dụ của ClassPoint) |
| `upload` | ImageUpload | 120 s | không bắt buộc chú thích |
| `poll` | MultipleChoice không đáp án | 20 s | không chấm |

**Vị trí (theo chỗ thầy đặt):** có hình bên phải → giữa, ngay dưới hình; Vẽ trên slide → góc phải trên (câu hỏi thu hẹp
còn 8,7 in để chừa chỗ); trắc nghiệm rộng → giữa, ngay dưới 4 phương án; dạng khác → giữa, y = 5,91 in; có dòng ghi chú
chân slide → góc phải dưới. `gan_tat_ca` **dừng** nếu nút đè lên chữ.

**Giữ nút thầy chỉnh:** `_giu_nut_classpoint` chép nút đang có trong deck cũ sang deck mới khi câu hỏi giữ nguyên (trắc
nghiệm: đáp án cũng phải khớp) — thầy đổi thời gian, vị trí thì dựng lại vẫn giữ. Câu hỏi đổi chữ → nút cũ bỏ, nút mới tự
gắn theo cấu hình mặc định. `ket_thuc` báo lỗi nếu còn slide ClassPoint chưa có nút.

Kiểm nhanh mọi nút: đọc thẻ `ACTIVITYMODEL` của từng hình `btnInknoe*` (xem `so_sua_tay.nut_classpoint`).

## File Word đăng Canvas (`_Tools/_Chung/canvas_hoat_dong.py`)

Thầy cần một file đăng Canvas cho hoạt động cặp/nhóm của **từng bài**, ngắn, chỉ nội dung đăng (không markdown).
Nội dung **đọc thẳng từ notebook học sinh**, nên luôn khớp notebook.

```
python _Tools/_Chung/canvas_hoat_dong.py          # mọi bài
python _Tools/_Chung/canvas_hoat_dong.py 5 11     # chỉ Bài 5, 11
```

- Bài lý thuyết → `Canvas_HoatDongCap_BaiNN.docx`: "Làm theo cặp (2 bạn). Một bạn tải notebook … về, upload lên Google
  Colab và share cho bạn cùng cặp (Người chỉnh sửa)… 2 bạn thực hiện các yêu cầu sau": Bắt đầu (phần 0) → Yêu cầu 1, 2
  (tên phần Cơ bản + các bước tự làm trong thẻ nhiệm vụ, bỏ bước "Chạy ô…", + "Trả lời … ở Ô trả lời") → Yêu cầu 3 (Ba
  câu chia sẻ, Nhật ký AI) → Nâng cao — nếu xong sớm → cách làm cặp → **Quy tắc đặt tên** `BaiNN_Lop_HoTenBan1_HoTenBan2`
  → **Nộp bài**: share link notebook (Viewer) và nộp link lên Canvas, mỗi bạn đều nộp → Hạn nộp.
- Thực hành → `Canvas_HoatDongNhom_BaiNN.docx`: nhóm 4 bạn; Yêu cầu = từng Bước + mục tiêu; Nhật ký AI + bảng vai trò;
  slide Canva theo template; Mở rộng; đặt tên `BaiNN_Lop_NhomX`; nộp link notebook + link Canva, mỗi nhóm một lần.
- Dự án nhiều buổi → mỗi buổi một file (bước lấy theo "(buổi N)" trong tiêu đề bước; việc riêng từng buổi ở `DU_AN`).
- Hạn nộp lấy từ `khoa_hoc.json` (`han_nop`). Bài không có notebook cặp/nhóm → bỏ qua (báo ra màn hình).
- Thầy sửa tay file Word → được sao lưu vào `_Backup/Sửa tay/` trước khi ghi đè; đưa sửa đổi vào script.
- Notebook khoá mới phải giữ khuôn: bảng "Phần | Con làm gì" ở ô đầu, tiêu đề `# PHẦN N — Tên (x phút)`, thẻ
  "📋 Nhiệm vụ" đánh số, ô "Ô TRẢ LỜI CỦA CON — Phần N" (lib_notebook tự làm đúng khuôn này).
