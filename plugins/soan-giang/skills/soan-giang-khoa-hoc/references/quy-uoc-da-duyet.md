# Quy ước thầy đã duyệt (khoá ML Level 1, 09/2026) — áp cho mọi khoá mới

Mỗi mục ghi rõ *vì sao* để áp đúng tinh thần khi gặp tình huống mới.

## Mạch và vai trò

- **Học sinh làm trung tâm.** Lý thuyết nằm trên web tự học; slide chỉ dẫn nhiệm vụ, chia sẻ, chốt, ôn. Thầy dừng
  cả đợt dựng khi slide "đang giảng quá".
- Mạch 80 phút: hook (quan sát dữ liệu/tình huống thật, **chỉ ra lệnh quan sát, không lộ số**) → tự học web + checkpoint
  cuối (đạt 8/10 tải chứng chỉ) → thử thách cặp đôi (hai bạn một máy, có thể khác lớp) → chia sẻ → kết quả tham khảo
  → chốt → ClassPoint ôn → ghi bài → Kahoot → dặn dò. Thực hành nhóm 4 bạn là tiết riêng.
- Bài mở đầu chưa học lập trình: thử thách cặp đặt ở chặng cuối trang web (không notebook).
- Dặn dò: nộp trên Canvas trước **23:59 Thứ 7** — chứng chỉ web, link notebook cặp (mỗi bạn nộp), quiz Canvas.

## Đánh số và thư mục

- **Không số tuần** ở bất kỳ đâu ("tính theo tuần không đúng"). Bài đánh số liên tục; lý thuyết, thực hành, dự án
  chung một dãy; gom 2 – 3 bài một module: `NN. Module/Lesson NN. Tên`, `Lesson NN_Thực hành. …`, `Lesson NN-MM_Dự án. …`.
- Gốc khoá: module + `_Tools/` + `_Backup/` + `TIEN_DO.md` + `khoa_hoc.json`.

## Nội dung và số liệu

- Hình, biểu đồ, kết quả chạy = **đầu ra notebook chạy thật** (được thêm chú thích, mũi tên); không vẽ "bản dựng".
- Dữ liệu mô phỏng ghi "mô phỏng"; dữ liệu thật ghi nguồn + giấy phép.
- Kết luận trung thực với số: vd mạng nơ-ron trên bảng nhỏ chỉ ngang logistic → nói rõ lợi thế chỉ lộ với dữ liệu lớn;
  model dùng dữ liệu "tương lai" → ghi "lạc quan hơn thực tế". Liên quan ≠ gây ra; nhóm nhỏ kém tin cậy.
- Công thức đúng chuẩn SGK; khác thư viện thì nói rõ (vd pandas `.std()` chia n − 1, SGK chia n).
- Chủ đề nhạy cảm: một câu nhắc trung tính "model không dùng để gán nhãn hay chẩn đoán bất kỳ ai".
- Nguồn: SGK, tài liệu chính thức, Google MLCC, Khan Academy, Seeing Theory, Kaggle Learn, D2L, Experience AI;
  GfG chỉ đọc thêm; link mới kiểm bằng `curl -L` (200) trước khi đăng.

## Giao diện Data Lab

Nền sáng, navy #0F172A, xanh #2563EB, teal #0D9488, amber #F59E0B (`bang_mau.py`); font Be Vietnam Pro (cài cả máy
trình chiếu), code JetBrains Mono. Icon Tabler thay nhãn chữ (ý nghĩa cố định ở `lib_icon.Y_NGHIA`). Biểu đồ dùng
`lib_hinh.dat_kieu()`.

## Slide

- Bìa: dòng khoá (tự lấy từ `khoa_hoc.json`), "BÀI N — TÊN", câu hỏi cả buổi, tên trường "Trường THCS và THPT Đinh Thiện
  Lý" (không "&"); không tagline.
- "Mục tiêu bài học" (Biết · Hiểu · Làm được), "Tiến trình" — ô "Mở ở đâu": **"Canvas → Bài học trên web",
  "Canvas → Notebook cặp đôi"** (không "Bài N →").
