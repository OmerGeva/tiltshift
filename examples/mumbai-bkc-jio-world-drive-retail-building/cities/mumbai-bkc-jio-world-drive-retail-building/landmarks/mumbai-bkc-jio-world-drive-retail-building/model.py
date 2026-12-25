"""Jio World Drive, a long mall with faceted pale cladding and a rooftop drive-in.

+X runs along North Avenue towards the forecourt, +Y faces the avenue. The
eastern block follows one Open Buildings record. The western wing's length,
its width and every height are estimates.
"""

from math import cos, hypot, pi, sin, sqrt

from art import ashlar, curtain, glass, metal, setts, warm

PLACE = dict(
    name="Jio World Drive",
    at=[72.85118669, 19.05374956],
    angle=29.3,
    view=[-52, 4, 10, 18.1, 58, 205],
    replace=[[
        (-165, -2), (-44.2, -2), (-44.2, -13.1), (-33.7, -13.1), (-33.7, -28.7),
        (-28.6, -28.7), (-28.6, -38.7), (31.3, -38.7), (31.3, -24.1), (41.9, -24.1),
        (41.9, -3.2), (37.9, -3.2), (37.9, 36.6), (-28.6, 36.6), (-28.6, 29.9), (-165, 29.9),
    ]],
    lot=dict(
        surface="plaza",
        ground=[
            (-165.3, -2.3), (-45.4, -2.3), (-45.4, -14.3), (-34.9, -14.3), (-34.9, -29.9),
            (-29.8, -29.9), (-29.8, -39.9), (34, -39.9), (34, -25.3), (43.1, -25.3),
            (43.1, 38), (-30, 38), (-30, 33.4), (-168.5, 33.4),
            (-168.5, 11), (-165.3, 11),
        ],
    ),
)

PALE = metal("cdd2d5")
LIGHT = metal("eceeee")
SHADE = metal("a9b1b7")
MIXED = metal("d2d6d8")
CONCRETE = "c9c8c4"
STONE = ashlar("c9a67c")
CORTEN = metal("7c4327")
BRONZE = metal("75583b")
DARK = metal("33383d")
TEAL = glass("2f6b6c")
TIMBER = "b9824f"
BAND = curtain("4b7f7e")

LOW, SKIN = 9.0, 12.0  # podium head, underside of the faceted skin
TOP, WING_TOP = 24.5, 23.5
DECK, WING_DECK = 22.6, 22.0
CELL = 2.0  # side of one rhombus


def rounded(points, steps):
    """A ring from (x, y, radius) corners."""
    ring = []
    for i, (x, y, r) in enumerate(points):
        if not r:
            ring.append((x, y))
            continue
        ends = []
        for px, py, _ in (points[i - 1], points[(i + 1) % len(points)]):
            d = hypot(px - x, py - y)
            ends.append((x + (px - x) * r / d, y + (py - y) * r / d))
        (ax, ay), (bx, by) = ends
        for k in range(steps + 1):
            t = k / steps * pi / 2
            # Square corners, so an arc is a blend of its two tangent points.
            u, v = 1 - sin(t), 1 - cos(t)
            ring.append((x + (ax - x) * u + (bx - x) * v, y + (ay - y) * u + (by - y) * v))
    return ring


def east(d=0, steps=4):
    return rounded([
        (-28.6 + d, -38.7 + d, 0), (31.3 - d, -38.7 + d, 8), (31.3 - d, -24.1 + d, 0),
        (37.9 - d, -24.1 + d, 0), (37.9 - d, 36.6 - d, 4), (-28.6 + d, 36.6 - d, 2),
        (-28.6 + d, -13.1 - d, 0), (-33.7 + d, -13.1 - d, 0), (-33.7 + d, -28.7 + d, 0),
        (-28.6 + d, -28.7 + d, 0),
    ], steps)


def west(d=0, steps=4):
    return rounded([
        (-165 + d, -2 + d, 2), (-44.2 + d, -2 + d, 0), (-44.2 + d, -13.1 + d, 0),
        (-28.6, -13.1 + d, 0), (-28.6, 29.9 - d, 0), (-165 + d, 29.9 - d, 8),
    ], steps)


