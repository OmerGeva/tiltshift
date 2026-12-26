"""Japanese American National Museum Pavilion, 1999.

Local axes follow the stone block at the rear, about 15 degrees clockwise of
east. First Street is on the negative Y side, Central Avenue on the positive X
side and the plaza on the negative X side. The glass hall, its trellis and the
First Street galleries all share one circle, centered on C. Walls and heights
follow the 2023 federal lidar. Zero is the median surveyed ground.
"""
from math import cos, hypot, radians, sin

from art import (ashlar, glass, leaf, metal, pavers, rectangle, standing_seam, warm, water)

C = (15.9, 6.85)
HALL, SOUTH, TRELLIS = 37.9, 37.57, 40.15


def on(r, a):
    return (C[0] + r * cos(radians(a)), C[1] + r * sin(radians(a)))


def arc(r, a, b, n):
    return [on(r, a + (b - a) * i / n) for i in range(n + 1)]


A0, A1 = 174.0, 231.7             # glass hall
S0, S1 = 246.3, 318.4             # First Street galleries
# Centerline of the freestanding granite wall, south to north.
SPINE = [(-3.7, -36.7), (-2.65, -35), (-1.5, -33), (-.6, -31), (0, -29), (.5, -26), (.8, -22), (.55, -18.5),
         (.1, -15), (-.7, -12), (-1.7, -9), (-3.05, -6), (-4.8, -3), (-7.1, 0), (-10.05, 4), (-12.9, 7),
         (-15.8, 9), (-19.4, 10.9), (-24.4, 13.1)]
# Garden wall along First Street, west to east.
RED = [(-6, -38.4), (-2, -39), (2, -39.6), (8, -40.1), (14, -40.25), (20, -40.15), (26, -40), (32, -39.35),
       (37, -38.2), (41.5, -36.9)]
# Top and bottom of the plaza steps, north to south.
UPPER = [(-29.3, 34.5), (-30.6, 27), (-30.6, 20), (-30.5, 16), (-30.2, 8), (-29.8, 4), (-29.3, 0), (-28.8, -4),
         (-27.3, -8), (-25.8, -12), (-23.8, -16), (-21.5, -20), (-18.7, -24), (-16.5, -28), (-14.2, -31), (-12.4, -32.7)]
LOWER = [(-31.9, 34.5), (-33.2, 27), (-33.7, 20), (-33.6, 16), (-33.2, 8), (-33, 4), (-32.6, 0), (-31.6, -4),
         (-30.6, -8), (-29.4, -12), (-28.4, -16), (-27.2, -20), (-25.4, -24), (-22, -28.5), (-18.6, -32.2), (-14.9, -34.9)]
GATE = [(-9.45, -23.6), (-6.6, -31.5)]     # blue wall over the old entrance

PLACE = dict(
    name="Japanese American National Museum Pavilion",
    at=[-118.23869971, 34.04963986],
    angle=-14.81,
    group="attraction",
    view=[2, -5, 6, 18.35, 58, 52],
    detail=60,
    replace=[[[-24.6, 13.6], [-22, 10.8], [-21.9, 4], [-20.2, -5], [-16.9, -12], [-10.4, -20.6], [-12.6, -35],
              [-8, -40.8], [2, -39.9], [32, -41], [45.6, -41], [45.6, -29.5], [44.8, -17.5], [41.4, -1.5],
              [35.6, 24.6], [34.7, 34.6], [29.7, 34.6], [29.7, 43.4], [-24.6, 43.4]]],
    lot=dict(ground=[[-35, -20], [-28, -29], [-20, -36.5], [-13, -42], [48.4, -42.3], [48.4, -28.5], [45.8, -18],
                     [36.8, 24.8], [35.8, 47], [-32.5, 47], [-35, 28]], surface="plaza"),
)

GRANITE = ashlar("cdbfa3")
STONE = ashlar("c6b89f")
TAN = "b9ae98"
SAND = ashlar("a9523f")
SANDCAP = "b9614b"
ROOF = "a89f8d"
STEEL = "a9b3b7"
PALE = "c6cbca"
GREY = "7f898e"
TEAL = glass("3f808b")
TEALS = [glass("3f808b"), glass("478a94"), glass("37747f")]
BLUE = glass("4b6675")
DARK = glass("26363d")
LAMP = warm("4d8d95")
ROOM = warm("3a5561")
STEP = "cdb98f"
RISER = "b3a07b"
TERRA = pavers("bb8a77")
SCREEN = metal("98a3a7")


