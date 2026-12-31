# -*- coding: utf-8 -*-
"""Chen slide "Vi du — …" dung hinh quiz (Assets/Quiz) vao slide day — thay chot 06/10/2026.

- KHONG sua slide co san: chi THEM slide moi ngay sau (hoac truoc) slide neo theo tieu de.
- Bai co ban *_DayHoc.pptx thi chen vao ban do (ban day that), khong thi Slide_*.pptx.
- Sao luu file vao <bai>/_Backup/Slide truoc chen vi du/ truoc khi luu; bo qua file dang mo (PowerPoint khoa).
- Chay lai bao nhieu lan cung duoc: slide co tieu de da ton tai thi bo qua. Sau khi build_slide.py dung lai slide,
  chay lai script nay de chen lai.
Chay: python chen_vi_du_quiz.py [loc so bai, vd 05 26]
"""
import glob
import os
import shutil
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
GOC = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import lib_slide as L  # noqa: E402
from lib_slide import Inches, Presentation, TEAL, XANH_DAM, CHU  # noqa: E402

NGUON = "Hình do bài học tạo bằng code chạy thật; cùng loại với câu hỏi đọc hình trong quiz Canvas."
DAU = "[vi-du-quiz]"

# bai -> [(hinh hoac [hinh, hinh], ("sau" | "truoc", tieu de neo), tieu de slide, cau hoi, goi y cho thay)]
SPEC = {
    "01": [
        ("Quiz/Bang sau thiet bi", ("sau", "Chặng 2: chốt và ghi bài"), "Ví dụ — AI hay chỉ làm theo quy tắc?",
         "Thiết bị nào học từ dữ liệu? Thiết bị nào chỉ làm theo quy tắc cài sẵn?",
         "Đối chiếu cột “cách làm việc”: học từ dữ liệu / thói quen người dùng là AI; hẹn giờ, ngưỡng cố định thì không."),
        ("Quiz/Anh 6x6 so", ("sau", "Chặng 3: chốt và ghi bài"), "Ví dụ — Máy nhận ảnh thành các con số",
         "Ảnh 6 × 6 này thành bao nhiêu con số? Ô đen ứng với số mấy?",
         "36 con số; ô đen là 1, ô trắng là 0."),
        ("Quiz/Bieu do thanh do tin cay tieng chim", ("sau", "Chặng 3: chốt và ghi bài"),
         "Ví dụ — Đọc độ tin cậy của dự đoán",
         "Máy chọn loài nào? Độ tin cậy cao nhất có bảo đảm máy đoán đúng không?",
         "Máy chọn thanh dài nhất; độ tin cậy chỉ là mức chắc chắn của máy, vẫn có thể sai."),
        ("Quiz/Bang dem tu sau chu chuc", ("sau", "Chặng 4: chốt và ghi bài"), "Ví dụ — Đếm từ để đoán từ tiếp theo",
         "Sau chữ “chúc”, máy đoán từ nào? Xác suất của từ đó là bao nhiêu?",
         "Từ gặp nhiều nhất; xác suất = số lần gặp từ đó : tổng số lần (đọc trong bảng)."),
        ("Quiz/Bieu do cot giong noi theo vung", ("sau", "Chặng 5: chốt và ghi bài"),
         "Ví dụ — Dữ liệu lệch thì kết quả lệch",
         "Vì sao một giọng vùng miền được nhận đúng ít hơn? Ai cần kiểm tra và sửa?",
         "Dữ liệu học có ít giọng vùng đó; người làm hệ thống cần bổ sung dữ liệu và kiểm tra lại."),
    ],
    "02": [
        ("Quiz/Duong trai cay theo so anh", ("sau", "Chặng 2: chốt và ghi bài"),
         "Ví dụ — Thêm ảnh học, độ chính xác tăng chậm dần",
         "Từ 20 lên 100 ảnh tăng nhiều hay ít hơn từ 1 000 lên 3 000 ảnh?",
         "Đoạn đầu tăng mạnh, đoạn sau chỉ tăng khoảng 1,5 điểm — thêm dữ liệu có ích nhưng chậm dần."),
        ("Quiz/Cot so anh moi loai", ("sau", "Chặng 3: chốt và ghi bài"), "Ví dụ — Loại nào có ít ảnh học?",
         "Model dễ đoán sai loại trái cây nào nhất? Nhóm nên làm gì?",
         "Loại có cột thấp nhất (ít ảnh nhất); bổ sung ảnh cho loại đó."),
        ("Quiz/Bang sau bai toan", ("sau", "Chặng 4: chốt và ghi bài"), "Ví dụ — Bài toán nào học theo cách nào?",
         "Dựa vào dữ liệu đang có, xếp sáu bài toán vào ba cách học.",
         "Có nhãn → có giám sát; không nhãn → không giám sát; thử và nhận thưởng / phạt → tăng cường."),
        ("Quiz/Bang hai model", ("sau", "Chặng 5: chốt và ghi bài"), "Ví dụ — Đánh giá trên ảnh mới",
         "Model nào nên đem dùng ngoài đường? Vì sao không chọn theo ảnh đã học?",
         "Chọn model đúng nhiều trên ảnh mới; model P 99% ảnh đã học nhưng 71% ảnh mới là học vẹt."),
    ],
    "04": [
        ("Quiz/Histogram chieu cao", ("sau", "Chốt 1"), "Ví dụ — Đọc biểu đồ tần số",
         "Khoảng chiều cao nào có nhiều bạn nhất? Mỗi cột cho biết điều gì?",
         "Cột cao nhất là khoảng 160–165 cm; mỗi cột là số học sinh có chiều cao trong khoảng đó."),
        ("Quiz/Phan tan dien tich gia", ("sau", "Chốt 1"), "Ví dụ — Đọc biểu đồ phân tán",
         "Mỗi chấm là gì? Diện tích tăng thì giá bán thay đổi thế nào?",
         "Mỗi chấm là một căn hộ; diện tích lớn hơn thì giá thường cao hơn (xu hướng đi lên)."),
    ],
    "05": [
        ("Quiz/Cot co giay", ("truoc", "Chặng 2 — Giá trị bất thường"), "Ví dụ — Tìm mốt trên biểu đồ cột",
         "Cỡ giày nào là mốt? Con nhìn vào đâu để biết?",
         "Cỡ 39 — cột cao nhất (15 đôi): giá trị xuất hiện nhiều nhất."),
        ("Quiz/Histogram thu nhap hai duong", ("truoc", "Chặng 3 — Độ lệch chuẩn"),
         "Ví dụ — Đường nào là số trung bình?",
         "Đường A hay đường B là số trung bình? Vì sao nó nằm lệch sang phải?",
         "Đường B: vài người thu nhập rất cao kéo trung bình sang phải; trung vị (A) ít bị ảnh hưởng."),
        ("Quiz/Ba dang bat thuong", ("truoc", "Chặng 3 — Độ lệch chuẩn"), "Ví dụ — Ba dạng giá trị bất thường",
         "Hình nào là bất thường toàn cục, theo bối cảnh, theo cụm?",
         "P: toàn cục (một điểm tách xa); Q: theo bối cảnh (tháng 12 nóng như hè); R: theo cụm."),
        ("Quiz/Tan so diem hai to", ("sau", "Ghi bài — Độ lệch chuẩn"),
         "Ví dụ — Cùng trung bình, khác độ lệch chuẩn",
         "Hai tổ cùng trung bình 6,5. Tổ nào có độ lệch chuẩn lớn hơn? Nhìn vào đâu để biết?",
         "Tổ N: các cột trải rộng từ khoảng 2 đến 10; tổ M dồn quanh 6–7 (độ lệch chuẩn 0,70 so với 1,58)."),
        ("Quiz/Bang game va deo kinh", ("sau", "Ghi bài — Xác suất và xác suất có điều kiện"),
         "Ví dụ — P(A | B) khác P(B | A)",
         "Tính P(đeo kính | chơi game trên 3 giờ) và P(chơi game trên 3 giờ | đeo kính). Vì sao khác nhau?",
         "30 : 50 = 60% và 30 : 80 = 37,5%. Mẫu số là nhóm đã biết (đứng sau dấu |), nên hai kết quả khác nhau."),
    ],
    "06": [
        ("Quiz/Bang nam cuon sach", ("sau", "Ghi bài: cách máy biểu diễn dữ liệu"), "Ví dụ — Bảng dữ liệu là ma trận",
         "Ba cột số của bảng tạo thành ma trận cỡ bao nhiêu? Vector của Sách 3 là gì?",
         "Ma trận 5 × 3; Sách 3 = (210, 60, 22)."),
        ("Quiz/Luoi bon diem", ("sau", "Ghi bài: Các tính khoảng cách giữa 2 vector"), "Ví dụ — Đo khoảng cách trên lưới",
         "Tính khoảng cách từ Q tới P và tới S. Điểm nào gần Q nhất?",
         "d(Q, P) = d(Q, R) = 5 m; d(Q, S) = √5 ≈ 2,24 m → S gần Q nhất."),
        (["Quiz/Bang bon ban so goc", "Quiz/Bang bon ban sau chuan hoa"], ("sau", "Chuẩn hóa dữ liệu cơ bản"),
         "Ví dụ — Trước và sau khi chuẩn hoá",
         "Trên số gốc, bạn nào gần A nhất? Sau khi đưa về 0–1 thì bạn nào gần A nhất?",
         "Số gốc: B (≈ 5,66) vì cột phút lấn át. Sau chuẩn hoá: C (≈ 0,33)."),
    ],
    "08": [
        ("Quiz/Bang khach xem phim", ("sau", "Chốt 1"), "Ví dụ — Feature và nhãn",
         "Muốn đoán khách có mua vé tháng sau không: cột nào là nhãn? Cột nào không được dùng làm feature?",
         "Nhãn: “Đã mua vé tháng sau?”. Cột “Số vé đã mua tháng sau” là thông tin tương lai — rò rỉ đáp án."),
        ("Quiz/Cot giao dich lech nhan", ("sau", "Chốt 2"), "Ví dụ — Dữ liệu lệch nhãn",
         "Model luôn đoán “Bình thường” đúng bao nhiêu phần trăm? Con số đó có chứng tỏ model tốt không?",
         "1960 : 2000 = 98% nhưng không bắt được giao dịch gian lận nào — độ chính xác đánh lừa."),
    ],
    "09": [
        ("Quiz/Tron phuong tien di hoc", ("sau", "Chốt 1"), "Ví dụ — Biểu đồ tròn",
         "Phương tiện nào được dùng nhiều nhất? Khi nào nên dùng biểu đồ tròn?",
         "Xe đạp 35%; dùng khi so các phần của một tổng (cộng lại 100%)."),
        ("Quiz/Hop gia ve ba hang", ("sau", "Chốt 1"), "Ví dụ — Biểu đồ hộp",
         "Hãng nào có trung vị giá vé thấp nhất? Hãng nào giá vé chênh lệch nhiều nhất?",
         "Hãng X trung vị thấp nhất; hãng Y hộp và râu dài nhất."),
        ("Quiz/Histogram giao hang", ("sau", "Chốt 2"), "Ví dụ — Biểu đồ lệch phải",
         "Biểu đồ lệch về phía nào? Số trung bình lớn hơn hay nhỏ hơn trung vị?",
         "Lệch phải (đuôi dài về phía nhiều phút); trung bình lớn hơn trung vị."),
        ("Quiz/Cot truc bi cat", ("sau", "Chốt 2"), "Ví dụ — Trục đứng bị cắt",
         "Cột N trông cao gấp nhiều lần cột M. Thực tế doanh thu chênh bao nhiêu phần trăm?",
         "50 so với 48 triệu: chỉ hơn khoảng 4%; trục bắt đầu từ 47 nên chênh lệch bị phóng to."),
    ],
    "10": [
        ("Quiz/Bon dam cham ABCD", ("sau", "Chốt 1"), "Ví dụ — Đọc hình dạng đám chấm",
         "Đám nào tương quan dương mạnh, âm, gần 0? Đám D có tương quan gần 0 nghĩa là không liên quan không?",
         "A dương mạnh, B âm, C gần 0. D hình chữ U: hệ số gần 0 nhưng vẫn liên quan (không phải đường thẳng)."),
        ("Quiz/Ban do nhiet quay nuoc", ("sau", "Chốt 1"), "Ví dụ — Bản đồ nhiệt tương quan",
         "Cặp cột nào liên quan mạnh nhất? Áo khoác bán liên quan thế nào với nhiệt độ?",
         "Nhiệt độ – ly nước 0,92; áo khoác – nhiệt độ −0,83 (trời nóng bán ít áo khoác)."),
    ],
    "12": [
        ("Quiz/Ba model P Q R", ("sau", "Chốt 2"), "Ví dụ — Học vẹt, chưa khớp, vừa khớp",
         "Model nào học vẹt, model nào chưa khớp, model nào nên chọn?",
         "P học vẹt (99% / 63%), Q chưa khớp (≈ mốc 56%), R vừa khớp (86% / 84%) — chọn R."),
    ],
    "13": [
        ("Quiz/Qua moi va 5 lang gieng", ("sau", "Chốt 1"), "Ví dụ — 5 láng giềng bỏ phiếu",
         "Với K = 5, quả mới là cam hay quýt? Con đếm phiếu thế nào?",
         "Đếm nhãn của 5 điểm nối nét đứt; nhãn nhiều phiếu hơn là dự đoán."),
        ("Quiz/Do chinh xac theo K moi", ("sau", "Chốt 2"), "Ví dụ — Chọn K",
         "Ở K = 1 hai đường khác nhau thế nào? Nên chọn K khoảng bao nhiêu?",
         "K = 1: 100% trên tập huấn luyện nhưng thấp trên tập kiểm định (học vẹt); chọn K nơi đường kiểm định cao nhất."),
    ],
    "15": [
        ("Quiz/Tien dien theo kWh", ("sau", "Chốt 1"), "Ví dụ — Đường hồi quy tiền điện",
         "Theo đường y = 3,1x + 14, hộ dùng 200 kWh trả khoảng bao nhiêu? Hệ số 3,1 nghĩa là gì?",
         "3,1 × 200 + 14 = 634 nghìn đồng; mỗi kWh thêm làm tiền tăng khoảng 3,1 nghìn."),
    ],
    "16": [
        ("Quiz/Sigmoid khach quay lai", ("sau", "Chốt 1"), "Ví dụ — Đường cong sigmoid",
         "Khách ghé khoảng bao nhiêu lần thì xác suất quay lại vượt 0,5?",
         "Khoảng 6 lần — nơi đường cong cắt vạch 0,5."),
        ("Quiz/Ma tran email lua dao", ("sau", "Chốt 2"), "Ví dụ — Đọc ma trận nhầm lẫn",
         "Có bao nhiêu email lừa đảo bị lọt? Kiểu sai nào nguy hiểm hơn?",
         "8 email lừa đảo bị đoán là bình thường (lọt); với email lừa đảo, bỏ sót nguy hiểm hơn báo nhầm."),
    ],
    "18": [
        ("Quiz/Cay di hoc do sau 2", ("sau", "Chốt 1"), "Ví dụ — Đọc một cây độ sâu 2",
         "Câu hỏi đầu tiên của cây là gì? Nhà cách 3 km và trời mưa thì cây đoán đi bằng gì?",
         "Gốc hỏi KhoangCach_km <= 4.6. 3 km → nhánh True; trời mưa (TroiMua = 1 > 0.5) → nhánh phải: XeBuyt."),
    ],
    "20": [
        ("Quiz/Phieu 15 cay khach moi", ("sau", "Chốt 1"), "Ví dụ — Rừng bỏ phiếu",
         "Rừng kết luận gì cho khách mới? Tỉ lệ 9 : 6 nói gì về độ chắc chắn?",
         "Rời app (9/15 = 60% phiếu) — đa số nhưng chưa áp đảo."),
        ("Quiz/Muc quan trong khach roi app", ("sau", "Chốt 2"), "Ví dụ — Mức quan trọng của các cột",
         "Cột nào giúp rừng nhiều nhất? “Quan trọng” có nghĩa là “gây ra” không?",
         "Số lần đăng nhập (0,48); quan trọng với model, không chứng minh quan hệ nhân quả."),
    ],
    "21": [
        ("Quiz/Bang tan suat da ngoai", ("sau", "Chốt 1"), "Ví dụ — Đếm để tính xác suất",
         "Trong 12 ngày đi dã ngoại có mấy ngày nắng? P(nắng | đi) bằng bao nhiêu?",
         "8 ngày; P(nắng | đi) = 8 : 12 ≈ 0,67."),
    ],
    "22": [
        ("Quiz/SVM hai loai ca phe", ("sau", "Chốt 1"), "Ví dụ — Đường phân chia và lề",
         "Ba điểm khoanh đỏ gọi là gì? Vì sao chúng quyết định đường phân chia?",
         "Vector hỗ trợ — nằm trên hai đường nét đứt; dời chúng thì lề và đường phân chia đổi."),
        ("Quiz/Linear va rbf hai vong tron", ("sau", "Chốt 2"), "Ví dụ — Kernel linear và rbf",
         "Vì sao kernel rbf đúng hơn hẳn trên dữ liệu hai vòng tròn lồng nhau?",
         "Một đường thẳng không tách được hai vòng tròn (63%); rbf tạo được biên cong (100%)."),
    ],
    "24": [
        ("Quiz/Hai model qua 5 phan", ("sau", "Chốt 1"), "Ví dụ — Điểm qua 5 phần",
         "Model nào có điểm trung bình cao hơn? Nếu chỉ chia một lần ở Phần 5 thì sẽ kết luận gì?",
         "Q cao hơn ở 4/5 phần; riêng Phần 5 hai model bằng nhau (75) — chia một lần dễ kết luận sai."),
        ("Quiz/GridSearch do sau cay", ("sau", "Chốt 2"), "Ví dụ — Dò độ sâu bằng kiểm định chéo",
         "Độ sâu nào được điểm cao nhất? Vì sao chỉ chấm tập kiểm tra sau khi chọn xong?",
         "max_depth = 4 (80%); chấm tập kiểm tra một lần cuối để con số không bị chọn theo."),
    ],
    "25": [
        ("Quiz/Bang sau model ung thu vu", ("sau", "Chốt 1"), "Ví dụ — So sáu model",
         "Nếu cần giải thích cho bác sĩ, con chọn model nào? Nếu chỉ cần điểm cao nhất thì sao?",
         "Giải thích được: hồi quy logistic (96,1%) hoặc cây sâu 3; điểm cao nhất: SVM rbf (97,5%) nhưng khó giải thích."),
    ],
    "26": [
        ("Quiz/Ba tam va hai diem moi", ("sau", "Chốt 1"), "Ví dụ — Gán điểm vào tâm gần nhất",
         "Điểm P và Q được gán vào nhóm của tâm nào?",
         "P → tâm A (khoảng cách² 5), Q → tâm C (khoảng cách² 5)."),
        ("Quiz/Khuyu tay cua hang sach", ("sau", "Chốt 2"), "Ví dụ — Đường khuỷu tay",
         "Chỗ gập của đường ở k bằng mấy? Vì sao không chọn k = 8?",
         "k = 4; sau đó đường gần như phẳng, thêm nhóm không giúp nhiều."),
        ("Quiz/Bang tam nhom khach ca phe", ("sau", "Chốt 2"), "Ví dụ — Đặt tên nhóm từ tâm",
         "Đặt tên cho ba nhóm khách A, B, C dựa vào tâm nhóm.",
         "A: khách quen (ghé 14 lượt/tháng); B: chi đậm, hay thử món mới; C: ít ghé, chi ít."),
    ],
    "28": [
        ("Quiz/Luoi bun hai duong", ("sau", "Chốt 1"), "Ví dụ — Tính tổng điểm hai đường",
         "Tính tổng điểm của đường A và đường B. Robot học lâu sẽ chọn đường nào?",
         "A: −6 − 1 + 10 = 3; B: −1 × 4 + 10 = 6 → chọn B dù dài hơn."),
        ("Quiz/Bang Q hanh lang 6 o", ("sau", "Chốt 2"), "Ví dụ — Đọc bảng Q",
         "Ở mỗi ô, robot khai thác sẽ đi hướng nào? Vì sao điểm Q tăng dần về phía đích?",
         "Luôn sang phải (Q phải lớn hơn); càng gần đích càng ít bước −1 và ít lần nhân 0,9."),
    ],
    "29": [
        ("Quiz/So do mang 3 5 2", ("sau", "Chốt 1"), "Ví dụ — Đếm tham số của mạng",
         "Mạng này có bao nhiêu trọng số? Thêm hệ số chặn thì có bao nhiêu tham số?",
         "Trọng số 3 × 5 + 5 × 2 = 25; thêm 5 + 2 hệ số chặn = 32 tham số."),
        ("Quiz/Loss mang lon it du lieu", ("sau", "Chốt 2"), "Ví dụ — Dấu hiệu học vẹt",
         "Từ khoảng epoch nào mạng bắt đầu học vẹt? Nên dừng ở đâu?",
         "Khoảng epoch 40 – 50: loss kiểm tra thấp nhất rồi tăng, trong khi loss huấn luyện vẫn giảm."),
        ("Quiz/Ba learning rate", ("sau", "Chốt 2"), "Ví dụ — Chọn learning rate",
         "Đường nào học quá chậm, đường nào nhảy quá đà, đường nào vừa?",
         "0,001: quá chậm (gần nằm ngang); 12: vọt lên rồi kẹt; 1: giảm đều về gần 0."),
    ],
    "30": [
        ("Quiz/Kem theo ngay", ("sau", "Chốt 1"), "Ví dụ — Chuỗi có mùa vụ",
         "Số ly kem lên xuống lặp lại thế nào? Phần nào nên dùng để kiểm tra model?",
         "Cao vào mùa hè, thấp mùa đông, lặp mỗi năm; kiểm tra trên phần sau cùng (2024), không xáo trộn."),
        ("Quiz/Bang du bao kem 5 ngay", ("sau", "Chốt 2"), "Ví dụ — So model với mốc",
         "Tính MAE của mốc “giống hôm qua” và của hồi quy trong 5 ngày. Model có đáng dùng không?",
         "Mốc: 208 : 5 = 41,6 ly; hồi quy: 94 : 5 = 18,8 ly → model tốt hơn mốc."),
    ],
    "31": [
        ("Quiz/Giao dien app gia xe", ("sau", "Chốt 1"), "Ví dụ — Tìm lỗi trên giao diện",
         "Ô ① và ô ③ có lỗi gì? Con sửa thế nào?",
         "① thanh trượt 0 – 40 năm rộng hơn dữ liệu 1 – 12; ③ số thô, âm, không đơn vị → Slider(1, 12) và câu chữ."),
        ("Quiz/Gia xe ngoai vung du lieu", ("sau", "Chốt 2"), "Ví dụ — Đoán ngoài vùng dữ liệu",
         "Vì sao xe 20 năm tuổi bị đoán giá âm? App nên xử lý thế nào?",
         "Đường hồi quy kéo dài ra ngoài vùng 1 – 12 năm; app nên chặn và báo “ngoài phạm vi dữ liệu”."),
    ],
}


