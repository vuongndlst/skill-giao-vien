---

name: web-bai-hoc-tuong-tac

description: Dựng trang web bài học tự học theo chặng cho BẤT KỲ MÔN NÀO (GitHub Pages, không cần máy chủ) — nhập tên/lớp, mỗi chặng một kiến thức có định nghĩa, ví dụ dạng bảng, hình + chú giải, video nhúng, phần tự thử, checkpoint gợi ý 2 mức; checkpoint cuối rút đề mới (một đáp án, nhiều đáp án, sắp xếp kéo thả, điền khuyết dropdown, đúng/sai), đạt ngưỡng thì tải chứng chỉ PNG có mã xác nhận; lưu tiến độ localStorage; trang kiểm tra mã cho giáo viên. Dùng khi giáo viên muốn học sinh tự học lý thuyết trên web thay vì nghe giảng, hoặc cần chứng chỉ hoàn thành bài nộp lên LMS (Canvas…).

---

## Chặng PRIMM 6 tab, "Đoán rồi chạy" — C++ 8, thầy duyệt 18–19/10/2026

- Mỗi chặng **6 tab**: Bối cảnh → **Đoán rồi chạy** → Kiểm chứng/Kiểm lỗi → Ghi nhớ → Luyện tập → Phản tư ✋. Thầy đã thử và bỏ: màn hình đơn có nút Tiếp ở từng câu, và kiểu cuộn dọc.
- Học sinh bấm **"Tiếp: ‹tên tab› →"** ở cuối tab; nút chỉ sáng khi xong tab đang mở; tab chưa tới bị khoá; vào chặng lần đầu mở tab Bối cảnh. **Không có nút "Nhiệm vụ còn lại"** trong từng câu. Hết chặng mới có nút "Khi thầy cho phép: sang Chặng N".
- Đầu chặng có ô **"🎯 Mục tiêu của chặng"** (từ `objectives`).
- Dạng câu **`doanchay`** (Code.org predict level): chọn màn hình → ▶ Chạy thử (code sáng từng dòng, có nhãn) → so ngay "Bạn đoán … máy in …"; `after` khoá lần sau tới khi xong lần trước; `showCode` cho code riêng từng lần; `screens:false` cho lựa chọn chữ; `run.real` chạy JSCPP thật (chương trình lỗi). Đoán sai không bắn pháo giấy.
- Khung dính (sticky) cần `.stage-page.flow-page { overflow: clip }` — `overflow: hidden` làm mất sticky.
- Kiểm tra: `node kiem_tra.cjs baiNN` (chạy thật mọi màn hình, đáp án, test case), `node dong_goi.cjs baiNN`; đổi phiên bản asset để trình duyệt không lấy bản cũ.
- Văn phong: chạy skill **van-phong-hoc-lieu** trước khi giao.

# Web bài học tương tác (dùng chung mọi môn)



## Cấu trúc dự án



```

<du an>/

  _Chung/lib_web.py, tim_url_goc.py, dang_web.py     <- chep tu scripts/

  _Web/assets/app.js, style.css, logo_*.png          <- chep tu assets/

  _Web/index.html, kiem-tra.html                     <- chep tu assets/

  _Web/baiNN/  (sinh tu dong: index.html, data.js, img/)

  Lesson NN. .../_Scripts/build_web.py               <- noi dung bai

  Lesson NN. .../Assets/*.png, URL_GOC.json

```



Đổi môn/trường: thay `logo_lsts*.png`; ghi tên khoá, khối, trường, `ds_lop`, `khoa_cc` (khoá tính mã chứng chỉ —

mỗi khoá học một chuỗi riêng), `tien_to_luu`, `repo` vào `<gốc khoá>/khoa_hoc.json` — `BaiWeb`, `dang_web.py` tự đọc

(`scripts/khoa_hoc.py`; vẫn truyền tay được qua tham số `BaiWeb(...)`). Khoá mới dựng bằng `tao_khoa_moi.py` (skill

`soan-giang-khoa-hoc`) — script tự sửa `index.html`, `kiem-tra.html` cho khớp.



## Quy trình dựng một bài



1. **Hình nguồn ngoài:** ghi bảng nguồn vào `Assets/NGUON_ANH.md` (tên hình → link trang), chạy

   `python tim_url_goc.py "<thu muc bai>"` → `Assets/URL_GOC.json` (URL ảnh gốc để **nhúng

   thẳng**, có bản dự phòng cục bộ). Hình GfG/nguồn ngoài: ghi nguồn dưới hình, chân trang ghi

   "chỉ dùng cho mục đích học tập".