class Path:
    """A facade unrolled into distance s and height z. Outside is on the right."""

    def __init__(self, points):
        self.legs, self.length = [], 0
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            n = hypot(bx - ax, by - ay)
            if n > .001:
                self.legs.append((self.length, n, ax, ay, (bx - ax) / n, (by - ay) / n))
                self.length += n

    def at(self, s, z, out):
        s = min(max(s, 0), self.length)
        for start, n, x, y, c, k in self.legs:
            if s <= start + n + 1e-6:
                break
        t = s - start
        return x + t * c + out * k, y + t * k - out * c, z

    def cuts(self, a, b):
        return [a] + [q[0] for q in self.legs if a + .01 < q[0] < b - .01] + [b]

    def strip(self, m, a, b, z, top, tint, out):
        s = self.cuts(a, b)
        for u, v in zip(s, s[1:]):
            m.quad(self.at(u, z, out), self.at(v, z, out), self.at(v, top, out), self.at(u, top, out), tint)


def skin(m, path, z0, z1, openings, screens):
    """Tumbling-block cladding. The wall itself shows as the third tone."""
    for a, b, z, top in screens:
        path.strip(m, a, b, z, top, TEAL, .08)
    for a, b, z, top in openings:  # crisp panes in front of the facets
        path.strip(m, a - .25, b + .25, z - .25, top + .25, SHADE, .2)
        path.strip(m, a, b, z, top, TEAL, .26)
    wide = CELL * sqrt(3)
    if not m.detail:
        # Coarse facets keep the texture without the cost of each rhombus.
        n = round(path.length / 7)
        for i in range(n):
            s = (i + .5) * path.length / n
            z = z0 + (z1 - z0) * (.3 if i % 2 else .72)
            if any(a - 3 < s < b + 3 and lo - 2.5 < z < hi + 2.5 for a, b, lo, hi in openings + screens):
                continue
            m.quad(*[path.at(s + u, z + v, .16) for u, v in ((-3, 0), (0, -2.2), (3, 0), (0, 2.2))],
                   LIGHT if i % 2 else SHADE)
        return
    for row in range(int((z1 - z0) / (1.5 * CELL)) + 2):
        for col in range(int(path.length / wide) + 2):
            cx, cz = (col + .5 * (row % 2)) * wide, z0 + row * 1.5 * CELL
            v = [(cx + CELL * cos(pi / 6 + k * pi / 3), cz + CELL * sin(pi / 6 + k * pi / 3)) for k in range(6)]
            c = (cx, cz)
            for kind, points in enumerate(((c, v[0], v[1], v[2]), (c, v[4], v[5], v[0]), (c, v[2], v[3], v[4]))):
                s = sum(p[0] for p in points) / 4
                z = sum(p[1] for p in points) / 4
                if not (.4 < s < path.length - .4 and z0 + .3 < z < z1 - .3):
                    continue
                if any(a < s < b and lo < z < hi for a, b, lo, hi in openings):
                    continue
                screen = any(a < s < b and lo < z < hi for a, b, lo, hi in screens)
                if kind == 2 and not screen or screen and kind == 1:
                    continue
                tint = MIXED if screen else LIGHT if kind == 0 else SHADE
                if kind == 1 and (col * 5 + row * 3) % 4 == 0:
                    tint = MIXED
                m.quad(*[path.at(p, min(max(q, z0), z1), .14) for p, q in points], tint)


def shell(m, ring, z, top, deck, floor):
    """Cladding wall, underside, roof deck and the inside of the parapet."""
    m.prism(ring, z, top, PALE, cap=False, bottom=True)
    m.cap(ring, deck, floor)
    for (ax, ay), (bx, by) in zip(ring, ring[1:] + ring[:1]):
        m.quad((bx, by, deck), (ax, ay, deck), (ax, ay, top), (bx, by, top), PALE)


