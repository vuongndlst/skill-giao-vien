# Slide trên Canva (canva.com)

**Canva** ở đây là trang thiết kế canva.com. **Canvas** là hệ thống lớp học (LMS). Hai tên rất giống nhau: khi nói với thầy cô, gọi đủ "Canva làm slide" và "Canvas lớp học". Câu yêu cầu chưa rõ là cái nào thì hỏi.

Dùng khi thầy cô nói quen dùng Canva, muốn slide trên Canva, hoặc gửi link thiết kế canva.com. Không nói gì thì làm PowerPoint như thường.

## Kết nối, một lần

Trong phiên không thấy công cụ của Canva (`create-design`, `read-design`, `edit-design-v2`) thì hướng dẫn thầy cô:

1. Trong ứng dụng Claude, mở **Settings**, chọn **Connectors**.
2. Chọn **Canva**, bấm kết nối, đăng nhập Canva và cho phép. Thầy cô tự nhập mật khẩu.
3. Mở phiên mới trong mục Code.

Không thấy Canva hoặc bị từ chối: tài khoản Canva Education có thể cần người quản trị của trường cho phép.

## Chọn cách làm

| | Cách 1. Claude soạn thẳng trên Canva | Cách 2. Đưa file PowerPoint vào Canva |
|---|---|---|
| Khi nào | Thầy cô muốn slide đẹp kiểu Canva, sẵn sàng rà lại | Cần giữ đúng từng slide, hình, ghi chú người dạy |
| Giữ gì | Câu chữ trong dàn ý. Hình do Canva làm mới | Bố cục, hình, chữ sửa được, ghi chú người dạy |
| Cần rà | Mọi hình vẽ, số trang, thứ tự đáp án | Phông chữ, chữ bị xuống dòng |

Vẫn dựng trọn bộ trước bằng `dung_bo.py`. Mọi slide lấy chữ từ `bai_day.json`, để Canva khớp với phiếu, quiz, website.

### Cách 1

1. Đổi mảng `slide` trong `bai_day.json` thành dàn ý: mỗi slide một mục có `title`, `description`, `points`. Trang đáp án thì bỏ ra hoặc để cuối cùng. Xáo thứ tự đáp án trắc nghiệm như trong file PowerPoint, đừng để đáp án đúng luôn là A.
2. Cho thầy cô xem dàn ý trước khi tạo, nếu thầy cô chưa duyệt slide PowerPoint.
3. Gọi `create-design` với `format: "Presentation"` và `outline`. Trong `brief` ghi: tiếng Việt, môn, lớp, phong cách, "giữ nguyên câu chữ và con số trong dàn ý, không thêm kiến thức hay số liệu mới". Trường có bộ nhận diện trên Canva thì dùng `brand_kit_id`.
4. Bài dài thì chia, mỗi lần khoảng 6 đến 8 slide, cùng một mô tả phong cách, rồi dùng `merge-designs`. Phần chia và ghép này chưa được chạy thử.
5. Chờ xong thì `read-design` lấy ảnh **mọi trang** và toàn bộ chữ. Kiểm tra:
   - có trang trắng thừa ở đầu không. Bản thử ngày 01/01/2027 có, xóa bằng `remove_page`;
   - chữ, số, công thức, dấu tiếng Việt khớp `bai_day.json`;
   - hình có đúng kiến thức không. Hình khoa học sai thì thay bằng hình trong `San_pham`;
   - chữ không đè nhau.
6. Sửa bằng `edit-design-v2`, xem lại ảnh, rồi mới lưu.

### Cách 2

Công cụ Canva nhận file PowerPoint qua **link công khai** (`import-design-from-url`), không nhận file PowerPoint tải thẳng từ máy.

- Slide trên máy: thầy cô mở canva.com, kéo file `<ma>_Slide.pptx` vào. Đây là cách nên dùng. Mở được thiết kế rồi thì gửi link cho Claude sửa tiếp.
- Slide đã có sẵn trên website công khai của thầy cô: dùng `import-design-from-url`.
- Không đưa slide lên trang công khai chỉ để nhập vào Canva: slide có trang đáp án.

## Đưa vào bài học

Claude không tự chia sẻ thiết kế. Nhờ thầy cô mở thiết kế, bấm **Chia sẻ**, chọn quyền xem cho người có link, rồi gửi link lại. Thêm link đó vào trang bài học trên Canvas. Thầy cô cũng có thể tải về PowerPoint hoặc PDF để dùng khi mất mạng.

Sửa nội dung bài về sau: sửa `bai_day.json`, dựng lại bộ học liệu, rồi sửa đúng những slide có đổi trên Canva. Không tạo thiết kế mới, vì link cũ đã nằm trong bài học.

Thiết kế mới nằm trong tài khoản Canva của thầy cô. Nói rõ tên thiết kế và link trong báo cáo cuối.
