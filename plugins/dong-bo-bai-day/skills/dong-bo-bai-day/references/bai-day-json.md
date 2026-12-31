# Các trường của `bai_day.json`

Đọc trọn một bài mẫu trong `mau/` trước khi viết: `tin_hoc_10_hoi_quy.json` (Tin học) hoặc `khtn_7_quang_hop.json` (Khoa học tự nhiên). Bài mới phải **chi tiết ngang bài mẫu**. Bộ dựng đếm và dừng nếu thiếu.

File dài. Viết từng phần bằng một script Python nhỏ (mỗi phần một biến, cuối cùng `json.dump`), dễ sửa hơn viết một lần cả file.

## Mức tối thiểu

| Phần | Ít nhất |
|---|---|
| `kien_thuc` | 3 chặng; mỗi chặng có định nghĩa hoặc bảng ví dụ và 2 câu hỏi; 2 chặng có `vi_du_bang`; 2 chặng có `loi_hay_gap`; 1 phần `thu` |
| `ngan_hang_web` | 10 câu một đáp án, 4 nhiều đáp án, 2 sắp xếp, 2 điền từ, 2 đúng sai |
| `slide` | 14 trang, 6 kiểu khác nhau, 3 trang `tu_kiem_tra`, 3 trang có hình |
| `video` | 9 cảnh, 300 tiếng lời đọc, 6 cảnh có hình, bảng hoặc công thức; 1 cảnh cho học sinh dừng lại tự làm |
| `quiz` | 5 câu NB, 5 câu TH, 3 câu VD; mỗi câu đúng 3 đáp án sai, hoặc là câu điền số |
| `thao_luan` | 2 bài nhóm có tình huống và kết quả cần thấy; ít nhất 1 bài có đáp án mẫu |
| `phieu` | 4 câu, có dòng làm mẫu và phần nâng cao |
| `so_tay`, `bao_cao` | 4 phần; 3 phần |

Giáo viên muốn bản ngắn thì thêm `"gon": true`. Khi đó bộ dựng không đếm nữa.

## Thông tin chung

| Trường | Ý nghĩa |
|---|---|
| `ma`, `nhan` | `T22` đứng đầu tên file (không dấu cách); `Tuần 22` hiện trên trang |
| `mon`, `lop`, `ten`, `truong`, `khoa`, `ds_lop` | `ds_lop` là danh sách lớp để học sinh chọn trên web |
| `thoi_luong`, `tong_phut` | Tổng phút của `tien_trinh` phải bằng `tong_phut` |
| `cau_hoi_lon`, `san_pham` | Câu hỏi mở bài; thứ học sinh có được cuối bài |
| `bia` | Bìa slide: `{hinh, the: [{ten, noi}]}` (2 thẻ) |
| `logo`, `logo_trang` | Đường dẫn ảnh, không bắt buộc |
| `muc_tieu` | `K: [..]`, `U: {generalization, khai_niem: [{ten, cau_hoi}]}`, `D: [..]`. Mã K1, U1, D1… đánh theo thứ tự |
| `tien_trinh` | `{ten, phut, gv, hs, ma}` |
| `chuan_bi`, `phan_hoa` | Danh sách việc chuẩn bị; `{nhom, cach}` |

## `kien_thuc`: mỗi mục là một chặng trên web và một thẻ trên Canvas

`ten`, `ten_ngan`, `ma`, `phut`, `muc_tieu`, `khoi_dong` (câu hỏi mở đầu), `dan: [..]`, `dinh_nghia: [{ten, html}]`, `y: [..]`, `nhan_manh`, `hinh`, `vi_du_bang: {tieu_de, de, cot, dong, nhan_manh: [số dòng], ket_luan}`, `thu: [..]`, `loi_hay_gap: [..]`, `tom_tat`, `hoi: [..]`.

`thu` (học sinh tự thử):

- `xep_loai`: `{ten, huong_dan, nhom: [2 nhóm], goi_y, muc: [{cau, nhom, vi_sao}]}`. Hợp mọi môn.
- `tung_buoc`: `{ten, huong_dan, nhan_chon, cot, lua_chon: [{nhan, dong: [[..]]}]}`. Hiện từng dòng theo lựa chọn.
- `duong_thang`: `{ten, huong_dan, diem, a, b, buoc, truc}`, `a` và `b` là `[nhỏ nhất, lớn nhất, ban đầu]`.