def tieu_de(s):
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            return " ".join(sh.text_frame.text.strip().split("\n")[0].split())
    return ""


def tim(prs, neo):
    neo = " ".join(neo.split())
    for i, s in enumerate(prs.slides):
        if tieu_de(s).startswith(neo):
            return i
    return None


def ve(prs, hinh, td, cau, goi_y):
    s = L.slide(prs, td, icon_khoa="quan_sat")
    ds = hinh if isinstance(hinh, list) else [hinh]
    kt = []
    for h in ds:
        with Image.open(L.anh(h)) as im:
            kt.append(im.size)
    rong = len(ds) > 1 or kt[0][0] / kt[0][1] > 2.0
    if rong:   # hinh ngang / hai hinh: dat tren, cau hoi ben duoi
        o_w = 11.8 / len(ds) - (0.2 if len(ds) > 1 else 0)
        for j, (h, (iw, ih)) in enumerate(zip(ds, kt)):
            sc = min(o_w / iw, 3.9 / ih)
            w, hh = iw * sc, ih * sc
            x0 = 0.75 + j * (o_w + 0.4) + (o_w - w) / 2
            L.H_(s, h, x=Inches(x0), y=Inches(1.4 + (3.9 - hh) / 2), w=Inches(w), h=Inches(hh))
        L.hop(s, Inches(.75), Inches(5.45), Inches(3.2), Inches(.4), "QUAN SÁT VÀ TRAO ĐỔI", size=15, bold=True,
              color=TEAL)
        L.hop(s, Inches(.75), Inches(5.85), Inches(11.8), Inches(.75), cau, size=21, bold=True, color=XANH_DAM)
    else:      # giong slide "Quan sat va trao doi" cua khoa
        iw, ih = kt[0]
        sc = min(7.15 / iw, 4.6 / ih)
        w, hh = iw * sc, ih * sc
        L.H_(s, ds[0], x=Inches(.75 + (7.15 - w) / 2), y=Inches(1.5 + (4.6 - hh) / 2), w=Inches(w), h=Inches(hh))
        L.hop(s, Inches(8.25), Inches(2.0), Inches(4.2), Inches(.45), "QUAN SÁT VÀ TRAO ĐỔI", size=15, bold=True,
              color=TEAL)
        L.hop(s, Inches(8.25), Inches(2.65), Inches(4.2), Inches(2.9), cau, size=22, bold=True, color=XANH_DAM)
    L.hop(s, Inches(.75), Inches(6.7), Inches(11.7), Inches(.25), NGUON, size=10.5, color=CHU)
    try:
        L.them_notes(s, "%s Gợi ý: %s\nHỏi 1–2 cặp trả lời trước khi nói đáp án.\n%s" % (DAU, goi_y, NGUON))
    except AttributeError:      # ban thay lam tay khong co o ghi chu trong notes master
        THIEU_NOTES.append(td)
    return s


