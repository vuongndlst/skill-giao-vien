# Lập khung khoá học + đề xuất cho ba khoá sắp tới

Khung dưới đây là **bản đề xuất** để trình thầy duyệt, không phải bản chốt. Mỗi khoá: thí điểm 2 – 4 bài đầu → thầy duyệt
→ làm lần lượt từng module.

## Cách lập khung (đã dùng cho ML Level 1: 34 bài, 15 module)

1. Đếm số buổi thật (trừ tuần định hướng, công dân số, thi) → số bài. Module 01 – 02 có thể là thư mục tài liệu (định
   hướng, Digital Citizenship) không đánh số bài.
2. Mỗi module 2 – 3 bài lý thuyết, thường kết bằng **một buổi thực hành nhóm** dùng dữ liệu/bài toán thật.
3. Cuối khoá: dự án nhóm 2 – 3 buổi (chọn đề → làm → poster/trình bày). Khoá ngắn: một buổi ôn tập + kiểm tra (`on_tap`).
4. Mỗi bài một **câu hỏi cả buổi** và một bộ dữ liệu/tình huống xuyên suốt; dữ liệu dùng chung cả khoá đặt ở
   `_Tools/_Web/du-lieu/`.
5. Ghi `ke_hoach.json` → `tao_khoa_moi.py` dựng thư mục + `TIEN_DO.md`.

`khoa_hoc.json` (mọi khoá phải có `khoa_cc`, `tien_to_luu` riêng — nếu dùng chung, chứng chỉ và tiến độ web của hai khoá
lẫn vào nhau):
```json
{"ten_khoa": "…", "ten_ngan": "…", "khoi": "Khối …", "truong": "Trường THCS và THPT Đinh Thiện Lý",
 "khoa_cc": "LSTS-…-CC", "tien_to_luu": "…_", "repo": "tai-khoan-github/…", "ngon_ngu": "python",
 "ds_lop": ["…A1", "…A2"], "han_nop": "23:59 Thứ 7"}
```

## Những chỗ còn gắn với khoá ML / buổi 80 phút — chỉnh khi đổi môn

| Chỗ | Hiện tại | Khi nào phải sửa |
|---|---|---|
| `lib_mach` (`bon_chang`, `web_mach`, `cap_doi`, `GHI_MACH`) | mốc 5' / 22' / 15' / 12' / 6' cho buổi 80 phút | buổi 45 phút (THCS thường vậy): rút web còn 3 chặng ≈ 12', cặp đôi 10', bỏ Kahoot hoặc 3 câu |
| `lib_slide.ket_thuc` | lý thuyết ≥ 6 ClassPoint, ≥ 2 đọc hình | buổi ngắn: thêm tham số tối thiểu 4 |
| `lib_thuc_hanh` (`RUBRIC`, 6 bước, `VI_SAO`) | quy trình dự án dữ liệu / ML | C++, Python cơ bản: đổi thành "Phân tích bài toán → Thiết kế → Viết code → Kiểm thử → Cải tiến → Nhật ký AI" |
| `_Web/index.html` câu "Đạt 8/10" | đề 10 câu | đổi nếu `W.ghi(so_cau, dat)` khác |
| Khối web `chay_tung_dong` | ghi vết Python thật (sys.settrace) | C++: cần ghi vết từ chương trình C++ chạy thật (in trạng thái từng bước) — chưa có |
| `chay_thu`, `chay_hinh` (nbclient) | kernel Python | C++: ô `%%writefile` + `!g++` chạy được, nhưng máy thầy **chưa có g++** → cài WinLibs/MSYS2 hoặc chạy thử trên Colab |

---

## A. Deep Learning + Computer Vision — Khối 11 (≈ 37 tuần)

Giả định 1 buổi 80 phút/tuần; học sinh đã học ML Level 1 (Python, pandas, scikit-learn, Bài 29 mạng nơ-ron).
≈ 2 tuần định hướng + **35 bài** (23 lý thuyết · 9 thực hành · 3 dự án). Chèn `on_tap` nếu trường có kiểm tra định kỳ.