def inset(ring, d):
    """Offset a counterclockwise ring inward with mitred corners."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a, b = (q[0] - p[0], q[1] - p[1]), (r[0] - q[0], r[1] - q[1])
        la, lb = hypot(*a), hypot(*b)
        n, k = (-a[1] / la, a[0] / la), (-b[1] / lb, b[0] / lb)
        s = d / max(.35, 1 + n[0] * k[0] + n[1] * k[1])
        out.append((q[0] + s * (n[0] + k[0]), q[1] + s * (n[1] + k[1])))
    return out


def tray(m, ring, z, roof, top, tint, cap=TAN, t=.45, deck=ROOF):
    """Walls that rise past a flat roof as a parapet."""
    inner = inset(ring, t)
    m.sides(ring, z, ring, top, tint)
    m.sides(ring, top, inner, top, cap)
    m.sides(inner[::-1], roof, inner[::-1], top, cap)
    m.cap(inner, roof, deck)


def ledge(m, r, depth, z, h, a, b, n, tint):
    """A curved shelf seen from above, below and outside."""
    o, i = arc(r + depth, a, b, n), arc(r, a, b, n)
    for p, q, s, t in zip(o, o[1:], i[1:], i):
        m.quad((*p, z), (*q, z), (*q, z + h), (*p, z + h), tint)
        m.quad((*p, z + h), (*q, z + h), (*s, z + h), (*t, z + h), tint)
        if m.detail:
            m.quad((*t, z), (*s, z), (*q, z), (*p, z), tint)
    for p, q, s in ((i[0], o[0], 1), (o[-1], i[-1], 1)):
        m.quad((*p, z), (*q, z), (*q, z + h), (*p, z + h), tint)


def ribbon(m, path, t, z, tops, tint, cap):
    """A thick standing wall on a curved line. Tops gives a height at each point."""
    left, right = [], []
    for i, q in enumerate(path):
        p, r = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
        d = hypot(r[0] - p[0], r[1] - p[1])
        n = (-(r[1] - p[1]) / d * t / 2, (r[0] - p[0]) / d * t / 2)
        left.append((q[0] + n[0], q[1] + n[1]))
        right.append((q[0] - n[0], q[1] - n[1]))
    for i in range(len(path) - 1):
        a, b, c, d = right[i], right[i + 1], left[i + 1], left[i]
        u, v = tops[i], tops[i + 1]
        m.quad((*a, z), (*b, z), (*b, v), (*a, u), tint)
        m.quad((*c, z), (*d, z), (*d, u), (*c, v), tint)
        m.quad((*a, u), (*b, v), (*c, v), (*d, u), cap)
    m.quad((*left[0], z), (*right[0], z), (*right[0], tops[0]), (*left[0], tops[0]), tint)
    m.quad((*right[-1], z), (*left[-1], z), (*left[-1], tops[-1]), (*right[-1], tops[-1]), tint)


def stone_joints(m, w, z0, z1, step, margin=.0, tint="a4977f"):
    if m.detail:
        for i in range(1, int((z1 - z0) / step)):
            w.panel(w.length / 2, z0 + i * step, w.length - 2 * margin, .06, tint, .03)


def hall(m):
    """Two-story glass hall with a cantilevered sunshade."""
    n, levels = 16, [1.5, 2.5, 4.0, 5.6, 7.1, 8.0, 9.5, 11.1]
    line = arc(HALL, A0, A1, n)
    lit = {(1, 0), (1, 1), (2, 1), (4, 1), (5, 0), (5, 1), (5, 2), (8, 1), (8, 2), (9, 1), (9, 2), (11, 0), (11, 1),
           (14, 1), (14, 2), (3, 4), (6, 5), (7, 5), (10, 4), (12, 5), (13, 4), (2, 3), (8, 4)}
    for i, w in enumerate(m.wall(a, b) for a, b in zip(line, line[1:])):
        rows = [(a, b, LAMP if (i, j) in lit else TEALS[(i * 5 + j * 3) % 3])
                for j, (a, b) in enumerate(zip(levels, levels[1:]))]
        if not m.detail:          # join dark panes, keep each lit one
            joined = []
            for a, b, tint in rows:
                if joined and tint != LAMP and joined[-1][2] != LAMP:
                    joined[-1] = (joined[-1][0], b, TEALS[0])
                else:
                    joined.append((a, b, tint if tint == LAMP else TEALS[0]))
            rows = joined
        for a, b, tint in rows:
            w.panel(w.length / 2, a, w.length, b - a, tint, 0)
        if m.detail:
            w.box(0, 1.5, .13, .2, 9.6, STEEL, out=.03, top=False)
        else:
            w.panel(.07, 1.5, .14, 9.6, STEEL, .06)
        if m.detail:
            w.panel(w.length / 2, 2.5, .05, 8.6, STEEL, .03)
        if i in (9, 10):          # the entrance through the curved glass
            w.box(w.length / 2, 4.0, w.length + .1, .5, .16, STEEL, out=.15)
            for s in ((.25, .5, .75) if m.detail else (.5,)):
                w.panel(w.length * s, 1.5, .09, 2.5, PALE, .06)
    for z in levels[1:-1]:
        if m.detail or z in (4.0, 7.1):
            ledge(m, HALL, .16, z - .05, .1, A0, A1, n, STEEL)
    ledge(m, HALL, .3, 11.1, .42, A0, A1, n, PALE)
    # Flat roof behind the glass, up to the granite wall.
    back = [p for p in SPINE if -24 < p[1] < 11.5]
    m.cap(arc(HALL, A0, A1, n) + [(-7.4, -23.7), (.5, -23.7)] + back, 11.38, ROOF)
    # Sunshade: outer fascia, open slats and tapered brackets.
    b0, b1 = 176.3, 233.4
    k = 24 if m.detail else 16
    ledge(m, TRELLIS - .16, .16, 12.3, .38, b0, b1, k, PALE)
    ledge(m, HALL + .2, .16, 12.42, .2, b0, b1, k, PALE)
    for r in ((38.4, 38.75, 39.1, 39.45, 39.78) if m.detail else (38.5, 39.1, 39.65)):
        i, o = arc(r, b0, b1, k), arc(r + (.17 if m.detail else .24), b0, b1, k)
        for p, q, s, t in zip(o, o[1:], i[1:], i):
            m.quad((*p, 12.6), (*q, 12.6), (*s, 12.6), (*t, 12.6), PALE)
            if m.detail:
                m.quad((*t, 12.54), (*s, 12.54), (*q, 12.54), (*p, 12.54), STEEL)
    for i in range(n + 1):
        a = b0 + (b1 - b0) * i / n
        p, q = on(HALL + .12, a), on(TRELLIS - .1, a)
        m.beam((*p, 11.45), (*p, 12.5), .09, STEEL, 4 if m.detail else 3)
        m.beam((*p, 11.55), (*q, 12.36), .1 if m.detail else .12, STEEL, 4 if m.detail else 3, .05)
        if m.detail:
            m.beam((*p, 12.42), (*q, 12.42), .06, STEEL, 4)
    m.light(*on(39.5, 208), 4.2, 7, "ffcf93")


def entrance(m):
    """Blue panel wall, a blank banner frame and the recessed doors below."""
    (a, b) = GATE
    w = m.wall(a, b)
    ring = [a, b, (-1, -31.5), (.2, -26), (.4, -23.6)]
    tray(m, ring, 4.55, 11.05, 11.45, BLUE, PALE, .3)
    m.cap(ring[::-1], 4.55, "858c8e")
    for z in (4.6, 6.1, 7.6, 9.1, 10.5):
        if m.detail or z in (4.6, 7.6):
            w.panel(w.length / 2, z, w.length, .09, STEEL, .05)
    for i in range(1, 6 if m.detail else 1):
        w.panel(w.length * i / 6, 4.6, .07, 6.4, STEEL, .05)
    w.panel(w.length / 2, 11.1, w.length + .1, .35, PALE, .06)
    w.box(3.0, 5.4, 4.3, .2, 4.0, GREY, out=.12)
    w.panel(3.0, 5.52, 4.06, 3.76, "d3d6d4", .235)
    back = m.wall((a[0] + 2.2, a[1] - .1), (b[0] + 2.0, b[1]))
    back.panel(back.length / 2, 1.5, back.length, 3.05, DARK, 0)
    for i in range(4):
        s = .95 + i * 1.25
        back.panel(s, 1.5, 1.12, 2.55, PALE, .05)
        back.panel(s, 1.72, .9, 2.2, ROOM if i in (1, 2) else DARK, .08)
    m.light(-6.5, -27.2, 3.6, 5, "ffcc8f")


def drum(m):
    """Museum store under a round canopy, a red stone base and a glass lantern."""
    n = 32 if m.detail else 14
    x, y = -6.3, -34.7
    m.column(x, y, 0, 6.0, 1.35, metal("8d9598"), n, cap=False)
    m.column(x, y, 1.35, 6.12, .2, PALE, n)
    m.column(x, y, 1.55, 5.85, 2.75, DARK, n, cap=False)
    m.column(x, y, 4.2, 6.25, .55, PALE, n, upper=6.4)
    under = [(x + 6.25 * cos(6.28319 * i / n), y + 6.25 * sin(6.28319 * i / n)) for i in range(n)]
    m.cap(under[::-1], 4.2, GREY)
    bays = 22
    for i in range(9, 20):
        a, b = (6.28319 * (i + k) / bays for k in (0, 1))
        w = m.wall((x + 5.93 * cos(a), y + 5.93 * sin(a)), (x + 5.93 * cos(b), y + 5.93 * sin(b)))
        for j, (z, h) in enumerate(((1.6, .95), (2.6, .75), (3.4, .78))):
            w.panel(w.length / 2, z, w.length - .1, h,
                    ROOM if (i, j) in ((11, 0), (11, 1), (12, 1), (14, 0), (14, 1), (15, 0), (17, 1), (18, 1)) else DARK, 0)
        if m.detail:
            w.box(0, 1.55, .09, .1, 2.65, STEEL, top=False)
            for z in (2.55, 3.35):
                w.panel(w.length / 2, z, w.length, .06, STEEL, .03)
            if i > 11:
                for j in range(5):
                    w.panel(w.length / 2, .3 + j * .19, w.length - .2, .07, "5c6568", .16)
    x, y = -6.05, -34.4
    m.column(x, y, 4.75, 4.08, 2.85, SAND, n, cap=False)
    rim = [(x + r * cos(6.28319 * i / n), y + r * sin(6.28319 * i / n)) for r in (4.08, 3.7) for i in range(n)]
    m.sides(rim[:n], 7.6, rim[n:], 7.6, SANDCAP)
    m.sides(rim[n:][::-1], 7.4, rim[n:][::-1], 7.6, SANDCAP)
    m.cap(rim[n:], 7.4, ROOF)
    # Lantern.
    m.column(x, y, 7.4, 2.8, 3.4, TEAL, n, cap=False)
    m.column(x, y, 7.4, 2.92, .22, PALE, n)
    m.column(x, y, 9.12, 2.92, .12, PALE, n)
    m.column(x, y, 10.75, 2.95, .4, PALE, n, cap=ROOF)
    k = 12
    for i in range(k):
        a, b = (6.28319 * (i + s) / k for s in (0, 1))
        w = m.wall((x + 2.84 * cos(a), y + 2.84 * sin(a)), (x + 2.84 * cos(b), y + 2.84 * sin(b)))
        for j, (z, h) in enumerate(((7.64, 1.46), (9.26, 1.47))):
            w.panel(w.length / 2, z, w.length - .06, h, warm("8fb3b6") if (i, j) in ((5, 0), (6, 0), (7, 1), (9, 0), (4, 1)) else
                    glass("83a9ae"), .05)
        if m.detail:
            w.box(0, 7.4, .08, .14, 3.4, STEEL, out=.05, top=False)
    # Store roof between the granite and red walls.
    m.prism([(-2.5, -39), (1.9, -39.5), (2, -31.5), (-1, -31.5), (-3, -35)], 0, 4.68, SAND, cap=ROOF)


def blocks(m):
    """Main galleries with the taller stone volume at the rear."""
    n = 20
    curve = arc(SOUTH, S0, S1, n)
    west = [p for p in SPINE if -27 < p[1] < 9.5][::-1]
    main = [(-24.4, 20.5), (-14, 20.5), (-14, 8.2)] + west[1:] + curve + [
        (41.45, -1.5), (34.7, -1.5), (34.7, 34.6), (29.7, 34.6), (29.7, 43.4), (-24.4, 43.4)]
    tray(m, main, 0, 12.85, 13.48, STONE)
    # Clad edges read as large stone panels.
    for a, b, z in (((-24.4, 43.4), (-24.4, 20.5), 1.5), ((29.7, 43.4), (-24.4, 43.4), 0), ((44, -18.1), (41.45, -1.5), 0),
                    ((34.7, -1.5), (34.7, 34.6), 7.1)):
        w = m.wall(a, b)
        stone_joints(m, w, z, 13.4, 1.55)
        for i in range(1, int(w.length / 5.2) if m.detail else 0):
            w.panel(i * 5.2, z, .05, 13.3 - z, "a4977f", .032)
    # Two staff windows and the plaza service door on the west end.
    w = m.wall((-24.4, 43.4), (-24.4, 20.5))
    for i, s in enumerate((4, 8.6, 13.2, 17.8)):
        for j, z in enumerate((3.0, 8.4)):
            w.panel(s, z, 2.5, 1.9, GREY, .05)
            w.panel(s, z + .1, 2.3, 1.7, ROOM if (i, j) in ((1, 0), (2, 1)) else DARK, .08)
    # High volume, equipment well and the stepped east end.
    high = [(-3.3, 24.5), (29.7, 24.5), (29.7, 43.42), (-3.3, 43.42)]
    m.sides(high, 12.85, high, 19.1, GRANITE)
    well = [[(-2, 25.7), (6.0, 25.7), (6.0, 33.4), (-2, 33.4)], [(-2, 34.7), (6.0, 34.7), (6.0, 42.3), (-2, 42.3)]]
    deck = inset([(7.2, 24.5), (29.7, 24.5), (29.7, 43.42), (7.2, 43.42)], .4)
    m.cap(high, 19.1, TAN, holes=[h[::-1] for h in well] + [deck[::-1]])
    m.sides(deck[::-1], 18.72, deck[::-1], 19.1, TAN)
    m.cap(deck, 18.72, ROOF)
    for h in well:
        m.sides(h[::-1], 13.05, h[::-1], 19.1, TAN)
        m.cap(h, 13.05, "827b70")
    unit = metal("a7adae")
    for x, y, w_, d in ((3.2, 38.6, 3.0, 5.6), (.3, 29.4, 2.8, 6.4)):
        m.box(x, y, 13.05, w_, d, 2.55, unit, bottom=False)
        for i in range(2):
            m.column(x, y + (i - .5) * d / 2, 15.6, .95, .18, "4d5456", 14 if m.detail else 8)
    for a, b in ((high[0], high[1]), (high[1], high[2]), (high[2], high[3]), (high[3], high[0])):
        w = m.wall(a, b)
        stone_joints(m, w, 13.4, 19.1, 1.45)
    tray(m, [(29.7, 24.5), (33.6, 24.5), (33.6, 34.55), (29.7, 34.55)], 12.85, 16.5, 16.75, GRANITE)
    # Roof lights: one long north monitor and four square boxes.
    x0, x1 = 6.2, 25
    m.quad((x1, 1.35, 12.85), (x0, 1.35, 12.85), (x0, 1.35, 16.75), (x1, 1.35, 16.75), GREY)
    m.quad((x0, 1.05, 16.75), (x1, 1.05, 16.75), (x1, 1.35, 16.75), (x0, 1.35, 16.75), PALE)
    m.quad((x0, -2.4, 13.5), (x1, -2.4, 13.5), (x1, 1.05, 16.75), (x0, 1.05, 16.75), standing_seam("9a9c97"))
    m.quad((x0, -2.4, 12.85), (x1, -2.4, 12.85), (x1, -2.4, 13.5), (x0, -2.4, 13.5), GREY)
    for x, s in ((x0, -1), (x1, 1)):
        p = [(x, -2.4, 12.85), (x, 1.35, 12.85), (x, 1.35, 16.75), (x, 1.05, 16.75), (x, -2.4, 13.5)]
        for i in range(1, 4):
            m.tri(*((p[0], p[i], p[i + 1]) if s > 0 else (p[0], p[i + 1], p[i])), GREY)
    w = m.wall((x1, 1.35), (x0, 1.35))
    for i in range(9):
        w.panel(1.1 + i * 2.08, 13.5, 1.9, 2.8, LAMP if i in (2, 5) else BLUE, .04)
    for x, y in ((11, -16), (20, -16), (30.5, -16), (30.5, -6.8)):
        m.box(x, y, 12.85, 3.4, 3.4, 2.7, TAN, bottom=False, top="cbc6b9")
        m.box(x, y, 15.55, 2.7, 2.7, .07, glass("7b9298"), bottom=False)
    # Lower roofs in the gap behind the granite wall.
    m.prism([(-21, 12.0), (-14, 9.0), (-14, 20.5), (-19.8, 20.5)], 1.5, 11.37, STONE, cap=ROOF)
    m.box(-22.1, 17.3, 6.75, 4.5, 6.3, .33, GREY)
    w = m.wall((-19.95, 20.4), (-20.9, 12.6))
    w.panel(w.length / 2, 1.5, 5.4, 5.0, ROOM, .05)
    for s in (-1.35, 0, 1.35):
        w.panel(w.length / 2 + s, 1.5, .1, 5.0, STEEL, .08)
    w.panel(w.length / 2, 7.4, 5.4, 3.4, BLUE, .05)
    # Loading dock on the service lane.
    m.box(1.8, 44.85, 6.3, 10, 2.9, .6, GREY)
    w = m.wall((29.7, 43.4), (-24.4, 43.4))
    for s in (25.5, 30.3):
        w.panel(s, .1, 3.9, 4.3, metal("8b9192"), .06)
        for i in range(8 if m.detail else 0):
            w.panel(s, .55 + i * .48, 3.9, .05, "6c7375", .08)
    w.panel(18, .1, 1.1, 2.3, GREY, .06)


def galleries(m):
    """Curved First Street front behind perforated steel sunscreens."""
    n = 20
    line = arc(SOUTH, S0, S1, n)
    for i, w in enumerate(m.wall(a, b) for a, b in zip(line, line[1:])):
        c = w.length / 2
        low = i < 15             # the cafe roof covers the east end
        if low:
            for j, (z, h) in enumerate(((1.6, 2.4), (4.1, 2.75))):
                w.panel(c, z, w.length - .12, h, ROOM if (i, j) in ((2, 0), (3, 0), (6, 1), (9, 0), (11, 0), (12, 1)) else BLUE, .05)
        w.panel(c, 7.2, w.length - .12, 5.2, SCREEN, .32)
        if m.detail:
            for k in range(1, 11):
                w.panel(c, 7.2 + k * .47, w.length - .14, .06, "707b80", .345)
            w.panel(c, 1.6, .06, 5.2, STEEL, .08) if low else None
        if m.detail:
            w.box(0, 1.5, .14, .36, 11, STEEL, out=.2, top=False)
        else:
            w.panel(.07, 1.5, .14, 10.9, STEEL, .36)
    ledge(m, SOUTH, .95, 6.95, .16, S0 + .5, S1, n, STEEL)
    ledge(m, SOUTH, 1.1, 12.4, .16, S0 + .5, S1, n, PALE)


def garden(m):
    """Walled stream garden, the cafe corner and the Central Avenue front."""
    n = 14
    floor = RED[2:8] + [(33.5, -27)] + arc(SOUTH, S0, 300, n)[::-1]
    m.cap(floor, 1.05, "b9a98b")
    ribbon(m, RED, .5, 0, [7.62] * len(RED), SAND, SANDCAP)
    # Openings with dark grilles on both faces of the wall.
    for a, b in zip(RED[2:7], RED[3:8]):
        for flip in ((False, True) if m.detail else (False,)):
            w = m.wall(b, a) if flip else m.wall(a, b)
            for s in (.27, .73):
                w.panel(w.length * s, 1.7, 1.75, 3.4, "2f2a28", .3)
                for k in range(1, 5 if m.detail else 1):
                    w.panel(w.length * s - .875 + k * .35, 1.7, .05, 3.4, "75493d", .33)
                w.panel(w.length * s, 1.55, 1.95, .15, SANDCAP, .34) if m.detail else None
    for a, b in zip(RED[:-1], RED[1:]):
        for w in (m.wall(a, b),):
            for z in (5.9, 6.75) if m.detail else ():
                w.panel(w.length / 2, z, w.length, .05, "8d4334", .29)
    # Fountain channel, boulders and planting.
    path = [(5, -35.2), (10, -36.4), (15, -36.9), (20, -36.7), (25, -35.4)]
    for (x, y), (u, v) in zip(path, path[1:]):
        m.quad((x, y - .7, 1.1), (u, v - .7, 1.1), (u, v + .7, 1.1), (x, y + .7, 1.1), water("5f8288"))
    for i in range(18 if m.detail else 0):
        t = i / 17 * 3.99
        k = int(t)
        x, y = (path[k][j] + (path[k + 1][j] - path[k][j]) * (t - k) for j in (0, 1))
        m.ellipsoid(x, y + (1.15 if i % 2 else -1.2), 1.3, .7 + .25 * (i % 3), .55, .45 + .12 * (i % 4), "8f7565", 7, 4, i)
    m.box(29.6, -34.2, 0, 6.6, 6.6, 2.95, "8a7a5c", bottom=False, top="6f8351")
    for x, y, r, z in ((29, -35, 1.3, 2.9), (31.2, -32.8, 1.2, 2.9), (4.2, -38.2, .9, 1), (13, -38.8, .8, 1), (22, -38.6, .9, 1),
                       (17, -33, .7, 1)):
        m.ellipsoid(x, y, z + .4, r, r, .75, leaf("5f7d45"), 9 if m.detail else 6, 5 if m.detail else 3)
    m.beam((8.8, -34.6, 1), (8.7, -34.5, 3.6), .14, "6d5844", 6, .08)
    m.ellipsoid(8.7, -34.5, 4.4, 2.3, 2.2, 1.35, leaf("6b8a4c"), 12 if m.detail else 7, 6 if m.detail else 4)
    # Cafe: red stone walls, glazed corner, thin canopy and slatted shade.
    # The canopy and shade ends follow Central Avenue, which runs askew.
    cafe = [(33.5, -37.9), (41.5, -36.9), (45.2, -36.6), (45.2, -29), (44.2, -18.4)] + \
        [p for p in arc(SOUTH - 1.2, 297, 317, 6)[::-1]] + [(33.5, -27)]
    tray(m, cafe, 0, 5.3, 5.72, SAND, SANDCAP, .3)
    m.prism([(32.6, -41.35), (45.4, -41.35), (45.6, -36.7), (41.5, -37.2), (37, -38.5), (32.6, -39.6)], 3.75, 4.1, GREY,
            cap="a8a294", bottom=True)
    for x in (34, 38, 42, 45):
        m.column(x, -41, 0, .14, 3.75, GREY, 8, cap=False)
    w = m.wall((33.4, -39.35), (41.4, -37.2))
    for i in range(4):
        w.panel(1 + i * 2, .4, 1.85, 3.1, ROOM if i in (1, 2) else DARK, .34)
    w = m.wall((45.2, -36.6), (45.2, -29))
    for i in range(4):
        w.panel(1 + i * 1.85, .4, 1.65, 3.2, ROOM if i in (0, 2) else DARK, .05)
    w = m.wall((45.2, -29), (44.2, -18.4))
    for i in range(4):
        w.panel(1.5 + i * 2.5, 1.3, 1.9, 2.7, ROOM if i == 1 else DARK, .05)
    x0, x1, y0, y1 = 37, 47.5, -34.6, -29.4
    for y in (y0 + .15, y1 - .15):
        m.box((x0 + x1) / 2, y, 7.55, x1 - x0, .3, .4, SAND, top=SANDCAP)
    for i in range(6):
        m.box(x0 + .15 + i * (x1 - x0 - .3) / 5, -32, 7.55, .3, y1 - y0 - .6, .4, SAND, top=SANDCAP)
    for i in range(24 if m.detail else 0):
        x = x0 + .5 + i * .42
        m.box(x, -32, 7.68, .1, y1 - y0 - .6, .14, "8b7a69")
    for x, y in ((x1 - .25, y0 + .25), (x1 - .25, y1 - .25)):
        m.box(x, y, 0, .5, .5, 7.55, SAND, top=False)
    for x, y in ((x0 + .25, y0 + .25), (x0 + .25, y1 - .25)):
        m.box(x, y, 5.3, .4, .4, 2.25, SAND, top=False)
    m.light(43, -39.6, 3.4, 4, "ffcb8c")


def avenue(m):
    """Low glazed bay along Central Avenue, on the skewed street line."""
    a, b = (41.45, -1.5), (35.8, 23.4)
    tray(m, [(34.7, -1.5), a, b, (35.4, 24.9), (34.7, 24.9)], 0, 7.05, 7.3, STONE, TAN, .2)
    w = m.wall(a, b)
    for i in range(10):
        s = w.length * (i + .5) / 10
        for j, (z, h) in enumerate(((.5, 1.05), (1.65, 2.3), (4.1, 1.8))):
            w.panel(s, z, 2.3, h, ROOM if (i, j) in ((1, 1), (2, 1), (5, 0), (5, 1), (8, 1), (6, 2)) else BLUE, .05)
        if m.detail:
            w.panel(s, .5, .06, 5.4, STEEL, .08)
    for z in (1.58, 3.98, 5.92):
        w.box(w.length / 2, z, w.length - .3, .5, .1, STEEL, out=.1)
    w = m.wall((44, -18.1), (41.45, -1.5))
    for i, s in enumerate((3.2, 7.6, 12)):
        w.panel(s, 1.2, 2.6, 4.6, GREY, .05)
        w.panel(s, 1.35, 2.4, 4.3, ROOM if i == 1 else DARK, .09)


def plaza(m):
    """Terrace, seven shallow steps and their long stone benches."""
    k = 7 if m.detail else 4

    def row(i):
        return [(a + (c - a) * i / k, b + (d - b) * i / k) for (a, b), (c, d) in zip(LOWER, UPPER)]

    h = 1.5 / k
    for i in range(k):
        p, q = row(i), row(i + 1)
        for j in range(len(p) - 1):
            m.quad((*p[j], h * i), (*p[j + 1], h * i), (*p[j + 1], h * (i + 1)), (*p[j], h * (i + 1)), RISER)
            m.quad((*p[j], h * (i + 1)), (*p[j + 1], h * (i + 1)), (*q[j + 1], h * (i + 1)), (*q[j], h * (i + 1)), STEP)
        m.quad((*q[0], 0), (*p[0], 0), (*p[0], h * (i + 1)), (*q[0], h * (i + 1)), RISER)
    top = UPPER + [(-7, -33), (-5, -24), (-15, -2), (-19, 11), (-19, 20.6), (-24.4, 20.6), (-24.4, 34.5)]
    m.cap(top, 1.5, TERRA)
    m.quad((-24.4, 34.5, 0), (-29.3, 34.5, 0), (-29.3, 34.5, 1.5), (-24.4, 34.5, 1.5), RISER)
    for j in range(3, 12):
        (a, b), (c, d) = row(k * (4 if j % 2 else 5) / 7)[j:j + 2]
        w = m.wall((a, b), (c, d))
        w.box(w.length / 2, .8, w.length * .86, .62, 1.2, ashlar("bfae8b"))
    if m.detail:
        for j in (12, 13, 14):
            p, q = LOWER[j], UPPER[j]
            m.beam((*p, 1.0), (*q, 2.45), .035, STEEL, 5)
            for x, y, z in ((*p, 1.0), (*q, 2.45)):
                m.beam((x, y, z - 1), (x, y, z), .035, STEEL, 5)
        for j in range(3, 11):   # pale bands in the terracotta terrace
            (a, b), (c, d) = UPPER[j], on(HALL + .5, 176 + (j - 3) * 6.6)
            w = m.wall((a, b), (c, d))
            m.quad(w.pt(.2, 1.52, -.15), w.pt(.2, 1.52, .15), w.pt(w.length, 1.52, .15), w.pt(w.length, 1.52, -.15), STEP)
    m.beam((-26, 17.5, 1.5), (-26, 17.5, 4.6), .18, "6b5743", 6, .1)
    for x, y, z, r in ((-26, 17.5, 6.8, 3.3), (-27.8, 16.4, 6.0, 2.2), (-24.8, 15.8, 6.2, 2.0)):
        m.ellipsoid(x, y, z, r, r, 2.1 if r > 3 else 1.5, leaf("55743f"), 12 if m.detail else 7, 6 if m.detail else 4)


def build(m):
    hall(m)
    ribbon(m, SPINE, .95, 0, [13.3 + (y + 36.7) / 49.8 * 2.3 for _, y in SPINE], GRANITE, TAN)
    if m.detail:
        for a, b in zip(SPINE[-3:], SPINE[-2:]):
            for w in (m.wall(a, b), m.wall(b, a)):
                for i in range(1, 10):
                    w.panel(w.length / 2, i * 1.45, w.length, .06, "9f927a", .5)
    entrance(m)
    drum(m)
    blocks(m)
    galleries(m)
    garden(m)
    avenue(m)
    plaza(m)
