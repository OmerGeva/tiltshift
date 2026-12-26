"""House of Tan Teng Niah, 37 Kerbau Road. The front is on the negative Y side.

A narrow arm with a covered walkway stands in front of a wider body. The plan
is a T, and one line of painted eaves boards runs around it.
"""

from math import cos, hypot, pi, sin
from art import clay, glass, pavers, warm

OUTLINE = [(-4.24, -12.6), (4.24, -12.6), (4.24, -2.96), (6.83, -2.96),
           (6.83, 12.6), (-7.24, 12.6), (-7.24, -2.96), (-4.24, -2.96)]

PLACE = dict(
    name="House of Tan Teng Niah",
    at=[103.850952532, 1.307075832],
    angle=144.24,
    group="attraction",
    view=[0, 0, 4.6, 20.62, 68, 190],
    detail=75,
    replace=[OUTLINE],
    lot=dict(ground=[-8.3, -13.7, 7.9, 13.6], surface="plaza"),
)

EAVE, SLOPE = 8.1, 0.5
FLOOR, TOP = 4.2, 7.95          # upper floor and wall top
INSET = 1.0                     # eaves overhang
TILE = clay("b5573f")
RIDGE = "9c4835"
DARK = "4b3a37"
CREAM = "f0e3d0"
GOLD = "e9b63c"
OCHRE = "d08a3c"
RED = "c5312d"
TEAL = "2f8f85"
GREEN = "8fc93a"
BLUE = "3a78b8"
ORANGE = "dc7a3a"
JADE = "2d8276"
BOARDS = ("d9534a", "efc044", "4d9fc4", "f1dcc0", "3f9a7c", "e28aa0")
# Frame, upper louvers, lower panels, lunette
SHUTTERS = [("c8455a", "e0697a", "c9a5d6", "e8b23a"),
            ("e6bd3f", "f0d264", "4aa58f", "2f8f85"),
            ("3f86c0", "5fa6d6", "d9606f", "efc044"),
            ("3f9a7c", "e9c04a", "6fa9d8", "d9534a"),
            ("d8703a", "4fa7a0", "e79aae", "4d9fc4")]


def flip(p):
    return p[::-1]


def shutters(m, w, s, z, width, height, k, light=False, frame=None):
    """An arched opening with a pair of louvered shutters and a carved fanlight."""
    trim, louver, panel, fan = SHUTTERS[k % len(SHUTTERS)]
    steps = 10 if m.detail else 5
    w.arch(s, z - 0.1, width + 0.34, height + 0.27, frame or trim, 0.05, steps)
    w.arch(s, z, width, height, fan, 0.10, steps)
    spring = height - width / 2
    low = spring * 0.44
    w.panel(s, z, width, low, panel, 0.15)
    w.panel(s, z + low, width, spring - low, warm(louver) if light else louver, 0.15)
    if not m.detail:
        return
    for side in (-1, 1):
        c = s + side * width / 4
        leaf = width / 2 - 0.16
        w.panel(c, z + 0.12, leaf, low - 0.24, "ead0dc" if k % 2 else "f3dcc4", 0.18)
        w.panel(c, z + 0.3, leaf * 0.4, low - 0.6, "c99a45", 0.205)
        for i in range(6):
            y = z + low + 0.12 + (spring - low - 0.2) * i / 6
            w.panel(c, y, leaf, 0.075, "5a4450", 0.18)
    w.panel(s, z, 0.055, spring, trim, 0.21)
    w.panel(s, z + low - 0.04, width, 0.08, trim, 0.21)
    w.panel(s, z + spring - 0.04, width, 0.09, trim, 0.21)
    for i in range(1, 6):
        a = pi * i / 6
        r = width * 0.44
        c = z + spring
        m.beam(w.pt(s + 0.16 * cos(a), c + 0.16 * sin(a), 0.12),
               w.pt(s + r * cos(a), c + r * sin(a), 0.12), 0.024, "7d4b33", 3)


