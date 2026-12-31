---

name: soan-giang-khoa-hoc

description: Soạn trọn một KHOÁ HỌC Tin học / AI theo mạch học sinh làm trung tâm như khoá Machine Learning Level 1 (Trường THCS và THPT Đinh Thiện Lý) — lập khung module/bài không số tuần, dựng khung thư mục + bộ công cụ bằng tao_khoa_moi.py, rồi mỗi bài làm đủ chuỗi hình/số liệu từ notebook chạy thật → web tự học tương tác có chứng chỉ → slide (hook, chốt hé lộ, ClassPoint đa dạng có NÚT tự gắn) → notebook cặp đôi + Gemini → quiz Canvas + Kahoot → file Word đăng Canvas hoạt động cặp/nhóm → README; rà soát 0 lỗi, đăng web. Dùng khi giáo viên muốn bắt đầu hoặc tiếp tục soạn một khoá mới (vd Deep Learning + Computer Vision lớp 11, C++ lớp 8, Python cơ bản lớp 10), hoặc hỏi quy trình/quy ước soạn giảng đã duyệt.

---

## Khoá C++ 8 chuẩn mới — bổ sung 19/10/2026


# Soạn giảng một khoá học (quy trình khoá ML Level 1)








## 1. Bắt đầu khoá mới



1. **Lập khung khoá** theo `references/lap-ke-hoach-khoa.md` (có sẵn khung đề xuất cho DL + CV lớp 11, C++ lớp 8,

   Python cơ bản lớp 10). Đánh số liên tục Bài 1…N, gom 2 – 3 bài một module, **không ghi số tuần ở đâu cả**.

   Trình thầy duyệt khung trước khi dựng.

2. Viết `khoa_hoc.json` (tên khoá, khối, **khoa_cc và tien_to_luu riêng**, repo web) và `ke_hoach.json`, rồi:

   ```

   python scripts/tao_khoa_moi.py "<thư mục gốc khoá>" khoa_hoc.json ke_hoach.json

   ```

   → `_Tools/` (bản mới nhất của mọi thư viện), `khoa_hoc.json`, thư mục `NN. Module/Lesson NN. Tên/{_Scripts,Assets,Colab}`,

   `TIEN_DO.md`. Thư mục gốc khoá nên ngắn (Windows giới hạn 260 ký tự đường dẫn).

3. **Thí điểm 2 – 4 bài đầu**, thầy duyệt giao diện + mạch rồi mới làm tiếp từng module. Sau mỗi module: rà soát, đăng web,

   cập nhật `TIEN_DO.md`.



## 2. Mỗi bài — chuỗi bắt buộc (chi tiết: `references/quy-trinh-mot-bai.md`)



```

hinh_notebook.py → chay_hinh.py      (hình + so_lieu.json từ notebook CHẠY THẬT — không vẽ "bản dựng")

build_web.py                          (5 chặng + checkpoint cuối, ≥ 1 khối tương tác)

build_slide.py                        (lib_mach; ClassPoint tự gắn nút)

build_notebook.py                     (bản học sinh + đáp án, chay_thu 0 lỗi)

build_quiz.py                         (Canvas + Kahoot, không trùng web/ClassPoint)

build_readme.py                       (nguồn, cách dạy)

canvas_hoat_dong.py                   (Word đăng Canvas hoạt động cặp/nhóm — đọc từ notebook học sinh)

do_trung.py · ra_soat_v2.py           (0 trùng, TONG SO LOI: 0)

```

Dựng lại hàng loạt: `python _Tools/_Chung/dung_lai_tat_ca.py [lọc tên bài] [--chi web,slide,notebook,quiz,readme,canvas]`.



## 3. Quy ước đã duyệt — tóm tắt (đủ: `references/quy-uoc-da-duyet.md`)



- **Mạch 80 phút:** hook 5' → tự học web 22' → cặp đôi 15' → chia sẻ, kết quả tham khảo, chốt, ClassPoint 12' → Kahoot 6'.

  Slide không giảng lý thuyết. Thực hành nhóm là tiết riêng.

- **Số liệu thật:** mọi hình, bảng, con số trên web/slide/quiz đọc từ `so_lieu.json`; dữ liệu mô phỏng ghi rõ "mô phỏng".

  Nguồn ưu tiên: SGK, tài liệu chính thức (Python, pandas, scikit-learn, PyTorch, TensorFlow, OpenCV, cppreference),

  Google MLCC, Khan Academy, Kaggle Learn; GfG chỉ đọc thêm. Kết luận phải trung thực với số (không thổi phồng DL).

- **Slide:** Data Lab (Be Vietnam Pro, navy/xanh/teal), icon thay nhãn chữ, tiêu đề ≤ 46 ký tự, ≤ 560 ký tự/slide,

  notes mọi slide; "Mục tiêu bài học", "Tiến trình" ("Canvas → Bài học trên web", "Canvas → Notebook cặp đôi"),

  thẻ "Nâng cao — nếu xong sớm"; animation hé lộ ở chia sẻ/chốt.

- **ClassPoint:** ≥ 6 câu/bài lý thuyết, ≥ 3 dạng khác trắc nghiệm, ≥ 2 câu đọc hình, bối cảnh mới; **nút ClassPoint tự gắn**

  theo mẫu thầy (xem `references/classpoint-va-canvas.md`).

- **Chủ đề nhạy cảm** (sức khoẻ, tâm lý, khuôn mặt…): nhắc trung tính rằng model không dùng để gán nhãn/chẩn đoán ai.

- **Sửa tay:** thầy sửa file nào thì file đó là bản đúng — `ket_thuc` tự sao lưu vào `_Backup/Sửa tay/`, dùng

  `so_sua_tay.py` so, rồi **đưa sửa đổi vào script** (hoặc thư viện nếu áp mọi bài). Không ghi đè file đang mở.



## 4. Chuyển môn / chuyển khối



- `khoa_hoc.json` đổi tên khoá, khối, trường, danh sách lớp (`ds_lop`), khoá chứng chỉ, repo web, hạn nộp.

- **Python / DL / CV:** dùng nguyên bộ; môi trường DL: venv riêng (kernel `py_dl`: PyTorch CPU, TensorFlow/Keras) —

  `chay_hinh`/`chay_thu` tự chọn kernel khi thấy torch/tensorflow/keras.

- **C++ (khối 8, đang làm):** không Colab/Gemini — OnlineGDB Classroom; `lib_cpp` (g++/gdb chạy thật: kết quả, lỗi,

  vết từng dòng, bài OnlineGDB có test) + `lib_mach_cpp` (mạch 70'). Chi tiết: mục B của `references/lap-ke-hoach-khoa.md`.

- **Theme:** `khoa_hoc.json` → `"chu_de"`: `data_lab` (ML) | `cpp`; `bang_mau.py` giữ các bảng màu, web tự sinh `chu_de.css`.



## 5. Bảo trì bộ công cụ



Sửa thư viện ở khoá đang chạy (`_Tools/_Chung`), rồi đồng bộ vào skill:

```

python scripts/dong_bo_khung.py ["<gốc khoá nguồn>"]    # mặc định: Grade 10 - Machine Learning

```

Bài mẫu đầy đủ để chép khi viết bài mới: `mau_bai/ly_thuyet_Bai29/_Scripts/` (lý thuyết: hình, web có khối `no_ron`,

slide 6 ClassPoint, notebook PyTorch/Keras, quiz, readme) và `mau_bai/thuc_hanh_Bai23/_Scripts/` (thực hành nhóm).



