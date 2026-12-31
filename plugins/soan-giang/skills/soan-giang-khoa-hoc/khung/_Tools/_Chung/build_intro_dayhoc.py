# -*- coding: utf-8 -*-
"""Bản slide dạy học Bài 1–2. Dữ liệu và hình lấy từ Assets của từng bài.

Chạy: python build_intro_dayhoc.py
Không ghi đè các bản slide cũ hoặc Bài 5 đã được giáo viên sửa tay.
"""
from pathlib import Path
from PIL import Image

from lib_slide import (Inches, XANH_DAM, TEAL, CHU, TRANG, bia, bang,
                       anh, dat_bai, dai, H_, hop, slide, slide_classpoint,
                       tao_prs, them_notes, them_notes_cp)

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "Nguồn: Google Machine Learning Crash Course; scikit-learn User Guide. Số liệu biểu đồ: thí nghiệm trong Assets của bài."


def task(prs, n, title, minutes, actions, stop):
    s = slide(prs, f"Làm trên web: Chặng {n} — {title}", icon_khoa="tu_hoc")
    hop(s, Inches(.8), Inches(1.55), Inches(11.5), Inches(.65),
        f"{minutes} phút · Làm cá nhân", size=22, bold=True, color=XANH_DAM)
    for i, a in enumerate(actions):
        hop(s, Inches(.9), Inches(2.55+i*.75), Inches(11.3), Inches(.58),
            f"{i+1}. {a}", size=20, color=CHU)
    dai(s, Inches(5.85), f"Làm xong checkpoint Chặng {n} thì DỪNG LẠI. Chưa mở chặng tiếp theo.",
        mau=XANH_DAM, chu=TRANG, size=19)
    them_notes(s, f"Cho học sinh làm đúng Chặng {n} trên web. {stop} Đi quanh lớp, hỗ trợ người chậm. "
              "Khi đa số hoàn thành checkpoint, yêu cầu cả lớp dừng và trở lại slide.")


def discuss(prs, n, q1, q2, notes):
    s = slide(prs, f"Dừng sau Chặng {n}: trao đổi", icon_khoa="chia_se")
    hop(s, Inches(.8), Inches(1.55), Inches(11.5), Inches(.5),
        "Trao đổi với bạn bên cạnh, sau đó chia sẻ với lớp.", size=18, color=TEAL)
    for i, q in enumerate((q1, q2)):
        hop(s, Inches(.95), Inches(2.5+i*1.25), Inches(11.2), Inches(.9),
            f"{i+1}. {q}", size=23, bold=True, color=XANH_DAM)
    them_notes(s, "Cho hai bạn trao đổi trước khi gọi trả lời. Không hiện đáp án trước. " + notes)


def note(prs, n, title, lines, source=SOURCE):
    s = slide(prs, f"Chặng {n}: chốt và ghi bài", icon_khoa="ghi_bai")
    hop(s, Inches(.8), Inches(1.4), Inches(11.5), Inches(.55), title,
        size=24, bold=True, color=XANH_DAM)
    for i, line in enumerate(lines):
        hop(s, Inches(.95), Inches(2.25+i*.85), Inches(11.1), Inches(.74),
            f"{i+1}. {line}", size=20, color=CHU)
    hop(s, Inches(.8), Inches(6.62), Inches(11.5), Inches(.32), source,
        size=10.5, color=CHU)
    them_notes(s, "Mời học sinh phát biểu trước khi chốt. Cho 1 phút ghi bài. " + source)


