# Đưa gói lên Canvas

Trước khi nhập: đối chiếu **tên khóa** với giáo viên. Khóa đang có học sinh vẫn nhập được vì mọi mục ở trạng thái chưa công bố.

## Cách 1: mã truy cập (tự động hoàn toàn)

Giáo viên tự làm một lần:

1. Canvas > Account > Settings > New Access Token. Đặt tên, chọn ngày hết hạn, bấm Generate.
2. Chép mã, dán vào file `~/.dong-bo-bai-day/canvas_token.txt`, lưu lại.

Không dán mã vào khung chat, không đưa lên GitHub. Lộ mã thì xóa ngay trong Settings.

```
python "S/scripts/len_canvas.py" --kiem-tra <link_khoa>
python "S/scripts/len_canvas.py" San_pham/<ma>_Canvas.imscc <link_khoa>
```

Thêm `--cong-bo` chỉ khi giáo viên bảo công bố.

## Cách 2: Chrome (không cần mã)

Dùng khi trường không cho tạo mã. Cần extension Claude in Chrome và giáo viên đã đăng nhập Canvas.

1. Mở `<link_khoa>/content_migrations`.
2. Content Type: **Canvas Course Export Package**.
3. Chọn file `<ma>_Canvas.imscc` bằng công cụ tải file của trình duyệt. Công cụ báo file quá lớn hoặc không chọn được thì nhờ giáo viên bấm Choose File và chọn file đó.
4. Chọn **All content**, bấm **Add to Import Queue** (bản cũ ghi Import), chờ Completed.

## Kiểm tra sau khi nhập

- Số mục trong module khớp số mục bộ dựng đã báo.
- Trang mục tiêu có Generalization, các link chặng mở đúng.
- Trang video phát được. Bài tập hiện rubric. Quiz đủ câu.
- Phần "Tài liệu giáo viên" chưa công bố.
- Nhập lại cùng một `ma` và `ten` sẽ cập nhật mục cũ. Thấy module trùng tên thì báo giáo viên, không tự xóa.
