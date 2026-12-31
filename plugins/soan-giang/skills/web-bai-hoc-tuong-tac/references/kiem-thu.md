# Kiểm thử một bài web trước khi đăng

Chạy máy chủ tĩnh: `python -m http.server 8765 --directory _Web`, mở `/baiNN/`.

1. **Toàn vẹn đáp án:** trong console, với mỗi câu (checkpoint + ngân hàng) thử mọi phương án /
   hoán vị / tổ hợp → đúng **một** tổ hợp khớp `q.h`. (Đoạn `__giai` trong phiên dựng Bài 4.)
2. **Checkpoint chặng:** trả lời sai → lần 1 hiện "Gợi ý:", lần 2 hiện lời giải; đúng hết → nút
   sang chặng mở.
3. **Lưu tiến độ:** chọn đáp án → tải lại trang → đáp án còn nguyên; vị trí cuộn còn nguyên.
4. **Kéo thả:** kéo thẻ bằng chuột (và cảm ứng trên điện thoại) → thứ tự đổi; nút ↑ ↓ vẫn chạy.
5. **Checkpoint cuối:** đề đúng cơ cấu; trượt → hiện lời giải + "Làm lại với đề mới"; đạt →
   chứng chỉ PNG (tên trường, bài, họ tên, lớp, điểm, mã, ngày), tải được; tải lại trang vẫn thấy
   chứng chỉ và lịch sử.
6. **Mã chứng chỉ:** mã trên PNG khớp `kiem-tra.html` và `lib_web.ma_xac_nhan()`.
7. **Ảnh nguồn ngoài:** mọi `figure img` có `naturalWidth > 0` (nhúng thẳng hoặc dự phòng).
8. **Mobile 375 px:** `scrollWidth == clientWidth` (không tràn ngang).
9. **Console:** không lỗi.
