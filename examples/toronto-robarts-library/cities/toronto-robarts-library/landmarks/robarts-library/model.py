"""Robarts Library, Toronto. One 120-degree side of the stack tower is drawn three times.

Local axes follow the west wall. The origin is the centre of the triangle.
"""
from math import cos, pi, sin

from art import curtain, glass, pavers, standing_seam, warm

STONE = "c9bea8"
PALE = "d6ccb9"
SHADE = "ab9f8c"
RIB = "8a8273"
BAND = "bdb3a0"
ROOF = "9d9488"
PLANT = standing_seam("a3a5a1")
DARK = glass("33353a")
PANE = glass("465058")
LAMP = warm("d8b77c")
METAL = "65676a"
WHITE = "d5d7d5"
FRAME = "8c9da3"


def at(points):
    """City survey points, moved to the centre of the triangle."""
    return [(x + 2.4, y + 4.6) for x, y in points]


FISHER = at([(9.3, -60.1), (9.3, -68.3), (16.7, -72.3), (21.4, -72.5), (27.3, -69.1),
             (41, -61.1), (42.9, -57.1), (42.9, -48.9), (35.8, -44.9), (33.5, -45.9),
             (31.9, -43.7), (27.7, -46), (24.3, -44.2), (20.6, -44.9), (16.6, -46.6),
             (14.6, -49.6), (14.6, -53.8), (10.5, -56.1)])
BISSELL = at([(17.7, 38.8), (24.5, 34.9), (33.5, 40), (44.2, 33.8), (49.7, 37),
              (49.8, 48), (52.3, 49.4), (52.3, 52.6), (49.8, 54), (49.8, 60.6),
              (27.6, 73.6), (21.8, 70.4), (19.4, 71.8), (16.6, 70.2), (16.6, 67.3),
              (7.1, 61.8), (7.1, 55.4), (17.8, 49.2)])
COMMON = at([(-61.5, -21.4), (-61.2, -38.9), (-59.6, -41.4), (-49.4, -44.2), (-43.8, -40.8),
             (-43.7, 23.9), (-59.2, 28.1), (-60.9, 20.4), (-61.5, 14)])
COMMON_ROOF = at([(-57.6, -20), (-54.6, -37.4), (-52.6, -41), (-48.6, -42), (-43.8, -39.8),
                  (-43.7, 23.9), (-58.6, 27.7), (-59.4, 20.2), (-58.8, 12)])
LOT = [(-61, -39), (-49, -42.5), (-31, -52), (10, -66), (19, -69.6), (32, -67),
       (46, -58), (47, -44), (58, -2), (58, 1), (56.5, 58), (53.5, 67), (30, 80), (18, 77),
       (7, 69), (-32, 52), (-58, 34.5), (-60.5, 25)]

PLACE = dict(
    name="Robarts Library",
    at=[-79.39951256, 43.6644542],
    angle=16.3,
    group="attraction",
    view=[2, -4, 25, 17.6, 62, -38],
    replace=[
        [(-29, -50), (-33, -34), (-37, -20), (-37, 20), (-33, 34), (-29, 50), (15, 34),
         (32, 25), (57, 1), (57, -1), (32, -25), (15, -34)],
        FISHER, BISSELL, COMMON,
    ],
    lot=dict(ground=LOT, surface="plaza"),
)


class Side:
    """t runs along one wall, d is the distance out from the centre."""

    def __init__(self, m, k):
        self.m, self.k = m, k
        a = pi + k * 2 * pi / 3
        self.c, self.s = cos(a), sin(a)

    def p(self, t, d, *z):
        return (d * self.c - t * self.s, d * self.s + t * self.c, *z)

    def strip(self, path, z, top, tint):
        for (a, b), (c, d) in zip(path, path[1:]):
            self.m.quad(self.p(a, b, z), self.p(c, d, z), self.p(c, d, top),
                        self.p(a, b, top), tint)

    def lean(self, low, z, high, top, tint):
        for a, b, c, d in zip(low, low[1:], high[1:], high):
            self.m.quad(self.p(*a, z), self.p(*b, z), self.p(*c, top), self.p(*d, top), tint)

    def lid(self, path, z, tint):
        self.m.cap([self.p(*q) for q in path], z, tint)

    def pane(self, t, d, w, z, h, tint):
        self.strip([(t - w / 2, d), (t + w / 2, d)], z, z + h, tint)

    def pier(self, t, w, back, front, z, top, tint=STONE):
        self.strip([(t - w / 2, back), (t - w / 2, front), (t + w / 2, front),
                    (t + w / 2, back)], z, top, tint)


