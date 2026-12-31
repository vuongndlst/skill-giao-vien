---
name: van-phong-hoc-lieu
description: Viết và rà văn phong học liệu lập trình tiếng Việt cho học sinh THCS (web bài học, slide, phiếu nhiệm vụ, lời nhân vật Bit) theo cách các trang dạy code cho thiếu nhi viết (Code.org, Scratch, Khan Academy, Raspberry Pi Projects, PRIMM) — câu ngắn mở bằng động từ, một việc mỗi bước, đoán rồi chạy, phản hồi chỉ chỗ cần nhìn; loại "văn AI" (humanizer), gạch câu yếu (red-pen), tự sửa tới khi sạch, chặn từ cấm tự động bằng kiem_van_phong.py, kiểm chứng mọi code và số liệu bằng chạy thật. Dùng khi soạn hoặc sửa chữ trên web/slide/phiếu cho học sinh, khi giáo viên chê "chữ khó hiểu", "văn AI", "rối", hoặc trước khi giao học liệu.
---

# Văn phong học liệu lập trình cho học sinh

Thầy Vương (LSTS, Tin học khối 8) chốt ngày 18–19/10/2026: học liệu phải **dễ đọc như Code.org**, không có "văn AI", đúng thuật ngữ. Skill này là quy trình 10 bước, chạy theo thứ tự, lặp tới khi sạch.

## 1. Viết theo cách các trang dạy code cho thiếu nhi

| Trang | Họ làm gì | Áp dụng |
|---|---|---|
| **Code.org** (Hour of Code, CS Discoveries) | Mỗi màn một mục tiêu; hướng dẫn 1–2 câu mệnh lệnh; nhân vật nói ngắn; có màn **Predict** rồi mới Run | Mỗi tab một việc; Bit nói ≤ 2 câu; tab **Đoán rồi chạy** |
| **Scratch Tutorials** | Mỗi thẻ một bước + hình; động từ đầu câu ("Kéo…", "Bấm…") | Câu mở bằng động từ: *Chọn, Bấm, Sửa, Kéo, Nhìn* |
| **Khan Academy** | "Talk-through" ngắn rồi thử ngay; bạn trợ giúp lỗi chỉ chỗ sai, không đưa đáp án | Phản hồi sai: chỉ **dòng** cần nhìn; gợi ý 2 mức |
| **Raspberry Pi Projects / PRIMM** | Predict → Run → Investigate → Modify → Make; "Test your code" ở cuối mỗi bước | Đoán trước khi chạy, so ngay; luôn có test case |

Nguyên tắc rút ra:
- **Một việc mỗi bước.** Không giảng trước khi học sinh thử. Cú pháp chỉ đưa ở tab Ghi nhớ, sau khi đã thấy chạy.
- **Câu ngắn** (≤ 20 chữ cho học sinh, tối đa 25). Mỗi màn tối đa 2 câu dẫn.
- **Mở bằng động từ**, nói rõ *làm gì · được gì · kiểm tra thế nào*.
- **Bám số dòng** của code đang hiện: "Dòng 7 …".
- **Phản hồi:** đúng → "Đúng." + 1 lý do; sai → chỉ chỗ cần nhìn, không chê, không đưa đáp án ngay. Đoán sai là bình thường: "Đoán sai cũng không sao, chạy xong bạn sẽ biết!".
- **Xưng hô:** Bit xưng "mình", gọi "bạn"; lời thầy (slide, phiếu, thẻ ✋) gọi "con"; không bao giờ "em/các em".

## 2. Quy trình 10 bước (chạy trước khi giao)

