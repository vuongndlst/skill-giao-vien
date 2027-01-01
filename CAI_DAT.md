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
git clone --depth 1 --filter=blob:none --sparse https://github.com/vuongndlst/skill-giao-vien "<thư mục nhà>/.dong-bo-bai-day/kho"
git -C "<thư mục nhà>/.dong-bo-bai-day/kho" sparse-checkout set plugins
python "<thư mục nhà>/.dong-bo-bai-day/kho/cai_dat.py"
```

Hai lệnh đầu chỉ tải phần cần cài, bỏ qua trang web và bài mẫu cho nhanh.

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

Thầy cô muốn xem từng bước có video: https://vuongndlst.github.io/skill-giao-vien/

## Tùy chọn, cài khi thầy cô cần

- **Canva**: thầy cô muốn slide trên canva.com. Thầy cô tự mở Settings, Connectors, Canva, đăng nhập và cho phép, rồi mở phiên mới. Xem `references/slide-canva.md` trong skill.
- **Node.js 18 trở lên**: `winget install -e --id OpenJS.NodeJS.LTS`. Cần cho hai mục dưới.
- **explainer-video**: video hoạt hình, 3D, bản đồ. Xem `references/video-theo-mon.md` trong skill.
- **find-skills**: tìm thêm skill cho môn. Xem `references/tim-skill.md` trong skill.

Hỏi thầy cô trước khi cài các mục này.

## Dùng với Codex hoặc Antigravity

Chưa chạy thử trọn quy trình, nói rõ điều này với thầy cô. Làm bước 1 đến bước 4 như trên, khác hai chỗ:

1. Chạy bộ cài kèm tên công cụ: `python cai_dat.py --codex` (chép skill vào `~/.agents/skills`) hoặc `python cai_dat.py --antigravity` (chép vào `~/.gemini/config/skills`). Mở lại ứng dụng sau khi cài.
2. Thay Claude in Chrome bằng ego lite: thầy cô tải từ https://lite.ego.app, tự cài, tự đăng nhập Canvas và YouTube trong đó. Skill điều khiển: https://github.com/citrolabs/ego-lite. Không cài được thì dựng file trên máy, thầy cô tự nhập gói `.imscc` theo `references/len-canvas.md`.
