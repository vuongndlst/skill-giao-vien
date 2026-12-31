# KHUNG CHUẨN CHO BUỔI THỰC HÀNH NHÓM

Áp dụng cho TH1 → TH6 và dự án cuối khoá. Mọi buổi thực hành dùng chung khung này, chỉ thay
dự án, dữ liệu và câu hỏi.

## 1. Hai hình thức

| Hình thức | Khi nào | Thời lượng | Sản phẩm |
|---|---|---|---|
| **Thực hành nhanh** — trong bài lý thuyết | Kỹ thuật vừa học áp dụng được ngay trên dữ liệu nhỏ, không cần báo cáo slide | 15–25 phút, cặp đôi | Notebook + 3 câu chia sẻ miệng |
| **Tiết thực hành riêng** — buổi TH | Dự án trọn quy trình từ khám phá tới đánh giá, dữ liệu ngoài | 1 tiết 80 phút (hoặc 2 tiết nếu dữ liệu lớn) | Notebook + slide Canva 5 phút |

## 2. Tiến trình một tiết thực hành riêng (80 phút)

| Phút | Việc | Ai làm |
|---|---|---|
| 0 – 8 | Giới thiệu dự án: video / trang Science Buddies, câu hỏi, dữ liệu. Chia vai. | GV mở đầu, nhóm chia vai |
| 8 – 50 | Làm notebook theo 6 bước. Người trình bày làm slide song song từ phút 30. | Nhóm |
| 50 – 75 | Báo cáo: mỗi nhóm **5 phút** + 1 phút vấn đáp (GV gọi ngẫu nhiên một thành viên giải thích một đoạn code). | Nhóm, cả lớp |
| 75 – 80 | GV nhận xét chung, nhắc nộp bài. | GV |

Lớp đông, không đủ giờ báo cáo hết: một nửa số nhóm báo cáo trong tiết, nửa còn lại báo cáo đầu buổi sau.

## 3. Sáu bước bắt buộc (notebook và slide cùng thứ tự)

1. **Khám phá** — số dòng × cột, mỗi dòng là gì, cột target.
2. **Làm sạch** — ô trống, dòng trùng, giá trị phi lý, chữ viết nhiều kiểu; ghi số dòng trước/sau.
3. **EDA** — hai biểu đồ trả lời câu hỏi dự án, mỗi biểu đồ một câu nhận xét có số.
4. **Model** — chia train/test, huấn luyện, đo trên tập test. *(Buổi chưa học model: thay bằng "Kết luận từ dữ liệu".)*
5. **Đánh giá** — so với mốc đoán bừa, model sai ở đâu, hạn chế của dữ liệu.
6. **Nhật ký AI** — hỏi AI gì, AI trả lời gì, nhóm kiểm chứng và sửa gì.

## 3b. Nhận xét khách quan, khoa học

- Mỗi nhận xét đi kèm **con số** và **cỡ nhóm**.
- Chỉ nói điều số liệu cho thấy: “đi cùng nhau”, “liên quan” — **không** nói “gây ra” khi chưa có thí nghiệm.
- Luôn so với **mốc** (cả khối, đoán bừa, luôn đoán nhãn nhiều nhất).
- Nêu **hạn chế**: dữ liệu mô phỏng, ít dòng, lệch nhãn, thiếu cột quan trọng.

## 4. Vai trò trong nhóm (đổi vai mỗi buổi)

| Vai | Việc chính |
|---|---|
| Người lo dữ liệu | Đọc mô tả dữ liệu, dẫn bước 1–2 |
| Người viết code | Gõ notebook, giữ code chạy được từ đầu tới cuối |
| Người kiểm chứng | Kiểm tra từng con số, đối chiếu phần AI viết, ghi nhật ký AI |
| Người trình bày | Làm slide Canva, trình bày 5 phút |

## 5. Dùng AI

- **Được phép** dùng AI để hỏi, gợi ý code, giải thích lỗi.
- Phải ghi **nhật ký AI** (bước 6 và slide 8).
- **Không hiểu thì không đưa vào.** Khi vấn đáp, bất kỳ thành viên nào cũng có thể được hỏi về bất kỳ đoạn code nào.

## 6. Nộp bài trên Canvas

1. **Link slide Canva** — chế độ *Bất kỳ ai có liên kết · Xem*.
2. **Link notebook Colab** — *Bất kỳ ai có đường liên kết · Người xem*.

Mỗi nhóm nộp **một lần**, ghi tên đủ thành viên.

## 7. Rubric chấm (10 điểm, dùng chung)

