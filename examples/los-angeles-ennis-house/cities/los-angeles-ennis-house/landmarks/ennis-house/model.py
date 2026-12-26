"""Ennis House, Los Angeles. Frank Lloyd Wright's hilltop textile-block house.

Numbers are metres in the survey frame: X runs along the house toward the
east-southeast, Y toward the entrance gate, Z above 240 m. `Site` moves them
to the model origin at the foot of the great south wall.
"""
from art import glass, leaf, metal, turf, warm, water

FOOT, SOUTH = 8.5, 13.0


def shift(points):
    return [(x, y + SOUTH) for x, y in points]


# Foot of the walls with its ground height, and the edge of the lot beside it.
BANK = [
    ((-37.9, -9.1, 9.0), (-39.8, -14.5)), ((-20, -9.1, 9.0), (-20, -17.5)),
    ((-9.5, -9.1, 9.1), (-12, -18.6)), ((-9.4, -10.45, 9.2), (-9, -19)), ((1.8, -10.45, 10.2), (4, -19)),
    ((2.2, -7.8, 11.0), (12, -19)), ((32.7, -7.8, 11.2), (32, -17)),
    ((38.5, -9.8, 9.7), (40, -13)), ((38.3, -2.4, 12.6), (42, -3)),
    ((37.6, 5, 14.3), (41.5, 6)), ((33.6, 13.3, 13.2), (35, 14.2)),
    ((20, 13.3, 13.0), (20, 14.2)), ((0, 13.2, 15.3), (0, 14.5)),
    ((-10, 14.7, 16.5), (-10, 15.5)), ((-31, 14.7, 16.6), (-31, 15.8)),
    ((-37.9, 11.6, 16.4), (-40, 13)), ((-37.9, 1, 14), (-40, 1)),
]

PLACE = dict(
    name="Ennis House",
    at=[-118.29292996, 34.11606391],
    angle=-21.5,
    view=[-1, 11, 7.5, 19.42, 63, 40],
    replace=[
        shift([(-37.6, -9.6), (2, -9.6), (2, -8.2), (33.4, -8.2), (33.4, 13.4), (-37.6, 13.4)]),
    ],
    lot=dict(ground=shift([p for _, p in BANK])),
)

BLOCK = 0.406  # sixteen inches
WALL = PLAIN = "dcc59c"
JOINT = "c7ae83"
WOVEN = "d3ba8f"
BAND = "c4a87c"
INK = "a58a62"
ROOF = "ddd6c7"
PAVE = "dccbab"
TEAK = "7c4a2c"
IRON = metal("38312c")
DARK = glass("33414b")
SOIL = "8d8a58"