def ring(sides, near, far):
    """Tower outline with stepped sides and three blunt corners."""
    return [s.p(t, d) for s in sides for t, d in
            [(-42.5, near), (-33.7, near), (-33.7, far), (33.7, far), (33.7, near), (42.5, near)]]


def occupied(*key):
    n = 17
    for v in key:
        n = (n * 31 + v * 13 + 7) % 1009
    return n % 10


def bay(s, t, low, number):
    """Ribbed stack bay with a projecting spine, slit windows and lower oriels."""
    m = s.m
    wings = [[(t - 6.1, 30), (t - 5.8, 30.5), (t - 2.1, 31.25), (t - 2.1, 30.5)],
             [(t + 2.1, 30.5), (t + 2.1, 31.25), (t + 5.8, 30.5), (t + 6.1, 30)]]
    spine = [(t - 1.25, 30.5), (t - 1.25, 31.9), (t + 1.25, 31.9), (t + 1.25, 30.5)]
    for path, z, top in [(w, low + 2.5, 55.2) for w in wings] + [(spine, low, 56)]:
        s.strip(path, z, top - .9, RIB)
        s.strip(path, top - .9, top, PALE)
        s.lid(path, top, PALE)
        s.strip(path, z - 5.4, z, PALE)
        foot = [(a, 30) for a, _ in path]
        s.lean(foot, z - 7.4, path, z - 5.4, SHADE)
        if m.detail:
            face = path[1:3]
            for i in range(1, 7):
                y = z + (top - z) * i / 7
                s.strip([(a, d + .05) for a, d in face], y, y + .38, BAND)
    s.pane(t, 31.95, 1.5, low - 4.7, 3.7, LAMP if occupied(s.k, number, 1) < 4 else PANE)
    for i in range(7):
        for side in (-1, 1):
            if occupied(s.k, number, i, side + 1) < 4:
                s.pane(t + side * 1.68, 30.56, .55, low + 3.4 + i * 4, 1.9, LAMP)
    if m.detail:
        for side in (-1, 1):
            a, b = t + side * 3 - .55, t + side * 3 + .55
            d = lambda q: 31.25 - (abs(q - t) - 2.1) * .203 + .06
            s.strip([(a, d(a)), (b, d(b))], low - 2, low + 1.4, PANE)


def corner(s, side):
    """The narrower bay beside each prow."""
    m, t = s.m, side * 38.1
    path = [(t - 3.1, 28.6), (t - 2.4, 30.3), (t + 2.4, 30.3), (t + 3.1, 28.6)]
    s.strip(path, 31, 53.6, RIB)
    s.strip(path, 53.6, 54.6, PALE)
    s.lid(path, 54.6, PALE)
    s.strip(path, 26.4, 31, PALE)
    s.lean([(a, 28.6) for a, _ in path], 22.6, path, 26.4, SHADE)
    s.pane(t + side * .4, 30.36, 1.6, 27.5, 2.6, LAMP if occupied(s.k, side + 3) < 5 else PANE)
    if m.detail:
        for i in range(1, 5):
            s.strip([(a, d + .05) for a, d in path[1:3]], 31 + i * 4.6, 31.9 + i * 4.6, BAND)
        s.strip([(t - .14, 30.38), (t + .14, 30.38)], 31, 53.6, DARK)


