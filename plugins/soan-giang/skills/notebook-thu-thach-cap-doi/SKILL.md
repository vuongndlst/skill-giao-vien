---
name: notebook-thu-thach-cap-doi
description: Soạn notebook Google Colab "thử thách cặp đôi" (15 phút, hai bạn một máy, có thể khác lớp) sau phần tự học lý thuyết — ô đầu ghi họ tên + lớp của cả hai bạn, mỗi thử thách có thẻ nhiệm vụ (mục tiêu bài học, yêu cầu từng bước, gợi ý lệnh, sản phẩm, tiêu chí đạt), hai tầng Cơ bản cho mọi cặp và Nâng cao cho cặp khá, ô trả lời tự luận, ba câu chia sẻ; sinh bản học sinh + bản đáp án và chạy thử bản đáp án 0 lỗi. Dùng khi dựng hoạt động luyện tập bằng Python/Pandas cho học sinh phổ thông.
---

# Notebook thử thách cặp đôi

Dùng `scripts/lib_notebook.py` (lớp `SoTay`, `cap=True`, `loai="khong"`). Ví dụ đầy đủ:
`references/vi_du_build_notebook_bai04.py`.

## Khung một notebook

1. **Mở đầu:** câu hỏi cả buổi · cách làm cặp (một gõ, một đọc thẻ nhiệm vụ và kiểm tra, đổi
   vai mỗi thử thách) · hai tầng Cơ bản / Nâng cao · bảng các phần.
2. **Phần 0:** ô 1 `HO_TEN_1, LOP_1, HO_TEN_2, LOP_2`; dữ liệu nhúng sẵn (không bắt tải file);
   nạp thư viện.
3. **Phần 1–2 — Cơ bản:** mỗi phần một `the_nhiem_vu(...)`:
   ```python
   nb.the_nhiem_vu("mục tiêu bài học mà thử thách này đo",
                   ["bước 1 …", "bước 2 — TỰ VIẾT một dòng …", "trả lời câu a, b"],
                   goi_y_lenh=[('bang.sort_values("cột")', "sắp xếp tăng dần")],
                   dat_khi="tiêu chí kiểm tra được",
                   san_pham="câu mẫu học sinh phải viết ra")
   ```
   Có **một ô học sinh tự viết** (bản HS để `...`, bản đáp án có lời giải) + **ô trả lời**
   (`tra_loi`) hỏi vì sao / cỡ nhóm / liên quan hay gây ra.
4. **Phần 3 — Nâng cao (không bắt buộc):** tự lập trình lại một công thức rồi so với thư viện;
   hoặc vòng lặp khám phá nhiều điều kiện. Bản HS để khung, **không gây lỗi khi chạy**
   (dòng in kết quả để comment).
5. **Ba câu chia sẻ:** một con số · một so sánh · một lời cảnh báo — dùng ngay ở slide chia sẻ.

## Quy ước

- ≤ 5 phần, ≤ 2 ô trả lời (`tao_hai_ban` tự kiểm), bản HS không lộ đáp án.
- `chay_thu(ban["DapAn"], phai_mo_khoa=False)` phải 0 lỗi.
- Gợi ý lệnh: tối đa 3 dòng, mỗi dòng một lệnh + nghĩa tiếng Việt.
- Mục tiêu trong thẻ nhiệm vụ phải khớp mục tiêu của bài trên web và slide.
- Gọi học sinh là "con"; dữ liệu mô phỏng ghi rõ.

## Gemini trong Colab (DATA LAB, 27/09/2026)

`nb.quy_tac_gemini()` ở đầu (Gemini để HIỂU, không chép; nút Explain error; Gemini có thể sai) · `nb.hoi_gemini("câu mẫu", …)`
ngay tại chỗ cần · `nb.vi_sao("…")` — ý nghĩa bước đó trong quy trình làm model · `nb.nhat_ky_ai()` cuối notebook.
Thông báo lỗi minh hoạ lấy từ Python 3.12 (như Colab) — chạy `py -3.12` nếu có.
