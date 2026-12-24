"""Green Hall and its carillon tower. Three gabled brick ranges around a court.

Local axes follow the building: +y runs up the quadrangle range, +x points to
the court. Survey elevations (NAVD88 metres) are kept in the recipe and shifted
by the elevation of the map ground beneath the tower.
"""
from art import ashlar, brick, glass, shingle, window, standing_seam, circle, rectangle

PLACE = dict(name="Galen Stone Tower and Green Hall", at=[-71.305299, 42.292966],
             angle=-29.5, group="tower", view=[2, 14, 17, 18.0, 58, 62],
             anchor=[0, 0, 56], detail=30, replace=[])

DATUM = 44.08
BASE = 36.0            # below the lowest ground on the sloping east side
BRICK = brick("8f6757")
DEEP = brick("745245")
STONE = ashlar("d3c8b0")
TRIM = "cfc4ac"
SLATE = shingle("7f8a80")
FLAT = standing_seam("6f726c")
PANE = glass("35444d")
LOUVER = "2c2d2f"
DOOR = "3c2c25"
ROOM = window("5b5a4a")


def up(z):
    return z-DATUM


class Range:
    """A gabled volume. `line` is its roof section, as (across, elevation)."""

    def __init__(self, m, axis, a, b, line):
        self.m, self.axis, self.a, self.b, self.line = m, axis, a, b, line

    def at(self, s, c, z):
        return (s, c, up(z)) if self.axis == "x" else (c, s, up(z))

    def face(self, pts, tint, flip=False):
        p = [self.at(*q) for q in pts]
        if (self.axis == "y") != flip:
            p = p[::-1]
        self.m.quad(*p, tint)

    def build(self, base=BASE, ends=(True, True), walls=(True, True), roof=SLATE, coping=(False, False)):
        a, b, line = self.a, self.b, self.line
        for (c, z), (d, w) in zip(line, line[1:]):
            self.face([(a, c, z), (b, c, z), (b, d, w), (a, d, w)], FLAT if z == w else roof)
            if ends[0]:
                self.face([(a, d, base), (a, c, base), (a, c, z), (a, d, w)], BRICK)
            if ends[1]:
                self.face([(b, c, base), (b, d, base), (b, d, w), (b, c, z)], BRICK)
        c, z = line[0]
        if walls[0]:
            self.face([(a, c, base), (b, c, base), (b, c, z), (a, c, z)], BRICK)
        d, w = line[-1]
        if walls[1]:
            self.face([(b, d, base), (a, d, base), (a, d, w), (b, d, w)], BRICK)
        if self.m.detail:
            for end, s, t in ((coping[0], a-.08, a+.42), (coping[1], b-.42, b+.08)):
                if end:
                    self.cope(s, t)
        return self

    def cope(self, s, t):
        """Raised stone edge over a gable wall."""
        for (c, z), (d, w) in zip(self.line, self.line[1:]):
            z1, w1 = z+.42, w+.42
            self.face([(s, c, z1), (t, c, z1), (t, d, w1), (s, d, w1)], TRIM)
            self.face([(s, d, w-.18), (s, c, z-.18), (s, c, z1), (s, d, w1)], TRIM)
            self.face([(t, c, z-.1), (t, d, w-.1), (t, d, w1), (t, c, z1)], TRIM)


def occupied(*key):
    """A fixed scatter of occupied rooms, about one in six."""
    n = 17
    for k in key:
        n = (n*31+int(round(k*7))) % 9973
    return n % 13 < 2


def opening(w, s, z, width, h, lights=3, transom=False, out=.05):
    """Stone surround around a band of leaded lights."""
    z = up(z)
    # The map drapes vertices within 0.1 m of local zero, so keep edges clear of it.
    while any(abs(q) < .12 for q in (z-.16, z, z+h*.52, z+h*.52+.13, z+h, z+h+.16)):
        z += .06
    w.panel(s, z-.16, width+.36, h+.32, TRIM, out)
    x, y = w.xy(s)
    tint = ROOM if occupied(x, y, z) else PANE
    if not w.model.detail:
        w.panel(s, z, width, h, tint, out+.05)
        return
    pitch = width/lights
    for i in range(lights):
        t = s-width/2+pitch*(i+.5)
        if transom:
            w.panel(t, z, pitch-.13, h*.52, tint, out+.05)
            w.panel(t, z+h*.52+.13, pitch-.13, h*.48-.13, tint, out+.05)
        else:
            w.panel(t, z, pitch-.13, h, tint, out+.05)


