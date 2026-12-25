"""Monarc at Met, the apartment tower of Met 3 at 201 SE 2nd Avenue, Miami.

A tall west slab and a lower north wing stand on a parking podium. Balcony
stacks widen and narrow from floor to floor, so the white wall between them
reads as long waves. Each stack below is a short list of (height, from, to)
keys, in metres along its wall.
"""
from math import sin

from art import circle, glass, metal, rectangle, warm, water, window


PODIUM = [(-62, -32.4), (-43, -33), (25, -33), (28.6, -31.7), (30.6, -29.4), (31.2, -26.4),
          (31.2, 28.6), (30.3, 32), (28.2, 34.1), (25, 34.9), (-54, 34.3), (-54, 30), (-62, 30)]

PLACE = dict(name="Monarc at Met", at=[-80.18935, 25.77215], angle=1.9,
             group="building", view=[-18, 0, 50, 17.95, 60, 62], replace=[PODIUM],
             lot=dict(ground=[-66.8, -35, 33.2, 36], surface="plaza"))

WHITE = "ecebe6"
SHADE = "d6d7d5"
SLAB = "c6cacd"
RAIL = metal("b6bdc2")
PANE = glass("33424f")
SHOP = glass("50666c")
STEEL = metal("8b949b")
PLAIN = metal("c6cbcd")
WEAVE = metal("929ba1")
STRIP = metal("e0e3e3")
ROOF = "cfd0cc"
DECK = "d8d2c4"
CONCRETE = "a9aba9"
GREEN = "6c8f55"
ROOMS = (warm("f3c27c"), window("d9b27d"), warm("e8b06e"))

LOW = [11.25 + 3.15*k for k in range(11)]
HIGH = [47.2 + 2.945*k for k in range(19)]
WING = HIGH[:14]
EAVE = 103.45
WING_EAVE = 88.45

WEST = [
    [(47, -30.5, -26), (75, -30.5, -25.5), (100, -31, -23.7)],
    [(11, -30.6, -20), (20, -31, -19.3), (24, -30.2, -17.5), (27, -28.8, -13.2), (36, -26.4, -13.2),
     (47, -24.6, -13.7), (59, -21.6, -15.2), (78, -21.4, -16), (100, -22, -15.6)],
    [(11, -13.5, -6), (17, -12.5, -5), (40, -12.9, -5), (47, -13.4, -5.6), (59, -12.5, -6.6),
     (78, -11.8, -7), (100, -13.6, -6)],
    [(11, -3.9, 3.7), (20, -3.2, 3.4), (30, -2.2, 2.5), (40, -1.5, 2.2), (60, -2.4, 2.5),
     (80, -3.6, 1.6), (100, -4.3, -.2)],
    [(11, 6.2, 12.8), (20, 6.6, 13.4), (30, 7.7, 12.8), (40, 7, 11.5), (60, 5.7, 10.5),
     (80, 5.4, 11), (100, 3.6, 11.2)],
    [(11, 16.2, 22.4), (20, 16.1, 22.3), (27, 15.1, 20.5), (40, 14.8, 19.4), (60, 13.9, 19),
     (80, 14.5, 19), (100, 13.4, 19)],
    [(11, 22.6, 31), (22, 22.7, 31), (27, 22.9, 31), (33, 25.1, 31.2), (43, 26.4, 31.3),
     (70, 25.2, 31.5), (100, 21, 31)],
]
EAST = [
    [(50, -31, -26.5), (62, -30.3, -27.5), (80, -30.2, -27.4), (94, -29.3, -25.5), (100, -29.8, -25.1)],
    [(50, -24.9, -18.2), (62, -24.1, -20), (80, -24.1, -20.5), (94, -24.7, -19.9), (100, -24.8, -19.3)],
    [(50, -13, -4.2), (62, -9.7, -4.3), (76, -9.9, -5.4), (91, -11.4, -5.6), (100, -12.5, -5.2)],
    [(50, -1.2, 2.4), (70, -1.2, 4.4), (85, -2.2, 4.3), (100, -3.4, 3.3)],
    [(50, 6.9, 10.2), (64, 6.5, 8.6), (80, 6.7, 10.8), (100, 6.9, 12.3)],
]
NORTH = [
    [(47, -53, -47.3), (62, -52.9, -48), (72, -53.3, -48.8), (85, -53, -48.1)],
    [(47, -43.8, -37.9), (62, -42.8, -38.7), (74, -43, -38.3), (85, -44.5, -37.2)],
    [(47, -35.7, -29.6), (62, -34.9, -30.5), (74, -35.8, -31.3), (85, -35.7, -30.5)],
    [(47, -25.8, -18.4), (60, -23.2, -18), (74, -23.3, -19.2), (85, -22.3, -18)],
    [(47, -14, -6.9), (60, -14.5, -8.7), (72, -13.6, -9.1), (85, -14.4, -9.5)],
    [(47, -5.4, -.3), (60, -4.8, -.5), (72, -5.8, -1.9), (85, -7.3, -2.2)],
    [(47, 3.2, 8.7), (57, 2.6, 7.7), (70, 4.4, 8.8), (85, 1.7, 8.4)],
    [(47, 16.8, 21.4), (61, 18, 26.9), (72, 17.1, 25), (80, 16.4, 22), (85, 16.4, 22.6)],
]
SOUTH = [
    [(50, -32, -27), (62, -30.3, -26.6), (74, -31, -27.2), (85, -31.3, -27.2)],
    [(50, -25.2, -18.1), (62, -22.5, -17.7), (74, -23.2, -18.9), (85, -22.8, -18.5)],
    [(50, -14.2, -7.5), (62, -14.3, -8.9), (74, -13, -8.9), (85, -14.1, -9.4)],
    [(50, -4.9, .2), (62, -5.1, -.6), (74, -6, -1.9), (85, -7.5, -2.2)],
    [(50, 2.8, 8), (66, 4.2, 8.5), (74, 4.9, 9.1), (85, 1.8, 8.4)],
    [(50, 16.5, 25.3), (62, 17.8, 26.9), (74, 16, 24), (80, 15, 21), (85, 15.1, 21.8)],
]


