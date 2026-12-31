window.BAI = {
 "bai": "T22",
 "ma": "t22",
 "nhan": "Tuần 22",
 "tieu_de": "Hồi quy tuyến tính đơn biến",
 "phan": "Tin học 10",
 "cau_hoi": "Chỉ biết một thông tin, làm sao máy dự đoán được một con số?",
 "gioi_thieu": [
  "Cuối tuần này, bạn có một mô hình dự đoán tiền taxi do chính mình huấn luyện.",
  "Mỗi chặng có vài câu hỏi. Trả lời đúng hết thì chặng sau mở ra."
 ],
 "loi_dan": "Cuối tuần này, bạn có một mô hình dự đoán tiền taxi do chính mình huấn luyện.",
 "thoi_gian": "khoảng 41 phút",
 "muoi": "DBBD|Machine Learning lớp 10|t22",
 "muc_tieu": [
  "Nhận ra bài toán Regression: dự đoán một con số từ dữ liệu đã có.",
  "Phân biệt đặc trưng (feature, x) và nhãn (target, y).",
  "Nêu công thức hồi quy đơn biến: y = a·x + b.",
  "Nêu ý nghĩa của MAE: trung bình mỗi lần dự đoán lệch bao nhiêu.",
  "Tính và so sánh tổng bình phương độ lệch của hai đường thẳng với 4 điểm dữ liệu.",
  "Tính MAE từ vài lần dự đoán.",
  "Dùng Google Colab huấn luyện mô hình dự đoán tiền taxi từ quãng đường, rồi đọc hệ số a, b và MAE.",
  "Dùng mô hình dự đoán tiền cho hai chuyến taxi và giải thích kết quả bằng lời của mình."
 ],
 "khoa": "Machine Learning lớp 10",
 "truong": "Trường THCS và THPT Đinh Thiện Lý",
 "khoi": "Lớp 10",
 "ds_lop": [
  "10A1",
  "10A2",
  "10A3",
  "10A4",
  "10A5",
  "10A6",
  "10A7",
  "10A8",
  "Khác"
 ],
 "khoa_cc": "DBBD-91790a0d",
 "tien_to_luu": "dbbd_91790a0d_",
 "chan_trang": "Tiến độ chỉ lưu trên trình duyệt này.",
 "chang": [
  {
   "ten": "Hồi quy là gì?",
   "ten_ngan": "Hồi quy",
   "phut": 7,
   "muc_tieu": "Nhận ra bài toán hồi quy, chỉ đúng cột x và cột y",
   "khoi_dong": "Nhìn một căn nhà, bạn dựa vào đâu để đoán giá?",
   "khoi": [
    {
     "t": "p",
     "html": "Người đoán bằng kinh nghiệm. Máy cần một quy tắc tính ra con số. Quy tắc đó lấy từ dữ liệu đã có."
    },
    {
     "t": "p",
     "html": "<video class=\"video-rieng\" controls preload=\"metadata\" poster=\"../video.png\" src=\"../video.mp4\"><track kind=\"captions\" srclang=\"vi\" label=\"Tiếng Việt\" src=\"../video.vtt\"></video>"
    },
    {
     "t": "dinh_nghia",
     "ten": "Hồi quy (Regression)",
     "html": "Bài toán dự đoán <b>một con số</b> từ dữ liệu đã có.",
     "ky_hieu": null
    },
    {
     "t": "dinh_nghia",
     "ten": "Đặc trưng và nhãn",
     "html": "Đặc trưng (feature, <b>x</b>) là cột dùng để dự đoán. Nhãn (target, <b>y</b>) là cột cần dự đoán.",
     "ky_hieu": null
    },
    {
     "t": "h",
     "text": "Ý chính"
    },
    {
     "t": "ds",
     "muc": [
      "Hồi quy dự đoán một con số.",
      "Đặc trưng x dùng để dự đoán. Nhãn y là thứ cần dự đoán.",
      "Đơn biến nghĩa là chỉ dùng một đặc trưng."
     ]
    },
    {
     "t": "cong_thuc",
     "html": "Biết x, dự đoán y"
    },
    {
     "t": "anh",
     "cap": "Quãng đường đi vào mô hình, mô hình cho ra tiền taxi.",
     "alt": "Quãng đường đi vào mô hình, mô hình cho ra tiền taxi.",
     "src": "img/T22_hinh_1.png"
    },
    {
     "t": "vi_du",
     "tieu_de": "Ví dụ: chỉ ra x và y",
     "de": "Với mỗi câu hỏi, tìm cột cần dự đoán trước, rồi tìm cột dùng để dự đoán.",
     "cot": [
      "Câu hỏi",
      "Đặc trưng x",
      "Nhãn y"
     ],
     "dong": [
      [
       "Đi 4 km hết bao nhiêu tiền taxi?",
       "Quãng đường",
       "Tiền taxi"
      ],
      [
       "Trời 32 độ thì bán được mấy cây kem?",
       "Nhiệt độ",
       "Số cây kem"
      ],
      [
       "Học 5 giờ một tuần thì được mấy điểm?",
       "Số giờ học",
       "Điểm"
      ]
     ],
     "ket_luan": "Hỏi “cần dự đoán cột nào?” trước. Cột đó là y.",
     "nhan_manh": []
    },
    {
     "t": "xep_loai",
     "tieu_de": "Tự thử: Có phải hồi quy không?",
     "huong_dan": "Đọc tình huống, bấm nhóm phù hợp.",
     "nhom": [
      "Hồi quy",
      "Không phải hồi quy"
     ],
     "goi": "Kết quả cần dự đoán là một con số hay một cái tên?",
     "muc": [
      {
       "t": "Dự đoán số khách đến rạp phim ngày mai.",
       "d": 0,
       "vi": "Số khách là một con số."
      },
      {
       "t": "Xếp email vào nhóm rác hoặc không rác.",
       "d": 1,
       "vi": "Kết quả là tên nhóm."
      },
      {
       "t": "Dự đoán giá một chiếc xe máy cũ.",
       "d": 0,
       "vi": "Giá là một con số."
      },
      {
       "t": "Nhận ra ảnh là chó hay mèo.",
       "d": 1,
       "vi": "Chó, mèo là tên nhóm."
      }
     ]
    },
    {
     "t": "loi_hay_gap",
     "muc": [
      "Nhầm x với y. Hãy tìm cột cần dự đoán trước.",
      "Thấy nhóm được đánh số 0, 1 thì tưởng là hồi quy. Ở đó 0 và 1 chỉ là tên nhóm."
     ]
    },
    {
     "t": "tom_tat",
     "html": "Hồi quy dự đoán một con số. x dùng để dự đoán, y là thứ cần dự đoán."
    }
   ],
   "checkpoint": [
    {
     "k": "mc",
     "id": "t22-q1",
     "q": "Bài toán nào là hồi quy?",
     "a": [
      "Lọc bình luận xấu",
      "Gom khách thành nhóm",
      "Nhận ra chữ viết tay",
      "Dự đoán tiền điện tháng sau"
     ],
     "h": "178f5c837701ae",
     "g1": "VGnhu4FuIMSRaeG7h24gbMOgIG3hu5l0IGNvbiBz4buRLg==",
     "g2": "VMOsbSBiw6BpIHRvw6FuIGPDsyBr4bq/dCBxdeG6oyBsw6AgbeG7mXQgY29uIHPhu5Eu"
    },
    {
     "k": "mc",
     "id": "t22-q2",
     "q": "Dự đoán cân nặng từ chiều cao. Cột nào là nhãn y?",
     "a": [
      "Cân nặng",
      "Chiều cao",
      "Số thứ tự",
      "Tên học sinh"
     ],
     "h": "a274d95c0fb95",
     "g1": "Q8OibiBu4bq3bmcgbMOgIHRo4bupIGPhuqduIGThu7EgxJFvw6FuLg==",
     "g2": "Q8OidSBo4buPaSBtdeG7kW4gYmnhur90IMSRaeG7gXUgZ8OsPw=="
    }
   ]
  },
  {
   "ten": "Mô hình là một đường thẳng",
   "ten_ngan": "Đường thẳng",
   "phut": 8,
   "muc_tieu": "Dùng y = a·x + b để tính giá trị dự đoán",
   "khoi_dong": "Nhà 3 phòng giá 4 tỉ. Nhà 4 phòng giá 5 tỉ. Nhà 5 phòng thì sao?",
   "khoi": [
    {
     "t": "dinh_nghia",
     "ten": "Hệ số góc a",
     "html": "x tăng 1 đơn vị thì giá trị dự đoán đổi <b>a</b> đơn vị.",
     "ky_hieu": null
    },
    {
     "t": "dinh_nghia",
     "ten": "Hệ số tự do b",
     "html": "Giá trị dự đoán khi <b>x = 0</b>.",
     "ky_hieu": null
    },
    {
     "t": "h",
     "text": "Ý chính"
    },
    {
     "t": "ds",
     "muc": [
      "Mô hình hồi quy đơn biến là công thức y = a·x + b.",
      "a cho biết đường thẳng dốc bao nhiêu.",
      "b là giá trị dự đoán khi x bằng 0."
     ]
    },
    {
     "t": "cong_thuc",
     "html": "y = a·x + b"
    },
    {
     "t": "vi_du",
     "tieu_de": "Ví dụ giải mẫu",
     "de": "Giá = 1 × số phòng + 1 (tỉ đồng, số ví dụ). Dự đoán giá nhà 3 phòng.",
     "cot": [
      "Bước",
      "Làm gì",
      "Kết quả"
     ],
     "dong": [
      [
       "1",
       "Tìm a và b trong công thức",
       "a = 1, b = 1"
      ],
      [
       "2",
       "Thay x = 3",
       "1 × 3 + 1"
      ],
      [
       "3",
       "Tính",
       "4 tỉ đồng"
      ]
     ],
     "ket_luan": "Có a và b, chỉ cần thay x là dự đoán được.",
     "nhan_manh": [
      2
     ]
    },
    {
     "t": "demo_tung_buoc",
     "tieu_de": "Dự đoán tiền taxi từng bước",
     "huong_dan": "Chọn quãng đường, bấm Bước tiếp. Công thức: tiền = 15 × số km + 12 (nghìn đồng, số ví dụ).",
     "nhan_chon": "Quãng đường",
     "cot": [
      "Bước",
      "Phép tính",
      "Kết quả"
     ],
     "mac_dinh": 0,
     "lua_chon": [
      {
       "nhan": "2 km",
       "dong": [
        [
         "Thay x",
         "15 × 2 + 12",
         ""
        ],
        [
         "Nhân trước",
         "15 × 2",
         "30"
        ],
        [
         "Cộng b",
         "30 + 12",
         "42 nghìn đồng"
        ]
       ]
      },
      {
       "nhan": "4 km",
       "dong": [
        [
         "Thay x",
         "15 × 4 + 12",
         ""
        ],
        [
         "Nhân trước",
         "15 × 4",
         "60"
        ],
        [
         "Cộng b",
         "60 + 12",
         "72 nghìn đồng"
        ]
       ]
      },
      {
       "nhan": "10 km",
       "dong": [
        [
         "Thay x",
         "15 × 10 + 12",
         ""
        ],
        [
         "Nhân trước",
         "15 × 10",
         "150"
        ],
        [
         "Cộng b",
         "150 + 12",
         "162 nghìn đồng"
        ]
       ]
      }
     ]
    },
    {
     "t": "loi_hay_gap",
     "muc": [
      "Cộng trước rồi mới nhân. Phải nhân a với x trước.",
      "Quên đơn vị. Kết quả 72 ở đây là 72 nghìn đồng."
     ]
    },
    {
     "t": "tom_tat",
     "html": "Nhân a với x, rồi cộng b."
    }
   ],
   "checkpoint": [
    {
     "k": "mc",
     "id": "t22-q3",
     "q": "Giá = 1 × số phòng + 1. Nhà 5 phòng được dự đoán bao nhiêu tỉ?",
     "a": [
      "6",
      "5",
      "10",
      "7"
     ],
     "h": "12cea567948398",
     "g1": "MSDDlyA1ICsgMSA9IDYu",
     "g2": "VGhheSB4IGLhurFuZyA1LCBuaMOibiB0csaw4bubYyBy4buTaSBj4buZbmcu"
    },
    {
     "k": "mc",
     "id": "t22-q4",
     "q": "Tiền = 15 × số km + 12. Đi thêm 1 km thì tiền dự đoán tăng bao nhiêu nghìn?",
     "a": [
      "27",
      "3",
      "12",
      "15"
     ],
     "h": "1952247dab74d1",
     "g1": "YSA9IDE1IGzDoCBwaOG6p24gdMSDbmcgdGjDqm0gY2hvIG3hu5dpIGttLg==",
     "g2": "TmjDrG4gc+G7kSDEkeG7qW5nIHRyxrDhu5tjIHPhu5Ega20u"
    }
   ]
  },
  {
   "ten": "Đường thẳng nào khớp nhất?",
   "ten_ngan": "Khớp nhất",
   "phut": 10,
   "muc_tieu": "Tính tổng bình phương độ lệch để so sánh hai đường thẳng",
   "khoi_dong": "Có vô số đường thẳng đi qua đám điểm. Máy chọn đường nào?",
   "khoi": [
    {
     "t": "dinh_nghia",
     "ten": "Độ lệch",
     "html": "Độ lệch = giá trị thật − giá trị dự đoán.",
     "ky_hieu": null
    },
    {
     "t": "dinh_nghia",
     "ten": "Đường khớp nhất",
     "html": "Đường có <b>tổng bình phương độ lệch nhỏ nhất</b>.",
     "ky_hieu": null
    },
    {
     "t": "h",
     "text": "Ý chính"
    },
    {
     "t": "ds",
     "muc": [
      "Đo độ lệch ở từng điểm.",
      "Bình phương từng độ lệch, rồi cộng lại.",
      "Huấn luyện mô hình là tìm a và b để tổng này nhỏ nhất."
     ]
    },
    {
     "t": "cong_thuc",
     "html": "Tổng độ lệch² càng nhỏ, đường càng khớp"
    },
    {
     "t": "anh",
     "cap": "Bốn điểm dữ liệu và đường y = x + 1. Vạch đỏ là độ lệch ở điểm thứ ba và thứ tư.",
     "alt": "Bốn điểm dữ liệu và đường y = x + 1. Vạch đỏ là độ lệch ở điểm thứ ba và thứ tư.",
     "src": "img/T22_hinh_3.png"
    },
    {
     "t": "vi_du",
     "tieu_de": "Ví dụ giải mẫu",
     "de": "An chọn giá = 1 × số phòng + 1. Tính tổng độ lệch².",
     "cot": [
      "Số phòng",
      "Giá thật",
      "Dự đoán",
      "Độ lệch",
      "Độ lệch²"
     ],
     "dong": [
      [
       "1",
       "2",
       "2",
       "0",
       "0"
      ],
      [
       "2",
       "3",
       "3",
       "0",
       "0"
      ],
      [
       "3",
       "5",
       "4",
       "1",
       "1"
      ],
      [
       "4",
       "6",
       "5",
       "1",
       "1"
      ],
      [
       "Tổng",
       "",
       "",
       "",
       "2"
      ]
     ],
     "ket_luan": "Tổng của An là 2. Đường nào có tổng nhỏ hơn 2 thì khớp hơn.",
     "nhan_manh": [
      4
     ]
    },
    {
     "t": "demo_ke_duong",
     "id": "kd2",
     "tieu_de": "Tìm a và b tốt nhất",
     "huong_dan": "Kéo a và b. Làm cho tổng bình phương độ lệch nhỏ nhất có thể.",
     "diem": [
      [
       1,
       2
      ],
      [
       2,
       3
      ],
      [
       3,
       5
      ],
      [
       4,
       6
      ]
     ],
     "mien": {
      "x": [
       0,
       5
      ],
      "y": [
       0,
       7
      ]
     },
     "a": {
      "min": 0,
      "max": 3,
      "dau": 0.5,
      "buoc": 0.1,
      "so_le": 1
     },
     "b": {
      "min": -1,
      "max": 3,
      "dau": 1,
      "buoc": 0.1,
      "so_le": 1
     },
     "tot": {
      "a": 1.4,
      "b": 0.5,
      "sse": 0.2
     },
     "nhan_x": "Số phòng",
     "nhan_y": "Giá (tỉ đồng)",
     "vach_x": [
      0,
      1,
      2,
      3,
      4,
      5
     ],
     "vach_y": [
      0,
      1,
      2,
      3,
      4,
      5,
      6
     ],
     "nhan_a": null,
     "nhan_b": null,
     "nhan_tot": null,
     "nhan": null
    },
    {
     "t": "loi_hay_gap",
     "muc": [
      "Cộng thẳng các độ lệch. Lệch +2 và −2 cộng lại bằng 0, dù cả hai lần đều sai.",
      "Chọn đường đi qua nhiều điểm nhất. Đường khớp nhất có thể không đi qua điểm nào."
     ]
    },
    {
     "t": "tom_tat",
     "html": "Tính độ lệch, bình phương, cộng lại. Tổng nhỏ nhất là đường khớp nhất."
    }
   ],
   "checkpoint": [
    {
     "k": "mc",
     "id": "t22-q5",
     "q": "Một đường thẳng có độ lệch 1, −2 và 2. Tổng độ lệch² bằng bao nhiêu?",
     "a": [
      "1",
      "9",
      "5",
      "3"
     ],
     "h": "67f12e6a2f1fc",
     "g1": "MSArIDQgKyA0ID0gOS4=",
     "g2": "QsOsbmggcGjGsMahbmcgdOG7q25nIHPhu5EgdHLGsOG7m2Mga2hpIGPhu5luZy4gQsOsbmggcGjGsMahbmcgY+G7p2Egc+G7kSDDom0gbMOgIHPhu5EgZMawxqFuZy4="
    },
    {
     "k": "mc",
     "id": "t22-q6",
     "q": "Đường của An có tổng 2, đường của Bình có tổng 0,5. Kết luận nào đúng?",
     "a": [
      "Đường của Bình khớp hơn",
      "Hai đường khớp như nhau",
      "Đường của An khớp hơn",
      "Chưa đủ thông tin để so"
     ],
     "h": "1b8065f5af353",
     "g1": "MCw1IG5o4buPIGjGoW4gMi4=",
     "g2": "VOG7lW5nIG5o4buPIGhheSB04buVbmcgbOG7m24gdGjDrCB04buRdD8="
    },
    {
     "k": "sx",
     "id": "t22-q7",
     "q": "Sắp xếp các bước so sánh hai đường thẳng.",
     "a": [
      "Cộng lại rồi so sánh",
      "Bình phương từng độ lệch",
      "Tính độ lệch từng điểm",
      "Tính giá trị dự đoán"
     ],
     "h": "11869ed627aad8",
     "g1": "Q8OzIGThu7EgxJFvw6FuIG3hu5tpIHTDrW5oIMSRxrDhu6NjIMSR4buZIGzhu4djaCwgY8OzIMSR4buZIGzhu4djaCBt4bubaSBiw6xuaCBwaMawxqFuZy4=",
     "g2": "TXXhu5FuIGPDsyDEkeG7mSBs4buHY2ggdGjDrCBwaOG6o2kgYmnhur90IMSRaeG7gXUgZ8OsIHRyxrDhu5tjPw=="
    }
   ]
  },
  {
   "ten": "Mô hình đáng tin tới đâu?",
   "ten_ngan": "MAE và Test",
   "phut": 8,
   "muc_tieu": "Tính MAE và giải thích vì sao phải đo trên tập Test",
   "khoi_dong": "Làm lại đúng đề đã ôn thì được 10 điểm. Điểm đó nói gì về bạn?",
   "khoi": [
    {
     "t": "dinh_nghia",
     "ten": "MAE (sai số tuyệt đối trung bình)",
     "html": "Trung bình mỗi lần dự đoán <b>lệch bao nhiêu</b>. Bỏ dấu âm, cộng lại, chia cho số lần.",
     "ky_hieu": null
    },
    {
     "t": "dinh_nghia",
     "ten": "Train và Test",
     "html": "Train là dữ liệu để mô hình học. Test là dữ liệu mô hình <b>chưa thấy</b>, dùng để đánh giá.",
     "ky_hieu": null
    },
    {
     "t": "h",
     "text": "Ý chính"
    },
    {
     "t": "ds",
     "muc": [
      "MAE cho biết trung bình mỗi lần dự đoán lệch bao nhiêu.",
      "MAE có cùng đơn vị với nhãn y.",
      "Đo MAE trên tập Test, vì mô hình chưa thấy dữ liệu đó."
     ]
    },
    {
     "t": "cong_thuc",
     "html": "Huấn luyện trên Train, đánh giá trên Test"
    },
    {
     "t": "anh",
     "cap": "Dữ liệu chia thành Train để huấn luyện và Test để đánh giá.",
     "alt": "Dữ liệu chia thành Train để huấn luyện và Test để đánh giá.",
     "src": "img/T22_hinh_4.png"
    },
    {
     "t": "vi_du",
     "tieu_de": "Ví dụ giải mẫu",
     "de": "Ba chuyến taxi lệch −5, 0 và 10 nghìn đồng. Tính MAE.",
     "cot": [
      "Bước",
      "Làm gì",
      "Kết quả"
     ],
     "dong": [
      [
       "1",
       "Bỏ dấu âm",
       "5, 0, 10"
      ],
      [
       "2",
       "Cộng lại",
       "15"
      ],
      [
       "3",
       "Chia cho 3 lần",
       "5 nghìn đồng"
      ]
     ],
     "ket_luan": "Trung bình mỗi chuyến, mô hình lệch 5 nghìn đồng.",
     "nhan_manh": [
      2
     ]
    },
    {
     "t": "loi_hay_gap",
     "muc": [
      "Quên bỏ dấu âm trước khi cộng.",
      "Đo MAE trên Train rồi kết luận mô hình tốt."
     ]
    },
    {
     "t": "tom_tat",
     "html": "MAE là trung bình của các lần lệch, đo trên tập Test."
    }
   ],
   "checkpoint": [
    {
     "k": "mc",
     "id": "t22-q8",
     "q": "Bốn lần dự đoán lệch 4, 8, 0 và 6. MAE bằng bao nhiêu?",
     "a": [
      "18",
      "4,5",
      "6",
      "4"
     ],
     "h": "12540e21ce061a",
     "g1": "KDQgKyA4ICsgMCArIDYpIDogNCA9IDQsNS4=",
     "g2": "TOG6p24gbOG7h2NoIDAgduG6q24gdMOtbmggbMOgIG3hu5l0IGzhuqduLg=="
    },
    {
     "k": "mc",
     "id": "t22-q9",
     "q": "Vì sao đánh giá mô hình trên tập Test?",
     "a": [
      "Tập Test có nhiều dòng hơn",
      "Mô hình chưa thấy tập Test",
      "Tập Test chạy nhanh hơn",
      "Tập Test dễ dự đoán hơn"
     ],
     "h": "2643412974004",
     "g1": "ROG7ryBsaeG7h3UgbeG7m2kgY2hvIGJp4bq/dCBtw7QgaMOsbmggbMOgbSB2aeG7h2MgdGjhuq10IHJhIHNhby4=",
     "g2": "TmdoxKkgdOG7m2kgdmnhu4djIHRoaSBs4bqhaSDEkcO6bmcgxJHhu4EgxJHDoyDDtG4u"
    }
   ]
  }
 ],
 "cuoi": {
  "so_cau": 10,
  "dat": 8,
  "co_cau": {
   "mc": 5,
   "ma": 2,
   "sx": 1,
   "dd": 1,
   "ds": 1
  },
  "ngan_hang": [
   {
    "k": "mc",
    "id": "t22-q10",
    "q": "Chữ 'đơn biến' cho biết điều gì về mô hình?",
    "a": [
     "Chỉ dùng một đặc trưng",
     "Chỉ có một dòng dữ liệu",
     "Chỉ dự đoán một lần",
     "Chỉ có một hệ số"
    ],
    "h": "9c256a3f2ee6a",
    "g1": "xJDGoW4gYmnhur9uIGzDoCBt4buZdCDEkeG6t2MgdHLGsG5nIHguIE3DtCBow6xuaCB24bqrbiBjw7MgYSB2w6AgYi4="
   },
   {
    "k": "mc",
    "id": "t22-q11",
    "q": "Quán kem dự đoán số cây kem từ nhiệt độ. Nhiệt độ là gì?",
    "a": [
     "Đặc trưng x",
     "Tập Test",
     "Nhãn y",
     "Hệ số b"
    ],
    "h": "f3161260a725e",
    "g1": "Tmhp4buHdCDEkeG7mSBkw7luZyDEkeG7gyBk4buxIMSRb8Ohbi4="
   },
   {
    "k": "mc",
    "id": "t22-q12",
    "q": "y = 20x + 100. Khi x = 5 thì y bằng bao nhiêu?",
    "a": [
     "120",
     "600",
     "200",
     "125"
    ],
    "h": "115752849c36a9",
    "g1": "MjAgw5cgNSArIDEwMCA9IDIwMC4="
   },
   {
    "k": "mc",
    "id": "t22-q13",
    "q": "Hệ số a là số âm. Khi x tăng, giá trị dự đoán ra sao?",
    "a": [
     "Không đổi",
     "Luôn bằng 0",
     "Giảm dần",
     "Tăng dần"
    ],
    "h": "1a3ca8b59c712b",
    "g1": "YSDDom0gdGjDrCDEkcaw4budbmcgdGjhurNuZyDEkWkgeHXhu5FuZy4="
   },
   {
    "k": "mc",
    "id": "t22-q14",
    "q": "Giá thật 5 tỉ, dự đoán 7 tỉ. Độ lệch bằng bao nhiêu?",
    "a": [
     "4",
     "−2",
     "12",
     "2"
    ],
    "h": "1f4047d28b2f5d",
    "g1": "NSDiiJIgNyA9IOKIkjIuIFPhu5Egw6JtIGNobyBiaeG6v3QgZOG7sSDEkW/DoW4gY2FvIGjGoW4gdGjhu7FjIHThur8u"
   },
   {
    "k": "mc",
    "id": "t22-q15",
    "q": "Vì sao bình phương độ lệch trước khi cộng?",
    "a": [
     "Để bớt phép tính",
     "Để tổng luôn bằng 0",
     "Để đường thẳng dốc hơn",
     "Để lệch âm, dương không bù nhau"
    ],
    "h": "181cd549d1bcf7",
    "g1": "QsOsbmggcGjGsMahbmcgdGjDrCBz4buRIG7DoG8gY8Wpbmcga2jDtG5nIMOibS4="
   },
   {
    "k": "mc",
    "id": "t22-q16",
    "q": "Mô hình A có MAE 120, mô hình B có MAE 80 trên cùng tập Test. Chọn mô hình nào?",
    "a": [
     "Không so sánh được",
     "Hai mô hình như nhau",
     "Mô hình B",
     "Mô hình A"
    ],
    "h": "2a7e62d4ed2a7",
    "g1": "TUFFIG5o4buPIGjGoW4gdGjDrCB0cnVuZyBiw6xuaCBs4buHY2ggw610IGjGoW4u"
   },
   {
    "k": "mc",
    "id": "t22-q17",
    "q": "Có 1.000 dòng, chia Train 80%, Test 20%. Tập Test có mấy dòng?",
    "a": [
     "20",
     "100",
     "800",
     "200"
    ],
    "h": "1042b33a1c1c60",
    "g1": "MjAlIGPhu6dhIDEuMDAwIGzDoCAyMDAu"
   },
   {
    "k": "mc",
    "id": "t22-q18",
    "q": "Huấn luyện mô hình hồi quy là làm gì?",
    "a": [
     "Xóa các điểm nằm xa đường",
     "Tìm a và b có tổng lệch² nhỏ nhất",
     "Chép lại dữ liệu trong bảng",
     "Vẽ thật nhiều đường thẳng"
    ],
    "h": "3cf177fe9a87e",
    "g1": "TcOheSB0w6xtIGEgdsOgIGIgxJHhu4MgxJHGsOG7nW5nIGto4bubcCBk4buvIGxp4buHdSBuaOG6pXQu"
   },
   {
    "k": "mc",
    "id": "t22-q19",
    "q": "Dữ liệu có dạng đường cong chữ U. Dùng đường thẳng thì sao?",
    "a": [
     "MAE bằng 0",
     "Lệch nhiều ở một số chỗ",
     "Không cần tập Test",
     "Khớp mọi điểm"
    ],
    "h": "458ffa8460126",
    "g1": "xJDGsOG7nW5nIHRo4bqzbmcga2jDtG5nIHXhu5FuIHRoZW8gZOG7ryBsaeG7h3UgxJHGsOG7o2Mu"
   },
   {
    "k": "ma",
    "id": "t22-q20",
    "q": "Hai bài toán nào cho ra một con số? <b>(Chọn 2 đáp án đúng.)</b>",
    "a": [
     "Lọc thư rác",
     "Dự đoán doanh thu",
     "Dự đoán nhiệt độ",
     "Nhận mặt người"
    ],
    "h": "186b90b7057e5c",
    "g1": "RG9hbmggdGh1IHbDoCBuaGnhu4d0IMSR4buZIGzDoCBjb24gc+G7kS4="
   },
   {
    "k": "ma",
    "id": "t22-q21",
    "q": "Câu nào đúng về MAE? <b>(Chọn 2 đáp án đúng.)</b>",
    "a": [
     "Càng nhỏ càng tốt",
     "Cùng đơn vị với y",
     "Là độ dốc đường thẳng",
     "Luôn bằng 0"
    ],
    "h": "1aed0abd52adb8",
    "g1": "TUFFIGzDoCB0cnVuZyBiw6xuaCDEkeG7mSBs4buHY2gsIHTDrW5oIGLhurFuZyDEkcahbiB24buLIGPhu6dhIHku"
   },
   {
    "k": "ma",
    "id": "t22-q22",
    "q": "Trong y = 15x + 12, câu nào đúng? <b>(Chọn 2 đáp án đúng.)</b>",
    "a": [
     "b = 12",
     "a = 15",
     "b = 15",
     "a = 12"
    ],
    "h": "145302d4e9e107",
    "g1": "YSDEkeG7qW5nIHRyxrDhu5tjIHgsIGIgxJHhu6luZyBt4buZdCBtw6xuaC4="
   },
   {
    "k": "ma",
    "id": "t22-q23",
    "q": "Việc nào làm trên tập Train? <b>(Chọn 2 đáp án đúng.)</b>",
    "a": [
     "Tìm hệ số a",
     "Tìm hệ số b",
     "Báo cáo MAE cuối cùng",
     "Thử với dữ liệu chưa thấy"
    ],
    "h": "11edcc9626e4bd",
    "g1": "VHJhaW4gZMO5bmcgxJHhu4MgdMOsbSBhIHbDoCBiLiDEkMOhbmggZ2nDoSB0aMOsIGTDuW5nIFRlc3Qu"
   },
   {
    "k": "sx",
    "id": "t22-q24",
    "q": "Sắp xếp các bước làm một mô hình hồi quy.",
    "a": [
     "Tính MAE trên Test",
     "Chia Train và Test",
     "Huấn luyện trên Train",
     "Xem và làm sạch dữ liệu"
    ],
    "h": "1b176e46ff66b3",
    "g1": "Q2hpYSBk4buvIGxp4buHdSB0csaw4bubYyBraGkgaHXhuqVuIGx1eeG7h24sIMSRw6FuaCBnacOhIHNhdSBjw7luZy4="
   },
   {
    "k": "sx",
    "id": "t22-q25",
    "q": "Sắp xếp các bước tính MAE.",
    "a": [
     "Bỏ dấu âm",
     "Cộng lại",
     "Tính từng độ lệch",
     "Chia cho số lần dự đoán"
    ],
    "h": "1f726cbb6f129a",
    "g1": "QuG7jyBk4bqldSDDom0gdHLGsOG7m2Mga2hpIGPhu5luZy4="
   },
   {
    "k": "dd",
    "id": "t22-q26",
    "q": "Điền từ còn thiếu.",
    "mau": "Cột dùng để dự đoán gọi là {0}. Cột cần dự đoán gọi là {1}.",
    "o": [
     [
      "đặc trưng",
      "hệ số",
      "nhãn"
     ],
     [
      "sai số",
      "đặc trưng",
      "nhãn"
     ]
    ],
    "h": "197a1b484d09dd",
    "g1": "xJDhurdjIHRyxrBuZyBsw6AgeCwgbmjDo24gbMOgIHku"
   },
   {
    "k": "dd",
    "id": "t22-q27",
    "q": "Điền từ còn thiếu.",
    "mau": "Mô hình học trên tập {0} và được đánh giá trên tập {1}.",
    "o": [
     [
      "Test",
      "MAE",
      "Train"
     ],
     [
      "Test",
      "MAE",
      "Train"
     ]
    ],
    "h": "193fdeccd08d52",
    "g1": "xJDDoW5oIGdpw6EgdHLDqm4gZOG7ryBsaeG7h3UgbcO0IGjDrG5oIGNoxrBhIHRo4bqleS4="
   },
   {
    "k": "ds",
    "id": "t22-q28",
    "q": "Đường khớp nhất luôn đi qua mọi điểm dữ liệu.",
    "h": "cd196f9fdc051",
    "g1": "xJDGsOG7nW5nIGto4bubcCBuaOG6pXQgY8OzIHThu5VuZyDEkeG7mSBs4buHY2jCsiBuaOG7jyBuaOG6pXQsIGPDsyB0aOG7gyBraMO0bmcgxJFpIHF1YSDEkWnhu4NtIG7DoG8u"
   },
   {
    "k": "ds",
    "id": "t22-q29",
    "q": "MAE tính trên tập Train thường đẹp hơn thực tế.",
    "h": "16f42948695da8",
    "g1": "TcO0IGjDrG5oIMSRw6MgdGjhuqV5IGThu68gbGnhu4d1IFRyYWluIGtoaSBo4buNYy4="
   }
  ]
 }
};