2. **Video:** chỉ dùng video đã xác minh bằng oEmbed

   (`https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=<id>&format=json`).

   Video dài: đặt `ket_thuc=` giây hoặc ghi "không bắt buộc".

3. **Viết `build_web.py`** theo khung sư phạm ở `references/khung-su-pham.md`

   (xem ví dụ đầy đủ `references/vi_du_build_web_bai04.py`).

4. Chạy `python build_web.py`. Script **tự từ chối ghi** nếu: checkpoint chặng thiếu `goi_y`,

   `goi_y` lộ đáp án, phương án mơ hồ ("cả ba", "tất cả", chữ cái trơn), hình nguồn ngoài thiếu

   `chu_giai`, ngân hàng cuối thiếu câu (mỗi dạng ≥ 2 × số câu rút), độ dài phương án chênh > 30

   ký tự, đáp án đúng dài hơn nhiễu > 10 ký tự.

5. **Kiểm thử trên trình duyệt** theo `references/kiem-thu.md` (desktop + mobile 375 px).

6. **Đăng:** `python dang_web.py "noi dung commit"` (sửa `TEN` repo trong script). Repo đặt

   ngoài OneDrive; lần đầu tự tạo repo công khai + bật Pages.



## API nhanh (`lib_web.py`)



```python

W = BaiWeb(4, "Tên bài", "Phần …", "Câu hỏi cả buổi?", ["đoạn mở đầu", ...], THU_MUC_BAI,

           muc_tieu=["…", ...])

c = W.chang("Tên chặng", "Tên ngắn", phut, "mục tiêu đo được", khoi_dong="câu hỏi mở đầu")

c.p(html) · c.h(text) · c.ds(*muc) · c.dinh_nghia(ten, html, ky_hieu)

c.vi_du(tieu_de, de, cot, dong, ket_luan, nhan_manh=[chỉ số dòng])   # ví dụ DẠNG BẢNG

c.anh("Ten hinh", "chú thích", chu_giai=[("English term", "nghĩa tiếng Việt"), ...])

c.video(yt_id, ten, ghi_chu, bat_dau=None, ket_thuc=None)

c.demo_tb_tv(...) · c.demo_truot(...)          # phần tự thử tương tác

c.demo_khoang_cach(tieu_de, huong_dan, cot, {"A": [..], "B": [..]}, mien=[[min, max], ..])

                                               # khoảng cách từng bước, ô chọn 'đưa về 0 – 1'

c.demo_tung_buoc(tieu_de, huong_dan, nhan_chon, cot, [(nhan, dong), ..])

                                               # thuật toán lặp: chọn phương án, bấm 'Bước tiếp'

c.hop(kieu, tieu_de, html)  # kieu: vi-du | chu-y | ml | thu

c.loi_hay_gap(*muc) · c.tom_tat(html) · c.doc_them((ten, url, ghi_chu), ...)

c.cau(W.mc(q, dung, [nhieu x3], giai, img=None, goi_y="…"), ...)

W.ma_(q, [dung...], [sai...], giai)   # tự thêm "(Chọn N đáp án đúng.)"

W.sx(q, [bước đúng thứ tự], giai)     # kéo thả + nút ↑ ↓

W.dd(q, "mẫu có {0} và {1}", [(dung, [nhieu...]), ...], giai)

W.ds(q, True/False, giai)

W.cuoi(*cau_ngan_hang)

W.ghi(so_cau=10, dat=8, co_cau={"mc": 4, "ma": 2, "sx": 1, "dd": 2, "ds": 1})

```



## Hành vi của trang (app.js)



- Chặng sau chỉ mở khi checkpoint chặng trước **đúng hết**. Sai lần 1 → hiện `goi_y` (gợi

  hướng, không lộ đáp án); sai từ lần 2 → hiện `giai` (lời giải).

- Checkpoint cuối: mỗi lần làm **rút đề mới**, xáo phương án, làm lại không giới hạn; câu nhiều

  đáp án phải chọn đủ và không thừa.

- localStorage lưu: tên, lớp, chặng đã qua, câu trả lời đang làm, vị trí cuộn, lịch sử các lần

  làm, điểm cao nhất; mở lại là học tiếp, tải lại chứng chỉ bất cứ lúc nào.