class Side:
    """One flat wall. `t` is the coordinate along it, `out` the distance in front."""
    def __init__(self, m, axis, at, sign, low=-99, high=99):
        self.m, self.axis, self.at, self.sign = m, axis, at, sign
        # Balconies stop at a corner that another wall's balcony turns. No cheek there.
        self.low, self.high = low, high
        # Walls facing +x and -y run left to right with increasing t.
        self.way = 1 if (axis == "x") == (sign > 0) else -1

    def p(self, t, z, out=0):
        d = self.at+self.sign*out
        return (d, t, z) if self.axis == "x" else (t, d, z)

    def sheet(self, low, high, z0, z1, paint, out):
        """A strip whose edges may lean. low and high are its (from, to) at each end."""
        (a, b), (c, d) = low, high
        if self.way < 0:
            a, b, c, d = b, a, d, c
        self.m.quad(self.p(a, z0, out), self.p(b, z0, out), self.p(d, z1, out), self.p(c, z1, out), paint)

    def panel(self, a, b, z0, z1, paint, out=.06):
        self.sheet((a, b), (a, b), z0, z1, paint, out)

    def shelf(self, a, b, z, depth, paint, up=True, inner=0):
        q = [self.p(a, z, inner), self.p(b, z, inner), self.p(b, z, depth), self.p(a, z, depth)]
        x = (q[1][0]-q[0][0])*(q[2][1]-q[1][1])-(q[1][1]-q[0][1])*(q[2][0]-q[1][0])
        self.m.quad(*(q if (x > 0) == up else q[::-1]), paint)

    def ends(self, a, b, z0, z1, depth, paint):
        lo, hi = (a, b) if self.way > 0 else (b, a)
        if self.low < lo < self.high:
            self.m.quad(self.p(lo, z0), self.p(lo, z0, depth), self.p(lo, z1, depth), self.p(lo, z1), paint)
        if self.low < hi < self.high:
            self.m.quad(self.p(hi, z0, depth), self.p(hi, z0), self.p(hi, z1), self.p(hi, z1, depth), paint)

    def ledge(self, a, b, z, h, depth, paint):
        self.panel(a, b, z-h, z, paint, depth)
        self.shelf(a, b, z, depth, paint)
        if self.m.detail:
            self.ends(a, b, z-h, z, depth, paint)
            self.shelf(a, b, z-h, depth, paint, False)

    def balcony(self, a, b, z, depth, floor=True):
        if not self.m.detail:
            self.panel(a, b, z-.24, z+.95, RAIL, depth)
            if floor:
                self.shelf(a, b, z, depth, SLAB)
            return
        # Pale slab edge, then the rail set just behind it. One cheek closes each end.
        self.panel(a, b, z-.24, z+.06, WHITE, depth)
        self.panel(a, b, z+.06, z+1.07, RAIL, depth-.05)
        self.ends(a, b, z-.24, z+1.07, depth-.02, RAIL)
        self.shelf(a, b, z, depth, SLAB)
        self.shelf(a, b, z-.24, depth, SHADE, False)