| Module | Bài |
|---|---|
| 01. Images as Data | 1 Ảnh là ma trận số: pixel, kênh màu, NumPy · 2 Biến đổi ảnh với OpenCV: cắt, đổi cỡ, xoay, histogram màu |
| 02. Classic Computer Vision | 3 Tích chập và bộ lọc: làm mờ, làm nét, cạnh (Sobel, Canny) · 4 Ngưỡng, contour, đếm vật thể · 5 **TH** Máy quét tài liệu mini |
| 03. Learning from Images | 6 Phân loại ảnh bằng ML cổ điển (đặc trưng tự chọn + KNN/SVM trên chữ số) · 7 Train/val/test, ma trận nhầm lẫn, quá khớp |
| 04. Neural Networks | 8 Từ perceptron tới MLP · 9 Loss, gradient descent, lan truyền ngược (trực quan) · 10 PyTorch: tensor, autograd, vòng huấn luyện · 11 **TH** MLP trên Fashion-MNIST |
| 05. Training Well | 12 Optimizer, learning rate, batch · 13 Chống quá khớp: dropout, weight decay, dừng sớm · 14 Tăng cường dữ liệu, chuẩn hoá · 15 **TH** Cứu một model quá khớp |
| 06. Convolutional Networks | 16 Lớp tích chập, pooling, feature map · 17 Kiến trúc kinh điển: LeNet → VGG → ResNet (kết nối tắt) · 18 **TH** CNN trên CIFAR-10 · 19 Nhìn vào bên trong CNN: feature map, Grad-CAM |
| 07. Transfer Learning | 20 Model huấn luyện sẵn, fine-tune (Keras/PyTorch) · 21 **TH** Phân loại ảnh lớp tự thu thập |
| 08. Object Detection | 22 Hộp bao, IoU, NMS, mAP (khái niệm) · 23 YOLO (Ultralytics): dùng model có sẵn, huấn luyện tập nhỏ · 24 **TH** Đếm xe / người trong video |
| 09. Segmentation and Landmarks | 25 Phân đoạn ảnh (U-Net ý tưởng, dùng thử model có sẵn) · 26 Điểm mốc bàn tay/cơ thể với MediaPipe · 27 **TH** Điều khiển trò chơi bằng cử chỉ |
| 10. Faces and Responsible AI | 28 Phát hiện ≠ nhận dạng khuôn mặt, embedding; quyền riêng tư, thiên lệch dữ liệu · 29 AI có trách nhiệm trong CV: đồng thuận, deepfake |
| 11. Generative Models | 30 Autoencoder, không gian ẩn · 31 GAN và diffusion (khái niệm, dùng thử) — nhận biết ảnh do AI tạo |
| 12. Deployment | 32 Xuất model (ONNX / TFLite), app Gradio dùng webcam · (hoặc gộp vào dự án) |
| 13. Final Project | 33 – 35 Dự án nhóm + triển lãm poster/demo |

- **Nguồn:** Dive into Deep Learning (d2l.ai), tài liệu chính thức PyTorch / TensorFlow / OpenCV / Ultralytics / MediaPipe,
  Google MLCC, CS231n notes (tham khảo cho thầy), Experience AI. Dữ liệu: MNIST, Fashion-MNIST (MIT), CIFAR-10,
  Oxford-IIIT Pet (CC BY-SA 4.0), COCO (chú thích CC BY 4.0) — ghi giấy phép từng bộ.
- **Máy:** Colab GPU miễn phí không luôn có → model nhỏ, ít epoch, có bản đã huấn luyện sẵn để lớp không phải chờ.
  Hình/số liệu tính trước bằng kernel `py_dl` (CPU); bài nặng ghi rõ thời gian chạy.
- **Nhạy cảm:** khuôn mặt, cơ thể — không thu ảnh học sinh khi chưa đồng ý; dùng dữ liệu công khai; câu nhắc trung tính.
- **Khối web nên viết thêm** (vào `tuong_tac.js`, đăng ký trong `lib_web`): `pixel` (lưới ảnh nhỏ ↔ số), `tich_chap`
  (kéo kernel 3×3 trên ảnh → feature map tính sẵn), `bo_loc` (chọn bộ lọc, ảnh kết quả tính sẵn), `iou` (kéo hai hộp).
  Dùng lại: `no_ron`, `tra_bang` (đường loss train/val), `nguong_nham_lan`, `mat_3d`.

## B. C++ — Khối 8 (ĐANG LÀM — thầy duyệt 28/09/2026)

Thư mục: `Grade 8/03. Lap trinh C++` (bài cũ đã zip + chuyển vào `_Backup/`). 6 buổi × **70 phút**: Bài 1 Ra lệnh cho
máy tính · 2 Máy tính làm toán · 3 Máy tính biết tự chọn · 4 Lặp lại · 5 Tự tạo lệnh mới — Hàm · 6 Ôn tập và kiểm tra.
Tối đa tới **hàm**, không mảng. Học sinh đã biết Scratch cơ bản → mỗi lệnh C++ nối với khối Scratch.