def pilaster(m, w, s, z, h, width, base, studs):
    """A slim painted pier with small round studs, base and capital."""
    if not m.detail:
        w.panel(s, z, width, h, base, 0.2)
    else:
        w.box(s, z, width, 0.24, h, base, 0.08)
        w.box(s, z, width + 0.1, 0.32, 0.26, studs, 0.08)
        w.box(s, z + h - 0.3, width + 0.1, 0.32, 0.3, "e9d3b0", 0.08)
        w.box(s, z + h - 0.36, width + 0.04, 0.29, 0.07, RED, 0.08)
        w.panel(s, z + 0.4, width * 0.55, h - 0.85, studs, 0.215)
        for i in range(9):
            y = z + 0.55 + (h - 1.2) * i / 8
            for d in (-0.075, 0.075):
                w.box(s + d, y, 0.055, 0.07, 0.055, DARK, 0.24)


def corner(m, x, y, k):
    """A broad striped pier at an outer corner of the upper floor."""
    tint = ("d9606f", "4aa58f")[k % 2]
    m.box(x, y, FLOOR, 0.62, 0.62, TOP - FLOOR, tint, top=False)
    m.box(x, y, TOP - 0.62, 0.8, 0.8, 0.4, "c98566")
    m.box(x, y, FLOOR, 0.74, 0.74, 0.3, "5fa6d6")
    if m.detail:
        for i, stripe in enumerate(("f3d9a4", "5fa6d6", "f1c95a", "4aa58f")):
            d = -0.21 + i * 0.14
            for j in (-1, 1):
                m.box(x + d, y + j * 0.31, FLOOR + 0.3, 0.06, 0.05, TOP - FLOOR - 0.92, stripe)
                m.box(x + j * 0.31, y + d, FLOOR + 0.3, 0.05, 0.06, TOP - FLOOR - 0.92, stripe)
        m.box(x, y, TOP - 0.72, 0.72, 0.72, 0.09, GOLD)
        m.box(x, y, TOP - 0.22, 0.7, 0.7, 0.08, "e28aa0")


def bands(m, w):
    """String course over the ground floor and a small painted cornice."""
    if not m.detail:
        w.panel(w.length / 2, FLOOR - 0.12, w.length, 0.2, ORANGE, 0.19)
        w.panel(w.length / 2, TOP - 0.24, w.length, 0.18, "eec65a", 0.17)
    else:
        w.box(w.length / 2, FLOOR - 0.12, w.length, 0.26, 0.2, ORANGE, 0.06)
        w.box(w.length / 2, TOP - 0.24, w.length, 0.24, 0.18, "eec65a", 0.05)
        w.box(w.length / 2, FLOOR + 0.08, w.length, 0.18, 0.07, "5fa6d6", 0.05)
        n = int(w.length / 0.42)
        for i in range(n):
            w.box((i + 0.5) * w.length / n, TOP - 0.36, 0.17, 0.13, 0.11,
                  BOARDS[i % 6], 0.06)


def canopy(m, w, s, width, z, reach, tint=JADE):
    """A pent roof of glazed bamboo tiles."""
    a, b = s - width / 2, s + width / 2
    m.quad(w.pt(a, z, reach), w.pt(b, z, reach), w.pt(b, z + 0.5, 0.05),
           w.pt(a, z + 0.5, 0.05), tint)
    m.quad(w.pt(b, z - 0.05, reach), w.pt(a, z - 0.05, reach), w.pt(a, z - 0.05, 0),
           w.pt(b, z - 0.05, 0), "8d5a3b")
    for q in (a, b):
        face = [w.pt(q, z - 0.05, reach), w.pt(q, z + 0.5, 0.05), w.pt(q, z - 0.05, 0.0)]
        m.tri(*(face if q == a else flip(face)), "d88f8a")
    w.panel(s, z - 0.12, width, 0.16, "a2573a", reach + 0.01)
    if m.detail:
        n = max(4, round(width / 0.36))
        for i in range(n + 1):
            q = a + width * i / n
            m.beam(w.pt(q, z + 0.05, reach), w.pt(q, z + 0.55, 0.05), 0.065, "3b9a8b", 4)
            w.box(q, z - 0.02, 0.15, 0.06, 0.15, "256b62", reach + 0.03)