def rows(w, places, levels, width=2.6, h=1.75, lights=4):
    for z in levels:
        for s in places:
            opening(w, s, z, width, h, lights)


def dormer(m, axis, face, back, c, eave, ridge, half=1.7, base=BASE, sill=None, h=2.6, low=None):
    """Gabled bay flush with the wall, running back into the main roof."""
    a, b = sorted((face, back))
    front = (face == a, face == b)
    Range(m, axis, a, b, [(c-half, eave), (c, ridge), (c+half, eave)]).build(
        base=base, ends=front, coping=front)
    # Wall direction keeps its outside on the right.
    way = 1 if face == a else -1
    if axis == "x":
        w = m.wall((face, c+half*way), (face, c-half*way))
    else:
        w = m.wall((c-half*way, face), (c+half*way, face))
    if sill:
        opening(w, half, sill, 1.35, h, 2, True)
    if low:
        opening(w, half, low, 1.35, 1.9, 2)
    return w


def quadrangle_range(m):
    west, east = -14.9, 1.0
    Range(m, "y", 4.5, 47.5, [(west, 55.6), (-7.6, 65.0), (east, 54.7)]).build(
        ends=(True, True), coping=(False, True))
    # Lower roof behind the porch, tucked against the tower.
    Range(m, "y", -4.2, 4.5, [(west, 55.6), (-10.25, 61.5), (0, 61.5)]).build(ends=(True, False))
    bays = [7.7, 14.6, 21.6, 28.6, 35.5]
    for y in bays:
        dormer(m, "x", west-.14, -11.0, y, 58.3, 60.5, 1.6, sill=55.0, h=3.0, low=51.3)
    for y in (8.2, 15.0, 21.7, 28.5, 35.5):
        dormer(m, "x", east+.14, -3.6, y, 58.0, 60.2, 1.6, sill=55.0, h=2.7, low=50.6)
    dormer(m, "x", west-.14, -12.0, 42.6, 57.3, 59.4, 1.9, sill=54.6, h=2.6, low=51.3)

    w = m.wall((west, 47.5), (west, 4.5))
    mids = [47.5-y for y in (11.15, 18.1, 25.1, 32.05, 39.0)]
    rows(w, mids, (49.1, 52.7), 2.9, 1.75, 4)
    e = m.wall((east, 4.5), (east, 47.5))
    mids = [y-4.5 for y in (11.6, 18.35, 25.1, 32.0)]
    rows(e, mids, (52.0,), 2.7, 1.75, 4)
    rows(e, mids[:2], (45.3, 48.6), 2.7, 1.85, 4)
    rows(e, mids[2:], (49.3,), 2.7, 1.6, 4)
    w.box(w.length/2, up(48.25), w.length, .3, .28, TRIM)
    if m.detail:
        w.box(w.length/2, up(55.15), w.length, .5, .35, TRIM)
        e.box(e.length/2, up(54.3), e.length, .5, .35, TRIM)

    # Court gable, with the low loggia beside it.
    g = Range(m, "x", -4.8, 4.2, [(39.3, 57.2), (43.5, 62.4), (47.8, 57.0)])
    g.build(ends=(False, True), coping=(False, True))
    g = m.wall((4.2, 39.3), (4.2, 47.8))
    for z, h in ((45.2, 2), (48.7, 2), (52.2, 2), (56.0, 2.8)):
        opening(g, 4.2, z, 3.3 if z < 56 else 2.1, h, 4 if z < 56 else 3, z > 55)
    m.prism([(1, 26), (4, 26), (4, 39.3), (1, 39.3)], up(BASE), up(48.6), STONE, FLAT)
    l = m.wall((4, 26), (4, 39.3))
    for i in range(5):
        l.arch(1.45+i*2.6, up(44.3), 1.8, 3.2, LOUVER, .05, 8 if m.detail else 4)