class Site:
    def __init__(self, m):
        self.m = m

    def box(self, x0, x1, y0, y1, z0, z1, paint, top=None):
        self.m.box((x0 + x1) / 2, (y0 + y1) / 2 + SOUTH, z0 - FOOT,
                   x1 - x0, y1 - y0, z1 - z0, paint, top=top, bottom=False)

    def slab(self, x0, x1, y0, y1, z, paint):
        z -= FOOT
        y0, y1 = y0 + SOUTH, y1 + SOUTH
        self.m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), paint)

    def face(self, side, at, a, b, z0, z1, paint, out=.03):
        """A panel on a wall facing one compass side of the house."""
        z0, z1 = z0 - FOOT, z1 - FOOT
        if side in "SN":
            y = at + SOUTH + (out if side == "N" else -out)
            p, q = ((a, y), (b, y)) if side == "S" else ((b, y), (a, y))
        else:
            x = at + (out if side == "E" else -out)
            p, q = (a + SOUTH, b + SOUTH) if side == "E" else (b + SOUTH, a + SOUTH)
            p, q = (x, p), (x, q)
        self.m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), paint)

    def band(self, x0, x1, y0, y1, z, sides="SNEW", paint=BAND, high=BLOCK):
        for side in sides:
            at, a, b = {"S": (y0, x0, x1), "N": (y1, x0, x1),
                        "E": (x1, y0, y1), "W": (x0, y0, y1)}[side]
            self.face(side, at, a, b, z, z + high, paint)

    def key(self, side, at, s, z, size=.31, inner=False):
        """An abstract stepped relief, one per patterned block."""
        h = size / 2
        self.face(side, at, s - h, s + h, z - h, z + h, INK, .045)
        self.face(side, at, s - h * .62, s + h * .62, z - h * .62, z + h * .62, WOVEN, .06)
        if inner:
            self.face(side, at, s - h * .1, s + h * .62, z - h * .62, z + h * .1, INK, .075)

    def joints(self, side, at, a, b, z0, z1, pitch=2 * BLOCK):
        """Quiet square joints at every second block, measured from the top."""
        if not self.m.detail or z1 - z0 < pitch:
            return
        n = max(1, round((b - a) / pitch))
        for i in range(1, n):
            q = a + (b - a) * i / n
            self.face(side, at, q - .016, q + .016, z0, z1, JOINT, .018)
        z = z1 - pitch
        while z > z0 + .2:
            self.face(side, at, a, b, z - .016, z + .016, JOINT, .018)
            z -= pitch

    def course(self, side, at, a, b, z, step=BLOCK):
        if self.m.detail:
            n = int((b - a) / step)
            for i in range(n):
                self.key(side, at, (a + b) / 2 + (i - (n - 1) / 2) * step, z + BLOCK / 2)

    def weave(self, side, at, a, b, z0, z1, holes=()):
        """Patterned blocks alternate with plain ones over a whole wall."""
        if not self.m.detail:
            return
        nx, nz = int((b - a) / BLOCK), int((z1 - z0) / BLOCK)
        for j in range(nz):
            for i in range(j % 2, nx, 2):
                s, z = a + (b - a) * (i + .5) / nx, z0 + (z1 - z0) * (j + .5) / nz
                if not any(p - .2 < s < q + .2 and u - .2 < z < v + .2 for p, q, u, v in holes):
                    self.key(side, at, s, z, .3, True)

    def block(self, x0, x1, y0, y1, z0, roof, rim, paint=WALL, wide=.3):
        """A flat-roofed volume behind a parapet, with a patterned top course."""
        self.box(x0, x1, y0, y1, z0, rim, paint, top=False)
        a, b, c, d = x0 + wide, x1 - wide, y0 + wide, y1 - wide
        self.slab(a, b, c, d, roof, ROOF)
        for rect in ((x0, x1, y0, c), (x0, x1, d, y1), (x0, a, c, d), (b, x1, c, d)):
            self.slab(*rect, rim, PLAIN)
        for side, at, p, q in (("N", c, a, b), ("S", d, a, b), ("E", a, c, d), ("W", b, c, d)):
            self.face(side, at, p, q, roof, rim, WOVEN, 0)
        self.band(x0, x1, y0, y1, rim - BLOCK)
        for side, at, p, q in (("S", y0, x0, x1), ("N", y1, x0, x1), ("E", x1, y0, y1), ("W", x0, y0, y1)):
            self.joints(side, at, p, q, z0, rim - BLOCK)

    def tiers(self, x0, x1, y0, y1, top, sides, floor=ROOF, step=.27):
        """Great battered walls. Every fifth course is patterned."""
        z, k, high = top, 0, 5 * BLOCK
        while z > FOOT + .01:
            low = max(FOOT, z - high)
            g = k * step
            a, b = x0 - g * ("W" in sides), x1 + g * ("E" in sides)
            c, d = y0 - g * ("S" in sides), y1 + g * ("N" in sides)
            self.box(a, b, c, d, low, z, WALL, top=PLAIN if k else floor)
            if z - low > BLOCK:
                self.band(a, b, c, d, z - BLOCK, sides)
                for side in sides:
                    at, p, q = {"S": (c, a, b), "N": (d, a, b), "E": (b, c, d), "W": (a, c, d)}[side]
                    self.joints(side, at, p, q, low, z - BLOCK)
                    if side in "SN":
                        self.course(side, at, p, q, z - BLOCK)
            z, k = low, k + 1

    def window(self, side, at, a, b, z0, z1, light=False, bars=0, frame=TEAK):
        self.face(side, at, a, b, z0, z1, frame, .07)
        n = bars + 1
        w = (b - a - .1) / n
        for i in range(n):
            s = a + .05 + i * w
            self.face(side, at, s + .04, s + w - .04, z0 + .09, z1 - .09,
                      warm("a98a5e") if light else DARK, .1)