def visual(prs, title, image, prompt, notes, source=SOURCE):
    s = slide(prs, title, icon_khoa="quan_sat")
    with Image.open(anh(image)) as im:
        iw, ih = im.size
    max_w, max_h = 7.15, 4.5
    scale = min(max_w / iw, max_h / ih)
    pic_w, pic_h = iw * scale, ih * scale
    H_(s, image, x=Inches(.75 + (max_w - pic_w) / 2),
       y=Inches(1.55 + (max_h - pic_h) / 2),
       w=Inches(pic_w), h=Inches(pic_h))
    hop(s, Inches(8.25), Inches(2.0), Inches(4.2), Inches(.45),
        "QUAN SÁT VÀ TRAO ĐỔI", size=15, bold=True, color=TEAL)
    hop(s, Inches(8.25), Inches(2.65), Inches(4.2), Inches(2.7), prompt,
        size=23, bold=True, color=XANH_DAM)
    hop(s, Inches(.75), Inches(6.65), Inches(11.7), Inches(.25), source,
        size=10.5, color=CHU)
    them_notes(s, notes + "\n" + source)


def table(prs, title, headers, rows, notes, source=SOURCE):
    s = slide(prs, title, icon_khoa="chot")
    bang(s, Inches(1.55), headers, rows, size=17, cao_dong=Inches(.74))
    hop(s, Inches(.75), Inches(6.65), Inches(11.7), Inches(.25), source,
        size=10.5, color=CHU)
    them_notes(s, notes + "\n" + source)


def close(prs, lesson, next_title, homework):
    s = slide(prs, "Trước khi kết thúc", icon_khoa="ghi_bai")
    hop(s, Inches(.8), Inches(1.65), Inches(11.4), Inches(.8),
        "Nói hoặc viết: hôm nay con đã đổi ý về điều gì?", size=23, bold=True, color=XANH_DAM)
    hop(s, Inches(.9), Inches(3.0), Inches(11.1), Inches(1.4), homework,
        size=21, color=CHU)
    hop(s, Inches(.9), Inches(5.6), Inches(11.1), Inches(.6),
        f"Bài sau: {next_title}", size=20, color=TEAL)
    them_notes(s, "Cho học sinh nêu một ý hoặc viết ra vở. Checkpoint cuối và chứng chỉ có thể làm tiếp ở nhà. "
              "Kahoot là hoạt động dự phòng trong 20 phút còn lại của tiết 80 phút.")


def save(prs, folder, name):
    out = folder / name
    prs.save(out)
    print(name, len(prs.slides), "slides")