| Tiêu chí | Điểm | Tốt (đủ điểm) | Khá | Cần cố gắng | Chưa đạt |
|---|---|---|---|---|---|
| Quy trình dữ liệu | 3,0 | Khám phá, làm sạch, EDA đủ; mỗi bước ghi rõ vấn đề và cách xử lý | Đủ bước nhưng làm sạch sơ sài hoặc thiếu số liệu trước/sau | Thiếu một bước; biểu đồ không có nhận xét | Chỉ chạy code mẫu, không có bước nào của nhóm |
| Model và đánh giá | 2,5 | Chia train/test, có chỉ số, so với mốc đoán bừa, chỉ ra model sai ở đâu | Có chỉ số và chia train/test, thiếu so sánh mốc | Có model nhưng đo trên chính dữ liệu train | Không có model hoặc không chạy được |
| Trình bày | 2,0 | Đúng 5 phút, đủ các phần, biểu đồ đủ nhãn, kết luận trả lời câu hỏi | Quá giờ ≤ 1 phút hoặc một biểu đồ thiếu nhãn | Slide nhiều chữ, đọc slide, kết luận mơ hồ | Không trả lời được câu hỏi của dự án |
| Hiểu và vấn đáp | 1,5 | Thành viên được gọi ngẫu nhiên giải thích đúng code và kết quả | Giải thích đúng nhưng cần gợi ý | Chỉ một bạn giải thích được | Không bạn nào giải thích được phần mình làm |
| Hợp tác và nhật ký AI | 1,0 | Vai trò rõ; nhật ký AI đủ hỏi gì, AI trả lời gì, nhóm kiểm chứng gì | Có nhật ký nhưng thiếu phần kiểm chứng | Nhật ký sơ sài hoặc chỉ một bạn làm | Không có nhật ký AI / không rõ ai làm gì |

Buổi chưa có model (TH1): tiêu chí 2 chấm **"Kết luận từ dữ liệu"** — kết luận có số liệu đi kèm và nêu được hạn chế.

## 8. File trong thư mục này

| File | Dùng để |
|---|---|
| `Template_BaoCao_ThucHanh.pptx` | Khung 8 phần (mỗi phần 1–2 slide, số slide tuỳ dự án) + slide hướng dẫn + slide rubric. Học sinh nhập vào Canva |
| `BaoCao_Mau_ThucHanh.pptx` | Một báo cáo hoàn chỉnh để tham khảo (bảng khối 10, dữ liệu mô phỏng) |
| `Template_Notebook_ThucHanh.ipynb` | Khung notebook 6 bước |
| `Notebook_Mau_ThucHanh.ipynb` | Notebook đi kèm báo cáo mẫu — đã chạy thử 0 lỗi |
| `_Scripts/build_mau.py` | Sinh lại toàn bộ file trên; mọi con số tính từ dữ liệu |

## 9. Sáu buổi thực hành dự kiến

| Buổi | Sau bài | Dự án | Nguồn ý tưởng | Dữ liệu | Có model? |
|---|---|---|---|---|---|
| TH1 | 9 | Mạng xã hội và sức khoẻ tinh thần — phần dữ liệu | Science Buddies AI p029 | **Đã dựng.** Kaggle *Social Media and Mental Health* (khảo sát 2022, 481 dòng, ODbL), bản sao `_Web/du-lieu/smmh.csv`; bộ Science Buddies dùng đã bị gỡ khỏi Kaggle | Không — EDA và kết luận |
| TH2 | 11 | Phân loại khối u lành/ác bằng KNN | Science Buddies AI p010 | **Đã dựng.** `sklearn.datasets.load_breast_cancer` (có sẵn, offline, CC BY 4.0) | KNN |
| TH3 | 13 | Mạng xã hội và sức khoẻ tinh thần — phần model | Science Buddies AI p029 | Như TH1 (`smmh.csv`) | Logistic |
| TH4 | 14 | Phân loại động vật | Science Buddies AI p018 | Bộ Zoo (UCI) — cần xác minh link | Cây quyết định |
| TH5 | 17 | Nước có uống được không? | Science Buddies AI p019 | Bộ Water Potability — cần xác minh link | Random Forest |
| TH6 | 20 | Gom nhóm bài hát thành playlist | Science Buddies AI p012 | Bộ Spotify songs — cần xác minh link | K-Means |

Trang Science Buddies có kiểm tra chống bot nên chưa mở trực tiếp được để lấy link dữ liệu và
video gốc; dữ liệu sẽ được xác minh (tải thử, đếm dòng/cột) khi dựng từng buổi.