def terraces(s):
    # Motor court and west wall, then the long terrace and the pool terrace.
    s.tiers(-37.3, -2, -8.45, 9.2, 16.0, "SW", PAVE)
    s.tiers(-2, 33, -7.15, 12.6, 16.0, "SNE", PAVE)
    s.box(-7, 28.2, -5.2, 12.6, 16, 17.55, WALL, top=PAVE)
    s.band(-7, 28.2, -5.2, 12.6, 17.14, "N")
    s.course("N", 12.6, -7, 28.2, 17.14)
    s.box(-31.5, -7.5, -8.45, -7.95, 16, 16.8, WALL, top=PLAIN)
    s.course("S", -8.45, -31.5, -7.5, 16.38)
    s.band(-31.5, -7.5, -8.45, -7.95, 16.38, "S")
    s.box(2, 33, -7.15, -6.65, 16, 16.8, WALL, top=PLAIN)
    s.band(2, 33, -7.15, -6.65, 16.38, "S")
    s.course("S", -7.15, 2, 33, 16.38)
    s.box(32.55, 33, -6.65, -1.6, 16, 16.8, WALL, top=PLAIN)
    s.box(-.8, 11.9, -5.35, -5.0, 16, 18.4, WALL, top=PLAIN)
    s.band(-.8, 11.9, -5.35, -5, 17.98, "S")
    s.box(11.9, 29.5, -4.35, -4.0, 16, 18.4, WALL, top=PLAIN)
    s.band(11.9, 29.5, -4.35, -4, 17.98, "S")
    s.slab(17.4, 29.2, -4, -1.7, 17.6, SOIL)
    s.box(29.2, 29.5, -4, -1.5, 16, 18.4, WALL, top=PLAIN)
    # Raised terrace beside the gate and the pool wall.
    s.tiers(-12.4, -.9, 8.6, 12.75, 18.85, "N", PAVE)
    s.box(-12.4, -.9, 12.4, 12.75, 18.85, 19.6, WALL, top=PLAIN)
    s.box(-1.2, -.9, 8.6, 12.4, 17.6, 19.6, WALL, top=PLAIN)
    s.box(-.9, 28.2, 12.2, 12.6, 17.55, 18.4, WALL, top=PLAIN)
    s.band(-.9, 28.2, 12.2, 12.6, 17.98, "N")
    s.course("N", 12.6, -.9, 28.2, 17.98)
    s.box(10.8, 21, 6.2, 10.9, 17.55, 17.67, "e7dcc6")
    s.slab(11.2, 20.6, 6.6, 10.5, 17.7, water("59b7c6"))
    # Stepped prow under the dining room.
    for x0, x1, y, top, rim in ((-5.3, -2.2, -11.5, 15.1, 15.55),
                                (-9.3, -5.3, -10.6, 12.65, 13.05),
                                (-2.2, 1.7, -10.6, 12.9, 13.1)):
        s.box(x0, x1, y, -8, FOOT, rim, WALL, top=False)
        s.slab(x0 + .3, x1 - .3, y + .3, -8.4, top, SOIL)
        for r in ((x0, x1, y, y + .3), (x0, x0 + .3, y + .3, -8), (x1 - .3, x1, y + .3, -8)):
            s.slab(*r, rim, PLAIN)
        s.band(x0, x1, y, -8, rim - BLOCK, "SEW")
        s.course("S", y, x0, x1, rim - BLOCK)
    s.box(-7.6, .2, -8.65, -7.3, 15.8, 16.85, WALL, top=PLAIN)
    s.band(-7.6, .2, -8.65, -7.3, 16.44, "S")
    # Lower terraces that wrap the east end.
    s.block(32.8, 38.4, -9.9, -2.4, FOOT, 12.6, 13.15)
    s.block(33, 37, -2.4, 2.8, FOOT, 17.5, 18.1)
    s.box(28.2, 33.6, 4, 9.2, 16, 16.4, WALL, top=PAVE)


