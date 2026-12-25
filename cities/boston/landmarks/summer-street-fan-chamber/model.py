"""Dewey Square Tunnel fan chamber at 17 South Street.

A windowless brick shaft. Five bays face the lawn and three open cells make
the roof. Local +X follows the long wall, so the south face runs west to east.
"""
from art import ashlar, brick, rectangle

L, D, H = 18.90, 5.81, 27.81
PLACE = dict(name="Summer Street Fan Chamber", group="civic",
             at=[-71.05736837, 42.35280938], angle=19.54,
             view=[0, 0, 12, 19.3, 58, 15], detail=52,
             replace=[[(-L/2, -D/2), (L/2, -D/2), (L/2, D/2), (-L/2, D/2)]])

RED = brick("ba6b4c")
BROWN = brick("865c4b")
STONE = "d8cdbd"
BASE = ashlar("b9b7b0")
COPING = "d9d2c4"
SLATE = "3d4a54"
JOINT = "2c363f"
SHAFT = "4b4744"
FLOOR = "24252a"

FOOT = 2.9            # top of the granite base
PANEL = 7.2, 14.6     # dark stone field on the south face
TOP = H-.22           # underside of the coping
COURSE = 1.52         # spacing of the shadow lines in the brick


def face(w, a, b, z, top, paint, out=0):
    w.model.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), paint)


def strip(w, s, width, z):
    """Stone fin with a front and two returns. Its ends meet other stone."""
    a, b, out = s-width/2, s+width/2, .13
    face(w, a, b, z, TOP, STONE, out)
    for p, q in (((a, 0), (a, out)), ((b, out), (b, 0))):
        w.model.quad(w.pt(p[0], z, p[1]), w.pt(q[0], z, q[1]),
                     w.pt(q[0], TOP, q[1]), w.pt(p[0], TOP, p[1]), STONE)


def courses(w, a, b, paint, skip=None):
    n = int((TOP-FOOT)/COURSE)
    for i in range(1, n+1):
        z = FOOT+i*COURSE
        if z < TOP-.4 and not (skip and skip[0]-.1 < z < skip[1]+.1):
            w.panel((a+b)/2, z, b-a, .075, paint, .025)


def south(w):
    bay = L/5
    lo, hi = PANEL
    left, right = bay, 4*bay
    face(w, 0, left, FOOT, TOP, RED)
    face(w, left, right, FOOT, lo, RED)
    face(w, left, right, hi, TOP, RED)
    face(w, left, right, lo, hi, SLATE)
    face(w, right, L, FOOT, TOP, BROWN)
    for i in (1, 2, 3):
        strip(w, i*bay, .26, hi)
    strip(w, right, .52, FOOT)
    if w.model.detail:
        courses(w, 0, left, "96523c")
        courses(w, left, right, "96523c", PANEL)
        courses(w, right, L, "6d4a3d")
        for i in range(1, 8):
            w.panel(left+(right-left)*i/8, lo, .08, hi-lo, JOINT, .05)
        for i in range(1, 5):
            w.panel((left+right)/2, lo+(hi-lo)*i/5, right-left, .08, JOINT, .07)


def west(w):
    # The wall runs north to south, and the stone fins divide it in three.
    face(w, 0, D, FOOT, TOP, RED)
    for i in (1, 2):
        strip(w, D*i/3, .26, FOOT)
    if w.model.detail:
        courses(w, 0, D, "96523c")


def plain(w):
    face(w, 0, w.length, FOOT, TOP, BROWN)
    if w.model.detail:
        courses(w, 0, w.length, "6d4a3d")


def roof(m):
    """Coping around three open cells. The depth is illustrative."""
    rim, web, deep = .42, .36, 5.5
    lip = .07
    outer = rectangle(0, 0, L+2*lip, D+2*lip)
    wide = (L-2*rim-2*web)/3
    cells = [rectangle((i-1)*(wide+web), 0, wide, D-2*rim) for i in range(3)]
    m.sides(outer, TOP, outer, H, COPING)
    m.cap(outer, H, COPING, [c[::-1] for c in cells])
    for c in cells:
        m.sides(c[::-1], H-deep, c[::-1], H, SHAFT)
        m.cap(c, H-deep, FLOOR)


def build(m):
    base = rectangle(0, 0, L+.12, D+.12)
    m.sides(base, -.8, base, FOOT, BASE)
    m.cap(base, FOOT, STONE)
    s, e, n, w = m.walls(rectangle(0, 0, L, D))
    south(s)
    plain(e)
    plain(n)
    west(w)
    roof(m)
    if m.detail:
        # Low areaway curb beside the west end, seen in the overhead photo.
        x, y = -L/2-1.2, -D/2+.75
        m.box(x, y-.65, -.4, 2.1, .18, .85, STONE, bottom=False)
        m.box(x, y+.65, -.4, 2.1, .18, .85, STONE, bottom=False)
        m.box(x-1.05, y, -.4, .18, 1.48, .85, STONE, bottom=False)