def roof(m):
    e = EAVE
    r = e + 4.24 * SLOPE
    b = e + 3.54 * SLOPE
    slopes = [
        [(-4.24, -12.6, e), (4.24, -12.6, e), (0, -8.36, r)],
        [(4.24, -12.6, e), (4.24, -2.96, e), (0, 1.28, r), (0, -8.36, r)],
        [(-4.24, -2.96, e), (-4.24, -12.6, e), (0, -8.36, r), (0, 1.28, r)],
        [(4.24, -2.96, e), (6.83, -2.96, e), (2.59, 1.28, r), (0, 1.28, r)],
        [(-7.24, -2.96, e), (-4.24, -2.96, e), (0, 1.28, r), (-3, 1.28, r)],
        [(6.83, -2.96, e), (6.83, 5.52, e), (2.59, 1.28, r)],
        [(-7.24, 5.52, e), (-7.24, -2.96, e), (-3, 1.28, r)],
        [(6.83, 5.52, e), (-7.24, 5.52, e), (-3, 1.28, r), (2.59, 1.28, r)],
        [(-7.24, 5.52, e), (6.83, 5.52, e), (3.29, 9.06, b), (-3.7, 9.06, b)],
        [(6.83, 12.6, e), (-7.24, 12.6, e), (-3.7, 9.06, b), (3.29, 9.06, b)],
        [(6.83, 5.52, e), (6.83, 12.6, e), (3.29, 9.06, b)],
        [(-7.24, 12.6, e), (-7.24, 5.52, e), (-3.7, 9.06, b)],
    ]
    for face in slopes:
        if len(face) == 3:
            m.tri(*face, TILE)
        else:
            m.quad(*face, TILE)
        if m.detail:
            tiles(m, face)
    m.cap(OUTLINE, e - 0.13, DARK)
    for face in ([(-4.24, -12.6), (4.24, -12.6), (4.24, -2.96), (-4.24, -2.96)],
                 [(-7.24, -2.96), (6.83, -2.96), (6.83, 12.6), (-7.24, 12.6)]):
        m.quad(*[(x, y, e - 0.16) for x, y in flip(face)], DARK)
    ridges = [((0, -8.36, r), (0, 1.28, r)), ((-3, 1.28, r), (2.59, 1.28, r)),
              ((-3.7, 9.06, b), (3.29, 9.06, b))]
    hips = [((-4.24, -12.6, e), (0, -8.36, r)), ((4.24, -12.6, e), (0, -8.36, r)),
            ((6.83, -2.96, e), (2.59, 1.28, r)), ((-7.24, -2.96, e), (-3, 1.28, r)),
            ((6.83, 5.52, e), (2.59, 1.28, r)), ((-7.24, 5.52, e), (-3, 1.28, r)),
            ((6.83, 5.52, e), (3.29, 9.06, b)), ((-7.24, 5.52, e), (-3.7, 9.06, b)),
            ((6.83, 12.6, e), (3.29, 9.06, b)), ((-7.24, 12.6, e), (-3.7, 9.06, b))]
    for p, q in ridges + hips:
        m.beam(p, q, 0.13, RIDGE, 5 if m.detail else 4)
    # Painted, pointed boards below the tile edge.
    step = 0.34 if m.detail else 1.36
    k = 0
    for w in m.walls(OUTLINE):
        w.box(w.length / 2, e - 0.14, w.length, 0.1, 0.17, RIDGE, 0.0)
        n = max(1, round(w.length / step))
        d = w.length / n
        for i in range(n):
            s = (i + 0.5) * d
            tint = BOARDS[k % 6]
            k += 1
            w.panel(s, e - 0.6, d, 0.47, tint, 0.03)
            if m.detail:
                m.tri(w.pt(s - d / 2, e - 0.6, 0.03), w.pt(s, e - 0.74, 0.03),
                      w.pt(s + d / 2, e - 0.6, 0.03), tint)
        m.quad(w.pt(w.length, e - 0.6, 0.0), w.pt(0, e - 0.6, 0.0),
               w.pt(0, e - 0.13, 0.0), w.pt(w.length, e - 0.13, 0.0), "8d5a3b")


