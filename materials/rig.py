"""Draw a pose as SVG. Same maths as assets/dance-rig.js. Canonical copy: course-estate-audit/dance-kit/.

Optional pose keys on top of build_rig.py's basics:
  h:    [left, right] hand shape, 0 = closed, 1 = open with fingers spread
  toe:  [left, right] degrees the shoe is tipped, + = toes down (pointed), - = toes up (heel dig). Turns about the ankle
  back: list of arm indexes drawn BEHIND torso and head (hands behind the head or back)
Look keys: head = cap | hat | bob | curls | short | wrap ; flare = True for wide trouser hems
"""
import math
from build_rig import BONES as B, POSES

def ik(a, t, l1, l2, s):
    dx, dy = t[0] - a[0], t[1] - a[1]
    d = math.hypot(dx, dy) or .001
    reach = min(d, l1 + l2 - .01)
    ux, uy = dx / d, dy / d
    m = (l1 * l1 - l2 * l2 + reach * reach) / (2 * reach)
    h = math.sqrt(max(0, l1 * l1 - m * m))
    return (a[0] + m * ux - s * h * uy, a[1] + m * uy + s * h * ux), (a[0] + reach * ux, a[1] + reach * uy), d - (l1 + l2)

def solve(p):
    r = math.radians(p["lean"]); sx, sy = math.sin(r), -math.cos(r)
    hx, hy = p["hip"]
    sw, hw = (3, 2) if p["side"] else (B["shoulder"], B["hip"])
    sc = (hx + sx * B["torso"], hy + sy * B["torso"])
    sh = [(sc[0] + k * sw * math.cos(r), sc[1] + k * sw * math.sin(r)) for k in (-1, 1)]
    hp = [(hx - hw, hy), (hx + hw, hy)]
    j = {"hips": hp, "shoulders": sh, "over": [], "arms": [], "legs": [],
         "head": (sc[0] + sx * B["head"] + p["head"][0], sc[1] + sy * B["head"] + p["head"][1])}
    for i in (0, 1):
        el, ha, o1 = ik(sh[i], p["hands"][i], B["upper"], B["fore"], p["e"][i])
        kn, an, o2 = ik(hp[i], p["feet"][i], B["thigh"], B["shin"], p["k"][i])
        j["arms"].append((sh[i], el, ha)); j["legs"].append((hp[i], kn, an)); j["over"] += [o1, o2]
    return j

def head_svg(style, hx, hy, R, side, C):
    """(behind, front) markup"""
    n = lambda v: f"{v:.1f}"
    cap, sw = C["cap"], 'stroke-width="1.7"'
    top = f'M{n(hx-R)} {n(hy-2)} A{R} {R} 0 0 1 {n(hx+R)} {n(hy-2)}'
    if style == "hat":
        b = R + (7 if side else 5)
        return "", f'<path d="M{n(hx-R+1)} {n(hy-4)} L{n(hx-R+3)} {n(hy-15)} Q{n(hx)} {n(hy-11)} {n(hx+R-3)} {n(hy-15)} L{n(hx+R-1)} {n(hy-4)} Z" fill="{cap}" {sw}/><path d="M{n(hx-b)} {n(hy-3.5)} H{n(hx+b)}" stroke-width="3.6"/>'
    if style == "bob":
        x = -2 if side else 0
        return f'<path d="M{n(hx-R-3+x)} {n(hy+11)} V{n(hy-2)} A{R+3} {R+3} 0 0 1 {n(hx+R+(1 if side else 3))} {n(hy-2)} V{n(hy+(-2 if side else 11))} Z" fill="{cap}" {sw}/>', f'<path d="{top} Q{n(hx+3)} {n(hy-8)} {n(hx-R)} {n(hy-2)} Z" fill="{cap}" {sw}/>'
    if style == "curls":
        x = hx - (3 if side else 0)
        pts = "".join(f'<circle cx="{n(x+14*math.cos(a))}" cy="{n(hy-4+12*math.sin(a))}" r="6.6" fill="{cap}" {sw}/>' for a in [math.pi*k/5 for k in range(4, 12)])
        return pts, f'<path d="{top} Z" fill="{cap}" stroke="{cap}" stroke-width="2.4"/>'
    if style == "wrap":
        return "", f'<path d="M{n(hx-R)} {n(hy-3)} C{n(hx-R-3)} {n(hy-22)} {n(hx+R+3)} {n(hy-22)} {n(hx+R)} {n(hy-3)} Z" fill="{cap}" {sw}/><path d="M{n(hx-R+1)} {n(hy-8)} Q{n(hx)} {n(hy-14)} {n(hx+R-1)} {n(hy-8)}" {sw}/>'
    if style == "short":
        return "", f'<path d="{top} Q{n(hx)} {n(hy-7)} {n(hx-R)} {n(hy-2)} Z" fill="{cap}" {sw}/>'
    return "", f'<path d="{top}' + (" h7" if side else "") + f' Z" fill="{cap}" {sw}/>'