## Câu hỏi trên web (`hoi` và `ngan_hang_web`)

| `k` | Trường |
|---|---|
| `mc` | `hoi, dung, sai: [3], giai, goi_y` |
| `ma` | `hoi, dung: [..], sai: [..], giai`. Nêu rõ số đáp án trong câu hỏi |
| `sx` | `hoi, buoc: [theo thứ tự đúng], giai` |
| `dd` | `hoi, mau: "Chữ {0} rồi {1}", o: [[đúng, nhiễu, nhiễu], ..], giai` |
| `ds` | `hoi, dung: true/false, giai` |

`goi_y` hiện khi sai lần đầu, `giai` hiện từ lần hai. Gợi ý không được nói luôn đáp án. Không lặp lời câu hỏi.

## `slide`: mỗi trang có `kieu, nhan, tieu_de, chot, ghi_chu`

`nhan` là loại hoạt động ở góc phải (Khởi động, Khái niệm, Thực hành…). `chot` là câu chốt ở thanh dưới. `ghi_chu` là lời nhắc giáo viên. Bìa, trang mục tiêu và trang đáp án tự sinh.

| `kieu` | Trường riêng |
|---|---|
| `hoi` | `hinh, hoi, the` |
| `cong_thuc` | `o: [{ky, ten, phu}], dau: ["=", "+"], the` |
| `hinh` | `hinh`, kèm `the` hoặc `buoc` |
| `bang` | `cot, dong, nhan_manh`, kèm `the` hoặc `buoc` |
| `so_sanh` | `hai: [{ten, mau, noi}]` hoặc `hai: [{ten, cot, dong, nhan_manh}]` |
| `buoc` | `buoc: [{ten, phu}], the` |
| `the` | `the: [{ten, noi, mau}]` |
| `so_lon` | `so, y, the` |
| `tu_kiem_tra` | `cau`: số thứ tự câu trong `quiz`, đếm từ 1 |
| `ghi_nho` | `y: [3 ý], the` |
| `video` | `buoc` |

`mau`: `teal`, `xanh`, `cam`, `do`.

## `video`: mỗi cảnh `{tieu_de, loi}` kèm một trong các phần

`y: [..]`, `hinh`, `the: [{ten, noi}]`, `bang: {cot, dong}`, `cong_thuc`, `buoc: [..]`, `so_sanh: [{ten, y}, {ten, y}]` (nên làm trước, đừng làm sau), `thu` kèm `dung_lai` (số giây chờ). `nhan`: chữ nhỏ góc phải. `nhan_vat`: `chi`, `nghi`, `vui`, `vay`. Cảnh đầu là bìa.

Lời viết theo cách đọc: "y bằng mười lăm nhân x". Hai câu ngắn hơn một câu dài.

Giọng đọc: có `loi_doc/01.mp3`, `02.mp3`… cạnh `bai_day.json`, đủ mọi cảnh, thì dùng giọng đó (thầy cô tự thu hoặc tạo bằng công cụ khác). Không có thì dùng VieNeu, một giọng cho cả tiếng Việt và tiếng Anh, chạy trên máy.

Quy tắc viết `loi` để đọc đúng tiếng Anh:

| Trường hợp | Viết | Không viết |
|---|---|---|
| Từ tiếng Anh | `Canvas`, `Regression`, `rubric` | `can vợt`, `ri-grét-sừn` |
| Từ trùng mặt chữ tiếng Việt | `<en>Do</en>`, `<en>can</en>` | `Do`, `can` |
| Chữ viết tắt đọc từng chữ | `<en>K U D</en>` | `KUD`, `ca u đê` |
| Cụm hoặc câu tiếng Anh | `<en>What do you see?</en>` | để trần, dễ lẫn hai thứ tiếng |

Thẻ `<en>` tự bị bỏ khỏi phụ đề. Soát bằng `doc_loi.py --xem bai_day.json`: đọc cột phiên âm, từ nào bị báo thì thêm thẻ. Đổi giọng: thêm `"giong": "Tên giọng"` ở ngoài cùng `bai_day.json`; mặc định là Hải Đăng.