def prow(m, s, n):
    """Pointed corner over an open two-legged base."""
    a, b = s.p(43.2, 29.05), n.p(-43.2, 29.05)
    tip = s.p(50.32, 29.05)
    for side, wall in ((1, s), (-1, n)):
        def q(t, z, d=29.05):
            return wall.p(side * t, d, z)

        def face(t0, t1, z0, z1, tint, d=29.05, z2=None):
            pts = [q(t0, z0, d), q(t1, z0 if z2 is None else z2, d), q(t1, z1, d), q(t0, z1, d)]
            m.quad(*(pts if side == 1 else pts[::-1]), tint)
        face(43.2, 48.7, 35, 53.7, RIB)
        face(43.2, 50.32, 53.7, 54.7, PALE)
        face(48.7, 50.32, 35, 53.7, DARK)
        face(43.2, 50.32, 28.4, 35, PALE, z2=34.9)
        for i in range(5):
            z = 35 + i * 3.75
            if occupied(s.k, i, 8) < 6:
                face(49, 50.1, z + .9, z + 2.7, LAMP, 29.12)
            if m.detail:
                face(43.2, 48.7, z + 3.1, z + 3.75, BAND, 29.11)
                face(48.7, 50.32, z + 3.3, z + 3.6, SHADE, 29.14)
    m.tri((*a, 28.4), (*b, 28.4), (*tip, 34.9), SHADE)
    # Tall reading room glass between the two corner legs.
    legs = m.wall(s.p(42.5, 28.6), n.p(-42.5, 28.6))
    mid = legs.length / 2
    for x in (.55, legs.length - .55):
        legs.box(x, 3.8, 1.1, 1.2, 25, STONE)
    legs.box(mid, 21.2, legs.length, 1, 1.1, STONE)
    for j, (z, h) in enumerate(((5, 8), (16, 4.6), (23, 4.6))):
        for side in (-1, 1):
            if occupied(s.k, j, side + 4) < 4:
                legs.panel(mid + side * 1.1, z, 1.9, h, LAMP, .06)
        if m.detail:
            legs.panel(mid, z, .18, h, SHADE, .1)
            legs.panel(mid, z + h * .5, 4.6, .16, SHADE, .1)
    m.cap([a, tip, b], 54.7, STONE)


def shaft(s, t):
    plan = [(-1.7, 30), (-.6, 32.1), (-3.15, 36.7), (3.15, 36.7), (.6, 32.1), (1.7, 30)]
    tops = [60.2, 60.2, 61.8, 61.8, 60.2, 60.2]
    pts = [s.p(t + a, d) for a, d in plan]
    m = s.m
    for i in range(5):
        a, b = pts[i], pts[i + 1]
        m.quad((*a, 0), (*b, 0), (*b, tops[i + 1]), (*a, tops[i]), PALE if i == 2 else STONE)
    top = [(*p, z) for p, z in zip(pts, tops)]
    m.quad(top[1], top[2], top[3], top[4], PALE)
    m.quad(top[0], top[1], top[4], top[5], PALE)
    if m.detail:
        for i in range(1, 20):
            s.pane(t, 36.75, 6.3, i * 3, .1, SHADE)