def tiles(m, face):
    """Raised rows of half-round tiles, running up from the eaves."""
    (ax, ay, az), (bx, by, _) = face[:2]
    length = hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / length, (by - ay) / length
    def local(p):
        dx, dy = p[0] - ax, p[1] - ay
        return dx * ux + dy * uy, -dx * uy + dy * ux
    pts = [local(p) for p in face]
    n = int(length / 0.62)
    for i in range(1, n):
        s = length * i / n
        reach = 0
        for (s1, t1), (s2, t2) in zip(pts, pts[1:] + pts[:1]):
            if abs(s2 - s1) > 1e-6 and min(s1, s2) <= s <= max(s1, s2):
                reach = max(reach, t1 + (t2 - t1) * (s - s1) / (s2 - s1))
        strips(m, ax, ay, az, ux, uy, s, reach)


def strips(m, ax, ay, az, ux, uy, s, reach):
    if reach < 0.3:
        return
    def p(q, t, up):
        return (ax + ux * q - uy * t, ay + uy * q + ux * t, az + t * SLOPE + up)
    d = 0.09
    m.quad(p(s - d, 0, 0.01), p(s, 0, 0.09), p(s, reach, 0.09), p(s - d, reach, 0.01), TILE)
    m.quad(p(s, 0, 0.09), p(s + d, 0, 0.01), p(s + d, reach, 0.01), p(s, reach, 0.09), TILE)


def door(m, w, s, z, width, height):
    w.panel(s, z, width + 0.36, height + 0.18, GOLD, 0.05)
    w.panel(s, z, width, height, OCHRE, 0.10)
    if m.detail:
        w.panel(s, z, 0.05, height, "7a4a24", 0.14)
        for c in (s - width / 4, s + width / 4):
            for y, h in ((0.12, 0.34), (0.5, 0.14), (0.68, 0.27)):
                w.panel(c, z + y * height, width / 2 - 0.2, h * height, "e0a45a", 0.13)


def front(m):
    """Covered walkway below three tall arched windows."""
    x, y, back = 3.24, -11.6, -9.2
    m.box(0, (y + back) / 2, 0, 2 * x, back - y, 0.22, "a4553d")
    recess = m.wall((-x, back), (x, back))
    recess.panel(x, 0.22, 2 * x, FLOOR - 0.42, RED, 0)
    door(m, recess, x, 0.22, 1.25, 2.75)
    for s in (1.25, 2 * x - 1.25):
        recess.panel(s, 1.15, 1.35, 1.85, GOLD, 0.05)
        recess.panel(s, 1.23, 1.15, 1.69, OCHRE, 0.10)
        # Blank scroll plaque
        recess.panel(s, 3.2, 1.2, 0.45, "e8dcc0", 0.06)
        recess.panel(s, 3.27, 0.5, 0.31, "3b3230", 0.10)
        if m.detail:
            recess.panel(s, 1.23, 0.05, 1.69, "7a4a24", 0.14)
    recess.panel(x, 3.2, 1.3, 0.42, GOLD, 0.06)
    recess.panel(x, 3.26, 1.16, 0.3, "3b3230", 0.10)
    m.quad((x, y, FLOOR - 0.2), (-x, y, FLOOR - 0.2), (-x, back, FLOOR - 0.2),
           (x, back, FLOOR - 0.2), "9a6038")
    for s in (-1, 1):
        cx, cy = s * (x - 0.3), y + 0.3
        m.box(cx, cy, 0, 0.78, 0.78, 0.3, "45445f")
        m.box(cx, cy, 0.3, 0.72, 0.72, 0.16, GOLD)
        m.box(cx, cy, 0.46, 0.68, 0.68, 0.14, "b06a8a")
        m.box(cx, cy, 0.6, 0.6, 0.6, FLOOR - 0.8, TEAL, top=False)
        m.quad((cx - 0.3, y - 0.02, 0.6), (cx + 0.3, y - 0.02, 0.6),
               (cx + 0.3, y - 0.02, 3.4), (cx - 0.3, y - 0.02, 3.4), GOLD)
    w = m.wall((-x, y), (x, y))
    w.box(x, 3.4, 2 * x - 1.2, 0.3, 0.6, "b97035", -0.17)   # blank lintel panel
    m.quad(w.pt(0, FLOOR, 0), w.pt(2 * x, FLOOR, 0), w.pt(2 * x, TOP + 0.05, 0),
           w.pt(0, TOP + 0.05, 0), TEAL)
    bands(m, w)
    canopy(m, w, x, 2 * x + 0.3, 3.95, 0.85)
    for i, s in enumerate((-1.72, 0, 1.72)):
        shutters(m, w, x + s, 4.62, 1.1, 2.86, i, light=i == 1)
    for i, s in enumerate((-2.62, -0.86, 0.86, 2.62)):
        pilaster(m, w, x + s, 4.45, 2.35, 0.32, ("e6bd3f", "d9606f", "5fa6d6", "efc044")[i],
                 ("3f9a7c", "4aa58f", "d9606f", "3f86c0")[i])
    m.light(0, -10.4, 3.6, 4.2, "ffc78a")