def shops(m, x0, x1, y, front, seed):
    """Bays along the avenue. Occupied windows match at both levels of detail."""
    n = round((x1 - x0) / 8.6)
    w = (x1 - x0) / n
    for i in range(n):
        x = x0 + (i + .5) * w
        kind = (i * 3 + seed) % 5
        tint = (STONE, DARK, STONE, CORTEN, CONCRETE)[kind]
        m.box(x, y - 1.2, 0, w - .5, 3 + front, LOW, tint, bottom=False)
        face = y + .3 + front / 2
        if kind in (0, 2):
            for j in range(3):
                pane = warm("d7ab72") if (i * 5 + j * 2 + seed) % 7 == 0 else glass("35494d")
                wx = x + (j - 1) * w * .28
                m.box(wx, face, 5.7, 1.35, .16, 2.1, pane)
        shop = warm("caa371") if (i + seed) % 3 == 1 else glass("3d5a5c")
        m.box(x, face, .3, w * .66, .16, 3.9, shop)
        if m.detail:
            m.box(x, face + .55, 4.45, w * .74, 1.3, .16, DARK)
            if kind in (1, 4):
                m.box(x, face, 5.6, w * .66, .14, 2.2, metal("565d61"))
            for q in (-1, 1):
                m.box(x + q * w * .12, face + .1, .3, .1, .1, 3.9, DARK)


def forecourt(m):
    """East front: weathered-steel corner, glazed entrance, dark shop, sign tower."""
    m.box(30.2, 28.4, 0, 17, 17.4, LOW, CORTEN, bottom=False)
    for i in range(4):
        y = 22 + i * 4.1
        lit = i in (0, 2)
        m.box(38.72, y, 5.6, .14, 2.1, 2.3, metal("c4bdb2"))
        m.box(38.82, y, 5.8, .14, 1.6, 1.9, warm("e0b67d") if lit else glass("40504f"))
    m.box(38.75, 29.5, .3, .16, 8.5, 3.8, warm("d8ad76"))
    for i in range(4):
        x = 25 + i * 3.6
        m.box(x, 37.15, 5.6, 1.7, .16, 2.1, warm("e0b67d") if i == 3 else glass("40504f"))
    m.box(34, 37.15, .3, 6, .16, 3.8, warm("d8ad76"))
    # Entrance hall, two floors of clear teal glazing under the skin.
    m.box(36.6, 14, 0, 1.4, 11, SKIN, BAND, bottom=False)
    m.box(39.6, 14, 4.5, 6.4, 11.4, .35, metal("a9bab8"))
    m.box(37.35, 14, .1, .12, 7, 3.6, warm("e2bd8a"))
    m.box(36.4, 2.6, 0, 2.6, 11.4, LOW, DARK, bottom=False)
    m.box(37.78, 2.6, .5, .14, 9, 5.6, glass("2f7770"))
    if m.detail:
        for i in range(8):
            m.box(37.4, 8.8 + i * 1.5, .1, .16, .13, SKIN - .2, metal("8fa3a1"))
        for y in (9, 19):
            m.column(42.2, y, 0, .14, 4.5, metal("9aa5a5"), 8)
        for z in (3, 6):
            m.box(38.7, 28.4, z, .08, 17.3, .07, "60331e")
    # Sign tower. The signs are blank panels.
    m.box(34.4, -13.4, 0, 15, 17.6, SKIN, STONE, bottom=False)
    m.box(34.6, -12.2, SKIN, 14, 15.4, 18.6, CONCRETE)
    for i in range(3):
        z = 14.2 + i * 3.7
        m.box(41.66, -8.6, z, .2, 6.2, 1.8, BRONZE)
        if m.detail:
            for k in range(6):
                m.box(41.8, -11.2 + k * 1.05, z + .1, .1, .12, 1.6, "4a3826")
            for k in range(1, 4):
                m.box(41.8, -8.6, z + k * .45, .1, 6, .08, "4a3826")
        size = (4.8, 3.8) if i == 2 else (4.6, 1.9)
        m.box(41.75, -15.9, z, .45, *size, metal("565a5c"))
    if m.detail:
        for z in range(14, 30, 2):
            m.box(34.6, -12.2, z, 14.06, 15.46, .05, "b3b2ae", top=False, bottom=False)
        for y in (-6.2, -5.6):
            m.beam((39, y + 1.76, 24.6), (39, y + 1.76, 30), .12, metal("90979a"), 6)
    # Vehicle entry beneath the curved south-east corner.
    m.box(30.75, -30.2, .1, .6, 8.4, 5, "202427")
    m.box(32, -30.2, 5.6, 3.6, 10.5, .45, metal("d8dad8"))


