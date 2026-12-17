/* dance-beat.js - generated beats for the dance courses. No recordings, every sound is made in the browser.
 *   var h = DanceBeat.start({ bpm: 110, beats: 32, pattern: "disco", swing: false, sound: function () { return true; },
 *                             hits: [{ at: 2.5, v: "clap" }], onFrame: function (x) {}, onStop: function () {} });
 *   h.stop();  h.hit("bell")  plays one sound now
 * x is the position in beats, counted from 0. onFrame runs on the system clock, so motion works with no audio.
 * hits = your own sounds at exact beat positions (not looped). pattern may be null for hits only, or your own object:
 *   { steps: 16, beats: 4, kick: [0, 4], clap: [4, 12], ... }  steps divide the bar of `beats` beats evenly. */
(function (root) {
  "use strict";
  var P = {
    hiphop: { steps: 8, beats: 4, kick: [0, 4], snare: [2, 6], hat: [0, 1, 2, 3, 4, 5, 6, 7] },
    swing: { steps: 12, beats: 4, kick: [0, 6], ride: [0, 3, 5, 6, 9, 11], hat: [3, 9] },
    pop: { steps: 16, beats: 4, kick: [0, 6, 8], clap: [4, 12], hat: [0, 2, 4, 6, 8, 10, 12, 14] },
    disco: { steps: 8, beats: 4, kick: [0, 2, 4, 6], clap: [2, 6], open: [1, 3, 5, 7] },
    afro: { steps: 16, beats: 4, kick: [0, 4, 8, 12], rim: [3, 6, 10, 12], shaker: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] },
    click: { steps: 4, beats: 4, tick: [0, 1, 2, 3] }
  };
  var ctx = null;
  function now() { return performance.now() / 1000; }
  function wake() {
    if (!ctx && (root.AudioContext || root.webkitAudioContext)) { try { ctx = new (root.AudioContext || root.webkitAudioContext)(); } catch (e) { ctx = null; } }
    if (ctx && ctx.state === "suspended") ctx.resume();
  }
  function env(t, v, len) { var g = ctx.createGain(); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + len); g.connect(ctx.destination); return g; }
  function tone(t, f0, f1, v, len, type) { var o = ctx.createOscillator(); o.type = type || "sine"; o.frequency.setValueAtTime(f0, t); if (f1 !== f0) o.frequency.exponentialRampToValueAtTime(f1, t + len * .6); o.connect(env(t, v, len)); o.start(t); o.stop(t + len + .02); }
  function noise(t, hp, v, len) {
    var b = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * len), ctx.sampleRate), d = b.getChannelData(0), i, s = ctx.createBufferSource(), f = ctx.createBiquadFilter();
    for (i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    s.buffer = b; f.type = "highpass"; f.frequency.value = hp; s.connect(f); f.connect(env(t, v, len)); s.start(t);
  }
  var V = {
    kick: function (t) { tone(t, 120, 45, .7, .22); }, snare: function (t) { noise(t, 1200, .35, .16); }, clap: function (t) { noise(t, 1600, .3, .12); },
    hat: function (t) { noise(t, 7000, .09, .04); }, open: function (t) { noise(t, 6500, .1, .16); }, shaker: function (t) { noise(t, 5500, .05, .05); }, ride: function (t) { noise(t, 8000, .1, .12); },
    rim: function (t) { tone(t, 900, 900, .22, .05, "square"); }, bell: function (t) { tone(t, 1250, 1250, .25, .14, "triangle"); }, low: function (t) { tone(t, 300, 220, .4, .14); }, tick: function (t) { tone(t, 1000, 1000, .25, .05); }
  };
  function hit(v, at, on) { if (!ctx || ctx.state !== "running" || (on && !on())) return; (V[v] || V.tick)(ctx.currentTime + Math.max(0, at - now())); }
  function start(o) {
    wake();
    var spb = 60 / o.bpm, t0 = now() + .15, p = typeof o.pattern === "string" ? P[o.pattern] : o.pattern, n = 0, dead = false, raf = 0, q = (o.hits || []).slice().sort(function (a, b) { return a.at - b.at; }), qi = 0;
    function due(x) { return t0 + x * spb; }
    function pump() {
      var lim = now() + .2;
      while (p && n * p.beats / p.steps < o.beats) {
        var x = n * p.beats / p.steps, frac = x - Math.floor(x);
        if (o.swing && Math.abs(frac - .5) < 1e-6) x = Math.floor(x) + 2 / 3;
        if (due(x) > lim) break;
        Object.keys(V).forEach(function (v) { if (p[v] && p[v].indexOf(n % p.steps) >= 0) hit(v, due(x), o.sound); });
        n++;
      }
      while (qi < q.length && due(q[qi].at) <= lim) { hit(q[qi].v, due(q[qi].at), o.sound); qi++; }
    }
    function stop(done) { if (dead) return; dead = true; clearInterval(timer); cancelAnimationFrame(raf); if (o.onStop) o.onStop(done === true); }
    var timer = setInterval(pump, 40);
    (function frame() {
      if (dead) return;
      var x = (now() - t0) / spb;
      if (x >= o.beats) { stop(true); return; }
      if (x >= 0 && o.onFrame) o.onFrame(x);
      raf = requestAnimationFrame(frame);
    })();
    return { stop: stop, hit: function (v) { hit(v, now(), o.sound); } };
  }
  root.DanceBeat = { start: start, patterns: P };
  if (typeof module !== "undefined") module.exports = root.DanceBeat;
})(typeof window !== "undefined" ? window : globalThis);
