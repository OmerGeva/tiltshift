"""Mani Bhavan, home of the Gandhi Smarak Nidhi, Mumbai. Laburnum Road is on -Y."""
from art import clay, glass, leaf, warm

W, F = 5.46, 10.81  # Half width and half depth of the cited footprint.
G, S1, S2, TERRACE, PARAPET = 0.6, 4.3, 7.9, 11.5, 12.5

PLACE = dict(
    name="Mani Bhavan (Gandhi Smarak Nidhi)",
    at=[72.8115531, 18.9599038],
    angle=-33.59,
    group="attraction",
    view=[0, -4, 5.6, 20.55, 62, 4],
    detail=52,
    replace=[[-W, -F, W, F]],
    lot=dict(
        ground=[-8.4, -13.75, 8.6, 12.4],
        driveway=dict(path=[[7.0, -9], [7.0, -13.7]], width=2.7, color="8a8d90"),
    ),
)

CREAM, TRIM, BROWN = "eadfbd", "f4ecd6", "76534b"
DARK, WOOD, SHUTTER, WHITE = "5f4039", "68453a", "80503c", "f3f0e6"
PLINTH, PAVE, IRON, TILE = "a39c8d", "8a8d90", "303234", clay("b4573f")


class Face:
    """One elevation. s runs along the wall and o runs out from it."""

    def __init__(self, m, side):
        self.m, self.side = m, side

    def p(self, s, o, z):
        return {
            "front": (s, -F - o, z), "back": (s, F + o, z),
            "right": (W + o, s, z), "left": (-W - o, s, z),
        }[self.side]

    def box(self, s, o, z, along, out, h, tint, **kw):
        x, y, _ = self.p(s, o, z)
        if self.side in ("right", "left"):
            along, out = out, along
        self.m.box(x, y, z, along, out, h, tint, **kw)

    def face(self, points, tint):
        """A sloping face that always looks up."""
        q = [self.p(*p) for p in points]
        (ax, ay, _), (bx, by, _), (cx, cy, _) = q[:3]
        if (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) < 0:
            q = q[::-1]
        (self.m.quad if len(q) == 4 else self.m.tri)(*q, tint)

    def hood(self, s, z, width, out, rise, ends=(True, True)):
        """Tiled lean-to roof with hipped ends and a timber eave."""
        a, b, e = s - width / 2 - .35, s + width / 2 + .35, out + .4
        i, j = (a + .8 if ends[0] else a), (b - .8 if ends[1] else b)
        self.face([(a, e, z), (b, e, z), (j, 0, z + rise), (i, 0, z + rise)], TILE)
        if ends[0]:
            self.face([(a, e, z), (i, 0, z + rise), (a, 0, z)], TILE)
        if ends[1]:
            self.face([(b, e, z), (j, 0, z + rise), (b, 0, z)], TILE)
        self.box(s, e / 2, z - .16, b - a, e, .15, WOOD)

    def window(self, s, z, width=1.1, height=1.95, light=False, base=False):
        m, trim = self.m, DARK if base else TRIM
        self.box(s, .05, z - .1, width + .34, .1, height + .28, trim, bottom=False)
        self.box(s, .11, z, width, .05, height,
                 warm("a88961") if light else glass("49443f"), top=False, bottom=False)
        if not m.detail:
            return
        self.box(s, .12, z - .16, width + .5, .24, .12, trim, bottom=False)
        self.box(s, .1, z + height + .12, width + .44, .2, .12, trim, bottom=False)
        self.box(s, .15, z + height * .7, width, .04, .07, WOOD, bottom=False)
        self.box(s, .15, z, .07, .04, height, WOOD, top=False, bottom=False)
        for d in (-1, 1):
            self.box(s + d * (width / 2 - .04), .15, z, .08, .04, height, WOOD,
                     top=False, bottom=False)
        self.box(s, .13, z + height + .1, .2, .24, .3, trim, bottom=False)

    def railing(self, s, o, z, width, across=False):
        """White fretwork. across=True runs outward at one end of a balcony."""
        m = self.m
        n = max(1, round(width / 1.05))

        def spot(t, h):
            return self.p(s, o + t, z + h) if across else self.p(s + t, o, z + h)

        def bar(t, h, along, tall):
            if across:
                self.box(s, o + t, z + h, .07, along, tall, WHITE, bottom=False)
            else:
                self.box(s + t, o, z + h, along, .07, tall, WHITE, bottom=False)

        bar(0, .86, width, .1)
        if not m.detail:
            bar(0, .4, width, .1)
            return
        bar(0, .08, width, .07)
        step = width / n
        for i in range(n):
            c = -width / 2 + step * (i + .5)
            for k in (-1, 1):
                m.beam(spot(c - step / 2, .47 - k * .37), spot(c + step / 2, .47 + k * .37),
                       .026, WHITE, 3)
            if i:
                bar(c - step / 2, .1, .06, .8)

    def balcony(self, s, z, width, out, height, bays=1, light=False, closed=(True, True),
                solid=False, ends=(True, True)):
        m = self.m
        self.box(s, out / 2, z - .42, width + .16, out + .08, .42, DARK if solid else BROWN)
        self.box(s, .06, z, width - .3, .1, height - .3, SHUTTER, top=False, bottom=False)
        for i in range(bays):
            c = s + (i - (bays - 1) / 2) * width / bays
            self.box(c, .13, z + .1, .95, .05, 2.1,
                     warm("a98a62") if light and i == bays // 2 else glass("39332f"),
                     top=False, bottom=False)
        for i in range(bays + 1):
            c = s - width / 2 + .07 + (width - .14) * i / bays
            self.box(c, out - .08, z, .13, .13, height, WOOD, top=False, bottom=False)
        self.box(s, out - .08, z + height - .34, width, .1, .24, WOOD)
        self.railing(s, out - .08, z, width - .1)
        for d, show in zip((-1, 1), closed):
            if show:
                self.railing(s + d * (width / 2 - .06), out / 2, z, out - .15, True)
        self.hood(s, z + height, width, out, .62, ends)
        if m.detail:
            for i in range(round(width / .75)):
                c = s - width / 2 + .3 + i * .75
                if c < s + width / 2 - .1:
                    self.box(c, out / 2, z - .58, .12, out - .2, .16, WOOD, top=False)
            self.box(s, out + .06, z - .3, width + .1, .05, .1, "96736a", bottom=False)