- Thẻ cặp đôi: "Cơ bản — mọi cặp" | **"Nâng cao — nếu xong sớm"**; dải cuối "Sau khi xong nộp bài lên Canvas".
- Animation hé lộ chỉ ở chia sẻ / kết quả tham khảo / chốt: câu hỏi hiện sẵn, đáp án hiện theo cú bấm (Fade).
- Tiêu đề ngắn theo chức năng ("Chốt"), ≤ 46 ký tự; ≤ 560 ký tự/slide (trung bình thầy giữ ≈ 320); notes mọi slide.
- Ghi bài: 4 dòng câu đầy đủ + 2 hình minh hoạ. Kahoot: gọn, "Đặt tên thật để cộng điểm".

## ClassPoint

- ≥ 6 câu/bài lý thuyết (1 dự đoán ở hook + 5 ôn), ≥ 3 dạng khác trắc nghiệm (Word Cloud, Trả lời ngắn, Điền chỗ trống,
  Vẽ trên slide, Tải ảnh lên), ≥ 2 câu đọc hình ("ĐỌC HÌNH" trong notes); thực hành/dự án ≥ 1 – 2 câu mở.
- Câu ôn = **vận dụng bối cảnh mới**, không chép web/Kahoot/Canvas (do_trung = 0). Trắc nghiệm: đáp án dùng ≥ 3 chữ
  cái, không 3 câu liền cùng đáp án, nhiễu dài tương đương và nhiễu thật.
- Nút ClassPoint tự gắn theo mẫu thầy — xem `classpoint-va-canvas.md`.
- ClassPoint **được** dùng số liệu/ví dụ của bài (ôn tại lớp).

## Canvas Quiz và Kahoot — độc lập với bài học (thầy chốt 28/09/2026)

