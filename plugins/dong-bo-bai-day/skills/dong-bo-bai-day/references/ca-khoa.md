# Làm một chương hoặc cả khóa

Giáo viên đưa tài liệu **một lần**. Claude chia thành nhiều bài, mỗi bài vẫn là một `bai_day.json` riêng. File `khoa.json` giữ phần chung và thứ tự.

```
Khoa_<ten>/
  tai_lieu/            tài liệu giáo viên đưa, để nguyên
  khoa.json            bản đồ khóa
  Ban_do_khoa.md       bản dễ đọc, script tự ghi
  Tuan_21_<ten>/       bai_day.json, hinh/, San_pham/, lien_ket.json
  Tuan_22_<ten>/
```

## Trình tự

1. **Đọc hết tài liệu một lượt** bằng `doc_tai_lieu.py`. Tài liệu dài thì ghi tóm tắt từng phần kèm số trang, để sau này mở đúng trang.
2. **Lập `khoa.json`**, chạy `python "S/scripts/dung_khoa.py" khoa.json` tới khi 0 lỗi.
3. **Dừng, đưa `Ban_do_khoa.md` cho thầy cô duyệt.** Hỏi gọn: đủ bài chưa, thứ tự đúng chưa, số tiết từng bài. Sai ở đây thì mọi bài sau đều sai.
4. **Làm trọn bài đầu tiên** theo quy trình trong SKILL.md. Dừng, mời thầy cô duyệt: mức khó, giọng văn, kiểu video, dạng bài tập. Bài này là mẫu cho các bài sau.
5. **Làm lần lượt các bài còn lại**, không hỏi lại. Mỗi bài: đọc lại đúng các trang tài liệu của bài, soạn, dựng nháp, xem bằng mắt, rồi mới sang bài kế. Không soạn nhiều bài một lúc cho nhanh.
6. **Dựng đủ video và PDF**: `python "S/scripts/dung_khoa.py" khoa.json --dung --video --pdf`. Chỉ bài mới hoặc vừa sửa được dựng.
7. **Đăng**: từng bài theo bước 6 của SKILL.md, theo thứ tự bài để module trên Canvas đúng thứ tự. Nhập xong ghi thêm `"canvas": "<link module>"` vào `lien_ket.json` của bài.
8. **Báo cáo**: bảng trạng thái, link từng module, việc thầy cô cần duyệt.

Thầy cô bảo "làm tới khi xong, không cần hỏi" thì bỏ hai lần dừng, nhưng vẫn đưa bản đồ trong báo cáo.

**Dừng giữa chừng.** Một khóa thường dài hơn một phiên hoặc một lượt dùng. Trạng thái nằm trong file, nên phiên sau chỉ cần "Làm tiếp khóa trong thư mục này": chạy `dung_khoa.py khoa.json`, đọc bài vừa làm xong để giữ giọng, rồi làm bài script báo tiếp theo.

## `khoa.json`

```json
{
 "ten": "Machine Learning, chương Hồi quy", "mon": "Tin học", "lop": "10",
 "canvas": "https://.../courses/123", "giong": "Hải Đăng", "kieu_video": "nguoi_que",
 "generalization": "Muốn tin một mô hình thì phải đo sai số của nó trên dữ liệu nó chưa thấy.",
 "muc_tieu": [{"ma": "C1", "noi": "Phân biệt bài toán hồi quy và phân loại"}],
 "bai": [
  {"ma": "T21", "ten": "Machine Learning là gì", "thu_muc": "Tuan_21_ML_la_gi", "cau_hoi": "Máy học từ đâu?",
   "phut": 80, "muc_tieu": ["C1"], "can_truoc": [], "tai_lieu": ["tai_lieu/chuong3.pdf#trang 10-18"]}
 ]
}
```

- `ma`, `ten`, `mon`, `lop` phải trùng với `bai_day.json` của bài.
- `generalization` của khóa rộng hơn của từng bài. Mỗi bài có Generalization riêng, không chép lại.
- `tai_lieu`: file kèm phần sau dấu `#` để biết đọc trang nào. Bài không có tài liệu thì để trống, script sẽ nhắc và báo cáo phải nói rõ Claude tự soạn.

Script báo lỗi khi: mục tiêu của khóa không bài nào dạy, bài cần học trước lại nằm sau, trùng mã, thiếu tài liệu, tên bài trong bản đồ khác tên trong bài.