def dancer(name, x, y, s=1.0, C=None, ground=True, ghost=False):
    """name: key of POSES, or a pose dict"""
    p = POSES[name] if isinstance(name, str) else name
    j = solve(p); G = C["floor"]
    f = lambda q: f"{q[0]:.1f} {q[1]:.1f}"
    def limb(a, w, c):
        d = f"M{f(a[0])} L{f(a[1])} L{f(a[2])}"
        if ghost: return f'<path d="{d}" stroke="{G}" stroke-width="{w}"/>'
        return f'<path d="{d}" stroke="{C["ink"]}" stroke-width="{w+3.4}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/>'
    def leg(i):
        a = j["legs"][i]; o = limb(a, 9, C["leg"])
        if C.get("flare") and not ghost:
            k, n = a[1], a[2]; dx, dy = n[0]-k[0], n[1]-k[1]; L = math.hypot(dx, dy) or 1; px, py = -dy/L, dx/L
            q = [(k[0]+px*5, k[1]+py*5), (n[0]+px*10, n[1]+py*10), (n[0]-px*10, n[1]-py*10), (k[0]-px*5, k[1]-py*5)]
            o += f'<path d="M{f(q[0])} L{f(q[1])} L{f(q[2])} L{f(q[3])}" fill="{C["leg"]}" stroke-width="1.7"/><path d="M{f(a[0])} L{f(k)}" stroke="{C["leg"]}" stroke-width="9"/>'
        return o
    def shoe(i):
        ax, ay = j["legs"][i][2]; q = p["shoe"][i]; t = p.get("toe", [0, 0])[i]
        d = f"M{ax-4*q:.1f} {ay-3:.1f} h{8*q} q{5*q} 1 {6*q} 7 h{-14*q} z"
        return f'<path d="{d}" fill="{G if ghost else C["shoe"]}"' + (f' stroke="{G}"' if ghost else ' stroke-width="1.6"') + (f' transform="rotate({t*q} {ax:.1f} {ay:.1f})"' if t else "") + '/>'
    def hand(i):
        if ghost: return ""
        (_, el, ha) = j["arms"][i]; o = ""
        if p.get("h", [0, 0])[i]:
            a = math.atan2(ha[1]-el[1], ha[0]-el[0])
            for k in (-.9, -.3, .3, .9):
                e = (ha[0]+9*math.cos(a+k), ha[1]+9*math.sin(a+k))
                o += f'<path d="M{f(ha)} L{f(e)}" stroke-width="4.4"/><path d="M{f(ha)} L{f(e)}" stroke="{C["skin"]}" stroke-width="2"/>'
        return o + f'<circle cx="{ha[0]:.1f}" cy="{ha[1]:.1f}" r="4" fill="{C["skin"]}" stroke-width="1.5"/>'
    sh, hp = j["shoulders"], j["hips"]
    w = 13 if p["side"] else 8
    back = p.get("back", [0] if p["side"] else [])
    torso = f"M{f(sh[0])} L{f(sh[1])} L{f(hp[1])} L{f(hp[0])} Z"
    hx, hy = j["head"]; R = B["headR"]
    behind, front = head_svg(C.get("head", "cap"), hx, hy, R, p["side"], C)
    o = f'<g transform="translate({x:g} {y:g}) scale({s:g})">'
    if ground: o += f'<path d="M8 153 H112" stroke="{G}" stroke-width="2"/>'
    for i in back: o += limb(j["arms"][i], 7, C["top"]) + hand(i)
    o += leg(0) + shoe(0) + leg(1) + shoe(1)
    if not ghost: o += behind
    if ghost: o += f'<path d="{torso}" fill="{G}" stroke="{G}" stroke-width="{w}"/><circle cx="{hx:.1f}" cy="{hy:.1f}" r="{R}" fill="{G}" stroke="{G}"/>'
    else:
        o += f'<path d="{torso}" stroke="{C["ink"]}" stroke-width="{w+3.4}" fill="{C["top"]}"/><path d="{torso}" fill="{C["top"]}" stroke="{C["top"]}" stroke-width="{w}"/>'
        o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{R}" fill="{C["skin"]}" stroke-width="1.7"/>' + front
    for i in (0, 1):
        if i not in back: o += limb(j["arms"][i], 7, C["top"]) + hand(i)
    return o + "</g>"

if __name__ == "__main__":
    bad = {n: [round(v, 1) for v in solve(p)["over"] if v > .5] for n, p in POSES.items()}
    print({n: v for n, v in bad.items() if v} or f"{len(POSES)} poses: every hand and foot target is within reach")
