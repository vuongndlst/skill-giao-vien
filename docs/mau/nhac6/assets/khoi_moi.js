/* Khối tương tác của khoá Machine Learning lớp 10: xep_loai, bang_thu, knn3. Nối vào app.js qua window.ML1_TT. */
(function () {
  "use strict";
  var el, LUU, MAU = ["#1D4ED8", "#B45309", "#0F766E", "#7C3AED", "#BE123C"];
  function khung(k) {
    return el("div", { class: "demo" }, [el("div", { class: "tieu-de-hop", text: k.tieu_de }), el("p", { html: k.huong_dan })]);
  }
  // Mỗi tình huống có các nút nhóm; bấm sai thì hiện gợi ý, bấm đúng thì hiện lý do.
  function xepLoai(k) {
    var o = khung(k), xong = 0, dem = el("div", { class: "xl-dem", "aria-live": "polite" });
    k.muc.forEach(function (m) {
      var ph = el("div", { class: "xl-ph", "aria-live": "polite" }), nut = [];
      var hang = el("div", { class: "xl-nut" }, k.nhom.map(function (t, i) {
        var b = el("button", { type: "button", text: t, onclick: function () {
          if (i === m.d) {
            nut.forEach(function (x) { x.disabled = true; }); b.className = "dung"; the.className = "xl xong";
            ph.textContent = "Đúng. " + m.vi; xong++; ve();
          } else { b.disabled = true; b.className = "sai"; ph.textContent = "Chưa đúng. " + (m.goi || k.goi); }
        } });
        nut.push(b); return b;
      }));
      var the = el("div", { class: "xl" }, [el("div", { class: "xl-de", html: m.t }), hang, ph]);
      o.appendChild(the);
    });
    function ve() { dem.textContent = "Đã xếp đúng " + xong + "/" + k.muc.length; }
    ve(); o.appendChild(dem); return o;
  }
  // Bảng ghi kết quả thử app. Lưu trong trình duyệt, không gửi đi.
  function bangThu(k) {
    var o = khung(k), KH = LUU + "_thu", dl = {}, tb = el("div", { class: "bt" }), kq = el("div", { class: "tom-tat", "aria-live": "polite" });
    try { dl = JSON.parse(localStorage.getItem(KH)) || {}; } catch (e) { /* bỏ qua */ }
    var loi = k.dong.map(function () { return el("b"); });
    k.dong.forEach(function (d, i) {
      function o_(ma, nhan) {
        var ip = el("input", { type: "number", min: 0, max: 120, inputmode: "numeric", value: dl[ma + i] || "", "aria-label": nhan + ", " + d.ten,
          oninput: function () { dl[ma + i] = ip.value; try { localStorage.setItem(KH, JSON.stringify(dl)); } catch (e) { /* bỏ qua */ } ve(); } });
        return el("label", {}, [nhan, ip]);
      }
      tb.appendChild(el("div", { class: "bt-dong" }, [el("div", { class: "bt-ten" }, [el("b", { text: (i + 1) + ". " + d.ten }), el("span", { text: d.ta })]),
        d.that === false ? el("span", { class: "bt-khong", text: "Tranh không có tuổi thật" }) : o_("t", "Tuổi thật"), o_("d", "App đoán"),
        el("div", { class: "bt-lech" }, ["Lệch", loi[i]])]));
    });
    function ve() {
      var lech = [];
      k.dong.forEach(function (d, i) {
        var t = parseFloat(dl["t" + i]), a = parseFloat(dl["d" + i]), co = d.that !== false && !isNaN(t) && !isNaN(a);
        loi[i].textContent = co ? Math.abs(a - t) + " tuổi" : "–"; if (co) lech.push([Math.abs(a - t), i]);
      });
      if (lech.length < 2) { kq.textContent = "Ghi ít nhất 2 tình huống để xem độ lệch trung bình."; return; }
      var tong = lech.reduce(function (s, x) { return s + x[0]; }, 0), max = Math.max.apply(null, lech.map(function (x) { return x[0]; }));
      var nhieu = lech.filter(function (x) { return x[0] === max; }).map(function (x) { return x[1] + 1; });
      kq.textContent = "Độ lệch trung bình: " + (tong / lech.length).toFixed(1).replace(".", ",") + " tuổi. " + (max ? "Lệch nhiều nhất ở tình huống " + nhieu.join(", ") + "." : "App đoán trúng mọi tình huống bạn đã ghi.");
    }
    o.appendChild(tb); o.appendChild(kq); ve(); return o;
  }
  // kNN 3 nhóm trên dữ liệu thật đã chuẩn hoá: kéo ngôi sao, đổi k, xem phiếu.
  function knn3(k) {
    var o = khung(k), NS = "http://www.w3.org/2000/svg", q = k.q.slice(), K = 5, keo = false;
    var W = 640, H = 400, X = [-2.8, 2.8], Y = [-1.7, 2.9];
    function px(x) { return 46 + (x - X[0]) / (X[1] - X[0]) * (W - 60); }
    function py(y) { return H - 40 - (y - Y[0]) / (Y[1] - Y[0]) * (H - 52); }
    function s(t, a, nd) { var e = document.createElementNS(NS, t); for (var i in a) e.setAttribute(i, a[i]); if (nd) e.textContent = nd; return e; }
    var chon = el("div", { class: "xl-nut" }), svg = s("svg", { viewBox: "0 0 " + W + " " + H, class: "knn3", tabindex: 0, role: "img", "aria-label": "Kéo ngôi sao hoặc dùng phím mũi tên để dời mẫu mới" });
    var kq = el("div", { class: "tom-tat", "aria-live": "polite" });
    var nut = [1, 3, 5, 9].map(function (v) { var b = el("button", { type: "button", text: "k = " + v, onclick: function () { K = v; ve(); } }); chon.appendChild(b); return b; });
    chon.appendChild(el("button", { type: "button", text: "Đưa sao về chỗ cũ", onclick: function () { q = k.q.slice(); ve(); } }));
    function hinh(c, x, y, r) {   // mỗi giống một hình, không chỉ dựa vào màu
      if (c === 0) return s("circle", { cx: x, cy: y, r: r });
      if (c === 1) return s("rect", { x: x - r * .9, y: y - r * .9, width: r * 1.8, height: r * 1.8 });
      return s("path", { d: "M" + x + " " + (y - r * 1.2) + "l" + r * 1.15 + " " + r * 2.1 + "h" + -r * 2.3 + "z" });
    }
    function ve() {
      nut.forEach(function (b, i) { var d = [1, 3, 5, 9][i] === K; b.className = d ? "chon" : ""; b.setAttribute("aria-pressed", d); });
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      svg.appendChild(s("path", { d: "M46 12V" + (H - 40) + "H" + (W - 14), stroke: "#475569", fill: "none" }));
      svg.appendChild(s("text", { x: W / 2, y: H - 12, "text-anchor": "middle", class: "nx" }, k.nhan_x));
      svg.appendChild(s("text", { x: 20, y: H / 2, "text-anchor": "middle", class: "nx", transform: "rotate(-90 20 " + H / 2 + ")" }, k.nhan_y));
      var gan = k.pts.map(function (p, i) { return [Math.hypot(p[0] - q[0], p[1] - q[1]), i]; }).sort(function (a, b) { return a[0] - b[0]; }).slice(0, K);
      var la = {}, phieu = [0, 0, 0];
      gan.forEach(function (g) { var p = k.pts[g[1]]; la[g[1]] = 1; phieu[p[2]]++;
        svg.appendChild(s("line", { x1: px(q[0]), y1: py(q[1]), x2: px(p[0]), y2: py(p[1]), stroke: "#0F172A", "stroke-width": 1.2 })); });
      k.pts.forEach(function (p, i) { var h = hinh(p[2], px(p[0]), py(p[1]), la[i] ? 7 : 4.5); h.setAttribute("fill", MAU[p[2]]); h.setAttribute("fill-opacity", la[i] ? 1 : .55); if (la[i]) h.setAttribute("stroke", "#0F172A"); svg.appendChild(h); });
      var d = ""; for (var i = 0; i < 10; i++) { var r = i % 2 ? 6 : 14, a = -Math.PI / 2 + i * Math.PI / 5; d += (i ? "L" : "M") + (px(q[0]) + r * Math.cos(a)) + " " + (py(q[1]) + r * Math.sin(a)); }
      svg.appendChild(s("path", { d: d + "z", fill: "#FBBF24", stroke: "#0F172A", "stroke-width": 1.5 }));
      var max = Math.max.apply(null, phieu), dau = [0, 1, 2].filter(function (c) { return phieu[c] === max; });
      kq.textContent = "Phiếu: " + phieu.map(function (n, c) { return "giống " + c + " có " + n; }).join(", ") + ". " + (dau.length > 1 ? "Hoà phiếu giữa giống " + dau.join(" và ") + ", cần đổi k." : "Máy đoán giống " + dau[0] + ".");
    }
    function dat(e) {
      var r = svg.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W, y = (e.clientY - r.top) / r.height * H;
      q[0] = Math.max(-2.6, Math.min(2.6, X[0] + (x - 46) / (W - 60) * (X[1] - X[0]))); q[1] = Math.max(-1.5, Math.min(2.7, Y[0] + (H - 40 - y) / (H - 52) * (Y[1] - Y[0]))); ve();
    }
    svg.addEventListener("pointerdown", function (e) { keo = true; svg.setPointerCapture(e.pointerId); dat(e); });
    svg.addEventListener("pointermove", function (e) { if (keo) dat(e); });
    ["pointerup", "pointercancel"].forEach(function (t) { svg.addEventListener(t, function () { keo = false; }); });
    svg.addEventListener("keydown", function (e) { var d = { ArrowLeft: [-.1, 0], ArrowRight: [.1, 0], ArrowUp: [0, .1], ArrowDown: [0, -.1] }[e.key]; if (!d) return; e.preventDefault(); q[0] += d[0]; q[1] += d[1]; ve(); });
    o.appendChild(chon); o.appendChild(svg);
    o.appendChild(el("p", { class: "goi-y-sx", text: "Chấm tròn xanh: giống 0. Ô vuông cam: giống 1. Tam giác xanh ngọc: giống 2. Ngôi sao vàng: mẫu mới." }));
    o.appendChild(kq); ve(); return o;
  }
  window.ML1_TT = { init: function (e, luu) { el = e; LUU = luu; }, xep_loai: xepLoai, bang_thu: bangThu, knn3: knn3 };
})();