def flank(m, w, right):
    """Long side of the front arm. The first bay opens into the walkway."""
    n = w.length
    ground = GREEN if right else "3aa7b0"
    w.panel(n / 2, 0, n, FLOOR, ground, 0)
    w.panel(n / 2, FLOOR, n, TOP + 0.05 - FLOOR, CREAM, 0)
    w.panel(n / 2, 0, n, 0.3, "7a6a72", 0.04)
    bands(m, w)
    first = 1.6 if right else n - 1.6
    w.arch(first, 0.1, 1.65, 3.1, RED, 0.06, 10 if m.detail else 6)
    w.arch(first, 0.1, 1.25, 2.8, OCHRE, 0.11, 10 if m.detail else 6)
    if m.detail:
        w.panel(first, 0.1, 0.05, 2.15, "7a4a24", 0.15)
    for i in range(4):
        s = 1.4 + i * (n - 2.6) / 3
        shutters(m, w, s, 4.62, 1.06, 2.72, i + right, light=i == (2 if right else 1),
                 frame="c9764a")


def wing(m, w, right):
    """The part of the body that steps out beside the arm."""
    n, c = w.length, w.length / 2 + (-0.12 if right else 0.12)
    w.panel(n / 2, 0, n, FLOOR, "e6b532", 0)
    w.panel(n / 2, FLOOR, n, TOP + 0.05 - FLOOR, BLUE if right else "d9a22f", 0)
    bands(m, w)
    shutters(m, w, c, 4.75, 1.02, 2.62, 2 if right else 0, light=right)
    for d in (-0.82, 0.82):
        pilaster(m, w, c + d, 4.55, 2.3, 0.26, "d9534a" if right else "4aa58f", GOLD)
    canopy(m, w, c, 1.95, 3.75, 0.7, "b5443c")
    w.panel(c, 0.1, 1.5, 2.95, "2f7d5b", 0.05)
    w.panel(c, 0.2, 1.2, 2.3, warm("c89a62") if right else glass("4b4a50"), 0.10)
    w.panel(c, 2.6, 1.2, 0.36, "e9dcc0", 0.10)
    if m.detail:
        w.panel(c, 0.2, 0.06, 2.3, "2f7d5b", 0.14)


