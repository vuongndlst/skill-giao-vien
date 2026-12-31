# Chọn kiểu video theo môn

Hỏi: **học sinh cần nhìn thấy cái gì thì mới hiểu?** Đừng chọn kiểu vì đẹp.

| Cần nhìn thấy | Dùng | Môn hay gặp |
|---|---|---|
| Các bước, công thức, bảng, so sánh | Người que và bảng, có sẵn. Dựng nhanh, dễ sửa | Toán, Tin, Ngữ pháp, KTPL |
| Thứ không nhìn được bằng mắt, đồ vật 3D, bản đồ, diễn biến | [explainer-video](https://github.com/doorlessai/explainer-video), MIT | Sinh, Hóa, Lí, Địa, Sử, Công nghệ |
| Thao tác thật: thí nghiệm, vận động, phần mềm | Thầy cô quay hoặc chụp thật | Thực hành, Thể dục, Âm nhạc, Mĩ thuật |

Thầy cô không nói gì thì dùng người que, và nói một câu rằng có thể đổi. Một khóa nên dùng một kiểu chính.

## Gợi ý kiểu trong explainer-video

Đọc `styles/INDEX.md` và `styles/<kiểu>/STYLE.md` của bộ đó để lấy ý, không chép nguyên nội dung mẫu.

| Môn | Kiểu nên xem trước |
|---|---|
| Sinh học | `cellular-bio-3d`, `organ-physiology-anim`, `anatomy-orbit-tutorial` |
| Vật lí | `intuitive-3d-physics`, `engineering-force-diagram`, `astrum-space-odyssey` |
| Hóa học | `industrial-flow-cutaway`, `cellular-bio-3d` |
| Địa lí | `geo-puzzle-diagram`, `vox-halftone`, `geopolitics-chokepoint` |
| Lịch sử | `geohistory-map-chronicle`, `nation-animated-chronicle`, `ancient-civ-mapboard` |
| Toán, Tin | `algorithm-manim-canvas`, `llm-transformer-3d` |
| Công nghệ | `machine-cutaway-3d`, `lesics-engineering-3d` |
| Kinh tế | `infographics-flat-motion`, `polymatter-vector-econ` |
| Văn, kể chuyện | `teded-editorial-cutout`, `kurzgesagt-cosmos`, `quote-highlighter-reel` |

## Cách làm với explainer-video

Bộ này mặc định đọc bằng edge-tts, tiếng Anh trong câu tiếng Việt sẽ sai. Vì vậy **lời luôn do skill này đọc bằng VieNeu**, explainer-video chỉ làm hình.

1. Cài một lần, hỏi thầy cô trước khi tải. Cần Node.js 18 trở lên và Chrome hoặc Edge.
   ```
   git clone --depth 1 https://github.com/doorlessai/explainer-video "<nhà>/.cache/doorlessai/explainer-video"
   npm --prefix "<nhà>/.cache/doorlessai/explainer-video" install --ignore-scripts
   ```
2. Viết xong mục `video` trong `bai_day.json` (mỗi cảnh cần `tieu_de`, `loi`). Tạo lời và mốc giây:
   ```
   python "S/scripts/dung_video.py" --loi bai_day.json video_rieng
   ```
   Thư mục `video_rieng` có `loi.wav`, `moc.json` (giây bắt đầu, kết thúc từng cảnh, từng câu) và phông Mali đủ dấu tiếng Việt.
3. Làm cảnh `video_rieng/index.html`. Bắt đầu từ mẫu chạy được: [mau/video_3d/index.html](../mau/video_3d/index.html) (quang hợp, 36 giây). Hình xuất hiện theo mốc trong `moc.json`, không đoán giây. Chữ trên hình ít, dùng phông Mali.
4. Soát rồi dựng hình, không lấy giọng và nhạc của bộ đó:
   ```
   node core/render/readcheck.mjs "<đường dẫn>/video_rieng/index.html" --aspect 16:9
   node core/build-film.mjs "<đường dẫn>/video_rieng/index.html" --no-voice --bgm none --out "<đường dẫn>/video_rieng/phim.mp4"
   ```
   Chạy trong thư mục explainer-video. Khoảng 3 giây máy cho 1 giây phim, nên chạy nền.
5. Thêm `"phim": "video_rieng/phim.mp4"` vào `bai_day.json` rồi dựng bộ như thường. Skill tự ghép giọng VieNeu, phụ đề, và nhúng vào web, slide, Canvas.
6. Xem một khung hình mỗi cảnh. Kiểm tra **đúng khoa học**: bản đồ, cấu trúc, tỉ lệ, chiều chuyển động. Hình minh họa không đúng tỉ lệ thì ghi trong lời.

Sửa lời thì mốc giây đổi: làm lại từ bước 2. Bộ dựng báo lỗi khi phim và lời lệch quá 1 giây.

Bản đồ có biên giới, biển đảo Việt Nam: chỉ dùng bản đồ từ nguồn chính thức thầy cô đưa, và nhắc thầy cô duyệt riêng phần này.
