# Cài đặt một lần (Claude đọc file này và làm)

Thầy cô chỉ dán một câu yêu cầu. Claude làm các bước dưới đây trên máy của thầy cô. Gọi người dùng là **thầy cô**. Mỗi bước báo một câu ngắn, không giải thích kỹ thuật.

Trước khi bắt đầu, nói cho thầy cô biết sẽ cài gì (bảng dưới) và cần khoảng 3 GB trống. Thầy cô đã dán câu yêu cầu cài trọn bộ thì làm luôn, chỉ dừng khi cần thầy cô đăng nhập.

| Tài nguyên | Dùng để | Cách cài |
|---|---|---|
| Python 3.12 | Chạy bộ dựng | bước 1 |
| Git, GitHub CLI | Tải skill, đăng website | bước 1 |
| LibreOffice | Xuất PDF. Máy có Word và PowerPoint thì bỏ qua | bước 1 |
| 7 skill trong kho | Quy trình soạn bài | bước 2 |
| Thư viện tạo Word, PowerPoint, Excel, ffmpeg | Tạo file, ghép video | bước 2 |
| Giọng đọc VieNeu | Đọc lời video, đúng cả tiếng Việt và tiếng Anh | bước 2 |
| Người que, bảng, sơ đồ, phông chữ cho video | Hình trong video | có sẵn trong skill |

## Bước 1. Công cụ nền

Kiểm tra từng thứ, chỉ cài thứ còn thiếu.

Windows:

```
winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
winget install -e --id Git.Git --accept-package-agreements --accept-source-agreements
winget install -e --id GitHub.cli --accept-package-agreements --accept-source-agreements
winget install -e --id TheDocumentFoundation.LibreOffice --accept-package-agreements --accept-source-agreements
```

Vừa cài xong mà gọi `python` hoặc `git` chưa được thì dùng đường dẫn đầy đủ: `%LOCALAPPDATA%\Programs\Python\Python312\python.exe`, `C:\Program Files\Git\cmd\git.exe`, `C:\Program Files\GitHub CLI\gh.exe`.

macOS: có Homebrew thì `brew install python@3.12 git gh` và `brew install --cask libreoffice`. Không có Homebrew thì hướng dẫn thầy cô tải từ python.org và libreoffice.org.

## Bước 2. Skill, thư viện, giọng đọc, công cụ video

Tải kho về thư mục nhà của thầy cô rồi chạy bộ cài. Đã có thư mục này thì `git pull` thay cho `git clone`.

```
git clone --depth 1 https://github.com/vuongndlst/skill-giao-vien "<thư mục nhà>/.dong-bo-bai-day/kho"
python "<thư mục nhà>/.dong-bo-bai-day/kho/cai_dat.py"
```

Bộ cài chép skill vào `~/.claude/skills`, cài thư viện và giọng đọc, rồi tự dựng một video thử khoảng 15 giây. Bước này tải khoảng 1,5 GB nên chạy nền và báo tiến độ. Không có Git thì tải file zip của kho từ GitHub rồi giải nén.

## Bước 3. Phần thầy cô tự làm

Claude chỉ hướng dẫn, không nhập mật khẩu hay mã truy cập thay thầy cô.

1. GitHub: thầy cô mở cửa sổ lệnh, gõ `gh auth login`, chọn GitHub.com, HTTPS, Login with a web browser.
2. Chrome: cài extension Claude in Chrome, đăng nhập sẵn Canvas và YouTube.

Chưa cần website thì bỏ qua GitHub. Chưa cần đăng video thì bỏ qua YouTube.

## Bước 4. Báo kết quả

- Bảng: thứ gì đã đủ, thứ gì còn thiếu và cách bổ sung.
- Mở video thử `~/.dong-bo-bai-day/Video_thu.mp4` cho thầy cô nghe.
- Nhắc thầy cô **mở phiên mới** trong mục Code, rồi đưa câu mẫu: "Dùng skill dong-bo-bai-day làm trọn module tuần … môn …, tài liệu trong thư mục này, khóa Canvas: …".

Chưa kiểm tra được bước nào thì nói rõ là chưa kiểm tra.