def corner_store(m, steps):
    """Tall glazed store at the west end beneath a broad timber canopy."""
    path = rounded([(-120, 28.9, 0), (-164, 28.9, 8), (-164, 13, 0), (-120, 13, 0)], steps)
    m.prism(path, 0, 8.2, glass("4d6b6a"), cap=False)
    # Lit rooms sit behind part of the glazing, never the full frontage.
    for x in (-153, -145.5, -130.5):
        m.box(x, 28.92, .35, 4.6, .14, 6.9, warm("d3a56c"))
    m.box(-164.02, 16.5, .35, .14, 4.4, 6.9, warm("d3a56c"))
    roof = rounded([(-119, 32.7, 0), (-167.6, 32.7, 9), (-167.6, 12, 0), (-119, 12, 0)], steps)
    m.prism(roof, 8.3, 8.9, metal("a9a49b"), cap=metal("b9b7b0"))
    m.cap(roof[::-1], 8.28, TIMBER)
    if m.detail:
        for i in range(12):
            m.box(-154 + i * 3.1, 29, 0, .12, .3, 8.25, metal("7d8584"))
        for i in range(3):
            m.box(-164.1, 13.6 + i * 2.7, 0, .3, .12, 8.25, metal("7d8584"))
        m.light(-161, 30.5, 7.6, 7, "ffc98a")
    # Stone portal to the mall beside the store.
    m.box(-161.2, 5.2, 0, 6.4, 13.4, SKIN, STONE, bottom=False)
    m.box(-164.48, 5.2, .1, .2, 8.4, 6.4, glass("41605e"))
    m.box(-164.62, 5.2, .3, .14, 3.4, 3.4, warm("dfb47c"))
    m.box(-164.6, 5.2, 9, .3, 6, 1.5, metal("8d6a4a"))


def roofs(m):
    # Drive-in deck: green lane by the avenue, brown field, pale southern bays.
    m.box(4, 22.4, DECK, 62, 6.6, .06, setts("61745f"), bottom=False)
    m.box(4, 3, DECK, 62, 31, .06, "8a7160", bottom=False)
    m.box(-1, -26, DECK, 50, 13, .06, "71807f", bottom=False)
    # Blank projection screen on a braced frame.
    m.box(-26.4, 3, 23.5, .5, 17, 6.4, "e8e9e6")
    for y in (-3.5, 3, 9.5):
        m.beam((-26.8, y, 29.4), (-30.5, y, WING_DECK), .16, DARK, 4)
        m.box(-26.7, y, DECK, .3, .3, 6.8, DARK, bottom=False)
    # Pale service blocks stepped behind the avenue parapet.
    for x, w, h in ((3, 34, 4.2), (12, 7, 6.4), (-20, 9, 3.4)):
        m.box(x, 30.4, DECK, w, 6 if w > 8 else 6.3, h, CONCRETE, bottom=False)
    m.box(29, 29.8, DECK, 11, 6.5, 4.4, metal("6b7276"), bottom=False)
    m.box(29, 29.8, 27.1, 12.6, 8, .3, metal("8b9194"))
    m.box(-17, -34, DECK, 14, 6, 3.4, CONCRETE, bottom=False)
    # Three blue glazed roofs over the western wing.
    for x, w, tint in ((-61, 15, "3b4d8c"), (-99, 21, "8fb9d6"), (-140, 13, "4d93a6")):
        m.box(x, 15, WING_DECK, w + 1, 13, .7, metal("b9bfc1"), bottom=False)
        a, b = x - w / 2, x + w / 2
        z, ridge = WING_DECK + .7, WING_DECK + 2.3
        m.quad((a, 9, z), (b, 9, z), (b, 15, ridge), (a, 15, ridge), glass(tint))
        m.quad((b, 21, z), (a, 21, z), (a, 15, ridge), (b, 15, ridge), glass(tint))
        m.tri((a, 21, z), (a, 9, z), (a, 15, ridge), metal("aeb6b9"))
        m.tri((b, 9, z), (b, 21, z), (b, 15, ridge), metal("aeb6b9"))
        if m.detail:
            for i in range(1, 6):
                s = a + (b - a) * i / 6
                for y in (9, 21):
                    m.beam((s, y, z + .06), (s, 15, ridge + .06), .07, metal("d5dadb"), 4)
    for x, y, w, d, h in ((-80, 24, 10, 5, 3.2), (-119, 24, 12, 5, 3.4), (-154, 23, 8, 6, 3),
                          (-80, 4, 12, 5, 2.4), (-120, 4, 9, 5, 2.4), (-39, -6, 7, 8, 3)):
        m.box(x, y, WING_DECK, w, d, h, CONCRETE, bottom=False)
    if not m.detail:
        return
    for i in range(20):  # parking bays, with a few parked cars
        x = -20 + i * 2.7
        for y in (-7, 5, 15):
            m.box(x, y, DECK + .06, .1, 4.6, .03, "d9d4c8", bottom=False)
            if (i * 7 + y) % 9 == 0:
                tint = metal(("dadcdc", "4a5058", "8a3a34", "9da5aa")[(i + y) % 4])
                m.box(x + 1.35, y, DECK + .3, 1.75, 4.2, .75, tint)
                m.box(x + 1.35, y - .2, DECK + 1.05, 1.5, 2.2, .5, glass("32414a"))
    for x in (25.2, 27.1, 29, 30.9, 32.8):
        m.box(x, 33.1, DECK + .6, 1.2, .1, 3.3, DARK)
    for x, y in ((-78, 24), (-82, 24), (-117, 24), (-121, 24)):
        m.column(x, y, 25.2, 1.1, .8, metal("858d91"), 10)