def porch_and_front(m):
    """Arched entrance and the gable that faces the quadrangle."""
    face = -16.0
    Range(m, "x", face, -7, [(-10.5, 58.3), (-6.1, 62.7), (-2.7, 59.2)]).build(
        ends=(True, False), coping=(True, False))
    Range(m, "x", -14.9, -7.5, [(-14.3, 55.9), (-10.4, 60.6), (-6.3, 60.6)]).build(
        ends=(True, False), coping=(False, False))
    m.prism(rectangle(-13.9, 0, 4.2, 5.5), up(BASE), up(58.7), BRICK, FLAT)
    w = m.wall((face, 2.75), (face, -2.75))
    s = 2.75
    n = 10 if m.detail else 5
    # A deep stone portal, stepped in toward the door.
    m.box(face-.3, 0, up(BASE), 1.0, 4.9, 55.7-BASE, STONE)
    for k, (width, h, tint) in enumerate(((3.9, 7.0, "b9ad95"), (3.3, 6.5, "998e79"), (2.7, 6.0, "4f473e"))):
        w.arch(s, up(47.95), width, h, tint, .85+.04*k, n)
    w.panel(s, up(47.95), 1.7, 2.6, DOOR, 1.0)
    w.panel(s, up(51.4), 1.5, 1.5, ROOM, 1.0)
    opening(w, s, 56.3, 1.4, 1.5, 2)
    for y in (-2.6, 2.6):
        m.box(face-.45, y, up(BASE), 1.0, .75, 58.2-BASE, STONE)
        m.column(face-.45, y, up(58.2), .42, 1.6, STONE, 4, .05, False, .7854)
    if m.detail:
        w.box(s, up(58.5), 5.5, .4, .6, TRIM)
        m.light(face-1.7, 0, up(50.3), 7, "ffc78a")
    # The map ground is smoother than the real terrace, so steps meet it.
    for i in range(8 if m.detail else 3):
        k = 1 if m.detail else 8/3
        m.box(face-1.1-.36*k*(i+.5), 0, up(BASE), .36*k, 5.6, 47.9-.3*k*i-BASE, STONE, bottom=False)
    g = m.wall((face, -2.75), (face, -10.5))
    for z, width, h, lights in ((49.1, 3.6, 2.0, 5), (53.0, 2.4, 3.6, 3)):
        opening(g, 4.2, z, width, h, lights, z > 52)
    g.box(g.length/2, up(48.25), g.length, .3, .28, TRIM)
    k = m.wall((-14.9, -10.5), (-14.9, -14.3))
    rows(k, (1.9,), (49.1, 52.7), 1.6, 1.75, 2)


