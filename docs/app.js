{
const $ = (s, g = document) => g.querySelector(s), $$ = (s, g = document) => [...g.querySelectorAll(s)];
const KHOA = "soan-bai-claude-v1"; let luu = {};
try { luu = JSON.parse(localStorage.getItem(KHOA) || "{}") || {}; } catch { luu = {}; }
const ghi = () => { try { localStorage.setItem(KHOA, JSON.stringify(luu)); } catch { /* trình duyệt chặn lưu: vẫn dùng được */ } };

/* đánh dấu việc đã làm */
const dem = () => {
  const b = $$(".buoc"); let n = 0;
  b.forEach((x) => { const ok = $(".dat input", x).checked; x.classList.toggle("xong", ok); $(".so", x).textContent = ok ? "✓" : x.dataset.so; n += ok; });
  $("#tien").textContent = `Xong ${n}/${b.length} bước`;
};
$$(".buoc input[type=checkbox], .truoc input").forEach((o) => { o.checked = !!luu[o.id]; o.addEventListener("change", () => { luu[o.id] = o.checked; ghi(); dem(); }); });
dem();
$("#xoa").addEventListener("click", () => { $$(".buoc input, .truoc input").forEach((o) => { o.checked = false; delete luu[o.id]; }); ghi(); dem(); });

/* chép */
document.addEventListener("click", async (e) => {
  const n = e.target.closest("[data-chep]"); if (!n) return;
  const p = n.closest(".chep").querySelector("pre"); let ok = true;
  try { await navigator.clipboard.writeText(p.textContent); }
  catch { const r = document.createRange(); r.selectNodeContents(p); const s = getSelection(); s.removeAllRanges(); s.addRange(r); ok = document.execCommand("copy"); }
  n.textContent = ok ? "Đã chép" : "Nhấn Ctrl+C"; setTimeout(() => { n.textContent = "Chép"; }, 2200);
});

/* xem đúng đoạn video của bước */
document.addEventListener("click", (e) => {
  const n = e.target.closest(".doan"); if (!n) return;
  const [a, b] = [Number(n.dataset.tu), Number(n.dataset.den)], k = document.createElement("div"), v = document.createElement("video");
  k.className = "khung"; v.controls = true; v.playsInline = true; v.preload = "metadata"; v.src = `video/huong_dan.mp4#t=${a}`;
  const t = document.createElement("track"); t.kind = "captions"; t.srclang = "vi"; t.label = "Tiếng Việt"; t.src = "video/huong_dan.vtt"; v.append(t);
  let dung = false; v.addEventListener("loadedmetadata", () => { if (Math.abs(v.currentTime - a) > 0.5) v.currentTime = a; }, { once: true });
  v.addEventListener("timeupdate", () => { if (!dung && v.currentTime >= b) { dung = true; v.pause(); } });
  k.append(v); n.replaceWith(k); v.play().catch(() => {});
});
document.addEventListener("play", (e) => { $$("video").forEach((v) => { if (v !== e.target) v.pause(); }); }, true);

/* phóng to ảnh */
const hop = $("#hop"), anh = $("#hop img");
$$("figure button").forEach((n) => n.addEventListener("click", () => { const i = $("img", n); anh.src = i.src; anh.alt = i.alt; hop.showModal(); }));
hop.addEventListener("click", () => hop.close());

/* câu yêu cầu theo lựa chọn */
const f = $("#lap"); if (luu.lap) for (const [k, v] of Object.entries(luu.lap)) { const o = f.elements[k]; if (!o) continue; if (o instanceof RadioNodeList) { if ([...o].some((x) => x.value === v)) o.value = v; } else if (o.type === "checkbox") o.checked = !!v; else o.value = v; }
const MON = JSON.parse($("#ds_mon").textContent);
$$("[data-mon]").forEach((n) => n.addEventListener("click", () => {
  const m = MON[n.dataset.mon]; f.elements.mon.value = m.mon; f.elements.bai.value = m.ten; f.elements.hinh.value = m.hinh; f.elements.rieng.value = m.cau; viet();
}));
const DUOI = { bao: { tuan: ["Tuần hoặc bài", "tuần 22"], chuong: ["Tên chương", "Trao đổi chất ở thực vật"], khoa: ["Tên khóa, số tuần", "cả học kì 2, 17 tuần"] } };
const viet = () => {
  const g = (k) => f.elements[k].value.trim(), d = [], doan = (t, mau) => ({ t, mau }), bao = g("bao"), [nh, vd] = DUOI.bao[bao];
  $("#nhan_bai").textContent = nh; f.elements.bai.placeholder = vd;
  const bai = doan(g("bai") || vd, 1), mon = doan(g("mon") || "Khoa học tự nhiên 7", 1), tiet = doan(g("tiet") || "2 tiết, 80 phút", 1), cv = doan(g("canvas") || "dán link khóa học", 1);
  if (bao === "tuan") d.push(["Dùng skill dong-bo-bai-day làm trọn module ", /^(|tuần.*|bài .*|chủ đề.*|unit.*|chương.*)$/i.test(g("bai")) ? "" : "bài ", bai, " môn ", mon, ", ", tiet, "."]);
  else d.push([`Dùng skill dong-bo-bai-day làm ${bao === "chuong" ? "trọn chương" : "trọn khóa"}: `, bai, ", môn ", mon, ", mỗi bài ", tiet, "."]);
  $$("[data-mon]").forEach((n) => n.setAttribute("aria-pressed", MON[n.dataset.mon].mon === g("mon")));
  const mm = MON.find((m) => m.mon === g("mon")), xm = $("#xem_mau"); xm.hidden = !mm;
  if (mm) { const a = document.createElement("a"); a.href = `mau/${mm.a}/${mm.ma}/`; a.target = "_blank"; a.rel = "noopener"; a.textContent = `Xem bài mẫu ${mm.mon}: ${mm.ten}`; xm.replaceChildren(a); }
  d.push(["Toàn bộ tài liệu nằm trong thư mục này."]);
  if (g("rieng")) d.push([g("rieng")]);
  if (bao !== "tuan") d.push(["Đọc hết tài liệu, lập bản đồ khóa cho tôi duyệt. Làm trọn bài đầu tiên, tôi duyệt xong thì làm lần lượt các bài còn lại."]);
  d.push([{ que: "Video: người que và bảng.", hoat: "Video: học sinh cần nhìn thấy thứ khó quan sát, nên dùng explainer-video để làm hình, giọng đọc vẫn là VieNeu.", goi: "Video: gợi ý cho tôi kiểu phù hợp với môn, tôi chọn rồi mới làm." }[g("hinh")]]);
  if (g("slide") === "canva") d.push(["Slide: soạn thẳng trên Canva của tôi, không cần PowerPoint. Cho tôi duyệt dàn ý trước, giữ nguyên câu chữ và con số."]);
  if (g("them")) d.push(["Môn của tôi cần thêm: ", doan(g("them"), 1), ". Tìm giúp 3 skill phù hợp, nói rõ nguồn và rủi ro, chờ tôi chọn rồi mới cài."]);
  const di = []; if (f.elements.web.checked) di.push("website lên GitHub"); if (f.elements.yt.checked) di.push("video lên YouTube ở chế độ Không công khai");
  if (f.elements.cv.checked) d.push(["Lớp học Canvas: ", cv, ". Làm giống nề nếp hai tuần gần nhất của khóa."]);
  if (di.length) d.push([`Đăng ${di.join(", ")}.`]);
  if (!f.elements.yt.checked) d.push(["Không đăng YouTube, video để trong gói Canvas."]);
  d.push([f.elements.cv.checked ? "Đưa lên Canvas ở trạng thái chưa công bố để tôi duyệt." : (di.length ? "Chưa đưa lên Canvas." : "Chỉ lưu trên máy, chưa đưa lên Canvas.")]);
  $$("[data-cau]").forEach((p) => { p.textContent = ""; d.forEach((x, i) => { if (i) p.append("\n"); x.forEach((y) => { if (typeof y === "string") p.append(y); else { const m = document.createElement("mark"); m.textContent = y.t; p.append(m); } }); }); });
  luu.lap = Object.fromEntries([...new FormData(f)].map(([k, v]) => [k, v])); for (const k of ["web", "yt", "cv"]) luu.lap[k] = f.elements[k].checked; ghi();
};
f.addEventListener("input", viet); f.addEventListener("submit", (e) => e.preventDefault()); viet();
}