def tower(m):
    sides = [Side(m, k) for k in range(3)]
    core = ring(sides, 28.6, 30)
    m.prism(core, 0, 57, DARK, cap=False)
    # Base and the two broad horizontal beams below the stacks.
    for z, top in ((0, 3.8), (13.7, 15.3)):
        m.prism(ring(sides, 29.7, 31.1), z, top, STONE, cap=PALE)
    outer, inner = ring(sides, 29.4, 31.4), ring(sides, 28.6, 30.6)
    m.prism(outer, 56.7, 59.6, STONE, cap=False)
    m.cap(outer, 59.6, PALE, [inner[::-1]])
    m.sides(inner[::-1], 58.6, inner[::-1], 59.6, SHADE)
    m.cap(inner, 58.6, ROOF)
    for i, s in enumerate(sides):
        for j, (t, low) in enumerate([(-25.4, 25), (-7.6, 27), (7.6, 27), (25.4, 25)]):
            bay(s, t, low, j)
        for t, w in ((0, 1.7), (-32.4, 2.4), (32.4, 2.4)):
            s.pier(t, w, 30, 31.3, 3.8, 56.7)
        for t in (-42, -34.4, 34.4, 42):
            s.pier(t, 1.1, 28.6, 29.5, 3.8, 56.7)
        for side in (-1, 1):
            corner(s, side)
            shaft(s, side * 16.7)
            for t in (3.9, 7.6, 11.3, 21.7, 25.4, 29.1):
                s.pier(side * t, 1.8, 30, 31, 3.8, 21.5 if t in (3.9, 11.3, 21.7, 29.1) else 18)
            s.pier(side * 38.1, 2, 28.6, 29.6, 3.8, 24)
            for n, t in enumerate((2, 5.75, 9.45, 13.4, 19.8, 23.55, 27.25, 30.6, 36, 40.2)):
                d = 30.08 if t < 34 else 28.68
                for f, z in enumerate((5, 9.4, 16.2)):
                    if occupied(i, n, f, side + 2) < 3:
                        s.pane(side * t, d, 1.5, z, 3.6 if f < 2 else 4.2, LAMP)
                if m.detail:
                    s.pane(side * t, d + .06, 1.8, 9, .3, SHADE)
        prow(m, s, sides[(i + 1) % 3])
    # Linked roof terrace and its three long hexagonal plant rooms.
    terrace, rooms = [], []
    for k in range(3):
        a = k * 2 * pi / 3
        rot = lambda x, y: (x * cos(a) - y * sin(a), x * sin(a) + y * cos(a))
        terrace += [rot(17.9, -11.4), rot(18, 11.3)]
        rooms.append([rot(*q) for q in [(12.2, -8.1), (17.9, -11.4), (24.9, -7.4),
                                        (24.9, 7.3), (17.9, 11.3), (12.2, 8.1)]])
    m.prism(terrace, 58.6, 62.2, STONE, cap=ROOF)
    for r in rooms:
        z = [67.2, 67.2, 65, 65, 67.2, 67.2]
        for i in range(6):
            j = (i + 1) % 6
            m.quad((*r[i], 58.6), (*r[j], 58.6), (*r[j], z[j]), (*r[i], z[i]), "aeb0ab")
        up = [(*p, q) for p, q in zip(r, z)]
        m.quad(up[0], up[1], up[4], up[5], PLANT)
        m.quad(up[1], up[2], up[3], up[4], PLANT)
    for s in sides:
        for t in (-37, -40):
            x, y = s.p(t, 25.5)
            m.box(x, y, 58.6, 2.4, 1.8, 1.5, "c7c9c5", s.k * 2 * pi / 3, bottom=False)
        if m.detail:
            m.beam(s.p(44.5, 26, 58.6), s.p(44.5, 26, 62.4), .08, "8c9293", 4)


def inset(points, k):
    x = sum(p[0] for p in points) / len(points)
    y = sum(p[1] for p in points) / len(points)
    return [(x + (a - x) * k, y + (b - y) * k) for a, b in points]


def lip(m, points, z, h, tint=PALE, roof=ROOF):
    inner = inset(points, .955)
    m.cap(points, z + h, tint, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], z + h, SHADE)
    m.cap(inner, z, roof)


def fisher(m):
    """Rare book library, a blind drum below a cantilevered reading floor."""
    base = inset(FISHER, .86)
    m.prism(base, 0, 13.6, STONE, cap=False)
    m.sides(base, 13.6, FISHER, 16.2, SHADE)
    m.prism(FISHER, 16.2, 17.6, PALE, cap=False)
    m.prism(inset(FISHER, .985), 17.6, 21.8, RIB, cap=False)
    m.prism(FISHER, 21.8, 23.5, PALE, cap=False)
    lip(m, FISHER, 22.8, .7)
    for j, w in enumerate(m.walls(inset(FISHER, .985))):
        n = int(w.length / 2.1)
        for i in range(n):
            lit = occupied(j, i, 5) < 3
            if lit or m.detail:
                w.panel((i + .5) * w.length / n, 17.9, .65, 3.6, LAMP if lit else DARK)
    m.prism(at([(20, -57), (25, -60), (30, -57), (30, -52), (25, -49.5), (20, -52)]),
            22.8, 25.6, STONE, cap=ROOF)
    # The decorative turret widens above its slender stem.
    stem = at([(28, -67), (31, -68.7), (34, -66.8), (34, -63), (31, -61.4), (28, -63)])
    head = at([(25.3, -67.4), (29.4, -69.4), (34.2, -66.7), (34.1, -62.3), (30.6, -60.6),
               (25.3, -63.6)])
    m.prism(stem, 0, 30, STONE, cap=False)
    m.sides(stem, 30, head, 32.5, SHADE)
    z = [39.2, 39.2, 37.4, 36.2, 36.2, 38]
    for i in range(6):
        j = (i + 1) % 6
        m.quad((*head[i], 32.5), (*head[j], 32.5), (*head[j], z[j]), (*head[i], z[i]), PALE)
    peak = [(*p, h) for p, h in zip(head, z)]
    for i in range(1, 5):
        m.tri(peak[0], peak[i], peak[i + 1], STONE)


