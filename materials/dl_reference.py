"""Independent Python reference for assets/dl-live.js.
python3 materials/dl_reference.py            prints the five rungs and the closest-distance table
python3 materials/dl_reference.py --check    compares with node over the whole range of every control, tests the model's
                                             claims on every setting, then proves that a planted fault is caught
Different route from the page: joints come from rig.py, and the picture is found by intersecting the four edge rays of
the lens with the wall the dancers stand on. The page projects points instead."""
import itertools, json, math, pathlib, subprocess, sys
import build_rig, rig
SHARED = dict(build_rig.BONES); build_rig.BONES.update(upper=26.5, fore=25.25)  # true-to-life arm span, same as the lab
R = pathlib.Path(__file__).resolve().parent.parent
F = {"main": 26, "front": 23, "wide": 13}
def pose(hip, hands, e): return dict(hip=hip, hands=hands, feet=[[48, 145], [72, 145]], k=[1, -1], e=e, shoe=[-1, 1], head=[0, 0], side=0, lean=0)
ready, finish = pose([60, 84], [[42, 92], [78, 92]], [1, -1]), pose([60, 88], [[42, -3], [78, 95]], [-1, -1])
ARMS = {"small": (18, 46, 38, 42), "medium": (44, 42, 24, 8), "full": (65.7, 48, 24, -2)}
def blobs(p):
    """circles that make up the figure: name -> (x from the middle, height above the floor, radius), rig units"""
    j = rig.solve(p); o = {"head": (j["head"][0] - 60, 150 - j["head"][1], 10.5)}
    for i, side in enumerate("LR"):
        _, el, ha = j["arms"][i]
        o["elbow" + side] = (el[0] - 60, 150 - el[1], 3.5); o["hand" + side] = (ha[0] - 60, 150 - ha[1], 4)
        o["foot" + side] = (p["feet"][i][0] + p["shoe"][i] * 6 - 60, 4, 4)
    return o
def dance(arms, end):
    r, y, ux, uy = ARMS[arms]
    return [blobs(p) for p in (ready, pose([60, 88], [[60 - r, y], [60 + r, y]], [-1, 1]), pose([60, 84], [[ux, uy], [78, 92]], [-1, -1]),
                               pose([60, 84], [[42, 92], [120 - ux, uy]], [1, 1]), ready if end == "start" else finish)]
SHAPES = {(a, e): dance(a, e) for a in ARMS for e in ("new", "start")}
def model(d, h, tilt, lens, n, arms, height, bpm, end):
    u = height / 139.5; B = [b for s in SHAPES[arms, end] for b in s.items()]
    half = max(abs(x) + r for _, (x, _, r) in B) * u; row = n * 2 * half + (n - 1) * 10
    long = math.degrees(math.atan(18 / F[lens])) ; short = math.atan(math.tan(math.radians(long)) * 9 / 16)
    top, bot = (h + d * math.tan(math.radians(tilt + s * long)) for s in (1, -1))
    def side(y):  # how far left or right the edge ray gets when it meets the wall at height y
        axis = math.hypot(d, y - h) * math.cos(math.atan2(y - h, d) - math.radians(tilt))
        return axis * math.tan(short)
    outer = (n - 1) / 2 * (2 * half + 10)
    cut = [any(k == "head" and (y + r) * u > top for k, (x, y, r) in B), bot > .5, any(k != "head" and (y + r) * u > top for k, (x, y, r) in B),
           any(outer + (abs(x) + r) * u > side(y * u) for k, (x, y, r) in B)]
    tall = 135.5 * u; vis = max(0, min(tall, top) - max(0, bot)) / tall
    room = 0
    while (room + 1) * 2 * half + room * 10 <= 2 * side(.72 * height) + 1e-6: room += 1
    eights = 0
    while (eights + 1) * 8 * 60 / bpm <= 15 + 1e-9: eights += 1
    a, z = blobs(ready), SHAPES[arms, end][-1]
    gap = max(math.dist(a[k][:2], z[k][:2]) for k in a if "elbow" not in k) * u
    return [row, 2 * side(.72 * height), vis, room, eights, 15 - eights * 480 / bpm, gap] + cut