def side(m, w, right):
    """A row of painted bays along the body."""
    n = w.length
    w.panel(n / 2, 0, n, FLOOR, "e0a93a" if right else "3f9a7c", 0)
    w.panel(n / 2, FLOOR, n, TOP + 0.05 - FLOOR, "e8c266", 0)
    w.panel(n / 2, 0, n, 0.35, "45445f", 0.04)
    bands(m, w)
    lit = (1, 4) if right else (0, 3)
    for i in range(6):
        s = 1.35 + i * (n - 2.7) / 5
        shutters(m, w, s, 4.62, 1.06, 2.72, i * 2 + right, light=i in lit)
        if i < 5:
            q = s + (n - 2.7) / 10
            w.panel(q, 0.35, 0.42, FLOOR - 0.55, BOARDS[(i + 2) % 6], 0.06)
            pilaster(m, w, q, 4.45, 2.5, 0.34, BOARDS[i], BOARDS[(i + 3) % 6])
        if i in (1, 4):
            w.panel(s, 0.1, 1.3, 2.75, "8d4a3a", 0.05)
            w.panel(s, 0.1, 1.06, 2.55, OCHRE, 0.10)
            if m.detail:
                w.panel(s, 0.1, 0.05, 2.55, "7a4a24", 0.14)
        else:
            w.panel(s, 1.3, 1.16, 1.5, ORANGE, 0.05)
            w.panel(s, 1.4, 0.94, 1.3, "4d9fc4" if i % 2 else glass("4a5662"), 0.10)
            if m.detail:
                w.panel(s, 1.4, 0.05, 1.3, CREAM, 0.14)
                w.panel(s, 2.0, 0.94, 0.05, CREAM, 0.14)


def rear(m, w):
    n = w.length
    w.panel(n / 2, 0, n, FLOOR, "3f9a7c", 0)
    w.panel(n / 2, FLOOR, n, TOP + 0.05 - FLOOR, CREAM, 0)
    bands(m, w)
    for i in range(4):
        s = 1.6 + i * (n - 3.2) / 3
        shutters(m, w, s, 4.62, 1.06, 2.72, i + 1, light=i == 2, frame="c9764a")
        if i in (0, 3):
            w.panel(s, 1.3, 1.16, 1.5, ORANGE, 0.05)
            w.panel(s, 1.4, 0.94, 1.3, glass("4a5662"), 0.10)
        else:
            w.panel(s, 0.1, 1.3, 2.75, "8d4a3a", 0.05)
            w.panel(s, 0.1, 1.06, 2.55, OCHRE, 0.10)


def build(m):
    m.box(-0.2, -0.05, 0, 16.2, 27.3, 0.09, pavers("b3aaa0"), bottom=False)
    front(m)
    x, y = 3.24, -11.6
    step, left, right, back = -1.96, -6.24, 5.83, 11.6
    flank(m, m.wall((x, y), (x, step)), True)
    flank(m, m.wall((-x, step), (-x, y)), False)
    # Inner faces of the walkway's end walls
    for s in (-1, 1):
        face = [(s * (x - 0.05), y + 0.6, 0.22), (s * (x - 0.05), -9.2, 0.22),
                (s * (x - 0.05), -9.2, FLOOR - 0.2), (s * (x - 0.05), y + 0.6, FLOOR - 0.2)]
        m.quad(*(face if s < 0 else flip(face)), RED)
    wing(m, m.wall((x, step), (right, step)), True)
    wing(m, m.wall((left, step), (-x, step)), False)
    side(m, m.wall((right, step), (right, back)), True)
    side(m, m.wall((left, back), (left, step)), False)
    rear(m, m.wall((right, back), (left, back)))
    for i, p in enumerate([(-x + 0.22, y + 0.22), (x - 0.22, y + 0.22),
                           (right - 0.22, step + 0.22), (left + 0.22, step + 0.22),
                           (right - 0.22, back - 0.22), (left + 0.22, back - 0.22)]):
        corner(m, *p, i)
    roof(m)
    m.light(4.55, -3.0, 3.3, 3.2, "ffc27c")
    for px, py, h in ((5.75, -5.2, 12.6), (6.45, -7.6, 13.6), (-6.0, -4.9, 11.6)):
        m.tree(px, py, 0.05, h, "palm")
    if m.detail:
        for px, py in ((4.35, -4.6), (4.4, -6.2), (-4.4, -6.6)):
            m.column(px, py, 0.09, 0.2, 0.42, "b5603f", 8, 0.28)
            m.dome(px, py, 0.5, 0.38, 0.62, "4f8245", 7, 3)