THIEU_NOTES = []


def chen(bai, ds):
    th = glob.glob(os.path.join(GOC, "[0-9][0-9]. *", "Lesson %s*" % bai))
    th = [t for t in th if os.path.isdir(t)]
    assert len(th) == 1, (bai, th)
    d = th[0]
    f = (glob.glob(os.path.join(d, "Slide_*_DayHoc.pptx")) or glob.glob(os.path.join(d, "Slide_*.pptx")))[0]
    try:
        open(f, "r+b").close()
    except PermissionError:
        print("BO QUA (file dang mo):", os.path.basename(f))
        return 0
    L.dat_bai(d)
    prs = Presentation(f)
    co = {tieu_de(s) for s in prs.slides}
    them = 0
    cuoi = {}
    for hinh, (kieu, neo), td, cau, goi_y in ds:
        if " ".join(td.split()) in co:
            continue
        i = tim(prs, cuoi.get((kieu, neo), neo) if kieu == "sau" else neo)
        if i is None:
            print("  KHONG THAY NEO '%s' trong %s" % (neo, os.path.basename(f)))
            continue
        ve(prs, hinh, td, cau, goi_y)
        lst = prs.slides._sldIdLst
        moi = lst[-1]
        lst.remove(moi)
        lst.insert(i + 1 if kieu == "sau" else i, moi)
        if kieu == "sau":
            cuoi[(kieu, neo)] = td
        them += 1
    if them:
        bk = os.path.join(d, "_Backup", "Slide truoc chen vi du")
        os.makedirs(bk, exist_ok=True)
        if not os.path.exists(os.path.join(bk, os.path.basename(f))):
            shutil.copy2(f, bk)
        prs.save(f)
    print("Bai %s: them %d slide vi du -> %s (%d slide)" % (bai, them, os.path.basename(f), len(prs.slides)))
    return them


if __name__ == "__main__":
    loc = sys.argv[1:]
    tong = sum(chen(b, ds) for b, ds in SPEC.items() if not loc or b in loc)
    print("TONG:", tong)
    if THIEU_NOTES:
        print("Khong ghi duoc ghi chu (file khong co o notes):", THIEU_NOTES)