def lesson1():
    folder = ROOT / "03. Introduction to AI" / "Lesson 01. What is AI"
    dat_bai(str(folder))
    p = tao_prs()
    s = bia(p, "MỞ ĐẦU · AI VÀ MACHINE LEARNING", "BÀI 1 — AI LÀ GÌ?",
            "Quan sát, thử và tự giải thích trước khi ghi bài.",
            "Hệ thống nào quanh con đang dùng AI?")
    them_notes(s, "Tiến trình hoạt động 60 phút; 20 phút còn lại dành cho ổn định lớp, hỏi đáp, Kahoot hoặc checkpoint cuối.")
    visual(p, "Mở đầu: AI quanh con", "AI quanh con",
           "Ứng dụng nào con đã dùng? Nó giúp con làm việc gì?",
           "Cho học sinh nêu ví dụ trước khi gọi tên nhóm ứng dụng.")
    visual(p, "Một chiếc điện thoại, nhiều cách hoạt động", "AI dien thoai doi thuong",
           "Mở khóa bằng khuôn mặt và gợi ý video cần dữ liệu gì?",
           "Hình minh họa tạo bằng AI, không phải ảnh chụp sản phẩm thật. Hỏi đầu vào và kết quả của từng ứng dụng.",
           "Hình minh họa tạo bằng AI cho bài học; không mô tả sản phẩm cụ thể.")
    table(p, "Tình huống gần con: điện thoại mỗi ngày",
          ["Việc con làm", "Ứng dụng xử lý gì?", "Kết quả"], [
              ["Mở khóa bằng khuôn mặt", "Ảnh từ camera", "Xác nhận người dùng"],
              ["Xem video được gợi ý", "Lịch sử xem", "Đề xuất video"],
              ["Đặt báo thức lúc 6:00", "Giờ đã cài", "Báo đúng giờ"]],
          "Hỏi: hai dòng nào có thể dùng model học từ dữ liệu? Dòng nào chỉ cần quy tắc hẹn giờ? "
          "Tình huống do giáo viên biên soạn, không phải dữ liệu lấy từ người dùng thật.",
          "Tình huống tự biên soạn; ý tưởng ví dụ tham khảo GeeksforGeeks, Uses of AI in Everyday Life.")
    task(p, 1, "AI quanh con", 4, ["Xem bốn nhóm ứng dụng.", "Chọn một ứng dụng con từng dùng và nêu việc nó làm."],
         "Đừng yêu cầu học sinh đọc hết bài một lượt.")
    discuss(p, 1, "Ứng dụng nào xử lý ảnh? Ứng dụng nào gợi ý nội dung?",
            "Một ứng dụng có thể thuộc hơn một nhóm không?", "Chấp nhận ứng dụng có nhiều chức năng AI.")
    note(p, 1, "AI xuất hiện trong nhiều loại ứng dụng", [
        "Thị giác máy tính xử lý ảnh, video; xử lý ngôn ngữ làm việc với tiếng nói và chữ.",
        "Hệ gợi ý dự đoán nội dung phù hợp; AI tạo sinh tạo nội dung mới."])
    task(p, 2, "AI hay chỉ tự động?", 4, ["So sánh các ví dụ trên web.", "Chọn ví dụ nào dùng dữ liệu để học quy luật."],
         "Hỏi học sinh vì sao cùng là tự động nhưng cách hoạt động khác nhau.")
    discuss(p, 2, "Máy tính bỏ túi làm theo cách nào?",
            "Một hệ thống chỉ làm theo quy tắc cố định có luôn là AI không?", "Phân biệt ví dụ cụ thể với định nghĩa AI rộng.")
    table(p, "Hai cách giải một bài toán", ["Cách làm", "Con người chuẩn bị", "Máy thực hiện"], [
        ["Quy tắc cố định", "Các bước tính sẵn", "Làm theo quy tắc"],
        ["Học máy", "Dữ liệu và mục tiêu", "Tìm quy luật rồi dự đoán"]],
        "Lưu ý: AI rộng hơn học máy; vẫn có hệ AI dựa trên tri thức và quy tắc. Máy tính bỏ túi là ví dụ về quy tắc cố định thông thường.")
    visual(p, "AI, học máy và học sâu", "AI ML DL GfG",
           "Học máy nằm ở đâu trong sơ đồ?",
           "Giải thích: vòng lớn là AI, bên trong có ML; học sâu là phần nhỏ hơn, sẽ học ở cuối khóa. "
           "Hình từ GeeksforGeeks, chỉ dùng làm sơ đồ quan hệ, không lấy số liệu từ bài viết.",
           "Nguồn hình: GeeksforGeeks, AI vs ML vs DL (2026). URL đầy đủ: Assets/NGUON_ANH.md.")
    note(p, 2, "AI rộng hơn học máy", [
        "Học máy (ML) là một cách xây dựng AI: model học quy luật từ dữ liệu.",
        "Không phải chương trình tự động nào cũng là AI; AI cũng không chỉ gồm ML."],
        "Nguồn: Google, What is Machine Learning?; Elements of AI, University of Helsinki.")
    task(p, 3, "Máy nhìn chữ số", 5, ["Xem ảnh 8 × 8 và dự đoán của máy.", "Tìm một ảnh máy đoán sai dù rất tự tin."],
         "Để học sinh tự đọc hình rồi mới nói về độ tin cậy.")
    visual(p, "Kết quả nhận chữ số viết tay", "May du doan chu so",
           "Khung đỏ cho biết điều gì?", "Hỏi nhãn thật, dự đoán và độ tin cậy.",
           "Nguồn: scikit-learn load_digits (1.797 ảnh 8 × 8); kết quả chạy trong bài.")
    discuss(p, 3, "Máy nhận ảnh dưới dạng gì?", "Độ tin cậy cao có bảo đảm đúng không?",
            "Phân biệt điểm dự đoán do model đưa ra với xác suất đúng đã được hiệu chuẩn.")
    note(p, 3, "Dự đoán có thể sai", [
        "Ảnh 8 × 8 được biểu diễn bằng 64 giá trị độ sáng.",
        "Model thử trên ảnh chưa thấy; kết quả có thể sai dù điểm tin cậy cao."],
        "Nguồn: scikit-learn, load_digits; kết quả thí nghiệm trong bài.")
    task(p, 4, "Máy đoán chữ tiếp theo", 5, ["Gõ một từ và xem máy gợi ý.", "Cho máy viết tiếp từng bước; thử một từ không có trong dữ liệu."],
         "Nhắc đây là mô hình đếm cặp từ nhỏ để minh họa, không phải chatbot thật.")
    visual(p, "Máy nhỏ đếm cặp từ", "Du doan tu tiep theo",
           "Từ nào đi sau “trời” nhiều nhất trong 37 câu mẫu?",
           "Chỉ ra số lần đếm; tính tỉ lệ bằng số lần xuất hiện chia tổng số lần sau từ 'trời'.",
           "Nguồn: 37 câu tiếng Việt tự soạn; biểu đồ do bài học tạo.")
    discuss(p, 4, "Vì sao máy nhỏ không đoán được một số từ con gõ?",
            "Chatbot thật khác máy nhỏ này ở điểm nào?", "Chatbot dùng ngữ cảnh dài hơn và dự đoán token tiếp theo.")
    note(p, 4, "Từ mô hình nhỏ đến chatbot", [
        "Máy minh họa đếm các từ đi sau trong 37 câu mẫu.",
        "Chatbot ngôn ngữ dự đoán token tiếp theo dựa vào ngữ cảnh; nội dung tạo ra vẫn cần kiểm tra."],
        "Nguồn: Google Machine Learning Crash Course, Introduction to LLMs.")
    task(p, 5, "Nói về AI cho rõ", 4, ["Đọc các cách nói trên web.", "Viết lại một câu dễ gây hiểu lầm bằng lời của con."],
         "Không cấm học sinh dùng lối nói thông thường; chỉ cần mô tả được cơ chế khi giải thích.")
    discuss(p, 5, "Khi nói “AI hiểu con”, câu đó đang bỏ qua điều gì?",
            "Ai cần kiểm tra khi ứng dụng đưa ra kết quả sai?", "Gắn với trách nhiệm của người thiết kế và người sử dụng.")
    note(p, 5, "Nói rõ cơ chế và trách nhiệm", [
        "Khi giải thích kỹ thuật, nói hệ thống xử lý dữ liệu và tạo dự đoán hoặc nội dung.",
        "Người làm và người dùng hệ thống cần kiểm tra kết quả, nhất là khi ảnh hưởng đến người khác."])
    task(p, 6, "Thử thách cặp đôi", 15, ["Tìm hai từ máy đoán được và một từ chưa đoán được.",
                                    "Thêm câu “trời mưa to”; ghi lúc dự đoán đổi sang “mưa”."],
         "Hai bạn đổi vai giữa hai nhiệm vụ.")
    discuss(p, 6, "Vì sao thêm câu mới làm máy đổi dự đoán?",
            "Kết quả này nói gì về dữ liệu học?", "Để cặp học sinh dùng số liệu trên web bảo vệ câu trả lời.")
    visual(p, "Đối chiếu kết quả thử thách", "Du doan tu tiep theo",
           "Kết quả nào là do dữ liệu, kết quả nào là do lựa chọn của người làm?",
           "Nhắc: kết quả chỉ đúng cho 37 câu mẫu và quy tắc đếm của mô hình nhỏ.",
           "Nguồn: dữ liệu 37 câu tiếng Việt tự soạn trong bài học.")
    table(p, "Đáp án gợi ý: thử thách cặp đôi", ["Câu hỏi", "Kết quả tham khảo"], [
        ["Từ có trong dữ liệu", "“trời”, “hôm” có từ gợi ý tiếp theo"],
        ["Từ chưa có trong dữ liệu", "Máy nhỏ không có cặp từ để đếm"],
        ["Thêm “trời mưa to”", "Sau 2 câu, từ được chọn đổi sang “mưa”"]],
        "Chấp nhận từ khác nếu học sinh thử và đưa được bằng chứng trên web. Hỏi: vì sao kết quả đổi?",
        "Nguồn: 37 câu mẫu và thí nghiệm thêm câu tự soạn trong bài.")
    close(p, 1, "Máy học như thế nào?", "Làm checkpoint cuối và tải chứng chỉ khi có thời gian; nộp theo hướng dẫn trên Canvas.")
    save(p, folder, "Slide_AILaGi_Bai01_DayHoc.pptx")


