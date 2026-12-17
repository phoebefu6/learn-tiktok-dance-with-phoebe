"""The frame lab's dancer for page figures: same poses and arm span as assets/dl-live.js. L(...) works like pagelib.D."""
from build_rig import BONES
from pagelib import D
from dl_reference import pose, ready, finish, ARMS
def out(size):
    r, y, _, _ = ARMS[size]
    return pose([60, 88], [[60 - r, y], [60 + r, y]], [-1, 1])
OUT_S, OUT_M, OUT_F = out("small"), out("medium"), out("full")
def L(p, *a, **k):
    old = dict(BONES); BONES.update(upper=26.5, fore=25.25)
    s = D(p, *a, **k); BONES.update(old)
    return s
