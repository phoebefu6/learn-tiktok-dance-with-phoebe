/* dl-live.js - the Frame Lab for learn-tiktok-dance-with-phoebe (session 5)
 *
 * WHAT IS EXACT: the camera. A phone held upright is a pinhole: a lens of equivalent focal length f sees
 * 2 x atan(18 / f) degrees along the long side of the picture, and nine sixteenths of that tangent across it.
 * Every joint of every dancer is projected through that pinhole, with the phone's height, tilt and distance.
 * WHAT IS CONSTRUCTED: the dancer (arm span set equal to height), the eight-count dance, the three arm sizes,
 * ten centimetres of air between neighbours, the 15-second clip. Real lenses bend the edges; this one does not.
 *
 * Units: centimetres. One rig unit = height / 139.5, because the standing figure is 139.5 units tall.
 */
(function (root) {
  "use strict";
  var ARM = { upper: 26.5, fore: 25.25 }, TALL = 139.5, GROUND = 150, AIR = 10, CLIP = 15, ASPECT = 9 / 16;
  var LENS = { main: 26, front: 23, wide: 13 }, NAME = { main: "main camera", front: "front camera", wide: "ultra wide" };
  var SIZE = { small: { r: 18, y: 46, up: [38, 42] }, medium: { r: 44, y: 42, up: [24, 8] }, full: { r: 65.7, y: 48, up: [24, -2] } };
  var D0 = { d: 200, h: 120, tilt: 0, lens: "main", n: 1, arms: "medium", height: 170, bpm: 110, end: "new" };
  function rung(o) { var k, r = {}; for (k in D0) r[k] = D0[k]; for (k in o) r[k] = o[k]; return r; }
  var RUNGS = [
    rung({ name: "1 Too close", d: 100, arms: "small", note: "One metre from the phone, the distance at which you can still tap the screen. The face looks great. Look down." }),
    rung({ name: "2 Step back", d: 200, arms: "medium", note: "Two metres. The whole body is in, with hands a little wider than the elbows." }),
    rung({ name: "3 Arms open", d: 200, arms: "full", note: "Same spot, same phone. Now the arms go all the way out, as they would on a stage." }),
    rung({ name: "4 Three people", d: 320, n: 3, arms: "medium", note: "Three dancers side by side, further back. Tall and narrow is a bad shape for a row." }),
    rung({ name: "5 Clean loop", d: 320, n: 3, arms: "small", bpm: 96, end: "start", note: "Same spot, smaller arms, a tempo that fills fifteen seconds exactly, and a last picture that is also the first." })
  ];
  var BASE = { side: 0, lean: 0, head: [0, 0], k: [1, -1], e: [-1, 1], shoe: [-1, 1], feet: [[48, 145], [72, 145]] };
  function P(hip, hands, x) { var o = {}, k; for (k in BASE) o[k] = BASE[k]; o.hip = hip; o.hands = hands; for (k in x || {}) o[k] = x[k]; return o; }
  var READY = P([60, 84], [[42, 92], [78, 92]], { e: [1, -1] });
  var FINISH = P([60, 88], [[42, -3], [78, 95]], { e: [-1, -1] });
  function moves(arms) {
    var s = SIZE[arms], m = function (p) { return [120 - p[0], p[1]]; };
    return { ready: READY, out: P([60, 88], [[60 - s.r, s.y], [60 + s.r, s.y]]),
      left: P([60, 84], [s.up, [78, 92]], { e: [-1, -1] }), right: P([60, 84], [[42, 92], m(s.up)], { e: [1, 1] }), finish: FINISH };
  }
  function ik(a, t, l1, l2, s) {
    var dx = t[0] - a[0], dy = t[1] - a[1], d = Math.sqrt(dx * dx + dy * dy) || .001, r = Math.min(d, l1 + l2 - .01), x = dx / d, y = dy / d;
    var m = (l1 * l1 - l2 * l2 + r * r) / (2 * r), h = Math.sqrt(Math.max(0, l1 * l1 - m * m));
    return [[a[0] + m * x - s * h * y, a[1] + m * y + s * h * x], [a[0] + r * x, a[1] + r * y]];
  }
  /* outline points of a pose in rig units: [x, y, radius, part]. All lab poses stand upright, so lean is 0. */
  function points(p) {
    var y = p.hip[1] - 42, out = [[p.hip[0], y - 17, 10.5, "head"]];
    [0, 1].forEach(function (i) {
      var a = ik([p.hip[0] + (i ? 14 : -14), y], p.hands[i], ARM.upper, ARM.fore, p.e[i]);
      out.push([a[0][0], a[0][1], 3.5, "elbow"], [a[1][0], a[1][1], 4, "hand"], [p.feet[i][0] + (i ? 6 : -6), GROUND - 4, 4, "foot"]);
    });
    return out;
  }
  function used(o) { var m = moves(o.arms); return [m.ready, m.out, m.left, m.right, o.end === "start" ? m.ready : m.finish]; }
  function half(o) { var w = 0; used(o).forEach(function (p) { points(p).forEach(function (q) { w = Math.max(w, Math.abs(q[0] - 60) + q[2]); }); }); return w * o.height / TALL; }
  function cam(o) { var a = o.tilt * Math.PI / 180; return { c: Math.cos(a), s: Math.sin(a), t: 18 / LENS[o.lens] }; }
  function depth(o, y) { var k = cam(o); return o.d * k.c + (y - o.h) * k.s; }
  function see(o) {
    var a = Math.atan(cam(o).t), b = o.tilt * Math.PI / 180;
    return { top: o.h + o.d * Math.tan(b + a), bottom: o.h + o.d * Math.tan(b - a), width: 2 * depth(o, .72 * o.height) * cam(o).t * ASPECT };
  }
  function row(o) { return 2 * half(o) * o.n + AIR * (o.n - 1); }
  function cuts(o) {
    var u = o.height / TALL, s = see(o), k = cam(o), edge = (row(o) / 2 - half(o)), c = { head: false, feet: s.bottom > .5, hands: false, sides: false };
    used(o).forEach(function (p) {
      points(p).forEach(function (q) {
        var y = (GROUND - q[1]) * u, r = q[2] * u;
        if (y + r > s.top) c[q[3] === "head" ? "head" : "hands"] = true;
        if (Math.abs(q[0] - 60) * u + r + edge > depth(o, y) * k.t * ASPECT) c.sides = true;
      });
    });
    return c;
  }
  function fits(o) { var c = cuts(o); return !(c.head || c.feet || c.hands || c.sides); }
  function closest(o) { for (var i = 8; i <= 60; i++) { var q = {}, k; for (k in o) q[k] = o[k]; q.d = i * 10; if (fits(q)) return q.d; } return null; }
  function body(o) { var s = see(o), H = 135.5 * o.height / TALL; return Math.max(0, Math.min(H, s.top) - Math.max(0, s.bottom)) / H; }
  function people(o) { return Math.floor((see(o).width + AIR) / (2 * half(o) + AIR) + 1e-9); }
  function music(bpm) { var e = 480 / bpm, n = Math.floor(CLIP / e + 1e-9); return { eight: e, n: n, spare: Math.max(0, CLIP - n * e) }; }
  function jump(o) {
    var a = points(READY), b = points(o.end === "start" ? READY : FINISH), m = 0;
    a.forEach(function (q, i) { if (q[3] !== "elbow") m = Math.max(m, Math.sqrt(Math.pow(q[0] - b[i][0], 2) + Math.pow(q[1] - b[i][1], 2))); });
    return m * o.height / TALL;
  }
  function run(o) { return { see: see(o), half: half(o), row: row(o), cuts: cuts(o), fits: fits(o), closest: closest(o), body: body(o), people: people(o), music: music(o.bpm), jump: jump(o) }; }
  function m1(cm) { return (cm / 100).toFixed(1) + " m"; }
  function verdict(o) {
    var r = run(o), c = r.cuts, L = [], s;
    if (c.head) L.push("the head"); if (c.feet) L.push("the feet"); if (c.hands) L.push("a raised hand"); if (c.sides) L.push(o.n > 1 ? "the ends of the row" : "the arms at the sides");
    if (L.length) {
      s = "Cut off: " + L.join(", ").replace(/, ([^,]*)$/, " and $1") + ". ";
      s += r.closest === null ? "No distance up to 6 metres fixes it. Make the arms smaller, use fewer people or level the phone." :
        r.closest > o.d ? "Move the phone back to " + m1(r.closest) + " and everything fits." : "Come closer, to " + m1(r.closest) + ", or level the phone.";
    } else s = "Everything is in the shot. " + (r.people > o.n ? "There is room for " + r.people + " people with arms this size." : "Nobody else would fit beside them.");
    return s + (r.jump < .5 ? " The last picture is the first picture, so the loop has no jump." : " At the loop a hand jumps " + Math.round(r.jump) + " cm in one frame.");
  }
  /* position in beats inside one clip -> the two poses to blend and how far */
  function at(o, x) {
    var m = moves(o.arms), n = music(o.bpm).n * 8, i = Math.floor(x) % n, S = [m.ready, m.out, m.ready, m.left, m.ready, m.out, m.ready, m.right], last = o.end === "start" ? m.ready : m.finish;
    function p(k) { return k === n - 1 ? last : S[k % 8]; }
    var f = x - Math.floor(x);
    return i === n - 1 ? [last, last, 0] : [p(i), p(i + 1), f < .45 ? 0 : (f - .45) / .55];
  }
  var DL = { rungs: RUNGS, run: run, verdict: verdict, closest: closest, fits: fits, music: music, moves: moves, at: at, half: half };
  root.DL = DL;
  if (typeof module !== "undefined") module.exports = DL;

  /* ---------- widget ---------- */
  if (typeof document === "undefined") return;
  var Rig = root.DanceRig, Beat = root.DanceBeat, B = root.DANCE_POSES.bones, W = 180, HH = 320;
  B.upper = ARM.upper; B.fore = ARM.fore; /* true-to-life arm span, on this page only */
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }

  function mount(host) {
    var st = rung(RUNGS[0]), on = 0, play = null, sound = true;
    host.innerHTML = "";
    var bar = el("div", "dl-bar"); host.appendChild(bar);
    RUNGS.forEach(function (r, i) { var b = el("button", "dl-rung", r.name); b.type = "button"; b.addEventListener("click", function () { DL.setRung(i); }); bar.appendChild(b); });
    var note = el("p", "dl-note"); host.appendChild(note);
    var split = el("div", "dl-split"), stage = el("div", "dl-stage"), side = el("div"); split.appendChild(stage); split.appendChild(side); host.appendChild(split);
    var phone = el("div", "dl-phone"), world = el("div", "dl-world"); phone.setAttribute("role", "img"); phone.setAttribute("aria-label", "What the phone sees"); phone.appendChild(world); stage.appendChild(phone);
    world.innerHTML = '<svg width="900" height="240" viewBox="0 0 900 240"><rect class="dl-ground" x="0" y="230" width="900" height="10"/><g class="dl-row"></g></svg>';
    var men = world.querySelector(".dl-row");
    var count = el("div", "dl-count"); for (var c = 1; c <= 8; c++) count.appendChild(el("span", null, c)); stage.appendChild(count);
    var pb = el("button", "dl-play", "▶ Play"); pb.type = "button"; stage.appendChild(pb);
    var plan = el("div", "dl-plan"); side.appendChild(plan);
    function field(label, node) { var w = el("div", "dl-field"); w.appendChild(el("span", "dl-lab", label)); w.appendChild(node); side.appendChild(w); }
    var sl = {};
    function slider(key, label, lo, hi, step, show) {
      var i = el("input"), t = el("b", "dl-tv"), w = el("div", "dl-tempo"); i.type = "range"; i.min = lo; i.max = hi; i.step = step; i.setAttribute("aria-label", label);
      i.addEventListener("input", function () { st[key] = +i.value; own(); }); w.appendChild(i); w.appendChild(t); field(label, w); sl[key] = [i, t, show];
    }
    function choice(key, label, opts) {
      var g = el("div", "dl-choice"); g.setAttribute("role", "group"); g.setAttribute("aria-label", label); g.dataset.key = key;
      opts.forEach(function (o) { var b = el("button", null, o[1]); b.type = "button"; b.dataset.v = o[0]; b.addEventListener("click", function () { if (key === "sound") { sound = o[0]; draw(); } else { st[key] = o[0]; own(); } }); g.appendChild(b); });
      field(label, g);
    }
    slider("d", "Distance", 80, 600, 10, m1);
    choice("arms", "Arms", [["small", "Small"], ["medium", "Medium"], ["full", "All the way"]]);
    choice("n", "Dancers", [[1, "1"], [2, "2"], [3, "3"]]);
    choice("end", "Last picture", [["new", "Big finish"], ["start", "Same as the first"]]);
    slider("bpm", "Tempo", 80, 180, 2, function (v) { return v + " bpm"; });
    choice("lens", "Lens", [["main", "Main"], ["front", "Front"], ["wide", "Ultra wide"]]);
    slider("h", "Phone height", 30, 160, 10, m1);
    slider("tilt", "Phone tilt", -20, 20, 5, function (v) { return v === 0 ? "level" : Math.abs(v) + (v > 0 ? "° up" : "° down"); });
    slider("height", "Dancer height", 150, 190, 5, function (v) { return v + " cm"; });
    choice("sound", "Sound", [[true, "On"], [false, "Off"]]);
    var read = el("div", "dl-read"); read.style.marginTop = "14px"; host.appendChild(read);
    var say = el("p", "dl-say"); say.setAttribute("aria-live", "polite"); host.appendChild(say);
    var xb = el("button", "dl-ramp", "End where you began"); xb.type = "button"; host.appendChild(xb);
    var xo = el("div", "dl-seam"); host.appendChild(xo);
    host.appendChild(el("p", "dl-rail", "The camera geometry is exact for an ideal lens. The dancers, the dance, the arm sizes and the 15-second clip are a constructed model. Real ultra wide lenses bend the edges, and phones crop a little more when they steady a video, so leave spare room. The beat is generated in your browser; no recording is used."));

    function own() { on = -1; xo.innerHTML = ""; draw(); }
    function show(p) {
      var s = st.height / TALL, w = 2 * half(st) + AIR, o = "";
      for (var i = 0; i < st.n; i++) o += '<g class="' + (i % 2 ? "dr-alt" : "") + '" transform="translate(' + (450 + (i - (st.n - 1) / 2) * w - 60 * s) + " " + (230 - GROUND * s) + ") scale(" + s + ')">' + Rig.svg(p) + "</g>";
      men.innerHTML = o;
    }
    function lens() { /* plane of the dancers -> phone screen, as one projective matrix */
      var k = cam(st), kx = k.t * ASPECT, A = st.d * k.c + (230 - st.h) * k.s, Q = (230 - st.h) * k.c - st.d * k.s;
      world.style.transform = "matrix3d(" + [W / 2 / kx, 0, 0, 0, -k.s * W / 2, HH / 2 * (k.c / k.t - k.s), 0, -k.s, 0, 0, A, 0, W / 2 * (A - 450 / kx), HH / 2 * (A - Q / k.t), 0, A].map(function (v) { return (v / A).toFixed(9); }).join(",") + ")";
    }
    function planSvg(r) {
      var q = 92, X = 26, F = 222, x = X + st.d / 100 * q, y = function (cm) { return F - cm / 100 * q; }, far = 700, a = Math.atan(cam(st).t), b = st.tilt * Math.PI / 180, s = st.height / 100 * q / TALL;
      var ph = y(st.h), up = y(st.h + far * Math.tan(b + a)), dn = y(st.h + far * Math.tan(b - a)), xe = X + far / 100 * q;
      var lo = Math.min(F, y(r.see.bottom)), hi = Math.max(6, y(r.see.top)), flip = x > 480;
      plan.innerHTML = '<svg viewBox="0 0 620 258" role="img" aria-label="Side view: the phone, what it sees, and the dancer"><path class="dl-cone" d="M' + X + " " + ph + " L" + xe + " " + up + " L" + xe + " " + dn + ' Z"/><path class="dl-under" d="M0 ' + F + ' H620 V258 H0 Z"/><path class="dl-floor" d="M4 ' + F + ' H616"/><path class="dl-stand" d="M' + (X - 5) + " " + ph + " V" + F + '"/><rect class="dl-ph" x="' + (X - 9) + '" y="' + (ph - 15) + '" width="8" height="30" rx="2" transform="rotate(' + -st.tilt + " " + X + " " + ph + ')"/><g transform="translate(' + (x - 60 * s) + " " + (F - GROUND * s) + ") scale(" + s + ')"><g transform="translate(120 0) scale(-1 1)">' + Rig.svg("s_stand") + '</g></g><path class="dl-slice" d="M' + (x + 24) + " " + lo + " V" + hi + '"/><text class="dl-cap2" x="' + (flip ? x - 32 : x + 34) + '" y="' + Math.max(18, Math.min(200, (lo + hi) / 2)) + '"' + (flip ? ' text-anchor="end"' : "") + '>in the shot</text><path class="dl-line" d="M' + X + " 236 H" + x + '"/><text class="dl-cap2" x="' + Math.max(X + 22, (X + x) / 2) + '" y="248" text-anchor="middle">' + m1(st.d) + "</text></svg>";
    }
    function draw() {
      var r = run(st);
      Array.prototype.forEach.call(bar.children, function (b, i) { b.classList.toggle("on", i === on); });
      note.textContent = on >= 0 ? RUNGS[on].note : "Your own setting.";
      Object.keys(sl).forEach(function (k) { sl[k][0].value = st[k]; sl[k][1].textContent = sl[k][2](st[k]); });
      side.querySelectorAll(".dl-choice").forEach(function (g) { var v = g.dataset.key === "sound" ? sound : st[g.dataset.key]; Array.prototype.forEach.call(g.children, function (b) { var y = b.dataset.v === String(v); b.classList.toggle("on", y); b.setAttribute("aria-pressed", y); }); });
      lens(); planSvg(r);
      read.innerHTML = "";
      [[Math.round(r.body * 100) + "%", "of the body is in the shot"], [(r.row / 100).toFixed(2) + " of " + (r.see.width / 100).toFixed(2) + " m", "width the dance needs, of width in the shot"], [r.music.n + " + " + r.music.spare.toFixed(1) + " s", "full eights in 15 seconds, and time left over"], [Math.round(r.jump) + " cm", "biggest jump when the clip loops"]].forEach(function (x) {
        var k = el("div", "dl-stat"); k.appendChild(el("span", "dl-v", x[0])); k.appendChild(el("span", "dl-k", x[1])); read.appendChild(k);
      });
      say.textContent = verdict(st);
      if (play) go(); else show(moves(st.arms).out);
    }
    function seam(before) {
      var a = st.end === "start" ? READY : FINISH, s = '<svg viewBox="0 0 300 184" role="img" aria-label="The last picture and the first picture of the clip side by side"><g transform="translate(14 22)">' + Rig.svg(a) + '</g><g class="dr-alt" transform="translate(166 22)">' + Rig.svg(READY) + '</g><text class="dl-cap2" x="74" y="182" text-anchor="middle">last picture</text><text class="dl-cap2" x="226" y="182" text-anchor="middle">first picture</text></svg>';
      xo.innerHTML = s; xo.appendChild(el("p", "dl-say", before < .5 ? "This clip already ends where it began, so there is nothing to fix. Choose Big finish to see the jump." : "Before: a hand jumped " + Math.round(before) + " cm at the loop. Now: 0 cm. Nobody learned a new move. The dance just comes home one beat before the end."));
    }
    xb.addEventListener("click", function () { var b = jump(st); st.end = "start"; if (b >= .5) on = -1; draw(); seam(b); });
    function rest() { pb.textContent = "▶ Play"; Array.prototype.forEach.call(count.children, function (e) { e.classList.remove("on"); }); show(moves(st.arms).out); }
    function go() {
      var h = play, n = music(st.bpm).n * 8; play = null; if (h) h.stop();
      pb.textContent = "■ Stop";
      var me = Beat.start({ bpm: st.bpm, beats: n * 2, pattern: "pop", sound: function () { return sound; },
        onFrame: function (x) { var q = at(st, x % n), i = Math.floor(x) % 8; show(Rig.mix(q[0], q[1], q[2])); Array.prototype.forEach.call(count.children, function (e, k) { e.classList.toggle("on", k === i); }); },
        onStop: function () { if (play === me) { play = null; rest(); } } });
      play = me;
    }
    pb.addEventListener("click", function () { if (play) play.stop(); else go(); });
    DL.setRung = function (i) { st = rung(RUNGS[i]); on = i; xo.innerHTML = ""; draw(); };
    DL.state = function () { return st; };
    draw();
  }
  function boot() { var h = document.getElementById("dl-bench"); if (h) mount(h); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(typeof window !== "undefined" ? window : globalThis);