def body(m):
    m.box(0, 0, 0, 2 * W + .12, 2 * F + .12, G, PLINTH, bottom=False)
    m.box(0, 0, G, 2 * W, 2 * F, S1 - G, BROWN, top=False, bottom=False)
    m.box(0, 0, S1, 2 * W, 2 * F, TERRACE - S1, CREAM, top=False, bottom=False)
    m.box(0, 0, S1 - .16, 2 * W + .24, 2 * F + .24, .22, DARK)
    m.box(0, 0, TERRACE - .12, 2 * W + .5, 2 * F + .5, .2, TRIM, top="a8a398")
    if m.detail:
        m.box(0, 0, S2 - .1, 2 * W + .1, 2 * F + .1, .14, TRIM)
        m.box(0, 0, TERRACE - .3, 2 * W + .24, 2 * F + .24, .18, TRIM)
    # Parapet with short balustraded openings, all inside the wall line.
    t, z = .24, TERRACE + .08
    for x, y, w, d in ((0, -F + t / 2, 2 * W, t), (0, F - t / 2, 2 * W, t),
                       (-W + t / 2, 0, t, 2 * F - 2 * t), (W - t / 2, 0, t, 2 * F - 2 * t)):
        m.box(x, y, z, w, d, PARAPET - z - .1, CREAM, bottom=False, top=False)
        m.box(x, y, PARAPET - .1, w + .14, d + .14, .1, TRIM)
    for side, spots in (("front", (-2, 0, 2)),
                        ("left", (-7, -4.9, -2.8, -.7, 1.4, 3.5, 5.6, 7.7)),
                        ("right", (-7, -4.9, -2.8, -.7, 1.4, 3.5, 5.6, 7.7))):
        f = Face(m, side)
        for s in spots:
            f.box(s, .015, TERRACE + .3, 1.6, .03, .5, "8b8475", top=False, bottom=False)
            if m.detail:
                for i in range(7):
                    f.box(s + (i - 3) * .225, .04, TERRACE + .3, .1, .05, .5, TRIM,
                          top=False, bottom=False)