def court_range(m):
    """Double-ridged range that steps down the slope beside the tower."""
    Range(m, "x", -7.6, 5.7, [(-16.2, 57.4), (-10.6, 64.35), (-4.2, 64.35)]).build(
        coping=(True, True))
    Range(m, "x", 5.7, 11.8, [(-16.2, 54.1), (-10.2, 61.6), (-4.4, 54.3)]).build(ends=(False, True))
    Range(m, "x", 11.8, 29.1, [(-16.2, 54.1), (-10.2, 61.6), (-6.85, 57.4), (-4.6, 57.4), (.5, 51.3)]).build(
        coping=(False, True))
    Range(m, "x", 29.1, 31.7, [(-9.4, 51.2), (-4.8, 57.1), (.5, 51.3)]).build(ends=(False, True))
    Range(m, "x", 31.7, 34.5, [(-9.4, 51.2), (-4.8, 57.1), (-1.7, 53.6)]).build(
        ends=(False, True), coping=(False, True))
    for x in (14, 20, 25.8, 30.6):
        dormer(m, "y", .64, -3.8, x, 54.4, 56.2, 1.35, sill=51.8, h=2.0)
    n = m.wall((31.7, .5), (11.8, .5))
    rows(n, [31.7-x for x in (14, 17, 20, 23, 25.8, 28.4)], (44.6, 48.2), 1.9, 1.8, 3)
    s = m.wall((-7.6, -16.2), (29.1, -16.2))
    # The surveyed link to Founders Hall meets this wall at x = 10 to 22.
    rows(s, [2.0, 5.3, 8.6, 11.8], (45.7, 49.3, 53.1), 2.2, 1.9, 3)
    rows(s, [15.7, 32.0, 34.9], (45.2, 49.0), 2.0, 1.8, 3)
    west = m.wall((-7.6, -14.4), (-7.6, -16.2))
    west.box(.9, up(48.2), 1.8, .2, .25, TRIM)
    e = m.wall((29.1, -16.2), (29.1, -9.4))
    rows(e, (3.4,), (43.0, 46.8, 50.6), 2.6, 1.8, 4)
    opening(e, 5.2, 55.6, 1.5, 2.4, 2, True)
    e = m.wall((34.5, -9.4), (34.5, -1.7))
    rows(e, (3.9,), (42.2, 46.2), 3.3, 1.9, 4)
    opening(e, 4.3, 50.6, 2.0, 2.7, 3, True)
    f = m.wall((29.1, -9.4), (34.5, -9.4))
    rows(f, (2.7,), (42.4, 46.4), 2.2, 1.8, 3)
    if m.detail:
        s.box(s.length/2, up(48.2), s.length, .26, .25, TRIM)
        n.box(n.length/2, up(51), n.length, .5, .3, TRIM)


def north_ranges(m):
    Range(m, "y", 44.5, 56.9, [(-10, 56.1), (-5.4, 61.85), (-1, 56.2)]).build(coping=(False, True))
    Range(m, "x", -26.6, -9.9, [(44.8, 54.3), (49.2, 60.05), (52, 58.3), (53.8, 54.6)]).build(
        ends=(True, False), coping=(True, False))
    Range(m, "x", -3, 10.3, [(48.1, 53.2), (54.4, 60.55), (58.1, 56.0)]).build(ends=(False, False))
    Range(m, "x", 10.3, 28.7, [(43.7, 50.4), (48.7, 56.6), (50.6, 56.7), (54.4, 60.55), (59.9, 53.9)]).build(
        ends=(True, True), coping=(False, True))
    Range(m, "x", 28.7, 41.1, [(43.7, 50.4), (48.7, 56.25), (53.6, 50.5)]).build(
        ends=(False, True), coping=(False, True))
    Range(m, "y", 53, 64.8, [(-3.3, 55.0), (1.5, 60.5), (5.9, 55.0)]).build(
        ends=(False, True), coping=(False, True))
    m.box(-11.1, 47.7, up(55), 1.5, 3.2, 66.4-55, BRICK)
    m.box(-11.1, 47.7, up(65.7), 1.8, 3.5, .3, TRIM)
    if m.detail:
        for y in (46.8, 47.7, 48.6):
            m.column(-11.1, y, up(66.0), .27, .4, "94705f", 6)
    for x in (-21.6, -16.2):
        dormer(m, "y", 44.66, 48, x, 57.2, 59.1, 1.45, sill=54.0, h=2.6)
    dormer(m, "y", 53.94, 50.5, -22.5, 57.9, 59.6, 1.45, sill=54.6, h=2.6)
    for x in (17.2, 22.8, 29.3, 35.5):
        dormer(m, "y", 43.56, 47.8, x, 53.5, 55.3, 1.35, sill=51.0, h=2.0)
    dormer(m, "y", 53.74, 49.6, 35.1, 53.6, 55.4, 1.35, sill=51.0, h=2.0)
    dormer(m, "y", 60.04, 56.5, 13, 56.2, 57.9, 1.5, sill=53.8, h=2.0)

    s = m.wall((-26.6, 44.8), (-14.9, 44.8))
    rows(s, (2.2, 5.0, 7.9, 10.4), (49.0, 52.0), 1.8, 1.6, 3)
    w = m.wall((-26.6, 53.8), (-26.6, 44.8))
    rows(w, (4.6,), (48.9,), 3.4, 1.9, 5)
    opening(w, 4.6, 53.2, 2.2, 3.2, 3, True)
    n = m.wall((-10, 53.8), (-26.6, 53.8))
    rows(n, (3, 6, 9, 12.5, 15), (47.2, 50.8), 1.8, 1.7, 3)
    n = m.wall((-1, 56.9), (-10, 56.9))
    rows(n, (4.6,), (46.4, 50.2, 54.2), 2.6, 1.9, 4)
    n = m.wall((5.9, 64.8), (-3.3, 64.8))
    rows(n, (4.5,), (44.2, 47.8, 51.4), 3.2, 1.9, 4)
    opening(n, 4.5, 55.2, 1.9, 2.4, 3, True)
    n = m.wall((28.7, 59.9), (10.3, 59.9))
    rows(n, (2.2, 5.6, 9, 12.4, 15.7), (42.8, 46.4, 50.0), 2.1, 1.8, 3)
    n = m.wall((41.1, 53.6), (28.7, 53.6))
    rows(n, (2.2, 6, 9.6), (41.2, 45.0), 2.1, 1.8, 3)
    s = m.wall((10.3, 43.7), (41.1, 43.7))
    rows(s, (2.8, 6.9, 9.7, 12.5, 15.7, 19, 22.1, 25.2, 28.2), (43.3, 46.9), 1.9, 1.8, 3)
    c = m.wall((4.2, 48.1), (10.3, 48.1))
    rows(c, (3,), (45.2, 48.8), 2.4, 1.8, 3)
    e = m.wall((41.1, 43.7), (41.1, 53.6))
    rows(e, (3.0, 6.9), (41.0, 45.0), 2.4, 1.8, 3)
    opening(e, 5, 49.8, 2.2, 3.0, 3, True)
    e = m.wall((28.7, 53.6), (28.7, 59.9))
    rows(e, (3.4,), (42.8, 46.4, 50.0), 2.2, 1.8, 3)
    e = m.wall((5.9, 58.1), (5.9, 64.8))
    rows(e, (3.4,), (43.4, 47.0, 50.6), 2.4, 1.8, 3)
    if m.detail:
        for w in (s, m.wall((28.7, 59.9), (10.3, 59.9))):
            w.box(w.length/2, up(50.1 if w is s else 53.55), w.length, .5, .3, TRIM)


