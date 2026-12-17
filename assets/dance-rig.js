/* dance-rig.js - jointed dancer, shared figure for the dance courses.
 * Poses come from assets/dance-poses.js (materials/build_rig.py). Same maths as materials/rig.py:
 * hands and ankles are targets, elbows and knees are solved, limb lengths never change.
 * DanceRig.svg(pose, {alt}) returns SVG markup for a 120 x 160 box. DanceRig.mix(a, b, t) blends two poses.
 * pose = a name or a pose object. Colours come from CSS classes dr-*; wrap in <g class="dr-alt"> for the second colourway. */
(function (root) {
  "use strict";
  if (!root.DANCE_POSES && typeof require === "function") require("./dance-poses.js");
  var D = root.DANCE_POSES, B = D.bones, LOOK = D.look || {};
  function ik(a, t, l1, l2, s) {
    var dx = t[0] - a[0], dy = t[1] - a[1], d = Math.sqrt(dx * dx + dy * dy) || .001, r = Math.min(d, l1 + l2 - .01);
    var ux = dx / d, uy = dy / d, m = (l1 * l1 - l2 * l2 + r * r) / (2 * r), h = Math.sqrt(Math.max(0, l1 * l1 - m * m));
    return [[a[0] + m * ux - s * h * uy, a[1] + m * uy + s * h * ux], [a[0] + r * ux, a[1] + r * uy]];
  }
  function mix(a, b, t) {
    if (typeof a === "string") a = D.poses[a];
    if (typeof b === "string") b = D.poses[b];
    function m(x, y) { return Array.isArray(x) ? x.map(function (v, i) { return m(v, y[i]); }) : x + (y - x) * t; }
    var o = {}, n = t < .5 ? a : b;
    ["hip", "hands", "feet", "lean", "head"].forEach(function (k) { o[k] = m(a[k], b[k]); });
    o.toe = m(a.toe || [0, 0], b.toe || [0, 0]);
    ["k", "e", "shoe", "side", "h", "back"].forEach(function (k) { if (n[k] !== undefined) o[k] = n[k]; });
    return o;
  }
  function n1(v) { return v.toFixed(1); }
  function headSvg(style, x, y, R, side) {
    var top = "M" + n1(x - R) + " " + n1(y - 2) + " A" + R + " " + R + " 0 0 1 " + n1(x + R) + " " + n1(y - 2), b, i, a, o;
    function P(d, c) { return '<path class="' + (c || "dr-cap") + '" d="' + d + '"/>'; }
    if (style === "hat") { b = R + (side ? 7 : 5); return ["", P("M" + n1(x - R + 1) + " " + n1(y - 4) + " L" + n1(x - R + 3) + " " + n1(y - 15) + " Q" + n1(x) + " " + n1(y - 11) + " " + n1(x + R - 3) + " " + n1(y - 15) + " L" + n1(x + R - 1) + " " + n1(y - 4) + " Z") + '<path class="dr-o" d="M' + n1(x - b) + " " + n1(y - 3.5) + " H" + n1(x + b) + '" stroke-width="3.6"/>']; }
    if (style === "bob") return [P("M" + n1(x - R - 3 - (side ? 2 : 0)) + " " + n1(y + 11) + " V" + n1(y - 2) + " A" + (R + 3) + " " + (R + 3) + " 0 0 1 " + n1(x + R + (side ? 1 : 3)) + " " + n1(y - 2) + " V" + n1(y + (side ? -2 : 11)) + " Z"), P(top + " Q" + n1(x + 3) + " " + n1(y - 8) + " " + n1(x - R) + " " + n1(y - 2) + " Z")];
    if (style === "curls") { o = ""; b = x - (side ? 3 : 0); for (i = 4; i < 12; i++) { a = Math.PI * i / 5; o += '<circle class="dr-cap" cx="' + n1(b + 14 * Math.cos(a)) + '" cy="' + n1(y - 4 + 12 * Math.sin(a)) + '" r="6.6"/>'; } return [o, P(top + " Z", "dr-cap dr-capflat")]; }
    if (style === "wrap") return ["", P("M" + n1(x - R) + " " + n1(y - 3) + " C" + n1(x - R - 3) + " " + n1(y - 22) + " " + n1(x + R + 3) + " " + n1(y - 22) + " " + n1(x + R) + " " + n1(y - 3) + " Z") + '<path class="dr-o" d="M' + n1(x - R + 1) + " " + n1(y - 8) + " Q" + n1(x) + " " + n1(y - 14) + " " + n1(x + R - 1) + " " + n1(y - 8) + '" stroke-width="1.7"/>'];
    if (style === "short") return ["", P(top + " Q" + n1(x) + " " + n1(y - 7) + " " + n1(x - R) + " " + n1(y - 2) + " Z")];
    return ["", P(top + (side ? " h7" : "") + " Z")];
  }
  function svg(p) {
    if (typeof p === "string") p = D.poses[p];
    var r = p.lean * Math.PI / 180, sx = Math.sin(r), sy = -Math.cos(r), sw = p.side ? 3 : B.shoulder, hw = p.side ? 2 : B.hip;
    var sc = [p.hip[0] + sx * B.torso, p.hip[1] + sy * B.torso];
    var sh = [-1, 1].map(function (k) { return [sc[0] + k * sw * Math.cos(r), sc[1] + k * sw * Math.sin(r)]; });
    var hp = [[p.hip[0] - hw, p.hip[1]], [p.hip[0] + hw, p.hip[1]]];
    var arms = [0, 1].map(function (i) { return [sh[i]].concat(ik(sh[i], p.hands[i], B.upper, B.fore, p.e[i])); });
    var legs = [0, 1].map(function (i) { return [hp[i]].concat(ik(hp[i], p.feet[i], B.thigh, B.shin, p.k[i])); });
    function f(q) { return n1(q[0]) + " " + n1(q[1]); }
    function limb(a, w, c) { var d = "M" + f(a[0]) + " L" + f(a[1]) + " L" + f(a[2]); return '<path class="dr-o" d="' + d + '" stroke-width="' + (w + 3.4) + '"/><path class="' + c + '" d="' + d + '" stroke-width="' + w + '"/>'; }
    function leg(i) {
      var a = legs[i], o = limb(a, 9, "dr-leg");
      if (LOOK.flare) {
        var k = a[1], m = a[2], dx = m[0] - k[0], dy = m[1] - k[1], L = Math.sqrt(dx * dx + dy * dy) || 1, px = -dy / L, py = dx / L;
        o += '<path class="dr-hem" d="M' + f([k[0] + px * 5, k[1] + py * 5]) + " L" + f([m[0] + px * 10, m[1] + py * 10]) + " L" + f([m[0] - px * 10, m[1] - py * 10]) + " L" + f([k[0] - px * 5, k[1] - py * 5]) + '"/><path class="dr-leg" d="M' + f(a[0]) + " L" + f(k) + '" stroke-width="9"/>';
      }
      return o;
    }
    function shoe(i) { var a = legs[i][2], q = p.shoe[i], t = (p.toe || [0, 0])[i]; return '<path class="dr-shoe" d="M' + n1(a[0] - 4 * q) + " " + n1(a[1] - 3) + " h" + 8 * q + " q" + 5 * q + " 1 " + 6 * q + " 7 h" + -14 * q + ' z"' + (t ? ' transform="rotate(' + n1(t * q) + " " + f(a) + ')"' : "") + "/>"; }
    function hand(i) {
      var el = arms[i][1], ha = arms[i][2], o = "";
      if ((p.h || [0, 0])[i]) { var a = Math.atan2(ha[1] - el[1], ha[0] - el[0]); [-.9, -.3, .3, .9].forEach(function (k) { var d = "M" + f(ha) + " L" + f([ha[0] + 9 * Math.cos(a + k), ha[1] + 9 * Math.sin(a + k)]); o += '<path class="dr-o" d="' + d + '" stroke-width="4.4"/><path class="dr-finger" d="' + d + '" stroke-width="2"/>'; }); }
      return o + '<circle class="dr-skin" cx="' + n1(ha[0]) + '" cy="' + n1(ha[1]) + '" r="4"/>';
    }
    var w = p.side ? 13 : 8, t = "M" + f(sh[0]) + " L" + f(sh[1]) + " L" + f(hp[1]) + " L" + f(hp[0]) + " Z", back = p.back || (p.side ? [0] : []);
    var hx = sc[0] + sx * B.head + p.head[0], hy = sc[1] + sy * B.head + p.head[1], R = B.headR, hd = headSvg(LOOK.head, hx, hy, R, p.side), o = "";
    back.forEach(function (i) { o += limb(arms[i], 7, "dr-top") + hand(i); });
    o += leg(0) + shoe(0) + leg(1) + shoe(1) + hd[0];
    o += '<path class="dr-o" d="' + t + '" stroke-width="' + (w + 3.4) + '"/><path class="dr-top dr-fill" d="' + t + '" stroke-width="' + w + '"/>';
    o += '<circle class="dr-skin" cx="' + n1(hx) + '" cy="' + n1(hy) + '" r="' + R + '"/>' + hd[1];
    [0, 1].forEach(function (i) { if (back.indexOf(i) < 0) o += limb(arms[i], 7, "dr-top") + hand(i); });
    return o;
  }
  root.DanceRig = { svg: svg, mix: mix, poses: D.poses };
  if (typeof module !== "undefined") module.exports = root.DanceRig;
})(typeof window !== "undefined" ? window : globalThis);