def paving(s):
    """Broad square slabs in the court and on the pool terrace."""
    if s.m.detail:
        for x0, x1, y0, y1, z in ((-29.8, -15.6, -7.95, 7.3, 16.02), (-.9, 25.6, 11, 12.2, 17.57),
                                  (-.9, 10.8, 6.4, 11, 17.57), (21, 25.6, 5.5, 11, 17.57)):
            for i in range(1, int((x1 - x0) / 1.22) + 1):
                s.slab(x0 + i * 1.22 - .02, x0 + i * 1.22 + .02, y0, y1, z, JOINT)
            for i in range(1, int((y1 - y0) / 1.22) + 1):
                s.slab(x0, x1, y0 + i * 1.22 - .02, y0 + i * 1.22 + .02, z, JOINT)


def garage(s):
    # Quarters and garage across the court, linked by the bridge over the gate.
    s.block(-36.95, -31.8, -7.6, -3.9, 16, 19.6, 19.85)
    s.window("S", -7.6, -35.2, -33.7, 17.4, 18.35)
    s.window("E", -31.8, -6.6, -5.8, 16.9, 18.7, True)
    s.window("S", -8.45, -35.2, -34.6, 14.75, 15.2, frame=INK)
    s.window("S", -8.75, -35.2, -34.6, 12.95, 13.4, frame=INK)
    s.block(-36.95, -32, -3.9, 11.2, 14, 21.1, 21.35)
    s.box(-36.6, -33.1, -3.6, 5.2, 21.1, 22.0, WALL, top=ROOF)
    s.box(-32, -29.8, -1.6, 9.2, 16, 18.85, WALL, top=PAVE)
    s.box(-30.15, -29.8, -1.6, 9.2, 18.85, 19.55, WALL, top=PLAIN)
    s.band(-32, -29.8, -1.6, 9.2, 19.1, "E")
    s.course("E", -29.8, -1.6, 9.2, 19.1)
    for i in range(7):
        s.window("E", -32, -.9 + i * 1.35, -.05 + i * 1.35, 19.2, 20.65, i in (1, 4))
    s.window("E", -29.8, 1.2, 4.4, 16.1, 18.3, frame=TEAK, bars=3)
    # Bridge. The two gateways stand open beneath it.
    for x0, x1 in ((-30.2, -21.2), (-16.3, -14.9), (-13.5, -12.2)):
        s.box(x0, x1, 9.2, 13.85, 16, 19.05, WALL, top=False)
        s.band(x0, x1, 9.2, 13.85, 16.65, "SN")
    s.box(-30.2, -12.2, 9.2, 13.85, 19.05, 19.7, WALL, top=PAVE)
    s.slab(-30.2, -12.2, 9.2, 13.85, 19.06, PLAIN)
    for y0, y1, side in ((9.2, 9.55, "S"), (13.5, 13.85, "N")):
        s.box(-30.2, -12.2, y0, y1, 19.7, 20.05, WALL, top=PLAIN)
        s.box(-30.2, -12.2, y0, y1, 20.46, 20.9, WALL, top=PLAIN)
        s.slab(-30.2, -12.2, y0, y1, 20.46, PLAIN)
        for i in range(10):
            x = -30.2 + i * 1.866
            s.box(x, x + 1.206, y0, y1, 20.05, 20.46, WALL, top=False)
        for z in (19.2, 20.48):
            at = y0 if side == "S" else y1
            s.band(-30.2, -12.2, y0, y1, z, side)
            s.course(side, at, -30.2, -12.2, z)
    # Plain iron lattices, an original simplification.
    for x0, x1, n in ((-21.2, -16.3, 11), (-14.9, -13.5, 3)):
        for z in (16.75, 17.6, 18.35, 18.98):
            s.box(x0, x1, 13.1, 13.16, z, z + .06, IRON)
        if s.m.detail:
            for i in range(n + 1):
                x = x0 + (x1 - x0) * i / n
                s.box(x - .025, x + .025, 13.1, 13.16, 16.68, 19, IRON, top=False)