def span(keys, z):
    z = min(max(z, keys[0][0]), keys[-1][0])
    for (z0, a, b), (z1, c, d) in zip(keys, keys[1:]):
        if z <= z1:
            t = (z-z0)/(z1-z0)
            return a+(c-a)*t, b+(d-b)*t


def occupied(side, stack, floor):
    n = side*37+stack*23+floor*41+stack*floor*7+side*floor*5
    return n % 19 in (3, 11, 16)


def facade(m, side, number, stacks, floors, depth, base, top, end=99):
    """Glass, balconies and lit rooms. The same rooms stay lit at a distance.
    Balconies may pass the `end` of the wall. Glass stops short of it."""
    for keys in stacks:
        levels = [base]+[z for z, *_ in keys if base < z < top]+[top]
        for z0, z1 in zip(levels, levels[1:]):
            (a, b), (c, d) = span(keys, z0), span(keys, z1)
            side.sheet((a+.45, min(b, end)-.45), (c+.45, min(d, end)-.45), z0, z1, PANE, .06)
    # Narrow windows run up the white wall between the stacks.
    for i, (one, two) in enumerate(zip(stacks, stacks[1:])):
        marks = sorted({base, top} | {z for keys in (one, two) for z, *_ in keys if base < z < top})
        for z0, z1 in zip(marks, marks[1:]):
            lo = (span(one, z0)[1], span(two, z0)[0])
            hi = (span(one, z1)[1], span(two, z1)[0])
            if min(lo[1]-lo[0], hi[1]-hi[0]) < 2.4:
                continue
            for share in ((.27, .73) if min(lo[1]-lo[0], hi[1]-hi[0]) > 5.2 else (.5,)):
                at = [e[0]+(e[1]-e[0])*share for e in (lo, hi)]
                side.sheet(*[(q-.55, q+.55) for q in at], z0, z1, PANE, .06)
                if m.detail:
                    for f in floors:
                        if z0 <= f < z1:
                            q = at[0]+(at[1]-at[0])*(f-z0)/(z1-z0)
                            side.panel(q-.62, q+.62, f-.28, f+.12, WHITE, .1)
    for f, z in enumerate(floors):
        for i, keys in enumerate(stacks):
            a, b = [round(4*t)/4 for t in span(keys, z)]
            a, b = max(a, side.low), min(b, side.high)
            side.balcony(a, b, z, depth)
            if occupied(number, i, f):
                b = min(b, end)
                mid, w = (a+b)/2, min(1.7, (b-a)/2-.6)
                s = (f+i) % 3-1
                side.panel(mid+s*.5-w, mid+s*.5+w, z+.12, z+2.5, ROOMS[(f+2*i) % 3], .11)


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def parapet(m, outline, z, top, paint, width=.45):
    """A roof edge with an inner face, so the roof sits below its rim."""
    cx = sum(x for x, _ in outline)/len(outline)
    cy = sum(y for _, y in outline)/len(outline)
    inner = [(x+(width if x < cx else -width), y+(width if y < cy else -width)) for x, y in outline]
    m.prism(outline, z, top, paint, cap=False)
    m.cap(outline, top, paint, [inner])
    m.sides(inner[::-1], z, inner[::-1], top, SHADE)