Quyết định của thầy: gọi học sinh là **con**; **không Colab, không Gemini** (lớp 8 cần tự phát triển tư duy) — code trên
**OnlineGDB Classroom** (tự chấm theo test), dự phòng Programiz; học sinh Submit rồi dán link lên Canvas; lớp 8A1 – 8A10;
hạn 23:59 Thứ 7; web + checkpoint + **chứng chỉ như khoá ML**; **bỏ phiếu giấy** (PAIR, PLAN lên web và ClassPoint);
theme riêng cho C++ (`"chu_de": "cpp"` — xanh C++ #00599C, trình soạn code tối); hook Bài 1 = vẽ que kem ốc quế theo
6 lệnh trên giấy → lộ đáp án → thuật toán, kèm slide ứng dụng thực tế của C++.

Mạch 70' (khung Tuần 1 của thầy): HOOK → LEARN (web, 3 chặng) → PAIR (chặng 4 web) → CHECK (chốt hé lộ + ClassPoint)
→ PLAN (Nhập – Xử lý – Xuất, vẽ sơ đồ khối) → CODE CẶP ĐÔI (Đồng → Bạc → Vàng) → CODE CÁ NHÂN (Debug + Boss, làm trọn
trên lớp, mỗi con tự nộp, Due date = giờ hết tiết) → EXIT. Bài 1: 8/10/7/8/5/14/13/5. Bài 2–5 mở đầu bằng Kahoot của
bài trước (`kahoot_on`): KAHOOT 5/HOOK 5/LEARN 10/PAIR 7/CHECK 8/PLAN 5/CẶP ĐÔI 12/CÁ NHÂN 13/EXIT 5. Bài 6 (on_tap):
Kahoot 7 · Thám tử lỗi 10 · Bản đồ kiến thức 8 · Quy định 5 · Quiz KT 15 · OnlineGDB KT 25.

**Hỗ trợ và gõ đúng (thầy chốt 01/10/2026):** gõ đúng y như đề (`lib_cpp.GO_DUNG`); kẹt lúc nào cũng giơ tay được hỗ
trợ — kể cả phần cá nhân; người hỗ trợ (thầy hoặc bạn đã xong) chỉ lỗi bằng lời; bạn hỗ trợ đủ 3 lần (thầy ghi nhận)
+1 điểm (`lib_cpp.GIO_TAY` — in trong Word Canvas, slide CODE, slide Tiến trình). Giờ kiểm tra: thầy chỉ giải thích đề.

**Đã làm xong Bài 1–6 (01/10/2026)** — mẫu cho khoá lập trình khác. Công cụ thêm khi làm Bài 2–6: `so_do_khoi.lap()`
(vòng lặp), `lib_cpp.anh_code` / `khung_ve_trong` / `ghi_nguon_anh`, `bien` cho phép một biến nhiều câu dẫn (list,
vd nhập lại mật khẩu trong while), mức `KT1–KT3` + `ghi_dac_ta(kiem_tra=True)` cho bài kiểm tra (tắt nộp muộn),
`lib_mach_cpp.kahoot_on`, `vet()` hiện đúng biến của for ở mọi vòng. Web Bài 6 (ôn tập) đọc lại vết chạy từ
`so_lieu.json` của Bài 1–5; quiz kiểm tra tự dò trùng với quiz Bài 1–5; `lib_quiz` Kahoot không dồn quá ⌈n/4⌉+1 đáp án
đúng vào một vị trí; `ra_soat_v2.py` hiểu khoá C++ (OnlineGDB thay notebook, `_Ôn tập` = on_tap).

**Quy tắc thử thách C++ (thầy chốt 30/09/2026)** — `ThuThach` tự kiểm, sai là không xuất đề:
- **Bảng biến** mọi bài có nhập liệu: Tên – Kiểu – Ý nghĩa – Câu dẫn. Tên **camelCase** (`chieuDai`, `chuVi`). Gợi ý giảm
  dần: Đồng/Bạc/Debug cho đủ; Vàng cho tên, con tự chọn kiểu; Boss con tự lập bảng (chỉ cho câu dẫn).
- **Câu dẫn trước MỌI `cin`**, mỗi `cin` một biến: `cout << "Moi ban nhap chieu dai HCN: ";` — không dấu, kết thúc `": "`,
  đề cho **nguyên văn** vì test chấm cả câu dẫn. Bài có nhập → test **Flexible** (bỏ qua dấu cách); bài in hình → Strict.
  `sai_mau` kiểm theo Flexible dễ dãi nhất (bỏ mọi khoảng trắng) → lỗi "thiếu dấu cách" không dùng làm bẫy được.
- **Debug mỗi bài** (cá nhân): `loi=[(đoạn đúng, đoạn sai, mô tả)]` ≥ 3 lỗi — biên dịch / kiểu dữ liệu / logic; mỗi lỗi
  RIÊNG LẺ phải làm code trượt; khung = đáp án đã cài lỗi, học sinh ghi `// Loi 1: ... -> da sua ...`.
- Code minh hoạ trên web/slide cũng theo camelCase + câu dẫn (web Bài 1 có hộp "Quy tắc của khoá").

Bộ công cụ riêng (trong `_Tools/_Chung`, đã có trong khung skill):
- `lib_cpp.py` — `chay` (g++ thật), `loi_bien_dich` (thông báo lỗi thật), `vet` (gdb chạy từng dòng → khối web
  `chay_tung_dong`, có dòng con gõ, biến chưa gán hiện "?"), `ThuThach` (đáp án chạy ra kết quả mong đợi; `sai_mau` phải
  trượt ≥ 1 test; `bien`, `loi`, `cau_dan_trong_code`, `giong` — xem quy tắc ở trên), `ghi_dac_ta` (Word cho thầy + `OnlineGDB/*.cpp`, test), `ghi_json` (**file JSON nhập thẳng OnlineGDB: Import Assignment → From JSON** — cấu trúc lấy từ file thầy Export, `_Tools/OnlineGDB_mau/`; test Flexible nếu có cin / Strict nếu in hình, 1 điểm/test, dòng 🔒 thành `readonly_ranges`; due date đặt sau khi nhập), `ghi_canvas` (Word đăng Canvas phần CODE: Phần 1 cặp đôi, Phần 2 cá nhân, bảng biến),
  `html_code` / `html_man_hinh` (khối code tô màu, màn hình, lỗi trên web).
- `lib_mach_cpp.py` — `bia_cpp`, `tien_trinh_cpp` (tổng phút = 70), `learn`, `pair`, `plan`, `code_rank` (2 slide: CODE 1 cặp đôi, CODE 2 cá nhân), `loi_hay_gap`,
  `dan_do_cpp`, `code_cua_so` (khung code trình soạn thảo trên slide).
- `so_do_khoi.py` — vẽ sơ đồ khối (lấy từ `_Tai nguyen chung`, đổi màu theo theme).

Mỗi bài: `_Scripts/chay_that.py` (code, kết quả, vết, lỗi, hình → `so_lieu.json`) · `thu_thach.py` (5 bài OnlineGDB: Đồng, Bạc, Vàng, Debug, Boss) ·
`build_onlinegdb.py` · `build_web.py` · `build_slide.py` · `build_quiz.py` · `build_readme.py`. Mẫu: Bài 1.
Chuỗi xuất ra OnlineGDB viết **không dấu**; tên nhập vào chỉ một từ (cin dừng ở dấu cách — bài
học có minh hoạ chạy thật "Minh Anh").
## C. Python cơ bản — Khối 10 (≈ 15 tuần)

**15 bài**, bám mạch lập trình Python của SGK Tin học 10 (Kết nối tri thức, chủ đề F — thầy đối chiếu lại số bài SGK).
Có thể dùng lại nhiều thứ của Bài 3 khoá ML (Python cơ bản trên Colab) và khối `chay_tung_dong`.

| Module | Bài |
|---|---|
| 01. Getting Started | 1 Python và Colab: `print`, biến, lệnh gán, kiểu dữ liệu · 2 Vào ra: `input`, đổi kiểu, phép toán |
| 02. Decisions and Loops | 3 Rẽ nhánh `if – elif – else` · 4 Lặp `for` với `range` · 5 Lặp `while`, điều kiện dừng · 6 **TH** Trò chơi đoán số / tính tiền điện bậc thang |
| 03. Lists and Strings | 7 Danh sách (list) và các lệnh thường dùng · 8 Xâu kí tự và các lệnh thường dùng · 9 **TH** Xử lý bảng điểm lớp (dữ liệu mô phỏng) |
| 04. Functions | 10 Hàm, tham số, giá trị trả về · 11 Phạm vi của biến, thư viện `math`, `random` |
| 05. Errors and Testing | 12 Nhận biết lỗi: cú pháp, lúc chạy, logic — đọc thông báo lỗi · 13 Kiểm thử và gỡ lỗi: bộ test, `assert`, in vết |
| 06. Project and Review | 14 **Dự án nhỏ** (ứng dụng console theo nhóm) · 15 **Ôn tập + kiểm tra** |

- Khối web chính: `chay_tung_dong` (ghi vết thật từng dòng), `loc_bang` (list/bảng), bảng "đoán kết quả trước khi chạy".
- ClassPoint hợp môn: Điền chỗ trống (lệnh còn thiếu), Vẽ trên slide (vẽ luồng chạy), Tải ảnh (chụp kết quả chạy).
- Nguồn: docs.python.org (Tutorial tiếng Anh), SGK Tin học 10, Kaggle Learn Python, CS50P (tham khảo cho thầy).