def spire(m, x, y, z, top, r, n=4):
    """Slim shaft and tapering cap."""
    neck = z+(top-z)*.55
    m.column(x, y, up(z), r, neck-z, TRIM, n, r*.86, False, .7854)
    m.column(x, y, up(neck), r*1.12, top-neck, TRIM, n, .07, None, .7854)


def tower(m):
    core, pier, mid = 4.55, 2.75, 4.05
    m.box(0, 0, up(BASE), 2*core, 2*core, 92.35-BASE, BRICK, top=FLAT, bottom=False)
    # The lower stage is broader; its parapet makes the balcony over the court.
    m.box(0, 0, up(BASE), 11.5, 11.5, 50.0-BASE, BRICK, top=STONE, bottom=False)
    m.box(0, 0, up(49.65), 11.8, 11.8, .38, TRIM)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*mid, sy*mid
            m.box(x, y, up(50), pier, pier, 82.5-50, BRICK, top=STONE, bottom=False)
            m.box(x, y, up(82.5), pier-.16, pier-.16, 88.6-82.5, BRICK, top=STONE, bottom=False)
            m.column(x, y, up(88.6), 1.42, 96.4-88.6, STONE, 8, 1.3, STONE, .3927)
            # Open crown: eight spirelets around a stone lantern.
            m.column(x, y, up(96.4), .74, 1.7, "a99d87", 8, .6, None, .3927)
            n = 8 if m.detail else 4
            for a, b in circle(x, y, 1.0, n, .3927 if m.detail else .7854):
                spire(m, a, b, 95.2, 99.46, .27 if m.detail else .42)
            for a, b in ((x+sx*1.36, y), (x, y+sy*1.36)):
                m.box(a, b, up(83), .72, .72, 90.4-83, STONE, bottom=False)
                spire(m, a, b, 90.4, 96.1, .4)
            if m.detail:
                for a, b in ((x+sx*1.45, y-sy*.85), (x+sx*1.45, y+sy*.85),
                             (x-sx*.85, y+sy*1.45), (x+sx*.85, y+sy*1.45)):
                    spire(m, a, b, 85.5, 92.0, .2)

    for w in m.walls(rectangle(0, 0, 2*core, 2*core)):
        s = w.length/2
        for d in (-1, 1):
            w.box(s+d*1.85, up(50), .62, .85, 91.2-50, BRICK, .1)
            x, y = w.xy(s+d*1.85, .1)
            spire(m, x, y, 91.2, 95.9, .42)
        # Parapet with pierced brick and stone cap.
        w.box(s, up(92.3), 5.6, .42, .85, BRICK, -.1)
        w.box(s, up(93.12), 5.6, .55, .28, TRIM, -.1)
        # Belfry opening, tracery and balcony.
        n = 12 if m.detail else 6
        w.arch(s, up(77.2), 3.0, 11.6, TRIM, .12, n)
        w.arch(s, up(77.5), 2.45, 10.9, LOUVER, .18, n)
        w.box(s, up(76.3), 3.9, 1.1, .4, TRIM, .45)
        w.box(s, up(77.42), 3.9, .2, .18, TRIM, .9)
        for d in (-.41, .41):
            w.box(s+d, up(77.5), .16, .2, 9.9, TRIM, .22)
        w.box(s, up(82.9), 2.45, .2, .3, TRIM, .22)
        if m.detail:
            for i in range(7):
                w.box(s-1.8+i*.6, up(76.7), .13, .13, .75, TRIM, .9)
            for d in (-.82, 0, .82):
                w.arch(s+d, up(83.4), .55, 2.4, "5b554b", .2, 6)
                w.arch(s+d, up(78.6), .55, 4.1, "3a3937", .2, 6)
                w.box(s+d, up(86.0), .1, .16, 1.5, TRIM, .22)
            for d in (-1, 0, 1):
                w.arch(s+d*.85, up(89.9), .5, 1.5, DEEP, .04, 5)
            for d in (-.6, .6):
                w.arch(s+d, up(73.4), .34, 1.8, LOUVER, .05, 5)
        # Stair slit, then the pointed window above the lower parapet.
        w.panel(s, up(64.5), .62, 4.5, TRIM, .04)
        w.panel(s, up(64.7), .34, 4.1, PANE, .08)
        w.arch(s, up(51.4), 1.9, 3.4, TRIM, .05, n)
        w.arch(s, up(51.65), 1.35, 2.85, PANE, .1, n)

    # Slender recessed shafts, with stone hoods, climb the corner piers.
    for w in m.walls(rectangle(0, 0, 2*(mid+pier/2), 2*(mid+pier/2))):
        for c in (pier/2, w.length-pier/2):
            for d in (-.55, .55):
                w.panel(c+d, up(51), .36, 31, DEEP, .035)
                if m.detail:
                    for z in (57.5, 64, 70.5, 77):
                        w.box(c+d, up(z), .4, .22, .42, "a8937e", .06)
            w.box(c, up(82.3), pier+.1, .2, .3, TRIM, .02)
    base = m.walls(rectangle(0, 0, 11.5, 11.5))
    for w in base:
        w.box(w.length/2, up(50.95), w.length, .22, .18, TRIM, -.15)
        if m.detail:
            for i in range(16):
                w.box(.35+i*.72, up(50), .16, .16, .95, TRIM, -.15)
    # Court door, on the exposed lower face.
    w = base[1]
    w.arch(w.length/2, up(43.0), 2.9, 4.8, TRIM, .06, 8)
    w.arch(w.length/2, up(43.0), 2.0, 4.0, DOOR, .11, 8)


def build(m):
    quadrangle_range(m)
    porch_and_front(m)
    court_range(m)
    north_ranges(m)
    tower(m)
