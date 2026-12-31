# Skill Claude cho giáo viên

Bạn đưa tài liệu bài học và link khóa Canvas. Claude soạn trọn một module tuần rồi đưa lên Canvas.

Bộ sản phẩm của một tuần:

- Trên máy: giáo án, slide PowerPoint, phiếu học tập, đáp án, rubric, phiếu báo cáo, sổ tay, Kahoot, video có lời đọc và phụ đề.
- Trên mạng: website tự học có chứng chỉ (GitHub Pages), video (YouTube).
- Trên Canvas: trang mục tiêu, trang từng chặng, bài nhóm, đáp án, bài cá nhân có rubric, quiz. Tất cả ở trạng thái chưa công bố để bạn duyệt.

Dùng được cho mọi môn. Có sẵn hai bài mẫu: Tin học 10 và Khoa học tự nhiên 7.

## Cần chuẩn bị

| Cần | Lấy ở đâu |
|---|---|
| Gói Claude trả phí (Pro trở lên) | [claude.com/pricing](https://claude.com/pricing) |
| Ứng dụng Claude trên máy tính, mục **Code** | [claude.com/download](https://claude.com/download) |
| Extension Claude in Chrome | [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) |
| Tài khoản GitHub, để đăng website | [github.com/signup](https://github.com/signup) |
| Kênh YouTube, để đăng video | Tùy chọn |

## Cài skill

1. Mở [claude.ai/customize/plugins](https://claude.ai/customize/plugins), đăng nhập đúng tài khoản Claude của bạn.
2. Bấm **Add**, chọn **Add marketplace**, dán `vuongndlst/skill-giao-vien`.
3. Tìm `dong-bo-bai-day` trong danh sách rồi cài.
4. Mở ứng dụng Claude, mục Code, tạo phiên mới. Gõ `/`, thấy `dong-bo-bai-day` là được.

Không thêm được marketplace: tải [dong-bo-bai-day.zip](tai-ve/dong-bo-bai-day.zip), ở bước 2 chọn **Upload plugin** rồi chọn file này.

Quen dùng cửa sổ lệnh:

```
claude plugin marketplace add vuongndlst/skill-giao-vien
claude plugin install dong-bo-bai-day@skill-giao-vien
```

## Dùng lần đầu

1. Tạo một thư mục cho tuần cần soạn. Chép tài liệu vào đó.
2. Mở ứng dụng Claude, mục Code, chọn thư mục này.
3. Gửi câu sau, thay phần trong ngoặc:

```
Dùng skill dong-bo-bai-day. Kiểm tra máy của tôi trước, thiếu gì thì hướng dẫn tôi cài.
Sau đó làm trọn module tuần [22] môn [Khoa học tự nhiên 7], [2 tiết, 80 phút].
Tài liệu nằm trong thư mục này. Khóa Canvas: [dán link].
Đăng web lên GitHub, video lên YouTube (không công khai), rồi đưa lên Canvas, chưa công bố.
```

4. Khi Claude báo xong, mở module trên Canvas, đọc lại nội dung, rồi bạn tự bấm Publish.

Hướng dẫn có hình: [PDF từng bước](huong-dan/Huong_dan_tung_buoc.pdf) · [Video](huong-dan/Video_huong_dan.mp4).

## Có gì trong kho

| Plugin | Skill | Dùng để |
|---|---|---|
| `dong-bo-bai-day` | dong-bo-bai-day | Làm trọn module tuần, mọi môn |
| `soan-giang` | web-bai-hoc-tuong-tac | Website bài học theo chặng, có chứng chỉ |
| | slide-ml-hoc-sinh-trung-tam | Slide lấy học sinh làm trung tâm |
| | notebook-thu-thach-cap-doi | Notebook Colab cho hai bạn một máy |
| | thuc-hanh-nhom-bao-cao | Buổi thực hành nhóm với dữ liệu |
| | van-phong-hoc-lieu | Rà câu chữ học liệu cho học sinh THCS |
| | soan-giang-khoa-hoc | Soạn cả khóa Tin học hoặc AI |

Cài bộ thứ hai theo cùng cách, chọn `soan-giang`.

## Skill của tác giả khác

Kho này không chép lại skill của người khác. Bạn cài từ nguồn gốc:

| Skill | Dùng để | Nguồn | Giấy phép |
|---|---|---|---|
| ppt-master | Slide PowerPoint thiết kế riêng, có thuyết minh | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | MIT |
| frontend-slides | Slide dạng trang web | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | MIT |
| ui-ux-pro-max | Giao diện, màu, phông | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| viet-nhu-nguoi | Viết tiếng Việt tự nhiên | [anhnx000/viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) | MIT |
| universal-examprep | Ôn thi | [ZeKaiNie/universal-examprep-skill](https://github.com/ZeKaiNie/universal-examprep-skill) | MIT |
| seek2mp4 | Xuất trang web thành video | [TongDucThanhNam/seek2mp4](https://github.com/TongDucThanhNam/seek2mp4) | Apache-2.0 |
| education-agent-skills | Thiết kế bài học, rubric, hỏi nhanh | [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills) | Xem trong kho gốc |
| academic-research-skills | Nghiên cứu, viết bài báo | [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Xem trong kho gốc |
| drawio-skill | Vẽ sơ đồ | [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) | Xem trong kho gốc |

## Trước khi dùng trên lớp

- Đọc lại mọi nội dung và đáp án. Claude có thể sai.
- Không đưa tên, điểm, ảnh, email của học sinh vào tài liệu gửi cho Claude.
- Website trên GitHub Pages là công khai. Chỉ dùng hình bạn có quyền dùng.
- Không dán mật khẩu hay mã truy cập vào khung chat.

## Giấy phép

[MIT](LICENSE). Phông Mali và Be Vietnam Pro dùng giấy phép SIL OFL 1.1. Biểu tượng Tabler dùng giấy phép MIT.