def roof(m):
    # Tiled stair head near the right wall, and a low tank at the rear.
    x, y, w, d, a, b = 3.0, -4.3, 4.3, 3.4, 13.35, 14.3
    m.box(x, y, TERRACE, w, d, a - TERRACE, CREAM, top=False, bottom=False)
    ridge = x - .75
    left, right = x - w / 2, x + w / 2
    for yy, s in ((y - d / 2, 1), (y + d / 2, -1)):
        tri = [(left, yy, a), (right, yy, a), (ridge, yy, b - .08)]
        m.tri(*tri[::s], CREAM)
    n, k = y - d / 2 - .25, y + d / 2 + .25
    m.quad((left - .25, n, a - .1), (ridge, n, b), (ridge, k, b), (left - .25, k, a - .1), TILE)
    m.quad((ridge, n, b), (right + .1, n, a), (right + .1, k, a), (ridge, k, b), TILE)
    m.box(left - .04, y, TERRACE + .1, .08, 1.3, 1.65, WOOD, bottom=False)
    m.box(3.4, 8.3, TERRACE, 2.1, 2.1, .85, "d5cfc1", bottom=False)


def front(m):
    f = Face(m, "front")
    for i, s in enumerate((-4.25, -2.35, 2.35, 4.25)):
        f.window(s, 1.45, 1.0, 1.95, light=i == 2, base=True)
    # Doorway, two columns and a shallow curved pediment.
    f.box(0, .05, G, 1.5, .1, 2.75, WOOD, bottom=False)
    f.box(0, .12, G, 1.0, .06, 2.05, glass("352a26"), top=False, bottom=False)
    f.box(0, .12, G + 2.2, 1.2, .06, .4, warm("b99467"), top=False, bottom=False)
    for i, h in enumerate((.2, .4, .6)):
        f.box(0, 1.5 - i * .32, 0, 2.7, .34, h, PLINTH, bottom=False)
    f.box(0, .36, 0, 2.7, .72, G, PLINTH, bottom=False)
    for s in (-1.05, 1.05):
        x, y, _ = f.p(s, .46, 0)
        m.box(x, y, G, .46, .46, .5, DARK, bottom=False)
        m.column(x, y, G + .5, .17, 2.15, BROWN, 10 if m.detail else 6, .145, cap=False)
        m.box(x, y, G + 2.65, .44, .44, .22, DARK)
    f.box(0, .4, G + 2.87, 2.75, .8, .34, DARK)
    n = 10 if m.detail else 6
    arc = [(-1.35 + 2.7 * i / n, G + 3.21 + .72 * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        p, q, r, s = (f.p(a, .7, G + 3.21), f.p(b, .7, G + 3.21), f.p(b, .7, zb), f.p(a, .7, za))
        if za == arc[0][1]:
            m.tri(p, q, r, BROWN)
        elif zb == arc[-1][1]:
            m.tri(p, q, s, BROWN)
        else:
            m.quad(p, q, r, s, BROWN)
        f.face([(a, .8, za), (b, .8, zb), (b, 0, zb), (a, 0, za)], DARK)
        if m.detail:
            m.beam(f.p(a, .74, za), f.p(b, .74, zb), .07, DARK, 4)
    # First floor: three grouped windows between the corner balconies.
    for i, s in enumerate((-1.45, 0, 1.45)):
        f.window(s, S1 + .95, .9, 1.8, light=i == 0)
    # Second floor: a wide timber balcony between two windows.
    f.balcony(0, S2 + .05, 6.1, 1.25, 2.75, 3, light=True)
    for i, s in enumerate((-4.3, 4.3)):
        f.window(s, S2 + .85, 1.0, 1.9, light=i == 1)
    m.light(0, -F - 1.0, 3.3, 3.2, "ffc98a")


def corners(m):
    # Each first-floor balcony reads as two wings around the front corner.
    f = Face(m, "front")
    for d, side in ((-1, "left"), (1, "right")):
        f.balcony(d * (W - 1.23), S1 + .05, 2.5, 1.25, 2.55, 1, light=d > 0)
        Face(m, side).balcony(-F + 1.45, S1 + .05, 2.6, 1.2, 2.55, 1)


def sides(m):
    bays = (-9.3, -6.75, -4.2, -1.6, .85, 2.55, 4.3, 6.75, 9.3)
    lit = {("left", 0, 2), ("left", 1, 5), ("left", 2, 0), ("left", 2, 6),
           ("right", 0, 5), ("right", 1, 2), ("right", 1, 8), ("right", 2, 4)}
    for side in ("left", "right"):
        f = Face(m, side)
        for floor, z in enumerate((1.45, S1 + .9, S2 + .85)):
            for i, s in enumerate(bays):
                if floor and i in (3, 7) or floor == 1 and i == 0:
                    continue
                f.window(s, z, .72 if i == 5 else 1.08, 1.95,
                         light=(side, floor, i) in lit, base=not floor)
        # Two timber stacks, enclosed between the upper balconies.
        for j, s in enumerate((bays[3], bays[7])):
            f.box(s, .55, S1, 2.2, 1.05, .1, DARK)
            f.box(s, .55, S1 + 2.55, 2.2, 1.05, S2 - S1 - 2.5, SHUTTER)
            for z, top in ((S1 + .05, False), (S2 + .05, True)):
                stack(f, s, z, top, light=(side == "left") == (j == 0) and top)


def stack(f, s, z, top, light):
    if top:
        f.balcony(s, z, 2.35, 1.15, 2.55, 1, light)
        return
    m = f.m
    f.box(s, .58, z - .42, 2.5, 1.2, .42, BROWN)
    f.box(s, .06, z, 2.05, .1, 2.5, SHUTTER, top=False, bottom=False)
    f.box(s, .13, z + .1, .95, .05, 2.1, glass("39332f"), top=False, bottom=False)
    for d in (-1, 1):
        f.box(s + d * 1.05, 1.02, z, .13, .13, 2.5, WOOD, top=False, bottom=False)
        f.railing(s + d * 1.05, .55, z, .95, True)
    f.railing(s, 1.02, z, 2.1)


def rear(m):
    f = Face(m, "back")
    for floor, z in enumerate((1.45, S1 + .9, S2 + .85)):
        for i, s in enumerate((-3.6, 0, 3.6)):
            f.window(s, z, 1.08, 1.95, light=(floor, i) in ((1, 0), (2, 2)), base=not floor)


def court(m):
    m.box(0, -.7, 0, 16.9, 25.9, .1, "aaa59a", bottom=False)
    m.box(7.0, -11.3, .1, 2.7, 4.7, .035, PAVE, bottom=False)
    front_y = -13.42
    m.box(0, front_y, 0, 10.4, .26, 1.0, BROWN, bottom=False)
    m.box(0, front_y, 1.0, 10.4, .36, .1, DARK)
    for d in (-1, 1):
        m.box(d * 8.4, -.6, 0, .18, 25.5, 1.3, BROWN, bottom=False)
        for x in (5.45, 8.3):
            m.box(d * x, front_y, 0, .55, .55, 2.05, BROWN, bottom=False)
            m.box(d * x, front_y, 2.05, .74, .74, .16, DARK)
            urn = [(.2, 2.21), (.31, 2.42), (.1, 2.66), (.13, 2.78), (0, 2.92)]
            m.lathe(d * x, front_y, urn, BROWN, 8 if m.detail else 5)
    m.box(0, front_y, 1.86, 10.4, .05, .05, IRON)
    # The commemorative board stays blank.
    m.box(-.5, front_y - .19, .72, 1.75, .09, 1.35, BROWN)
    m.box(-.5, front_y - .25, .8, 1.58, .05, 1.19, "e9e1c9")
    if m.detail:
        for i in range(33):
            m.box(-5.1 + i * .319, front_y, 1.1, .035, .035, .86, IRON, top=False, bottom=False)
        for x, y0 in ((-5.72, 1), (5.72, 1)):
            for i in range(7):
                m.box(x, front_y + .45 + i * .3, .1, .04, .04, 1.75, IRON, bottom=False)
            for z in (.2, 1.6):
                m.box(x, front_y + 1.35, z, .05, 2.0, .05, IRON)
    for i, x in enumerate((-4.4, -3.1, -1.95, 2.1, 3.2, 4.5)):
        m.dome(x, -12.55, .1, .5, .75 + .25 * (i % 2), leaf("5c7b40"),
               8 if m.detail else 5, 3 if m.detail else 2)


def build(m):
    body(m)
    roof(m)
    front(m)
    corners(m)
    sides(m)
    rear(m)
    court(m)
