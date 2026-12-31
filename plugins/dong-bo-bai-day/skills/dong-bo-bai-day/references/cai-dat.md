# Cài đặt lần đầu

Làm một lần cho mỗi máy, khoảng 3 GB trống, 15 đến 30 phút tùy mạng.

| Cần | Để làm gì | Bắt buộc |
|---|---|---|
| Gói Claude trả phí (Pro trở lên), ứng dụng Claude cho máy tính, mục Code | Chạy skill | Có |
| Python 3.10 trở lên (khuyên dùng 3.12) | Tạo file, video, giọng đọc | Có |
| Thư viện Python, ffmpeg | Word, PowerPoint, Excel, ghép video | Có, `--cai` tự cài |
| Giọng đọc VieNeu (khoảng 1,5 GB) | Đọc lời video, tiếng Việt và tiếng Anh cùng một giọng | Có, `--cai` tự cài vào `~/.dong-bo-bai-day/giong` |
| Word và PowerPoint, hoặc LibreOffice | Xuất PDF | Có, nếu muốn có PDF |
| Extension Claude in Chrome | Đọc khóa học, nhập Canvas, đăng YouTube | Có, nếu không dùng mã Canvas |
| Tài khoản GitHub, Git, GitHub CLI | Đăng website | Có, nếu muốn có web |
| Tài khoản YouTube | Đăng video | Tùy chọn |
| Node.js 18 trở lên | explainer-video (hoạt hình, 3D, bản đồ) và find-skills | Tùy chọn, cài khi cần: `winget install -e --id OpenJS.NodeJS.LTS` |

Claude kiểm tra bằng `kiem_tra_may.py`. Trên Windows, thiếu công cụ thì xin phép giáo viên rồi cài bằng `winget`:

```
winget install -e --id Python.Python.3.12
winget install -e --id Git.Git
winget install -e --id GitHub.cli
winget install -e --id TheDocumentFoundation.LibreOffice
```

Rồi cài thư viện và giọng đọc:

```
python "S/scripts/kiem_tra_may.py" --cai
```

Cài xong cần đóng và mở lại ứng dụng Claude. Đăng nhập GitHub: giáo viên mở cửa sổ lệnh, tự chạy `gh auth login`, chọn GitHub.com, HTTPS, Login with a web browser.