def bissell(m):
    """Information faculty wing with deep window bays and an open top gallery."""
    body = inset(BISSELL, .965)
    m.prism(body, 0, 26, STONE, cap=False)
    m.prism(BISSELL, 0, 3, SHADE, cap=PALE)
    m.prism(BISSELL, 25.6, 27.6, PALE, cap=False)
    lip(m, BISSELL, 26.8, .8)
    for j, w in enumerate(m.walls(body)):
        if w.length < 5:
            continue
        n = max(1, round(w.length / 4.3))
        for i in range(n):
            x = (i + .5) * w.length / n
            w.panel(x, 22.7, w.length / n - .7, 2.5, DARK)
            w.panel(x, 4, 1.8, 4.6, LAMP if occupied(j, i, 3) < 4 else DARK)
            w.box(x, 9.6, 2.8, 1.3, 9.2, PALE, .3)
            w.panel(x, 11, 1.5, 6.4, LAMP if occupied(j, i, 7) < 3 else DARK, 1)
            if m.detail:
                w.panel(x, 19.6, 1.9, 1.9, LAMP if occupied(j, i, 9) < 3 else DARK)
                w.panel(x, 6.2, 1.8, .25, SHADE, .08)
    m.prism(at([(17.7, 38.8), (24.5, 34.9), (34.6, 40.7), (34.6, 45.5), (22, 52.9), (17.8, 50.5)]),
            26.8, 31.2, STONE, cap=ROOF)
    for r in ([(16.6, 67.3), (19.5, 65.8), (21.8, 67.3), (21.8, 70.4), (19.4, 71.8), (16.6, 70.2)],
              [(47, 49.4), (49.8, 48), (52.3, 49.4), (52.3, 52.6), (49.8, 54), (47, 52.6)]):
        m.prism(at(r), 3, 29.4, PALE, cap=STONE)


def links(m):
    """Covered terraces hold the two wings to the tower."""
    south = at([(1.9, -36.4), (16.6, -45.3), (19.6, -43.6), (19.6, -26.1)])
    north = at([(2.6, 27.8), (22.5, 16.2), (22.5, 22.5), (27.9, 25.6), (28, 36.9),
                (24.5, 34.9), (17.7, 38.8), (8, 37.2)])
    for j, r in enumerate((south, north)):
        m.prism(inset(r, .9), 0, 11, DARK, cap=False)
        m.prism(r, 0, 3.8, STONE, cap=PALE)
        m.prism(r, 11, 12.4, PALE, cap=False)
        m.prism(inset(r, .98), 12.4, 15.6, PANE, cap=False)
        m.prism(r, 15.6, 17, STONE, cap=ROOF)
        for i, w in enumerate(m.walls(inset(r, .98))):
            n = int(w.length / 2.4)
            for q in range(n):
                if occupied(j, i, q) < 4:
                    w.panel((q + .5) * w.length / n, 12.6, 1.7, 2.7, LAMP)
    x, y = 16.4, -31.5
    m.box(x, y, 17, 3, 12, 1.4, "c9cac5", .5, bottom=False)
    m.box(17, 31, 17, 3, 11, 1.2, "c9cac5", -.02, bottom=False)


