# Cài đặt lần đầu

| Cần | Để làm gì | Bắt buộc |
|---|---|---|
| Gói Claude trả phí (Pro trở lên), ứng dụng Claude cho máy tính, mục Code | Chạy skill | Có |
| Python 3.9 trở lên | Tạo file, video | Có |
| Extension Claude in Chrome | Đọc khóa học, nhập Canvas, đăng YouTube | Có, nếu không dùng mã Canvas |
| Tài khoản GitHub, Git, GitHub CLI | Đăng website | Có, nếu muốn có web |
| Tài khoản YouTube | Đăng video | Tùy chọn |

Claude kiểm tra bằng `kiem_tra_may.py`. Trên Windows, thiếu công cụ thì xin phép giáo viên rồi cài bằng `winget`:

```
winget install -e --id Python.Python.3.12
winget install -e --id Git.Git
winget install -e --id GitHub.cli
```

Cài xong cần đóng và mở lại ứng dụng Claude. Đăng nhập GitHub: giáo viên mở cửa sổ lệnh, tự chạy `gh auth login`, chọn GitHub.com, HTTPS, Login with a web browser.