1. **/humanizer — bỏ dấu hiệu văn AI** (5 nhóm dấu hiệu, chuyển thể tiếng Việt từ Wikipedia *Signs of AI writing* và checklist humanizer: `references/dau-hieu-van-ai.md`). Xoá câu mở rỗng ("Hãy cùng…", "Bạn có biết…"), tính từ khen rỗng ("vô cùng thú vị"), ẩn dụ sáo ("chìa khoá", "hành trình khám phá", "mở ra cánh cửa"), câu tổng kết thừa ("Tóm lại…").
2. **/red-pen — gạch câu yếu.** Câu nào không nói *ai làm gì, kết quả gì* thì sửa hoặc xoá. Gạch câu dài > 25 chữ, câu bị động không chủ thể, câu giải thích trước khi học sinh thử.
3. **/self-critique — tự sửa tới khi sạch.** Đọc lại như một học sinh lớp 8: có từ nào chưa học? có bước nào phải đoán ý? Sửa, rồi chạy lại bước 5.
4. **/humanizer lần 2.** Đọc to; câu nào nghe như máy dịch hoặc quảng cáo thì viết lại bằng lời thầy nói trên lớp.
5. **/auto-block-banned-words — chặn từ cấm tự động:**
   ```
   python scripts/kiem_van_phong.py <thư mục nguồn bài> --canh-bao
   ```
   Thoát mã 1 nếu còn LỖI (từ văn AI, xưng "em", thuật ngữ sai). Cảnh báo: câu dài, nhiều "!", nhiều "—", từ nên tránh. Cần 0 LỖI trước khi giao.
6. **/sound-like-your-posts — đúng giọng thầy.** Theo `references/giong-thay.md`: câu mệnh lệnh ngắn, ví dụ quầy trà sữa của lớp, gọi "con".
7. **/ban-the-AI-patterns — tránh mẫu câu AI:** "không chỉ … mà còn …", "Điều này giúp …", "Đây là một … quan trọng", chuỗi 3 tính từ, chuỗi câu hỏi tu từ, mỗi đoạn đều kết bằng câu cảm thán.
8. **/ban-the-AI-words** — danh sách đầy đủ trong `scripts/kiem_van_phong.py` (`TU_AI`, `MAU_AI`, `TU_NHE`). Thêm từ mới vào đây khi thầy chê.
9. **/fact-checker — kiểm chứng dữ liệu thật.** Mọi đoạn code và màn hình trên web/slide/phiếu phải **chạy thật** (JSCPP như web + g++) trước khi ghi; mọi con số (giá, tổng tiền, số lần lặp) tính lại bằng máy. Khoá C++ 8: `node kiem_tra.cjs baiNN` và các `assert` trong script slide.
10. **/anti-AI style — rà cuối.** Một học sinh đọc màn hình có biết ngay phải bấm gì không? Nếu phải đọc hai lần, viết lại.

## 3. Thuật ngữ thống nhất

| Dùng | Không dùng |
|---|---|
| chương trình, câu lệnh, dòng | đoạn mã lệnh, câu code |
| in ra màn hình | xuất hiện, nói, hô (khi nói về lệnh) |
| màn hình (kết quả chạy) | output, đầu ra |
| dữ liệu nhập, câu dẫn | input, lời nhắc |
| biến, khai báo, gán, kiểu dữ liệu | "cái hộp" thay tên (chỉ dùng để giải thích) |
| test case, màn hình mong đợi | ví dụ chấm |
| thông báo lỗi | báo đỏ |

## 4. Ví dụ sửa

| Văn AI / câu yếu | Sửa |
|---|---|
| Hãy cùng khám phá thế giới vô cùng thú vị của vòng lặp nhé! | Gõ 100 lệnh cout thì quá dài. Dùng vòng lặp for để máy tự lặp. |
| Biến đóng vai trò quan trọng giúp chương trình lưu trữ dữ liệu một cách hiệu quả. | Biến là chỗ máy nhớ một số. Khai báo: `int soLy = 2;` |
| Đọc chương trình, chọn màn hình bạn nghĩ sẽ hiện. Bước này không chấm đúng sai. | Đoán thử nhé! Đoán sai cũng không sao, chạy xong bạn sẽ biết. |
| Bấm từng nút. Dòng đang chạy sáng lên; dòng bị bỏ qua mờ đi. Nhãn ở dòng 7 cho biết… | Bấm ▶ và nhìn dòng nào sáng lên. |
| Chưa đúng rồi, bạn hãy suy nghĩ thật kỹ và thử lại nhé!! | Nhìn lại dòng 4: 3 < 3 đúng hay sai? |

## 5. Nơi áp dụng trong khoá C++ 8

- Nguồn web: `_Nguon_ChuanMoi/baiNN/lesson.js`; slide: `baiNN/slide_baiNN.py` (thư viện `lib_slide_chuan.py` tự chặn dòng quá dài bằng `_gon`).
- Kiểm: `python scripts/kiem_van_phong.py "…/_Nguon_ChuanMoi" --canh-bao` rồi `node kiem_tra.cjs baiNN`.