def lesson2():
    folder = ROOT / "03. Introduction to AI" / "Lesson 02. ML Fundamentals"
    dat_bai(str(folder))
    p = tao_prs()
    s = bia(p, "MỞ ĐẦU · AI VÀ MACHINE LEARNING", "BÀI 2 — MÁY HỌC NHƯ THẾ NÀO?",
            "Thử với dữ liệu, đọc kết quả, rồi giải thích.", "Vì sao cùng một model có lúc đoán tốt, có lúc đoán kém?")
    them_notes(s, "60 phút hoạt động, 20 phút dự phòng. Không có Colab cho học sinh.")
    visual(p, "Mở đầu: hai cách dạy máy", "Quy tac va hoc",
           "Cách nào phù hợp hơn với chữ số viết tay? Vì sao?", "Lấy dự đoán của học sinh trước.")
    visual(p, "Hộp thư: tin nào đáng nghi?", "Hop thu va thu rac",
           "Nếu model đánh dấu nhầm một tin quan trọng, con muốn kiểm tra gì?",
           "Hình minh họa tạo bằng AI, không phải giao diện thật. Hỏi về dữ liệu có nhãn và lỗi dự đoán.",
           "Hình minh họa tạo bằng AI cho bài học; không phải ảnh chụp sản phẩm thật.")
    table(p, "Ví dụ: hộp thư tự lọc thư rác", ["Tin nhắn mẫu", "Nhãn khi học", "Từ dễ gây chú ý"], [
        ["Nhận lịch học tuần tới", "Bình thường", "lịch học"],
        ["Trúng quà, bấm link ngay!", "Thư rác", "trúng quà, link"],
        ["Nhận quà của lớp vào thứ Sáu", "Bình thường", "quà"]],
        "Hỏi: nếu chỉ học từ 'quà' thì tin thứ ba có thể bị nhầm ra sao? "
        "Đây là ví dụ tự biên soạn để học sinh thấy model cần nhiều dấu hiệu, không phải dữ liệu thật.",
        "Tình huống tự biên soạn; ý tưởng ứng dụng tham khảo GeeksforGeeks, Machine Learning Projects.")
    task(p, 1, "Quy tắc hay học từ ví dụ?", 4, ["Xem hai cách nhận chữ số viết tay.",
                                                "Chọn nơi con người viết quy tắc và nơi máy tìm quy luật."],
         "Cho học sinh tự so sánh.")
    discuss(p, 1, "Vì sao khó viết đủ quy tắc cho mọi chữ số 1?",
            "Trong ví dụ học máy, “đáp án” của ảnh dùng để làm gì?", "Giới hạn vào học có giám sát trong ví dụ này.")
    note(p, 1, "Model học quy luật từ ví dụ", [
        "Trong học có giám sát, mỗi ảnh học đi kèm nhãn đúng.",
        "Model tìm mối liên hệ giữa ảnh và nhãn, rồi dự đoán cho ảnh mới."],
        "Nguồn: Google, What is Machine Learning?; scikit-learn User Guide.")
    task(p, 2, "Thêm ví dụ học", 5, ["Kéo thanh số ảnh học từ 10 đến 1.000.",
                                     "Ghi độ chính xác trên ảnh mới ở ba mốc 10, 100 và 1.000."],
         "Yêu cầu học sinh đọc trục và đơn vị.")
    visual(p, "Đọc biểu đồ độ chính xác", "Cang nhieu vi du",
           "Khi thêm ảnh, độ chính xác thay đổi ra sao trong thí nghiệm này?",
           "Nhắc số liệu là trung bình năm lần, không phải quy luật luôn tăng.",
           "Nguồn: scikit-learn load_digits; trung bình 5 lần chia dữ liệu trong bài.")
    discuss(p, 2, "Thêm từ 10 lên 100 ảnh giúp nhiều hay ít hơn từ 500 lên 1.000?",
            "Có thể kết luận thêm dữ liệu luôn làm model tốt hơn không?",
            "Chốt đúng phạm vi: dữ liệu đủ chất lượng và phù hợp thường giúp model, nhưng không bảo đảm tăng ở mọi lần thử.")
    note(p, 2, "Đọc kết quả trên ảnh mới", [
        "Độ chính xác = số dự đoán đúng / tổng số ảnh thử × 100%.",
        "Trong thí nghiệm này, thêm ảnh học giúp độ chính xác tăng; mức tăng chậm dần.",
        "Muốn đánh giá công bằng, thử trên ảnh model chưa học."],
        "Nguồn: Google ML Crash Course, Data characteristics; số liệu của bài.")
    task(p, 3, "Dữ liệu thiếu và nhãn sai", 5, ["Quan sát khi giấu một chữ số khỏi dữ liệu học.",
                                              "So kết quả khi nhãn đúng và khi gắn sai nhiều nhãn."],
         "Nhắc chữ số bị giấu không nằm trong các lớp đầu ra của model thí nghiệm.")
    visual(p, "Khi thiếu một chữ số", "Thieu mot chu so",
           "Các ảnh số bị giấu được model xếp vào lớp nào?",
           "Đọc rõ: model thí nghiệm chỉ được chọn trong 9 lớp đã học.",
           "Nguồn: scikit-learn load_digits; thí nghiệm loại một lớp trong bài.")
    visual(p, "Khi nhãn học bị sai", "Nhan sai",
           "Độ chính xác thay đổi thế nào khi tăng tỉ lệ nhãn sai?",
           "Số liệu trung bình năm lần; tránh khẳng định một nhãn sai luôn làm giảm độ chính xác.",
           "Nguồn: scikit-learn load_digits; trung bình 5 lần gắn nhãn sai trong bài.")
    discuss(p, 3, "Vì sao model không thể gọi đúng tên chữ số bị giấu trong thí nghiệm này?",
            "Trước khi cho model học, nhóm nên kiểm tra nhãn thế nào?",
            "Giới hạn kết luận cho bộ phân loại đóng 9 lớp; hệ thống ngoài đời có thể có cơ chế báo không biết.")
    note(p, 3, "Chất lượng dữ liệu ảnh hưởng kết quả", [
        "Dữ liệu học cần đủ các lớp và tình huống sẽ gặp khi sử dụng.",
        "Nhãn sai có thể làm model học lệch; nhóm cần kiểm tra nhãn.",
        "Trong thí nghiệm 9 lớp, model không thể trả lời lớp thứ 10."],
        "Nguồn: Google ML Crash Course, Data characteristics; thí nghiệm trong bài.")
    task(p, 4, "Ba cách học", 4, ["Đọc ba tình huống trên web.",
                                    "Tìm dấu hiệu: có nhãn, không nhãn hay có điểm thưởng."],
         "Học sinh phân loại trước khi hiện bảng chốt.")
    discuss(p, 4, "Gom bài hát thành nhóm khác gì nhận ảnh có nhãn?",
            "Robot được thưởng khi đi đúng đang học theo cách nào?", "Khuyến khích nêu dấu hiệu, không chỉ nêu tên.")
    visual(p, "Nhìn hình: học có giám sát", "Hoc co giam sat GfG",
           "Trong hình, đâu là dữ liệu và đâu là nhãn?",
           "Dịch nhanh: labeled data = dữ liệu có nhãn; output = kết quả. "
           "Hình GeeksforGeeks minh họa riêng học có giám sát, không dùng để giải thích hai cách học còn lại.",
           "Nguồn hình: GeeksforGeeks, Supervised and Unsupervised Learning. URL: Assets/NGUON_ANH.md.")
    table(p, "Ba cách học máy", ["Cách học", "Tín hiệu học", "Ví dụ"], [
        ["Có giám sát", "Nhãn đúng cho ví dụ", "Nhận chữ số"],
        ["Không giám sát", "Dữ liệu không có nhãn đích", "Gom bài hát"],
        ["Tăng cường", "Thưởng hoặc phạt sau hành động", "Robot tìm đường"]],
        "Đây là ba cách học phổ biến; AI tạo sinh có thể dùng nhiều cách trong các giai đoạn huấn luyện.",
        "Nguồn: Google, What is Machine Learning?")
    note(p, 4, "Nhận biết từ tín hiệu học", [
        "Có nhãn đúng: học có giám sát. Không có nhãn đích: học không giám sát.",
        "Thử hành động và nhận thưởng hoặc phạt: học tăng cường."],
        "Nguồn: Google, What is Machine Learning?")
    task(p, 5, "Một dự án học máy", 4, ["Sắp xếp các bước trong dự án trên web.",
                                              "Nêu việc nhóm phải làm nếu kết quả thử chưa tốt."],
         "Học sinh giải thích thứ tự bằng ví dụ cụ thể.")
    discuss(p, 5, "Vì sao phải nêu rõ câu hỏi trước khi chọn model?",
            "Khi thử trên dữ liệu mới chưa tốt, nhóm quay lại bước nào?", "Có thể quay lại dữ liệu, mục tiêu hoặc cách làm.")
    visual(p, "Quy trình một dự án học máy", "Quy trinh du an",
           "Bước nào giúp biết model dùng được với dữ liệu mới?",
           "Mời học sinh chỉ trên hình; câu trả lời là đánh giá.",
           "Nguồn: sơ đồ do bài học biên soạn từ Google ML Crash Course.")
    note(p, 5, "Quy trình có thể quay lại", [
        "Nêu câu hỏi → chuẩn bị dữ liệu → huấn luyện → đánh giá → sử dụng và theo dõi.",
        "Nếu kết quả chưa đạt, quay lại điều chỉnh câu hỏi, dữ liệu hoặc model."],
        "Nguồn: Google ML Crash Course, ML development phases.")
    task(p, 6, "Thử thách cặp đôi", 12, ["Tìm mốc ảnh ít nhất đạt 90% trong thí nghiệm.",
                                    "Giấu ba chữ số; ghi lớp máy nhầm nhiều nhất.",
                                    "Nếu còn thời gian, thử thanh nhãn sai."],
         "Đổi vai sau nhiệm vụ đầu. Yêu cầu báo kết quả kèm số liệu.")
    discuss(p, 6, "Số liệu nào hỗ trợ kết luận của cặp con?",
            "Muốn model dùng tốt cho học sinh trong lớp, dữ liệu cần ra sao?", "Chốt câu trả lời có bằng chứng.")
    table(p, "Đáp án gợi ý: thử thách cặp đôi", ["Nhiệm vụ", "Kết quả trong thí nghiệm"], [
        ["Đạt từ 90%", "Mốc đầu tiên là 200 ảnh học: 92,6%"],
        ["Giấu số 5", "55 ảnh số 5; model không đoán đúng ảnh nào"],
        ["Giải thích", "Model chỉ có 9 nhãn đầu ra khi giấu số 5"]],
        "Đáp án cho dữ liệu hiện hành; cho cặp học sinh đối chiếu trên web. Nhắc không khái quát cho mọi model.",
        "Nguồn: scikit-learn load_digits; số liệu thí nghiệm trong bài.")
    close(p, 2, "Python cơ bản trên Colab", "Hoàn thành checkpoint cuối và chứng chỉ khi có thời gian; nộp theo hướng dẫn trên Canvas.")
    save(p, folder, "Slide_MayHoc_Bai02_DayHoc.pptx")


if __name__ == "__main__":
    lesson1()
    lesson2()