def tower(m):
    # Solid stucco volumes. The slab meets the ground on the avenue.
    m.prism(ring(-62, -32.4, -43, 30), 0, 46, WHITE, cap=ROOF)
    slab = ring(-62, -28.7, -43, 29.8)
    m.prism(slab, 46, 104.05, WHITE, cap=ROOF)
    parapet(m, slab, 104.05, 107.2, WHITE)
    core = ring(-43, 13.6, -40.6, 29.8)
    m.prism(core, 88.9, 107.2, WHITE)
    wing = ring(-54, 15.2, 24.9, 34.2)
    m.prism(wing, 43.3, 88.9, WHITE, cap=False)
    m.cap([(-40.6, 15.2), (24.9, 15.2), (24.9, 34.2), (-54, 34.2), (-54, 29.8), (-40.6, 29.8)], 88.9, ROOF)
    # Rim of the wing, open where it runs into the slab.
    for a, b in (((-40.6, 15.4), (24.9, 15.4)), ((24.7, 15.4), (24.7, 34.2)),
                 ((24.9, 34), (-54, 34)), ((-53.8, 34.2), (-53.8, 29.8))):
        wall = m.wall(a, b)
        m.box(*wall.xy(wall.length/2), 88.9, wall.length, .4, 2.8, WHITE, wall.angle, bottom=False)

    west, east = Side(m, "x", -62, -1, -99, 30), Side(m, "x", -43, 1)
    north, south = Side(m, "y", 34.2, 1), Side(m, "y", 15.2, -1, -99, 24.9)
    facade(m, west, 1, WEST[1:], LOW+HIGH, 1.95, 8.6, 103.2, 30)
    # Above the podium one more stack turns the southwest corner.
    facade(m, Side(m, "x", -62, -1, -28.7), 5, WEST[:1], HIGH, 1.95, 47.2, 103.2)
    facade(m, east, 2, EAST, HIGH[1:], 1.6, 47.3, 103.2)
    facade(m, north, 3, NORTH, WING, 1.6, 43.6, 88.2, 24.9)
    facade(m, south, 4, SOUTH, WING[1:], 1.7, 47.3, 88.2, 24.9)

    # The roof slab gathers the stacks into longer eaves.
    for side, z, depth, eaves in (
            (west, EAVE, 2.05, ((-28.7, -20.5), (-19, -.8), (2.7, 19), (20.6, 30))),
            (east, EAVE, 1.85, ((-29.8, -18.6), (-14.1, 3), (6.7, 12.3))),
            (north, WING_EAVE, 1.8, ((-53.3, -47.7), (-44.9, -29.8), (-21.7, -16.9), (-15, -9.6),
                                    (-8, -1.8), (0, 8.2), (16.7, 24.1))),
            (south, WING_EAVE, 1.8, ((-31.9, -27), (-22.4, -17.5), (-15.2, -9.6), (-8.1, -1.7),
                                    (.3, 7.8), (15.4, 25)))):
        for a, b in eaves:
            side.ledge(a, b, z, .5, depth, WHITE)

    # Corner balconies return along the short ends.
    ends = ((Side(m, "y", 30, 1), LOW, -63.95, -58, 1.75), (Side(m, "y", 29.8, 1), HIGH, -63.95, -58, 1.95),
            (Side(m, "y", -28.7, -1), HIGH, -63.95, -56, 1.8), (Side(m, "x", 24.9, 1), WING, 13.5, 19.4, 2))
    for i, (side, floors, a, b, depth) in enumerate(ends):
        side.panel(a+2.4, b-.5, floors[0], floors[-1]+2.6, PANE)
        for f, z in enumerate(floors):
            side.balcony(a, b, z, depth, False)
            if occupied(6+i, i, f) and f % 2:
                side.panel(a+2.6, b-1, z+.12, z+2.5, ROOMS[f % 3], .11)
    slab_south, wing_east = ends[2][0], ends[3][0]
    slab_south.ledge(-64.05, -55.8, EAVE, .5, 2, WHITE)
    slab_south.ledge(-51, -42, EAVE, .5, 1.4, WHITE)
    for z in HIGH[-3:]:
        slab_south.balcony(-50.6, -42.6, z, 1.1)
    slab_south.panel(-50.2, -43, 96, 103, PANE)
    for a, b in ((-54.6, -53.4), (22.4, 23.6), (28.4, 29.6)):
        side = slab_south if a < 0 else wing_east
        side.panel(a, b, 50, 102 if a < 0 else 87, PANE)


