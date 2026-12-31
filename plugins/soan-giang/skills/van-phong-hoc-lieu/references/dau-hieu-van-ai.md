# Dấu hiệu "văn AI" trong tiếng Việt — bản chuyển thể cho học liệu

Tổng hợp và viết lại bằng tiếng Việt từ: hướng dẫn **Signs of AI writing** của Wikipedia, checklist 29 mẫu của skill **humanizer** (blader/humanizer), skill **anti-ai-writing**, và các skill tự phê bình (self-critique). Đây không phải bản dịch. Ví dụ đều lấy từ học liệu lập trình cho học sinh lớp 8.

Dấu hiệu chỉ là manh mối. Điều quan trọng hơn: câu có **đúng**, **cụ thể** và **dùng được** cho học sinh không.

## 1. Nội dung
| Dấu hiệu | Ví dụ xấu | Sửa |
|---|---|---|
| Thổi phồng tầm quan trọng | "Vòng lặp là một trong những khái niệm quan trọng bậc nhất của lập trình." | "Vòng lặp giúp máy làm một việc nhiều lần." |
| Bình luận rỗng ở cuối đoạn | "…, qua đó giúp bạn phát triển tư duy." | Bỏ câu đó. |
| Nói mơ hồ về nguồn | "Nhiều chuyên gia cho rằng…" | Nêu tên nguồn, hoặc bỏ. |
| Mục "thách thức và triển vọng" rập khuôn | "Tuy nhiên, vẫn còn một số thách thức…" | Nêu đúng lỗi hay gặp, kèm cách sửa. |

## 2. Từ ngữ và ngữ pháp
| Dấu hiệu | Ví dụ xấu | Sửa |
|---|---|---|
| Từ vựng AI | khám phá, hành trình, bí kíp, chìa khoá, vô cùng, tuyệt vời, đầy thú vị | Dùng từ thường ngày: học, làm, cách, rất (ít dùng) |
| Né động từ "là" | "Biến đóng vai trò như một chiếc hộp lưu trữ…" | "Biến là chỗ máy nhớ một số." |
| Song song phủ định | "không chỉ … mà còn …", "không phải X mà là Y" | Nói thẳng một ý. |
| Bộ ba theo thói quen | "nhanh chóng, dễ dàng và hiệu quả" | Một tính từ đúng, hoặc không cần. |
| Khoảng giả | "từ những bạn mới bắt đầu đến các lập trình viên chuyên nghiệp" | Bỏ. |
| Bị động không chủ thể | "Dữ liệu được nhập vào." | "Khách gõ số, máy cất vào biến soLy." |

## 3. Trình bày
| Dấu hiệu | Ví dụ xấu | Sửa |
|---|---|---|
| Lạm dụng gạch ngang — | "Biến — chỗ để nhớ — rất cần — luôn khai báo" | Tách câu. Mỗi câu tối đa 1 dấu —. |
| Lạm dụng in đậm | Mỗi câu 3–4 chữ đậm | Mỗi màn tối đa 1–2 chữ đậm (chữ khoá). |
| Emoji làm định dạng | 🎯🔥✨💡 ở mọi dòng | Emoji chỉ ở tiêu đề thẻ, tối đa 1. |
| Báo trước thay vì nói | "Dưới đây là cú pháp của vòng lặp." | Đưa luôn cú pháp. |
| Gạch đầu dòng có tiêu đề in đậm ở mọi ý | "**Khởi tạo:** … **Điều kiện:** …" khắp nơi | Chỉ dùng khi thật sự là bảng định nghĩa. |

## 4. Dấu vết "nói chuyện với người dùng"
| Dấu hiệu | Ví dụ xấu | Sửa |
|---|---|---|
| Câu chào kết | "Chúc bạn học tốt nhé!", "Hy vọng bài học hữu ích." | Bỏ. Kết bằng việc cần làm tiếp. |
| Nịnh | "Câu hỏi rất hay!", "Bạn làm tuyệt vời lắm!" | "Đúng." + một lý do. |
| Rào đón | "Có thể nói rằng…", "Về cơ bản thì…" | Bỏ phần rào. |
| Chữ mẫu sót lại | "[Tên bài]", "TODO", "Lorem" | Kiểm tra bằng script. |

## 5. Độn chữ và rào đón
| Dấu hiệu | Ví dụ xấu | Sửa |
|---|---|---|
| Cụm độn | "thực tế là", "nhìn chung", "nói một cách đơn giản", "một cách dễ dàng" | Bỏ. |
| Chồng từ rào | "có lẽ có thể sẽ" | Chọn một, hoặc nói chắc. |
| Kết luận mơ hồ | "Tóm lại, vòng lặp rất hữu ích." | Bỏ, hoặc thay bằng câu tự kiểm. |

## Quy trình (theo humanizer + self-critique)
1. Quét theo 5 nhóm trên (script `kiem_van_phong.py` bắt phần lớn).
2. Viết lại đoạn bị gắn cờ. Giữ nguyên nghĩa và mọi số liệu.
3. Rà lần 2 với câu hỏi: "Đoạn này còn chỗ nào nghe như máy viết không?"
4. Không đụng vào code C++ và màn hình chạy thật.
5. Đọc to như thầy nói trên lớp. Câu nào không nói được tự nhiên thì viết lại.