def house(s):
    # West rooms over the entrance, their balcony and the corner bay.
    s.block(-14.5, -6.5, -3.4, 4.9, 16, 23.1, 23.65)
    s.block(-13.45, -6.5, 4.9, 8.6, 16, 22.9, 23.15)
    s.box(-15.5, -13.4, -.4, 8.6, 18.05, 18.45, WALL, top=PAVE)
    s.box(-15.5, -15.15, -.4, 8.6, 18.45, 19.3, WALL, top=PLAIN)
    s.slab(-15.5, -13.4, -.4, 8.6, 18.06, INK)
    s.band(-15.5, -13.4, -.4, 8.6, 18.85, "W")
    s.course("W", -15.5, -.4, 8.6, 18.85)
    s.course("W", -15.5, -.4, 8.6, 18.06)
    s.box(-15.6, -14.5, -3.4, -.4, 16, 16.7, WALL, top=PLAIN)
    s.box(-15.4, -14.5, -.4, .2, 16, 18.05, WALL, top=False)
    s.window("W", -14.5, 1.5, 2.7, 16, 18, True)
    s.window("W", -14.5, 3.3, 4.6, 16.6, 18)
    s.window("W", -14.5, -2.5, -1.6, 19.6, 21.5)
    s.window("W", -14.5, .9, 2.2, 19.3, 21.4, True, 1)
    s.window("W", -13.45, 5.9, 7.7, 19.3, 21.3, bars=1)
    s.weave("W", -14.5, -3.4, 4.9, 16.4, 23.2, [(-2.5, -1.6, 19.6, 21.5), (.2, 4.9, 16, 21.5)])
    s.weave("S", -3.4, -14.5, -8.1, 18.8, 23.2, [(-13.4, -12.2, 19.2, 20.5), (-11.4, -10.5, 19.2, 20.5)])
    s.window("S", -3.4, -13.4, -12.2, 19.2, 20.5)
    s.window("S", -3.4, -11.4, -10.5, 19.2, 20.5, True)
    s.window("N", 8.6, -11.8, -10.7, 21.25, 21.75)
    s.window("N", 8.6, -9.9, -8.8, 21.25, 21.75)
    s.window("N", 8.6, -11.4, -8, 19.2, 19.7)
    s.box(-8.0, -6.1, -4.1, -.9, 18.9, 20.7, DARK, top=False)
    s.box(-8.05, -6.1, -4.2, -.9, 16, 18.9, WALL, top=PLAIN)
    s.block(-8.1, -6.0, -4.35, -.85, 20.7, 26.1, 26.4)
    s.slab(-8.1, -6.0, -4.35, -.85, 20.71, INK)

    # Dining tower. A light batter and an all-over woven surface.
    s.block(-6.9, -.6, -7.6, 7.4, 16, 20, 20.2, WALL)
    s.block(-6.7, -.7, -7.42, 7.2, 20, 24.5, 24.95)
    tall = [(-5.7, -1.7, 16, 22.95)]
    s.weave("S", -7.6, -6.9, -.6, 17, 19.8, tall)
    s.weave("S", -7.42, -6.7, -.7, 20.2, 24.5, tall)
    s.weave("N", 7.4, -6.9, -.6, 17.6, 19.8, tall)
    s.weave("N", 7.2, -6.7, -.7, 20.2, 24.5, tall)
    s.weave("W", -6.7, -7.42, -4.4, 20.2, 24.5)
    s.weave("E", -.7, -7.42, -3.4, 20.2, 24.5)
    s.weave("E", -.7, 2.4, 7.2, 20.7, 24.5)
    for side, y, base in (("S", -7.6, 18.2), ("N", 7.4, 17.6)):
        near = (lambda d: (y - d, y)) if side == "S" else (lambda d: (y, y + d))
        for x0, x1, top, d in ((-4.95, -4.6, 22.6, .42), (-2.9, -2.55, 22.6, .42),
                               (-5.75, -5.5, 21.2, .24), (-2.0, -1.75, 21.2, .24)):
            s.box(x0, x1, *near(d), base, top, WALL)
        s.box(-4.95, -2.55, *near(.5), 22.45, 22.95, WALL)
        s.box(-4.95, -2.55, *near(.5), base - .45, base, WALL)
        s.window(side, y + (-.12 if side == "S" else .12), -4.6, -2.9, base, 22.45, True, 2)
        for x0, x1 in ((-5.5, -4.95), (-2.55, -2.0)):
            s.window(side, y - (.1 if side == "S" else -.1), x0, x1, base, 20.9)
    s.window("S", -7.6, -4.4, -3.1, 16, 17.7)

    # Living room, its east shoulder and the tall hearth.
    s.block(-1.4, 11.65, -3.4, 2.5, 17.5, 25.05, 26.2)
    s.block(11.65, 17.2, -3.4, 2.5, 17.5, 24.2, 24.6)
    for i, z in enumerate((22.1, 23.3, 24.5)):
        s.band(-.6, 11.65, -3.4, 2.5, z, "S", BAND)
        s.course("S", -3.4, -.5, 11.6, z)
        if i < 2:
            s.band(11.65, 17.2, -3.4, 2.5, z - .4, "SE", BAND)
            s.course("S", -3.4, 11.7, 17.2, z - .4)
    s.window("S", -3.4, 3.9, 7.4, 17.7, 20.3, True, 3)
    s.window("S", -3.4, 3.9, 7.4, 20.85, 21.5, bars=2)
    for x in (2.7, 7.9):
        s.window("S", -3.4, x, x + .75, 17.7, 20.3)
        s.window("S", -3.4, x, x + .75, 20.85, 21.5)
    s.box(2.4, 8.95, -3.75, -3.4, 21.5, 21.85, WALL)
    s.box(2.4, 8.95, -3.65, -3.4, 20.38, 20.78, WALL)
    s.window("S", -3.4, -.2, 1.1, 18.1, 19.8)
    s.window("S", -3.4, 12.1, 12.8, 17.7, 19.9)
    s.window("S", -3.4, 13.7, 15.5, 17.9, 19.9, True, 1)
    s.window("S", -3.4, 16.2, 16.9, 17.7, 19.9)
    s.box(11.7, 17.4, -3.75, -3.4, 19.95, 20.35, WALL)
    s.window("E", 17.2, -2.9, -1.2, 18, 19.9)
    s.block(-.7, 3.2, 2.5, 5.2, 17.5, 20.45, 20.7)
    s.block(2.1, 7.9, 2.5, 6.3, 17.5, 21.9, 22.2)
    s.block(3.55, 6.65, 1.2, 5.7, 21.9, 25.6, 25.9)
    s.window("N", 5.2, .1, 1.3, 17.6, 20)

    # Loggia. A regular march of piers looks north over the pool terrace.
    s.box(7.9, 26.7, .9, 4.5, 17.5, 20.55, WALL, top=ROOF)
    s.box(7.9, 26, 4.3, 5.45, 20.1, 20.55, WOVEN, top=ROOF)
    s.slab(7.9, 26, 4.3, 5.45, 20.11, INK)
    s.band(7.9, 26, 4.3, 5.45, 20.13, "N")
    s.course("N", 5.45, 7.9, 26, 20.13)
    for i in range(12):
        x = 8.45 + i * 1.42
        s.box(x, x + .5, 4.5, 5.0, 17.55, 20.1, WOVEN, top=False)
        if i < 11:
            s.window("N", 4.5, x + .5, x + 1.42, 17.6, 20.1, i in (1, 2, 5, 8))
    s.box(17.2, 26.7, 1.9, 2.65, 20.55, 22.1, WALL, top=PLAIN)
    s.band(17.2, 26.7, 1.9, 2.65, 21.7, "SN")
    s.course("N", 2.65, 17.2, 26.7, 21.7)
    s.course("S", 1.9, 17.2, 26.7, 21.7)
    s.box(17.2, 26.7, -.8, .9, 17.5, 20.55, WALL, top=ROOF)
    for i in range(6):
        s.window("S", -.8, 17.7 + i * 1.45, 18.8 + i * 1.45, 17.7, 19.9, i in (2, 3))

    # East bedroom and the narrow tower at the end of the gallery.
    s.block(26.65, 33.6, -1.55, 4, 16, 22, 22.3)
    s.block(25.6, 28.45, 1.3, 7.7, 16, 23.2, 23.5)
    s.window("S", -1.55, 29.6, 31.4, 18, 19.8, True, 1)
    s.window("S", -1.55, 27.3, 28.1, 18, 19.8)
    s.window("E", 33.6, 0, 1.6, 18.1, 19.9)
    s.window("N", 7.7, 26.7, 27.3, 18, 20)
    s.course("S", -1.55, 26.7, 33.6, 21.9)
    s.course("N", 7.7, 25.7, 28.4, 23.1)
    s.course("S", -4.35, 11.9, 29.5, 17.98)
    s.course("S", -5.35, -.8, 11.9, 17.98)