def roof(m):
    # Stair and lift house, cooling towers and plant behind the screen.
    m.prism(ring(-52.6, 12.6, -46, 23), 104.05, 110.5, WHITE, cap=ROOF)
    m.prism(ring(-46, 13.6, -43.4, 23), 104.05, 107.45, SHADE)
    m.prism(ring(-61.2, .4, -55.2, 9.8), 105, 111.35, STEEL, cap=metal("717a80"))
    for x in (-59.7, -56.7):
        for y in (2.8, 7.4):
            m.cap(circle(x, y, 1.25, 10 if m.detail else 6), 111.39, "39434a")
    m.box(-47.4, 2, 104.05, 7, 19, 3.2, SHADE, top=ROOF, bottom=False)
    m.box(-53.4, -3.4, 104.05, 2.6, 13, 2.3, STEEL, bottom=False)
    for x, y, w, d, h in ((-54.6, -12, 2, 2, 2), (-54.4, -26, 4.6, 5, 3), (-54.6, 18.8, 2, 6.4, 2),
                          (-58.8, -3, 1, 8, 2.8), (-58, 22, 1, 6, 2.6)):
        if m.detail or h > 2.5:
            m.box(x, y, 104.05, w, d, h, STEEL, bottom=False)
    # Low screens cross the wing roof.
    for x in (-33, -28.4, -7, -.5, 6.5, 13):
        if m.detail:
            m.box(x, 25, 88.9, .35, 8, 1.5, WHITE, bottom=False)
    m.box(-30.8, 21.6, 88.9, 2.6, 7, 2.3, STEEL, bottom=False)
    m.box(21.5, 22.5, 88.9, 5, 5.5, 2.4, WHITE, top=ROOF, bottom=False)
    if m.detail:
        for x in (-25, -19, -12, 3, 10, 17):
            m.box(x, 28.8, 88.9, 1.6, 1.2, 1.1, STEEL, bottom=False)
            m.box(x+1, 20.4, 88.9, 1.4, 1.2, 1, SHADE, bottom=False)


def screen(m, a, b, start, top):
    """Woven metal over the garage, broken by leaning bands of plain sheet."""
    wall = m.wall(a, b)
    n = max(1, round(wall.length/(3.1 if m.detail else 4.4)))
    w, rows, z0 = wall.length/n, 9 if m.detail else 5, 11.9
    h = (top-z0)/rows

    def woven(i, j):
        j *= 9/rows
        u = (start+(i+.5)*w)*.92-j*2.3+4*sin(j*.55)
        return u % 21 > 5.4+2.6*sin((start+i*w)*.045+j*.35)
    for j in range(rows):
        i = 0
        while i < n:
            k = i
            while k < n and woven(k, j) == woven(i, j):
                k += 1
            kind = woven(i, j)
            wall.panel((i+k)*w/2, z0+j*h+.12, (k-i)*w-.1, h-.24, WEAVE if kind else PLAIN, .28 if kind else .1)
            if kind and m.detail:
                for q in range(i, k):
                    for r in (0, 1):
                        wall.panel((q+.27+.5*r)*w, z0+(j+.16+.36*r)*h, w*.36, h*.34, STRIP, .36)
            i = k


