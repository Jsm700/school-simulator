// 7. клас (Клет), урок 51 „Задачи от движение“ (стр. 90–92)
(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var M = L.M, ri = L.ri, pick = L.pick, num = L.num, rtext = L.rtext, shuffle = L.shuffle, frac = L.frac;
  function hm(h) { // часове → „2 h 30 min“
    var H = Math.floor(h + 1e-9), m = Math.round((h - H) * 60);
    return (H ? H + " h" : "") + (H && m ? " " : "") + (m ? m + " min" : "") || "0 h";
  }
  function ht(h) { return rtext(h) + " h"; } // 3/4 h

  // ---------- фигура: пътят ----------
  function road(kind) {
    var W = 320, b = '<svg viewBox="0 0 ' + W + ' 70" width="100%" style="max-width:320px;display:block;margin:0 auto" font-family="Nunito,Arial" font-weight="800">';
    b += '<line x1="20" y1="40" x2="300" y2="40" stroke="#17233B" stroke-width="3"/><circle cx="20" cy="40" r="5" fill="#17233B"/><circle cx="300" cy="40" r="5" fill="#17233B"/>';
    b += '<text x="20" y="64" font-size="15" text-anchor="middle" fill="#17233B">A</text><text x="300" y="64" font-size="15" text-anchor="middle" fill="#17233B">B</text>';
    function car(x, dir, col) { return '<path d="M' + x + ' 24 l' + (dir * 22) + ' 0 l' + (-dir * 8) + ' -7 m' + (dir * 8) + ' 7 l' + (-dir * 8) + ' 7" stroke="' + col + '" stroke-width="3" fill="none"/>'; }
    if (kind === "meet") b += car(30, 1, "#2563C9") + car(290, -1, "#E8743B") + '<text x="170" y="30" font-size="13" text-anchor="middle" fill="#7C3AED">среща</text><line x1="170" y1="34" x2="170" y2="46" stroke="#7C3AED" stroke-width="3"/>';
    else if (kind === "catch") b += car(30, 1, "#2563C9") + car(90, 1, "#E8743B") + '<text x="230" y="30" font-size="13" text-anchor="middle" fill="#7C3AED">настига</text>';
    else if (kind === "back") b += car(40, 1, "#2563C9") + car(280, -1, "#E8743B") + '<text x="160" y="28" font-size="13" text-anchor="middle" fill="#6B7385">натам и обратно</text>';
    else if (kind === "half") b += '<line x1="160" y1="32" x2="160" y2="48" stroke="#6B7385" stroke-width="2"/>' + car(40, 1, "#2563C9") + car(180, 1, "#E8743B") + '<text x="90" y="16" font-size="12" text-anchor="middle" fill="#6B7385">1-ва половина</text><text x="230" y="16" font-size="12" text-anchor="middle" fill="#6B7385">2-ра половина</text>';
    else b += car(40, 1, "#2563C9") + car(280, -1, "#E8743B") + '<text x="160" y="16" font-size="12" text-anchor="middle" fill="#2563C9">по течението → ← срещу течението</text>';
    return { html: b + "</svg>" };
  }

  // ---------- задачи ----------
  function meet() {
    for (;;) {
      var v1 = ri(5, 10) * 10, w = pick([10, 20]), v2 = v1 - w, d = pick([0.5, 1, 0.5]), x = pick([2, 3, 2.5, 1.5]);
      if (x <= d) continue; var S = v1 * x + v2 * (x - d);
      return { kind: "meet", key: "m" + v1 + w + d + x, prob: "Автомобил тръгва от A към B със скорост " + v1 + " km/h. " + (d === 0.5 ? "Половин час" : "Един час") + " по-късно от B към A тръгва камион, чиято скорост е с " + w + " km/h по-малка. Разстоянието AB е " + num(S) + " km. Колко часа е пътувал автомобилът до срещата?",
        varText: "x h — времето на автомобила до срещата (x > " + rtext(d) + ")", cellQ: "Колко km изминава камионът до срещата?", cell: v2 + "(x " + M + " " + rtext(d) + ")", cellWrong: [v2 + "x " + M + " " + rtext(d), v2 + "(x + " + rtext(d) + ")"],
        eq: v1 + "x + " + v2 + "(x " + M + " " + rtext(d) + ") = " + num(S), eqWrong: [v1 + "x + " + v2 + "(x + " + rtext(d) + ") = " + num(S), v1 + "x = " + v2 + "(x " + M + " " + rtext(d) + ")"],
        root: x, final: x, unit: "h", finalWhy: v1 + "x + " + v2 + "(x " + M + " " + rtext(d) + ") = " + num(S) + " → x = " + num(x) + ". Автомобилът е пътувал " + hm(x) + "." };
    }
  }
  function catchUp() {
    for (;;) {
      var v1 = pick([4, 5, 6, 12, 15, 30, 40]), k = pick([1.5, 2, 3]), v2 = v1 * k, dmin = pick([20, 30, 40, 60, 90]), d = dmin / 60;
      var x = v1 * d / (v2 - v1); if (Math.abs(x * 60 - Math.round(x * 60)) > 1e-9) continue;
      return { kind: "catch", key: "c" + v1 + k + dmin, prob: "От един град тръгва колоездач със скорост " + v1 + " km/h. След " + dmin + " min по същия път тръгва втори колоездач със скорост " + num(v2) + " km/h. След колко минути вторият ще настигне първия?",
        varText: "x h — времето на втория до настигането (x > 0)", cellQ: "Колко km е изминал първият, когато вторият го настигне?", cell: v1 + "(x + " + rtext(d) + ")", cellWrong: [v1 + "x + " + rtext(d), v1 + "(x " + M + " " + rtext(d) + ")"],
        eq: num(v2) + "x = " + v1 + "(x + " + rtext(d) + ")", eqWrong: [num(v2) + "x + " + v1 + "x = " + v1 + " · " + rtext(d), num(v2) + "(x + " + rtext(d) + ") = " + v1 + "x"],
        root: x, final: Math.round(x * 60), unit: "min", finalWhy: "Когато го настигне, двамата са изминали един и същ път: " + num(v2) + "x = " + v1 + "(x + " + rtext(d) + ") → x = " + rtext(x) + " h = " + Math.round(x * 60) + " min." };
    }
  }
  function back() {
    for (;;) {
      var v1 = ri(4, 9) * 10, dv = pick([10, 20, 30]), m = pick([10, 12, 15, 20, 30]), v2 = v1 + dv;
      var s = m / 60 * v1 * v2 / dv; if (!Number.isInteger(s) || s > 400) continue;
      return { kind: "back", key: "b" + v1 + dv + m, prob: "Камион изминава разстоянието между два града със скорост " + v1 + " km/h. Обратно увеличил скоростта си с " + dv + " km/h и пътувал " + m + " min по-малко. Намерете разстоянието между градовете.",
        varText: "x km — разстоянието (x > 0)", cellQ: "За колко часа изминава пътя обратно?", cell: "x/" + v2, cellWrong: ["x/" + v1 + " " + M + " " + dv, v2 + "x"],
        eq: "x/" + v1 + " " + M + " x/" + v2 + " = " + frac(m, 60), eqWrong: ["x/" + v2 + " " + M + " x/" + v1 + " = " + frac(m, 60), "x/" + v1 + " " + M + " x/" + v2 + " = " + m],
        root: s, final: s, unit: "km", finalWhy: "Времето натам минус времето обратно = " + m + " min = " + frac(m, 60) + " h: x/" + v1 + " " + M + " x/" + v2 + " = " + frac(m, 60) + " → x = " + s + " km." };
    }
  }
  function half() {
    for (;;) {
      var t1 = pick([45, 50, 40, 36, 30]), t2 = pick([40, 30, 36, 24, 20]), dv = pick([10, 12, 15, 20]); if (t2 >= t1) continue;
      var x = dv / (60 / t2 - 60 / t1); if (!Number.isInteger(x) || x > 150) continue;
      var a = frac(60, t1), b = frac(60, t2);
      return { kind: "half", key: "h" + t1 + t2 + dv, prob: "Автомобил изминава половината от разстоянието между два града за " + t1 + " min. После увеличава скоростта си с " + dv + " km/h и изминава втората половина за " + t2 + " min. Намерете разстоянието между градовете.",
        varText: "x km — половината от разстоянието (x > 0)", cellQ: "Каква е скоростта през първата половина (в km/h)?", cell: "x : " + frac(t1, 60) + " = " + a + "x", cellWrong: ["x · " + frac(t1, 60), "x : " + t1],
        eq: b + "x " + M + " " + a + "x = " + dv, eqWrong: [a + "x " + M + " " + b + "x = " + dv, b + "x + " + a + "x = " + dv],
        root: x, final: 2 * x, unit: "km", finalWhy: "Скоростите са " + a + "x и " + b + "x km/h; разликата им е " + dv + ": x = " + x + " km. Но x е половината — разстоянието е " + 2 * x + " km." };
    }
  }
  function river() {
    for (;;) {
      var c = pick([2, 3, 4]), T1 = pick([2, 3, 4, 5]), T2 = T1 + pick([1, 2]), x = c * (T1 + T2) / (T2 - T1); if (!Number.isInteger(x) || x > 40) continue;
      return { kind: "river", key: "r" + c + T1 + T2, prob: "Катер се отдалечил от пристанище по течението на река за " + T1 + " h и се върнал обратно за " + T2 + " h. Скоростта на течението е " + c + " km/h. На какво разстояние от пристанището се е отдалечил катерът?",
        varText: "x km/h — скоростта на катера в спокойна вода (x > " + c + ")", cellQ: "Каква е скоростта срещу течението?", cell: "x " + M + " " + c, cellWrong: ["x + " + c, c + " " + M + " x"],
        eq: T1 + "(x + " + c + ") = " + T2 + "(x " + M + " " + c + ")", eqWrong: [T1 + "(x " + M + " " + c + ") = " + T2 + "(x + " + c + ")", T1 + "x + " + c + " = " + T2 + "x " + M + " " + c],
        root: x, final: T1 * (x + c), unit: "km", finalWhy: "Пътят натам и обратно е един и същ: " + T1 + "(x + " + c + ") = " + T2 + "(x " + M + " " + c + ") → x = " + x + " km/h. Разстоянието е " + T1 + " · " + (x + c) + " = " + T1 * (x + c) + " km." };
    }
  }
  function problem(lv) { return pick(lv === 1 ? [meet, catchUp, back, meet] : [meet, catchUp, back, half, river])(); }

  // ---------- 1. s = v · t ----------
  function genSvt(lv) {
    var t = pick(["s", "v", "t"]), v = ri(3, 12) * 10, hours = lv === 1 ? pick([0.5, 1.5, 2, 2.5, 3, 0.75]) : pick([0.75, 1.25, 4.8, 2.4, 1 + 1 / 3, 2 + 2 / 3]);
    var s = v * hours; if (!Number.isInteger(s)) return genSvt(lv);
    if (t === "s") return { key: "s" + v + hours, q: "v = " + v + " km/h,   t = " + hm(hours), fields: [{ label: "s =", val: s, after: "km" }], check: false, why: "t = " + hm(hours) + " = " + ht(hours) + ". s = v · t = " + v + " · " + rtext(hours) + " = " + s + " km.", hints: ["Първо минутите в часове: 30 min = 1/2 h, 45 min = 3/4 h, 20 min = 1/3 h."] };
    if (t === "v") return { key: "v" + v + hours, q: "s = " + s + " km,   t = " + hm(hours), fields: [{ label: "v =", val: v, after: "km/h" }], check: false, why: "t = " + ht(hours) + ". v = s : t = " + s + " : " + rtext(hours) + " = " + v + " km/h.", hints: ["v = s : t. Деление на дроб = умножение по обратната."] };
    return { key: "t" + v + hours, q: "s = " + s + " km,   v = " + v + " km/h", ask: "Колко минути?", fields: [{ label: "t =", val: Math.round(hours * 60), after: "min" }], check: false, why: "t = s : v = " + s + " : " + v + " = " + ht(hours) + " = " + Math.round(hours * 60) + " min.", hints: ["t = s : v, после часовете по 60."] };
  }
  // ---------- 2. Мерни единици ----------
  function genUnits(lv) {
    var t = pick(lv === 1 ? ["min", "min", "ms"] : ["min", "ms", "hm"]);
    if (t === "min") { var m = pick([10, 12, 15, 20, 24, 30, 36, 40, 45, 48, 50]); return { key: "m" + m, q: m + " min = ? h", ask: "Напиши като дроб, напр. 3/4", fields: [{ label: "", val: m / 60, after: "h" }], check: false, why: m + " min = " + m + "/60 h = " + frac(m, 60) + " h.", hints: ["1 h = 60 min, значи " + m + " min = " + m + "/60 h. Съкрати."] }; }
    if (t === "hm") { var h = ri(1, 4), mm = pick([12, 15, 20, 24, 36, 40, 45, 48]); return { key: "h" + h + mm, q: h + " h " + mm + " min = ? h", ask: "Като дроб, напр. 24/5", fields: [{ label: "", val: h + mm / 60, after: "h" }], check: false, why: h + " h " + mm + " min = " + h + " " + frac(mm, 60) + " h = " + rtext(h + mm / 60) + " h.", hints: [mm + " min = " + frac(mm, 60) + " h."] }; }
    var v = pick([36, 54, 60, 72, 90, 108, 120, 140]), ms = v * 1000 / 3600;
    return { key: "v" + v, q: v + " km/h = ? m/s", ask: "Закръгли до цяло число.", fields: [{ label: "", val: Math.round(ms), after: "m/s" }], check: false, why: v + " km/h = " + v + " · 1000 m : 3600 s ≈ " + num(Math.round(ms * 100) / 100) + " ≈ " + Math.round(ms) + " m/s.", hints: ["1 km = 1000 m, 1 h = 3600 s. Раздели на 3,6."] };
  }
  // ---------- 3–5 ----------
  function genCell(lv) { var p = problem(lv); return { key: p.key, fig: road(p.kind), prob: p.prob, ask: "Нека " + p.varText + ". " + p.cellQ, opts: [p.cell].concat(p.cellWrong), ans: p.cell, why: p.cellQ.replace(/\?$/, "") + ": " + p.cell + " (s = v · t).", wrong: "Не е това. Кой се движи по-дълго? Колко е скоростта му?" }; }
  function genEq(lv) { var p = problem(lv); return { key: p.key, fig: road(p.kind), prob: p.prob, ask: "Нека " + p.varText + ". Кое е уравнението?", opts: [p.eq].concat(p.eqWrong), ans: p.eq, why: p.finalWhy }; }
  function genFull(lv) {
    var p = problem(lv);
    return { key: p.key, fig: road(p.kind), prob: p.prob, fields: [{ label: "Отговор:", val: p.final, after: p.unit, wide: true }], check: false, why: p.finalWhy,
      hints: ["Нека " + p.varText + ".", p.cellQ + " → " + p.cell, "Уравнение: " + p.eq] };
  }

  var MG = { genSvt: genSvt, genUnits: genUnits, genCell: genCell, genEq: genEq, genFull: genFull, shuffle: shuffle, parse: L.parse, problem: problem };
  var LESSON = {
    eyebrow: "Урок 51", title: "Задачи от движение", color: "#D0461F",
    introRule: "<b>s = v · t</b>,  v = s : t,  t = s : v. Времето — в часове, когато скоростта е в km/h (30 min = 1/2 h). Таблица <b>v | t | s</b> за всеки, който се движи, после уравнение.",
    levels: [["основно", "среща, настигане, натам и обратно"], ["като в учебника", "и половината път, река с течение, часове с минути"]],
    cards: [
      { title: "s = v · t", n: 4, kind: "inputs", gen: "genSvt", rule: "s = v · t · v = s : t · t = s : v. Минутите в часове: 45 min = 45/60 = 3/4 h." },
      { title: "Мерни единици", n: 4, kind: "inputs", gen: "genUnits", rule: "1 h = 60 min. 1 km/h = 1000 m : 3600 s — делиш на 3,6. Дроб пиши така: 3/4." },
      { title: "Таблицата", n: 4, kind: "quiz", gen: "genCell", rule: "За всеки, който се движи: v, t, s = v · t. Кой тръгва по-късно — пътува по-малко време." },
      { title: "Уравнението", n: 3, kind: "quiz", gen: "genEq", rule: "Среща: пътищата се събират до цялото разстояние. Настигане: пътищата са равни. Натам и обратно: пътят е един и същ, времената се различават." },
      { title: "Цялата задача", n: 3, kind: "inputs", gen: "genFull", rule: "Таблица → уравнение → реши → отговори на <b>въпроса</b> (може да пита за минути или за цялото разстояние)." }
    ],
    // Тренажор (МатГеймс / „Математор“): анимация + таблица s/v/t + връзки + уравнение с t1 + помощ на 3 нива. Източник: trainer.html в тази папка.
    extra: [{ label: "🎯 Тренажор с анимация", sub: "виждаш как се движат · таблица s, v, t · уравнение · помощ на всяка стъпка",
      run: function (app, back, el) {
        var html = /*TRAINER*/null; if (!html) return;
        app.innerHTML = "";
        var b = el("button", "small", "← Към урока"); b.onclick = function () { clearInterval(tm); back(); }; app.appendChild(b);
        var f = document.createElement("iframe"); f.title = "Тренажор"; f.style.cssText = "width:100%;border:0;display:block;min-height:600px;background:transparent";
        f.srcdoc = html; app.appendChild(f);
        var tm = setInterval(function () { try { var d = f.contentDocument; if (!d || !d.body) return; var h = Math.max(d.body.scrollHeight, d.documentElement.scrollHeight); if (Math.abs(f.offsetHeight - h) > 4) f.style.height = h + "px"; } catch (e) {} }, 300);
        window.scrollTo(0, 0);
      } }],
    printLead: "Направи таблица (v, t, s), състави уравнение и отговори на въпроса.",
    print: function (lv) {
      var out = [], seen = {};
      while (out.length < 6) { var p = problem(lv); if (seen[p.key]) continue; seen[p.key] = 1; out.push({ q: p.prob, a: p.varText + ":  " + p.eq + ".  Отговор: " + num(p.final) + " " + p.unit + ". " + p.finalWhy }); }
      return out;
    }
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