def fits(*c): return not any(model(*c)[7:])
KEY = ["d", "h", "tilt", "lens", "n", "arms", "height", "bpm", "end"]
RUNGS = [(100, 120, 0, "main", 1, "small", 170, 110, "new"), (200, 120, 0, "main", 1, "medium", 170, 110, "new"), (200, 120, 0, "main", 1, "full", 170, 110, "new"),
         (320, 120, 0, "main", 3, "medium", 170, 110, "new"), (320, 120, 0, "main", 3, "small", 170, 96, "start")]
if __name__ != "__main__": build_rig.BONES.update(SHARED)
def node(cases):
    js = ("const L=require('./assets/dl-live.js'),K=%s,c=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(c.map(v=>{const o={};K.forEach((k,i)=>o[k]=v[i]);const r=L.run(o),c=r.cuts;"
          "return [r.row,r.see.width,r.body,r.people,r.music.n,r.music.spare,r.jump,c.head,c.feet,c.hands,c.sides]})))" % json.dumps(KEY))
    return json.loads(subprocess.run(["node", "-e", js], input=json.dumps(cases), cwd=R, capture_output=True, text=True, check=True).stdout)
def same(a, b): return len(a) == len(b) and all(abs(x - y) < 1e-6 for p, q in zip(a, b) for x, y in zip(p, q))
def closest(*c): return next((d for d in range(80, 601, 10) if fits(d, *c)), None)
if __name__ != "__main__":
    pass
elif "--check" in sys.argv:
    cases = list(itertools.product(range(80, 601, 40), (30, 80, 120, 160), range(-20, 21, 5), F, (1, 2, 3), ARMS, (150, 170, 190), (110,), ("new", "start")))
    cases += [(200, 120, 0, "main", 1, "medium", 170, b, "new") for b in range(80, 181, 2)] + RUNGS
    mine, js = [model(*c) for c in cases], node(cases)
    diff = [(c, a, b) for c, a, b in zip(cases, mine, js) if not same([a], [b])]
    assert not diff, diff[:3]
    bad = json.loads(json.dumps(js)); bad[1234][0] *= 1.002
    assert not same(mine, bad)
    # claims, level phone, every height, lens, arm size, phone height, number of people
    near = {c: closest(*c) for c in itertools.product(range(30, 161, 10), (0,), F, (1, 2, 3), ARMS, range(150, 191, 5), (110,), ("new", "start"))}
    inf = lambda v: v or 9999
    for (h, t, l, n, a, H, b, e), v in near.items():
        assert v is None or all(fits(d, h, t, l, n, a, H, b, e) for d in range(v, 601, 10))            # stepping back never breaks a level shot
        assert n == 3 or inf(near[h, t, l, n + 1, a, H, b, e]) >= inf(v)                                 # more people never need less room
        assert a == "full" or inf(near[h, t, l, n, {"small": "medium", "medium": "full"}[a], H, b, e]) >= inf(v)  # bigger arms never need less
        assert l != "front" or inf(near[h, t, "wide", n, a, H, b, e]) <= inf(v) <= inf(near[h, t, "main", n, a, H, b, e])
    assert all((m[6] < 1e-9) == (c[8] == "start") for c, m in zip(cases, mine))                           # the jump is zero only when the ends match
    assert [b for b in range(80, 181, 2) if abs(model(200, 120, 0, "main", 1, "small", 170, b, "new")[5]) < 1e-9] == [96, 128, 160]
    print("agree on", len(cases), "settings; planted fault caught;", len(near), "closest distances obey the claims")
else:
    for i, c in enumerate(RUNGS, 1): print(i, c, [round(v, 2) if isinstance(v, float) else v for v in model(*c)], "closest", closest(*c[1:]))
    print("closest distance, 170 cm, level at 1.2 m")
    for l in F: print(l, {a: [closest(120, 0, l, n, a, 170, 110, "new") for n in (1, 2, 3)] for a in ARMS})
    print("eights in 15 s", {b: (model(200, 120, 0, "main", 1, "small", 170, b, "new")[4], round(model(200, 120, 0, "main", 1, "small", 170, b, "new")[5], 1)) for b in (80, 90, 96, 100, 110, 120, 128, 140, 150, 160, 180)})