- Đáp án chỉ lưu dạng băm cyrb53 (Python `lib_web.cyrb53` khớp từng bit với JS). Mã chứng chỉ =

  băm(khoa_cc | bài | họ tên không dấu | lớp) — kiểm tra ở `kiem-tra.html`.

- Giới hạn phải nói với giáo viên: web tĩnh → học sinh cố tình đọc mã nguồn vẫn dò được đáp

  án; đây là đánh giá quá trình, điểm chính thức để ở LMS.



## Lỗi hay gặp khi dựng



- Heredoc bash làm hỏng `\n`, dấu nháy → viết script vá ra file rồi chạy.

- Số liệu gõ tay lệch dữ liệu → mọi con số đọc từ `so_lieu.json` / tính lại từ CSV.

- Dữ liệu mô phỏng phải ghi rõ "mô phỏng", không gọi là "dữ liệu thật".



## Khối tương tác 2D/3D và giao diện DATA LAB (27/09/2026)



`assets/tuong_tac.js` (chép vào `_Web/assets/`), gọi bằng `c.tuong_tac(loai, tieu_de, huong_dan, **du_lieu)`:

`tra_bang` (thanh trượt qua các mốc đã tính sẵn, biểu đồ đường/cột, phân bố phụ) · `du_doan_tu` (gõ từ → xác suất từ

tiếp theo) · `phan_tan_3d` (Plotly, tải khi cần) · `loc_bang` (lọc + phép tính, hiện dòng lệnh pandas) · `histogram`

(đổi bins) · `chay_tung_dong` (code Python từng dòng — ghi thật bằng sys.settrace). Mọi số liệu phải do notebook/script

chạy thật tính trước. `lib_web.gan_phien_ban` gắn `?v=<băm>` cho CSS/JS để trình duyệt học sinh nhận bản mới.

Code trên web tắt ghép ký tự (ligature) để học sinh thấy đúng `>=`.



Khối thêm khi triển khai Module 05 – 15 (dùng lại được cho môn khác):

`keo_diem` (kéo chấm trên trục số → trung bình, trung vị, độ lệch chuẩn chia n) · `duong_thang` (kéo a, b → MSE) ·

`mat_3d` (mặt sai số Plotly + đường gradient descent) · `cong_tac` (bật/tắt từng bước, bảng tổ hợp tính sẵn) ·

`chia_du_lieu` (lưới ô: test_size, stratify, chia lại) · `bieu_do_hop` (cột × nhóm, tứ phân vị tính sẵn) ·

`phan_tan_2d` (chọn 2 cột → phân tán + r) · `knn` (kéo điểm mới, K, bật/tắt thang đo 0 – 1) · `mat_phang`

(điểm 3D + mặt phẳng, tô theo nhãn) · `nguong_nham_lan` (kéo ngưỡng → chấm từng mẫu + ma trận nhầm lẫn) ·

`chia_nhanh` (câu hỏi chia nhánh + Gini) · `nhan_bayes` (phép nhân Naive Bayes, làm mịn) · `kiem_dinh_cheo`

(k vòng trên lưới ô) · `can_tieu_chi` (trọng số tiêu chí → xếp hạng model) · `kmeans_buoc` (gán / dời tâm từng bước) ·

`me_cung` (Q-learning: số tập → mũi tên, đường đi) · `chuoi_du_bao` (cửa sổ ngày, bật/tắt đường dự báo, MAE) ·

`app_thu` (giả lập app Gradio, tra lưới model tính sẵn, chặn ngoài vùng dữ liệu) · `no_ron` (kéo w₁, w₂, b).

`tra_bang` có thêm `so2`, `ten_so2` (hai đường, vd train / test); `histogram` có `cot` (chọn cột) và `duong`

(đường trung bình, trung vị).



**Kiểm tra hình khi không mở được trình duyệt:** `python scripts/xem_tt.py baiNN` (chạy qua PowerShell — Edge chạy

ngầm, `--user-data-dir` tạm) chụp mọi khối tương tác của một bài ra PNG. Thử link nguồn bằng `curl -L` trước khi đăng.

Nguồn ưu tiên: SGK Toán 10, Google ML Crash Course, tài liệu chính thức pandas / scikit-learn / PyTorch / TensorFlow,

Khan Academy, Seeing Theory, Kaggle Learn; GfG chỉ để đọc thêm.