def podium(m):
    m.prism([(-43, -33)]+PODIUM[2:10]+[(-43, 34.45)], 0, 39.6, STEEL, cap=CONCRETE)
    m.prism(ring(-54, 29.9, -43, 34.3), 0, 43.3, WHITE, cap=False)
    # Pool deck, one level above the open parking in the southeast corner.
    deck = [(-43, -33), (-6.4, -33), (-6.4, -12.8), (31.2, -12.8), (31.2, 28.6), (30.3, 32),
            (28.2, 34.1), (25, 34.9), (-43, 34.45)]
    m.prism(deck, 39.6, 43.3, SHADE, cap=DECK)
    # A white base below the screen, slightly proud of it.
    outer = [(-43, -33.3)]+[(25, -33.3), (28.8, -32), (30.9, -29.6), (31.5, -26.4), (31.5, 28.7),
             (30.6, 32.2), (28.4, 34.4), (25, 35.2)]+[(-47, 35)]
    edges = list(zip(outer, outer[1:]))
    start = 0
    for i, (a, b) in enumerate(edges):
        wall = m.wall(a, b)
        s = wall.length/2
        wall.panel(s, 0, wall.length, 11.8, WHITE, 0)
        m.quad((*a, 11.8), (*b, 11.8), (*wall.xy(wall.length, -.6), 11.8), (*wall.xy(0, -.6), 11.8), SHADE)
        # On the south, the woven screen stops at the parking parapet, then rises to the deck.
        screen(m, a, b, start, 40.9 if i < 5 else 43.6)
        start += wall.length
        n = int(wall.length//7)
        for k in range(n):
            t = (k+.5)*wall.length/n
            if k % 4 == 3:
                wall.panel(t, .1, 4.8, 4.1, STEEL, .05)
                continue
            wall.panel(t, .4, 5.2, 4, SHOP, .05)
            if (k*3+i) % 5 < 2:
                wall.panel(t+(.8 if k % 2 else -.8), .5, 2.4, 3.2, ROOMS[k % 3], .1)
            if m.detail:
                wall.panel(t, 2.9, 5.2, .12, WHITE, .12)
                wall.panel(t, .4, .12, 4, WHITE, .12)
            if i in (0, 4) and m.detail:
                wall.panel(t, 7, 4.6, 1.6, PANE, .05)
    # Blank curved sign wall and shelter at the market corner. No lettering.
    back = [(19, -33.3), (25, -33.3), (28.8, -32), (30.9, -29.6), (31.5, -26.4), (31.5, -20)]
    face = [(19, -34.4), (25.2, -34.4), (29.5, -32.9), (31.8, -30.1), (32.6, -26.4), (32.6, -20)]
    sign = face+back[::-1]
    m.prism(sign, 5, 12, WHITE)
    m.cap(sign[::-1], 5, SHADE)
    for x, y in ((25, -34.8), (30.8, -31.9), (32.8, -24)):
        m.light(x, y, 4.2, 5, "ffd7a0")
    # Low rims around the parking roof and the deck.
    for path, z, h in (([(-6.4, -32.8), (25, -32.8), (28.4, -31.5), (30.4, -29.3), (31, -26.4), (31, -12.8)], 39.6, 1.35),
                       ([(31, -12.8), (31, 28.5), (30.1, 31.8), (28, 33.9), (25, 34.7)], 43.3, 1.6),
                       ([(-6.4, -12.8), (-6.4, -32.8)], 43.3, 1.2), ([(31, -12.9), (-6.4, -12.9)], 43.3, 1.2),
                       ([(-43, -32.8), (-6.4, -32.8)], 43.3, 1.5)):
        for a, b in zip(path, path[1:]):
            wall = m.wall(a, b)
            m.box(*wall.xy(wall.length/2), z, wall.length, .35, h, WHITE, wall.angle, bottom=False)
    # The ramp drops into the garage at the east end of the open level.
    m.box(26, -21.5, 39.61, 7.4, 13, .05, "3d4348", bottom=False)
    if m.detail:
        for k in range(8):
            m.box(-3.5+3*k, -29.6, 39.61, .12, 4.8, .04, "e6e6df", bottom=False)
            m.box(-3.5+3*k, -16.2, 39.61, .12, 4.8, .04, "e6e6df", bottom=False)


def deck(m):
    z = 43.3
    # Clubhouse under the east face of the slab, glazed toward the pool.
    m.prism(ring(-43, -12, -32.6, 13.6), z, 47.2, WHITE, cap=ROOF)
    club = Side(m, "x", -32.6, 1)
    for k in range(6):
        a = -11.4+4.2*k
        club.panel(a, a+3.6, z+.2, z+3.1, SHOP)
        if k in (1, 2, 4):
            club.panel(a+.4, a+2.2, z+.3, z+2.7, ROOMS[k % 3], .11)
    # The main basin opens into a narrower one toward the palms.
    edge = [(-16.4, -8.4), (-.6, -8.4), (-.6, -5.5), (8.4, -5.5), (8.4, 1.5), (-.6, 1.5), (-.6, 3.5), (-16.4, 3.5)]
    pool = [(-15.7, -7.7), (-1.3, -7.7), (-1.3, -4.8), (7.7, -4.8), (7.7, .8), (-1.3, .8), (-1.3, 2.8), (-15.7, 2.8)]
    m.prism(edge, z, z+.2, "f0ede4", cap=False)
    m.cap(edge, z+.2, "f0ede4", [pool])
    m.cap(pool, z+.12, water("45b9c9"))
    # Lawns, hedges and planters.
    for x, y, w, d in ((-21.6, -2, 5, 12), (19, -2.6, 15, 9), (-15, 10.6, 24, 3)):
        m.quad(*[(*q, z+.1) for q in rectangle(x, y, w, d)], GREEN)
    for x, y, w, d, h in ((-1, -11.6, 60, 1.3, 1.9), (29.4, 5, 1.6, 30, 2), (11, 8, 32, 1.4, 1.5),
                          (-8, -22, 1.3, 19, 2), (-39.6, -22, 1.4, 18, 1.8)):
        m.box(x, y, z, w, d, h, GREEN, bottom=False)
    # Kitchen pavilion and slatted shade.
    m.box(-24, -28, 46.7, 12, 7, .5, SHADE)
    for x in (-29.6, -24, -18.4) if m.detail else ():
        for y in (-31, -25):
            m.box(x, y, z, .7, .7, 3.4, STEEL, bottom=False)
    for x0, y0, x1, y1 in ((-30, -23.8, -11, -20.6), (-31, -10.6, -24.2, -1.6)):
        if not m.detail:
            m.cap(ring(x0, y0, x1, y1), z+3, SHADE)
            continue
        for x in (x0, x1):
            for y in (y0, y1):
                m.box(x, y, z, .3, .3, 2.8, WHITE, bottom=False)
        for k in range(12):
            m.box(x0+(x1-x0)*k/11, (y0+y1)/2, z+2.8, .28, y1-y0+.6, .2, WHITE)
    # Cabanas along the hedge.
    for x in (13, 18, 23):
        if not m.detail:
            m.cap(rectangle(x, -9.3, 2.9, 2.6), z+2.8, "e9ddc8")
        else:
            m.box(x, -9.3, z+2.3, 2.9, 2.6, .18, "e9ddc8", top=False)
            m.prism(rectangle(x, -9.3, 2.9, 2.6), z+2.48, z+3.3, "e9ddc8", roof=rectangle(x, -9.3, .2, .2))
            for dx in (-1.3, 1.3):
                for dy in (-1.1, 1.1):
                    m.box(x+dx, -9.3+dy, z, .12, .12, 2.3, WHITE, top=False, bottom=False)
    if m.detail:
        for k in range(9):
            m.box(-15+2.5*k, 5, z+.12, .75, 1.9, .35, "f7f5ee", bottom=False)
        for k in range(5):
            m.box(-18, -6.4+2.2*k, z+.12, 1.9, .75, .35, "f7f5ee", bottom=False)
    for x, y, h in ((1.4, 4.4, 7), (7.6, 5, 6.4), (10.6, .4, 8), (13.6, 3.4, 7.6), (18, 3, 8), (22.6, 2.2, 7.4),
                    (2.4, -7.2, 7.8), (6, -6.8, 7), (16.6, -5, 8), (22.4, -5.4, 7.8), (29.2, 1.6, 6.6),
                    (29.3, -4.6, 7), (-20.8, 9, 5.6), (-8.8, -16, 5.2), (-9, -28.4, 5.4), (-34.6, -17, 5),
                    (-35, -28, 5.4)):
        m.tree(x, y, z, h, "palm")
    for x, y in ((-18, 4), (-4, 4.6), (9.5, -8.4), (20, 0), (-24, -22), (-28, -6)):
        m.light(x, y, z+2.4, 6, "ffcf92")
    for x in (-12, -4, 4):
        m.light(x, -2.6, z+.6, 5, "63d9e6")


def street(m):
    # Two-storey lobby and shops on the avenue, set in broad white frames.
    west = Side(m, "x", -62, -1)
    frames = ((-29.6, -13.4), (-12.4, 13), (14, 29.4))
    for a, b in frames:
        west.panel(a+.7, b-.7, .3, 7.2, SHOP, .08)
        n = round((b-a)/2.7)
        step = (b-a-1.4)/n
        for k in range(n):
            t = a+.7+k*step
            if k % 3 != 1:
                west.panel(t+.25, t+step-.25, .5, 3.4 if (k+int(b)) % 2 else 6.2, ROOMS[k % 3], .13)
            if m.detail and k:
                west.panel(t-.07, t+.07, .3, 7.2, STEEL, .18)
        if m.detail:
            west.panel(a+.7, b-.7, 3.6, 3.78, STEEL, .2)
        for t in (a, b):
            m.box(-62.8, t, 0, 1.7, .8, 7.4, SHADE, top=False, bottom=False)
        west.ledge(a-.4, b+.4, 8.6, 1.4, 1.7, SHADE)
        m.light(-63.6, (a+b)/2, 3, 9, "ffd9a6")
    # Deep canopy over the drop-off.
    m.box(-64.3, .4, 6.9, 4.4, 24.6, .8, WHITE)
    for y in (-8.6, -2.6, 3.4, 9.4):
        m.column(-65.2, y, 0, .5, 6.9, WHITE, 10 if m.detail else 4, cap=False)
        m.light(-64.4, y, 6.4, 4.5, "ffe0b0")


def build(m):
    podium(m)
    tower(m)
    roof(m)
    deck(m)
    street(m)