Dùng hình của skill khác thay người que: thêm `"phim": "video_rieng/phim.mp4"` ở ngoài cùng. Mỗi cảnh chỉ cần `tieu_de`, `loi` (và `dung_lai` ở cảnh cho học sinh tự làm). Xem [video-theo-mon.md](video-theo-mon.md).

## `quiz`: `{nhom, hoi, dung, sai: [3], giai, ma}`

`nhom`: `NB` nhận biết, `TH` thông hiểu, `VD` vận dụng. Câu điền số dùng `so` (và `sai_so` nếu cho lệch) thay cho `dung`, `sai`. Mỗi lần làm, Canvas rút 4 câu NB, 4 câu TH, 2 câu VD.

## `chang`: `{ten, phut, y_chinh, hinh_thuc, kien_thuc: [số thứ tự], dan_do, hoat_dong}`

Mỗi chặng thành một trang Canvas có thanh điều hướng. `hoat_dong`: `{loai, ten, mo_ta, ma, buoc?, link?}`.

| `loai` | Trên Canvas thành |
|---|---|
| `web` | Nút mở trang. Không ghi `link` thì lấy website vừa đăng |
| `video` | Video nhúng. Không ghi `link` thì dùng video tự dựng |
| `phieu` | Nút tải phiếu học tập |
| `thao_luan` | Discussion riêng, xem dưới |
| `bai_tap` | Assignment có rubric, phiếu báo cáo, sổ tay |
| `chung_chi` | Assignment nộp ảnh chứng chỉ; thêm `nang_cao` |
| `quiz` | Quiz, 2 lần, lấy điểm cao |
| `tom_tat` | Trang tóm tắt kiến thức |

`thao_luan`: `tieu_de, phut, nhom, tinh_huong, cho_san: {cot, dong}, buoc, phan_viec, ket_qua, goi_y, mau_cau, dap_an: {mau, nhin_ky, so_lai}`. Tình huống phải có việc để làm (tìm lỗi, tìm quy tắc, dự đoán), không chỉ "chia sẻ suy nghĩ".

Mỗi bài có đúng một `bai_tap`, một `quiz`.

## Bài làm của học sinh

- `phieu`: `{phan?, cau, ma, dong, bang?: {dau, hang, lam_mau: [số dòng], dap_an}, buoc?, goi_y?, nang_cao?, dap_an}`.
- `bai_tap`: `{ten, phu, diem, han?, han_chu, kieu_nop?, tinh_huong, nhiem_vu, vi_du: {cot, dong}, muc_do: [{ten, viec}], goi_y, tu_kiem, cach_nop, tieu_chi}`. `han` theo giờ UTC: 22h Việt Nam là `...T15:00:00Z`. `vi_du` lấy tình huống khác để học sinh không chép.
- `tieu_chi`: `{ten, ma, diem, muc: [{diem, mo_ta}]}`: ít nhất 3 mức, giảm dần, mức cuối 0 điểm. Tổng bằng `diem`.
- `so_tay`: `{ten, gioi_thieu, phan: [{ten, y, bang?, code?, hinh?, ket_qua?, cua_ban?}]}`. Làm trọn một **ví dụ khác** với bài tập; `cua_ban` chỉ chỗ áp dụng vào bài của học sinh. Có `code` thì phải chạy thật để lấy `ket_qua`.
- `bao_cao`: `{ten, huong_dan?, bang?: {cot, dong}, cau: [..], dong}`.

## `hinh`: luôn kèm `mo_ta` cho người dùng trình đọc màn hình

- `{"loai": "anh", "tep": "hinh/x.png"}`: đường dẫn tính từ thư mục chứa `bai_day.json`. Chỉ dùng hình giáo viên có quyền dùng, hoặc tự vẽ bằng SVG rồi chụp lại.
- `{"loai": "so_do", "o": ["Bước 1", "Bước 2", "Bước 3"]}`: sơ đồ mũi tên, 2 đến 4 ô.
- `{"loai": "do_thi", "diem": [[1, 2]], "duong": [[a, b]], "truc": ["x", "y"], "lech": false}`: bỏ `lech` thì vẽ vạch đỏ từ điểm tới đường. Hợp với số nhỏ; số lớn thì vẽ hình riêng.