- **Không** hỏi về dữ liệu, con số kết quả, ví dụ riêng của bài mà học sinh phải nhớ mới trả lời được (không "trong
  bài", "bảng khối 10", "72 bạn", không tên cột/biến/ví dụ của notebook, web, slide, OnlineGDB). Câu chữ luôn đưa
  **tình huống + dữ liệu mới** để tự đứng được khi học sinh làm ở nhà.
- **Câu có hình VẪN GIỮ** (thầy chốt lại 28/09/2026): hình minh hoạ khái niệm, hỏi ý nghĩa trục / ký hiệu / màu, đọc
  biểu đồ để suy luận — miễn trả lời được CHỈ từ hình + câu hỏi. Bỏ câu hỏi vụn về con số kết quả của bài ("tiêu đề ghi
  bao nhiêu %", "bảng có mấy dòng", "đường nào khớp nhất với 240 bạn"). Câu "Nhìn hình…" bắt buộc có `img`.
- **Tên hình / biểu đồ — MỌI hình của khoá (web, slide, quiz)** (thầy chốt 29/09/2026): "Biểu đồ cột / thanh /
  tần số / hộp / phân tán / đường …", "Bản đồ nhiệt …", "Bảng …", "Bảng chéo …", "Ma trận nhầm lẫn …", "Sơ đồ …",
  "Hình …" + nội dung (không dấu hai chấm). Tên bảng để bình thường ("Bảng thống kê mô tả giờ tập mỗi tuần").
  KHÔNG: kết luận, câu hỏi, lệnh code (df.describe(), plt.hist… → đưa vào câu hỏi / đáp án / lời giảng),
  "số liệu minh hoạ / dữ liệu mô phỏng / nguồn", nhắc bài khác. Ghi "mô phỏng" ở lời giảng hoặc đề, không ghi trên hình.
- **Ghi chú trên hình:** giữ nhãn trục, chú giải, số trên cột, nhãn gọi tên đường / điểm / vùng cần để đọc hình
  (đường cần phân biệt ghi kiểu nét: Đường A (liền), Đường B (nét đứt)); BỎ lời bình, kết luận, mũi tên chỉ đáp án.
  Kiểm tra tên / nhãn hình không mâu thuẫn với đáp án. Số trên hình viết dấu phẩy; câu nhập số luôn nhắc dấu chấm.
- **Câu hỏi có hình** viết cho học sinh dễ hiểu: "Nhìn biểu đồ … bên dưới: trục ngang là …, trục đứng là …; mỗi
  cột/chấm/đường là …" rồi mới hỏi — không chỉ ghi "Nhìn hình:".
- Đề kiểm tra (KTTX…): `viet_quiz(..., hien_dap_an=False)`; so trùng với ngân hàng câu các bài trong phạm vi
  (web, ClassPoint, Kahoot, Canvas) và viết lại câu giống ≥ 0,62; kiểm chứng đáp án tính toán độc lập từ dữ liệu.
- Cấu trúc đề: N1 Nhận biết (5) · N2 Hiểu và vận dụng (5) · **N3 Đọc hình (2)** · N4 Tình huống mới (2) ·
  N5 Nhiều đáp án (3) · N6 Tính toán (3) = 20 câu × 0,5 = 10 điểm.
- **Kahoot: câu hỏi 50 – 95 ký tự** (mẫu Kahoot giới hạn 95), luôn có bối cảnh cụ thể rồi mới hỏi, ví dụ "Camera ở bãi
  gửi xe tự đọc biển số xe ra vào. Ứng dụng này thuộc nhóm AI nào?" — không viết kiểu "Chatbot là nhóm?". Đáp án là cụm
  đủ nghĩa (≤ 60 ký tự), dài tương đương nhau. `viet_kahoot` chặn câu < 50 ký tự.
- `lib_quiz.GAN_BAI` chặn cụm từ gắn bài (câu hỏi lẫn Kahoot) — build dừng nếu vi phạm. Viết lại câu, đừng nới regex
  trừ khi báo nhầm rõ ràng (ví dụ "Trong bài toán").
- Tiêu đề + mô tả ngắn: `Quiz Bài N — <Tên bài>` / `Bài kiểm tra sự hiểu biết của con về <Tên bài> trong <linh_vuc>`
  (`linh_vuc` trong `khoa_hoc.json`: "Machine Learning", "lập trình C++"…). Không thêm mô tả phụ.
- Tên file cặp đôi (khoá mà hai bạn có thể khác lớp): `BaiNN_LopBan1_HoTenBan1_LopBan2_HoTenBan2`. Khoá cùng lớp (K8)
  giữ một lớp.

## Web

Nhập tên/lớp → 5 chặng → checkpoint cuối rút đề mới mỗi lần → chứng chỉ PNG có mã (kiểm ở `kiem-tra.html`). Mỗi bài
≥ 1 khối tương tác, số tính sẵn từ notebook. Nói với thầy giới hạn: web tĩnh, điểm chính thức ở LMS.

## Notebook

Ô đầu họ tên + lớp của **cả hai bạn**; thẻ nhiệm vụ (mục tiêu, bước, gợi ý lệnh, sản phẩm, đạt khi); Cơ bản + Nâng cao;
ô trả lời tự luận a, b; **Gemini trong Colab** để hiểu (không chép lời giải) + "🧭 Vì sao bước này?" + Nhật ký AI;
Ba câu chia sẻ. Không làm chứng chỉ trong Colab (chứng chỉ chỉ trên web).

## Sửa tay và an toàn file

- Thầy sửa file nào thì file đó là bản đúng → sao lưu, đưa sửa đổi vào script/thư viện. Không ghi đè file đang mở.
- Sao lưu nằm trong `<gốc>/_Backup/Sửa tay/`; hình không dùng chuyển `_Backup/Hình không dùng/` (không xoá).
- Không dùng `lib_render.py` (tắt PowerPoint) khi thầy đang mở PowerPoint.
- Dấu file (`_Scripts/.dau_file.json`) băm **nội dung** Office, bỏ `customXml/`, `docProps/`, `[trash]/` — phần
  SharePoint/OneDrive tự chèn sau khi tải lên — nên không báo nhầm "sửa tay". Có cảnh báo thì so văn bản với bản sao
  lưu trước khi kết luận.
