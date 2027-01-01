# Skill Claude cho giáo viên

Thầy cô đưa tài liệu một lần. Claude dựng một tuần, một chương hoặc cả khóa rồi đưa lên Canvas ở trạng thái nháp. Thầy cô duyệt và tự bấm Publish.

**[Mở trang tự học từng bước](https://vuongndlst.github.io/skill-giao-vien/)**: 9 bước có video ngắn, hình chụp thật, [kho mẫu câu lệnh theo môn](https://vuongndlst.github.io/skill-giao-vien/#mau-cau) và [bài mẫu của 14 môn](https://vuongndlst.github.io/skill-giao-vien/#mau).

Bộ sản phẩm của một tuần:

- Trên máy: giáo án, slide PowerPoint (hoặc soạn thẳng trên Canva), phiếu học tập, đáp án, rubric, phiếu báo cáo, sổ tay, Kahoot, video có lời đọc và phụ đề.
- Trên mạng: website tự học có chứng chỉ (GitHub Pages), video (YouTube, tùy chọn).
- Trên Canvas: trang mục tiêu, trang từng chặng, bài nhóm, đáp án, bài cá nhân có rubric, quiz. Tất cả ở trạng thái chưa công bố để thầy cô duyệt.

Dùng được cho mọi môn. Có bài mẫu của 14 môn: Toán, Vật lí, Hóa học, Khoa học tự nhiên, Tin học, Công nghệ, Ngữ văn, Tiếng Anh, Lịch sử, Địa lí, Giáo dục công dân, Mĩ thuật, Âm nhạc, Giáo dục thể chất. Trừ Tin học 10, đây là bài làm thử, chưa dạy trên lớp.

## Cài đặt: làm một lần

**1. Chuẩn bị tài khoản và ứng dụng**

| Cần | Lấy ở đâu |
|---|---|
| Gói Claude trả phí (Pro trở lên) | [claude.com/pricing](https://claude.com/pricing) |
| Ứng dụng Claude trên máy tính, mục **Code** | [claude.com/download](https://claude.com/download) |
| Extension Claude in Chrome | [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) |
| Tài khoản GitHub, để đăng website | [github.com/signup](https://github.com/signup) |
| Kênh YouTube, để đăng video | Tùy chọn |
| Tài khoản Canva, nếu muốn làm slide trên Canva | Tùy chọn. Trong Claude mở **Settings > Connectors > Canva** |

**2. Dán câu này vào mục Code của ứng dụng Claude**

```
Cài giúp tôi trọn bộ skill soạn bài ở https://github.com/vuongndlst/skill-giao-vien
Đọc file CAI_DAT.md trong đó rồi làm hết các bước: công cụ nền, skill, giọng đọc, công cụ làm video.
Làm thử một video ngắn cho tôi nghe. Bước nào cần tôi đăng nhập thì dừng lại và chỉ cho tôi.
```

Claude tự cài các thứ sau. Cần khoảng 3 GB trống.

| Tài nguyên | Để làm gì |
|---|---|
| Python, Git, GitHub CLI, LibreOffice | Chạy bộ dựng, đăng website, xuất PDF |
| 7 skill trong kho này | Quy trình soạn bài |
| Thư viện tạo file, ffmpeg | Word, PowerPoint, Excel, ghép video |
| Giọng đọc [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) | Đọc lời video, tiếng Việt và tiếng Anh cùng một giọng |
| Người que, bảng, sơ đồ | Hình trong video, có sẵn trong skill |

**3. Mở phiên mới, gõ `/`.** Thấy `dong-bo-bai-day` là được. Muốn cập nhật, dán lại đúng câu trên.

<details><summary>Cách cài khác</summary>

- Qua trang web: mở [claude.ai/customize/plugins](https://claude.ai/customize/plugins), bấm **Add**, chọn **Add marketplace**, dán `vuongndlst/skill-giao-vien`, rồi cài `dong-bo-bai-day` và `soan-giang`.
- Từ file: tải [dong-bo-bai-day.zip](tai-ve/dong-bo-bai-day.zip), chọn **Upload plugin**.
- Bằng cửa sổ lệnh: `claude plugin marketplace add vuongndlst/skill-giao-vien`, rồi `claude plugin install dong-bo-bai-day@skill-giao-vien`.

Ba cách này chỉ cài skill. Lần đầu dùng, Claude sẽ cài tiếp giọng đọc và thư viện.

</details>

## Bốn câu cần chốt trước

| Câu hỏi | Chọn |
|---|---|
| Tôi cần làm bao nhiêu? | Một tuần, một chương, hoặc cả khóa |
| Học sinh cần nhìn thấy gì thì mới hiểu? | Bước, công thức, bảng: video người que, có sẵn. Tế bào, bản đồ, máy móc: [explainer-video](https://github.com/doorlessai/explainer-video) |
| Slide làm ở đâu? | PowerPoint, có sẵn. Hoặc Canva: kết nối một lần, Claude soạn thẳng trong tài khoản của thầy cô |
| Môn của tôi có việc gì đặc thù? | Có thì nhờ Claude dùng [find-skills](https://github.com/vercel-labs/skills) tìm thêm, thầy cô chọn rồi mới cài |

## Dùng mỗi tuần

1. Tạo một thư mục cho tuần cần soạn. Chép tài liệu vào đó.
2. Mở ứng dụng Claude, mục Code, chọn thư mục này.
3. Gửi câu sau, thay phần trong ngoặc:

```
Dùng skill dong-bo-bai-day làm trọn module tuần [22] môn [Khoa học tự nhiên 7], [2 tiết, 80 phút].
Tài liệu nằm trong thư mục này. Khóa Canvas: [dán link].
Đăng web lên GitHub, rồi đưa lên Canvas, chưa công bố. Không đăng YouTube.
```

4. Khi Claude báo xong, mở module trên Canvas, đọc lại nội dung, rồi thầy cô tự bấm Publish.

### Làm cả chương hoặc cả khóa

```
Dùng skill dong-bo-bai-day làm trọn chương [Trao đổi chất ở thực vật], môn [Khoa học tự nhiên 7], mỗi bài [2 tiết].
Toàn bộ tài liệu nằm trong thư mục này. Lập bản đồ khóa cho tôi duyệt.
Làm trọn bài đầu tiên, tôi duyệt xong thì làm lần lượt các bài còn lại. Khóa Canvas: [dán link], để chưa công bố.
```

Dừng giữa chừng thì hôm sau mở lại thư mục và gửi: `Làm tiếp khóa trong thư mục này.`

### Làm slide trên Canva

```
Soạn slide bài [Định lí Pythagore, Toán 8] thẳng trên Canva của tôi. Cho tôi duyệt dàn ý từng slide trước.
Giữ nguyên câu chữ và con số trong giáo án. Xong thì xem lại từng trang, xóa trang trắng, rồi gửi tôi link.
```

Canva (canva.com) là trang làm slide, Canvas là lớp học trực tuyến. Đã thử với một bài 6 slide. Hình do Canva vẽ mới nên thầy cô cần xem kỹ.

Hướng dẫn có hình: [PDF từng bước](huong-dan/Huong_dan_tung_buoc.pdf) · [Video](huong-dan/Video_huong_dan.mp4).

## Có gì trong kho

| Plugin | Skill | Dùng để |
|---|---|---|
| `dong-bo-bai-day` | dong-bo-bai-day | Làm trọn một tuần, một chương hoặc cả khóa, mọi môn |
| `soan-giang` | web-bai-hoc-tuong-tac | Website bài học theo chặng, có chứng chỉ |
| | slide-ml-hoc-sinh-trung-tam | Slide lấy học sinh làm trung tâm |
| | notebook-thu-thach-cap-doi | Notebook Colab cho hai bạn một máy |
| | thuc-hanh-nhom-bao-cao | Buổi thực hành nhóm với dữ liệu |
| | van-phong-hoc-lieu | Rà câu chữ học liệu cho học sinh THCS |
| | soan-giang-khoa-hoc | Soạn cả khóa Tin học hoặc AI |

## Skill của tác giả khác

Kho này không chép lại skill của người khác. Thầy cô cài từ nguồn gốc:

| Skill | Dùng để | Nguồn | Giấy phép |
|---|---|---|---|
| explainer-video | Video hoạt hình, 3D, bản đồ, 133 kiểu | [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | MIT |
| find-skills | Tìm thêm skill theo việc cần làm | [vercel-labs/skills](https://github.com/vercel-labs/skills) | MIT |
| ppt-master | Slide PowerPoint thiết kế riêng, có thuyết minh | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | MIT |
| frontend-slides | Slide dạng trang web | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | MIT |
| ui-ux-pro-max | Giao diện, màu, phông | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| viet-nhu-nguoi | Viết tiếng Việt tự nhiên | [anhnx000/viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) | MIT |
| universal-examprep | Ôn thi | [ZeKaiNie/universal-examprep-skill](https://github.com/ZeKaiNie/universal-examprep-skill) | MIT |
| seek2mp4 | Xuất trang web thành video | [TongDucThanhNam/seek2mp4](https://github.com/TongDucThanhNam/seek2mp4) | Apache-2.0 |
| education-agent-skills | Thiết kế bài học, rubric, hỏi nhanh | [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills) | Xem trong kho gốc |
| academic-research-skills | Nghiên cứu, viết bài báo | [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Xem trong kho gốc |
| drawio-skill | Vẽ sơ đồ | [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) | Xem trong kho gốc |

## Dùng Codex hoặc Antigravity

Chưa chạy thử trọn quy trình với hai công cụ này. Bộ cài đặt được skill vào đúng thư mục của từng công cụ, phần trình duyệt dùng [ego lite](https://lite.ego.app). Xem mục cuối trong [CAI_DAT.md](CAI_DAT.md) và thử ở khóa Canvas nháp trước.

## Trước khi dùng trên lớp

- Đọc lại mọi nội dung và đáp án. Claude có thể sai.
- Không đưa tên, điểm, ảnh, email của học sinh vào tài liệu gửi cho Claude.
- Website trên GitHub Pages là công khai. Chỉ dùng hình thầy cô có quyền dùng.
- Không dán mật khẩu hay mã truy cập vào khung chat.

## Giấy phép

[MIT](LICENSE). Phông Mali và Be Vietnam Pro dùng giấy phép SIL OFL 1.1. Biểu tượng Tabler dùng giấy phép MIT.