def common(m):
    """The folded glass study wing of 2022, west of the tower."""
    glassy = curtain("8fb0b8")
    foot = [(x + 1.6, y) for x, y in COMMON[:2]] + [(x + .8, y + 1.7) for x, y in COMMON[2:3]]
    foot += COMMON[3:6] + [(x + 1.4, y - .3) for x, y in COMMON[6:]]
    m.prism(foot, 0, 5, glass("4d5e64"), cap=False)
    m.sides(foot, 5, COMMON, 5.05, WHITE)
    m.sides(COMMON, 5.05, COMMON, 5.7, WHITE)
    n = len(COMMON)
    for i in range(n):
        j = (i + 1) % n
        a, b, c, d = COMMON[i], COMMON[j], COMMON_ROOF[j], COMMON_ROOF[i]
        solid = i in (3, 4)
        span = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5
        m.quad((*a, 5.7), (*b, 5.7), (*c, 27.3), (*d, 27.3), METAL if solid else glassy)
        if solid:
            wall = m.wall(a, b)
            wall.panel(span / 2, 0, span, 5.7, METAL, .04)
            continue
        size = 2.9 if m.detail else 9
        mix = lambda p, q, f, u: tuple(v + (w - v) * u for v, w in zip((*p, 5.7), (*q, 27.3)))
        out = ((b[1] - a[1]) / span * .07, (a[0] - b[0]) / span * .07)
        push = lambda p: (p[0] + out[0], p[1] + out[1], p[2])
        for f in range(1, 5):
            u = f / 5
            lo, hi = u - .012, u + .012
            m.quad(push(mix(a, d, 0, lo)), push(mix(b, c, 0, lo)), push(mix(b, c, 0, hi)),
                   push(mix(a, d, 0, hi)), FRAME)
        if m.detail:
            count = max(1, round(span / size))
            for q in range(count + 1):
                f = q / count
                e0, e1 = max(0, f - .05 / span), min(1, f + .05 / span)
                pt = lambda p, r, e: tuple(v + (w - v) * e for v, w in zip(p, r))
                m.quad(push((*pt(a, b, e0), 5.7)), push((*pt(a, b, e1), 5.7)),
                       push((*pt(d, c, e1), 27.3)), push((*pt(d, c, e0), 27.3)), FRAME)
    m.prism(COMMON_ROOF, 27.3, 28.2, WHITE, cap=False)
    lip(m, COMMON_ROOF, 27.6, .6, WHITE, "c9cbc8")
    for r in ([(-54.4, 4), (-45, 4), (-45, 21.5), (-55.6, 21.5), (-56, 8)],
              [(-51.6, -36.6), (-45, -36.6), (-45, -8.6), (-51, -8.6), (-54.6, -12), (-54.6, -24)]):
        m.prism(at(r), 27.6, 28.05, "b7bab8", cap="6f8a4a")
    for y, w, z, top in ((-2, 2.8, 5, 24), (20.6, 6.2, 0, 17)):
        m.box(-36.3, y + 4.6, z, 10.2, w, top - z, METAL, top="8a8c8b")
    m.box(-34.3, -25.2, 0, 6.2, 15, 9, SHADE, top=ROOF)
    if m.detail:
        for dy in (-2.1, 0, 2.1):
            m.box(-34.3, -25.2 + dy, 9, 1.5, 1.4, 1.5, "bfc1bd", bottom=False)
    for x, y in ((-54, -42), (-58, -20), (-58, 5)):
        m.light(x, y, 4.4, 6, "ffd6a0")


def grounds(m):
    m.cap(LOT, .04, pavers("bcb6aa"))
    lawns = [[(27, -27.5), (44, -36.5), (52, -9), (47, -7)],
             [(33, 26), (52, 13), (54, 35), (47, 38.5), (37, 40)],
             [(-30, 47), (-6, 36), (2, 42), (4, 58), (-6, 60)],
             [(-27, -50), (-1, -44), (9, -53), (8, -62)]]
    for r in lawns:
        m.cap(r, .09, "7f9c5a")
    for x, y, h in ((40, -26, 9), (46, -18, 11), (47, 24, 12), (49, 32, 10), (-18, 46, 13),
                    (-9, 50, 14), (-1, 55, 12), (-14, -51, 12), (-4, -53, 10), (5, -57, 9)):
        m.tree(x, y, 0, h, "maple")
    for x, y in ((36, -38), (43, -14), (43, 14), (31, 34), (-24, -47)):
        m.light(x, y, 3.6, 6, "ffd09a", True)


def build(m):
    grounds(m)
    tower(m)
    links(m)
    fisher(m)
    bissell(m)
    common(m)