def grounds(m, s):
    up = [(x, y + SOUTH, z - FOOT) for (x, y, z), _ in BANK]
    low = [(x, y + SOUTH, .12) for _, (x, y) in BANK]
    for i in range(len(BANK)):
        j = (i + 1) % len(BANK)
        m.quad(low[i], low[j], up[j], up[i], turf("7f8a52"))
    # Sloping ground behind the stepped terraces at the northeast corner.
    hub = (37, 2.7, 14.4)
    rim = [(37, -2.4, 12.8), (38.3, -2.4, 12.6), (37.6, 5, 14.3), (33.6, 13.3, 13.2), (33, 2.7, 15)]
    for a, b in zip(rim, rim[1:]):
        m.tri(*((x, y + SOUTH, z - FOOT) for x, y, z in (hub, a, b)), turf("7f8a52"))
    s.box(-31, -8, 9.2, 14.7, FOOT, 16.62, WALL, top=PAVE)
    # Canopy positions and heights follow the lidar. Species are illustrative.
    for x, y, z, h, kind in (
        (-9, 14.6, 16, 9.5, "cedar"), (-28.5, 15, 15, 12, "cedar"),
        (23, 14.2, 11.5, 14, "pine"), (31, 11, 14.2, 10.5, "pine"),
        (35.5, 6.5, 14.3, 8, "oak"), (39.8, -5, 10.5, 18, "pine"),
        (39.5, 2, 13, 9.5, "oak"), (-38.7, 3, 11.5, 11, "oak"),
        (-1, 9.4, 17.6, 3.8, ""), (21.8, -2.7, 17.6, 3, ""),
        (0, -14.8, 9.2, 6, ""), (4.5, -13, 9.8, 5.6, ""), (9, -13.8, 9.4, 5.2, ""),
        (24, -11, 10.4, 3.4, ""), (28, -13.5, 9.2, 3.4, ""), (33.5, -12.5, 9, 3.8, ""),
        (-30, -13.4, 8.5, 3.4, ""), (-25, -12.2, 8.6, 3.2, ""), (-18, -13, 8.6, 3, ""),
        (-12.5, -13, 8.7, 3.6, ""), (-35, -13, 8.6, 3.6, ""), (15, -13, 9.6, 3.2, ""),
    ):
        m.tree(x, y + SOUTH, z - FOOT, h, kind)
    s.box(-28.8, -22.5, 7.4, 8.9, 16, 16.35, SOIL)
    if m.detail:
        for i in range(9):
            m.dome(-28.2 + i * .66, 8.15 + SOUTH, 16.3 - FOOT, .42, .5 + .25 * (i % 3), leaf("6c8350"), 7, 3)
        for i in range(7):
            m.dome(18.2 + i * 1.6, -3 + SOUTH, 17.55 - FOOT, .55, .6 + .2 * (i % 2), leaf("758a53"), 7, 3)
    for x, y, z, r in ((-17.8, 8.6, 18.6, 5), (-15.9, 2, 17.8, 4), (-3.7, -9, 17.2, 4.5),
                       (5.6, -4.4, 18.3, 4), (16, 6.4, 18.2, 6), (-31, 6, 18.2, 3.5)):
        m.light(x, y + SOUTH, z - FOOT, r, "ffc27a")


def build(m):
    s = Site(m)
    grounds(m, s)
    terraces(s)
    paving(s)
    garage(s)
    house(s)