def build(m):
    steps = 4
    # Recessed podiums, with the glazed gallery visible under the skin.
    for ring, floor in ((east(1.4, steps), LOW), (west(1.4, steps), LOW)):
        m.prism(ring, 0, floor, CONCRETE, cap=False)
        m.prism(ring, floor, SKIN, BAND, cap=False)
    shell(m, east(0, steps), SKIN, TOP, DECK, "8e8f8b")
    shell(m, west(0, steps), SKIN, WING_TOP, WING_DECK, "9b9d99")

    e, w = east(0, steps), west(0, steps)
    # Index the unrolled fronts from the finished rings.
    corner = max(range(len(e)), key=lambda i: (round(e[i][0], 3), e[i][1]))
    front = Path([(37.9, -4.6)] + e[corner:corner + 2 * steps + 2])
    skin(m, front, SKIN, TOP,
         [(5.2, 7.6, 14.2, 20.4), (15.4, 22, 14, 21), (49, 58.5, 13.4, 16), (72, 88, 13.4, 15.6)],
         [(48.5, 60.5, 16, 21.4), (68, 92, 15.6, 20.4)])
    bend = Path(e[1:steps + 3])
    skin(m, bend, SKIN, TOP, [], [(4, 15, 15.4, 21.5)])
    k = next(i for i, p in enumerate(w) if abs(p[0] + 28.6) < .01 and p[1] > 20)
    wing = Path(w[k:] + w[:1])
    skin(m, wing, SKIN, WING_TOP,
         [(16, 28, 13.4, 15.6), (52, 70, 13.4, 15.6), (92, 106, 13.4, 15.6)],
         [(14, 30, 15.6, 20.2), (50, 73, 15.6, 20.2), (90, 109, 15.6, 20.2), (137, 152, 14.5, 20)])

    shops(m, -27.5, 20.8, 35.2, .8, 2)
    shops(m, -118.6, -29.6, 28.5, .8, 0)
    forecourt(m)
    corner_store(m, steps)
    roofs(m)

    # Plain service side.
    for i in range(9):
        x = -158 + i * 13.4
        m.box(x, -2.05, 14.5, 7, .14, 3, metal("8d9598"))
    for i in range(4):
        m.box(-21 + i * 13, -38.75, 14.5, 7, .14, 3.4, metal("8d9598"))
    if m.detail:
        for z in (15, 18, 21):
            m.box(-104.6, -2.02, z - .7, 119, .08, .07, SHADE)
            m.box(-3, -38.72, z - .7, 51, .08, .07, SHADE)
