"""Brazos Lofts, the former Capitol Chevrolet row · Austin, Texas."""
from math import cos, pi, sin
from art import brick, glass, metal, rectangle, warm

PLACE = {'name': 'Brazos Lofts',
 'at': [-97.7413899, 30.2663404],
 'angle': -17.97,
 'group': 'building',
 'order': 80,
 'view': [28, 6, 5, 19.05, 59, 268],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [35, 0, 18.4]}

# Local metres. Fifth Street is north, San Jacinto east, Brazos west.
W, E, S, N = -42.0, 42.0, -19.35, 19.35
FOOT = -2.6
BUFF = brick("ccb594")
TAN = brick("c6a87c")
GREY = brick("bfae96")
RED = brick("96634f")
CREAM = brick("ddd4be")
NEW = brick("d6bb9d")
STONE = "cdbfa5"
FRAME = metal("2b2a29")
DARK = "2c2926"
GREEN = "1f4038"
MEMBRANE = "d5d4ce"
PANES = (glass("3d4c55"), glass("46565e"), glass("37454e"))
ROOM = (warm("4c5455"), warm("504f4a"))


class Front:
    """Openings on one wall, with a repeatable choice of occupied rooms."""

    def __init__(self, m, a, b, seed):
        self.m, self.w, self.k = m, m.wall(a, b), seed

    def pane(self):
        self.k += 1
        return ROOM[self.k % 2] if self.k*7 % 10 < 3 else PANES[self.k % 3]

    def window(self, a, b, z, top, cols=2, rows=3, sill=True, fin=False):
        w, c, width = self.w, (a+b)/2, b-a
        w.panel(c, z, width, top-z, self.pane(), .06)
        if self.m.detail:
            bar = .075
            for i in range(cols+1):
                w.panel(a+bar/2+(width-bar)*i/cols, z, bar, top-z, FRAME, .11)
            for j in range(rows+1):
                w.panel(c, z+(top-z-bar)*j/rows, width, bar, FRAME, .12)
            if sill:
                w.box(c, z-.16, width+.24, .22, .16, STONE, .1)
        if fin:
            self.fin(a, b, z+(top-z)*.58)

    def fin(self, a, b, z):
        """Thin projecting metal shade above a door or halfway up a window."""
        if self.m.detail:
            self.awning(a-.15, b+.15, z, .95, .22, metal("30332f"))

    def awning(self, a, b, z, out, rise, tint):
        w, m = self.w, self.m
        p, q = w.pt(a, z+rise, .05), w.pt(b, z+rise, .05)
        r, s = w.pt(b, z, out), w.pt(a, z, out)
        u, v = w.pt(a, z-.02, .05), w.pt(b, z-.02, .05)
        r2, s2 = w.pt(b, z-.2*rise-.03, out), w.pt(a, z-.2*rise-.03, out)
        m.quad(s, r, q, p, tint)
        m.quad(s2, r2, r, s, tint)
        m.quad(u, v, r2, s2, tint)
        m.quad(u, s2, s, p, tint)
        m.quad(r2, v, q, r, tint)

    def balcony(self, a, b, z, top, transom=None, fin=False):
        """A shaded loggia with a glazed door, guard rail and optional transom."""
        w, c, width = self.w, (a+b)/2, b-a
        w.panel(c, z, width, top-z, DARK, .05)
        if transom:
            self.window(a, b, top+.12, transom, 1, 1, False)
        if not self.m.detail:
            return
        w.panel(c+width*.12, z+.05, width*.62, top-z-.35, self.pane(), .09)
        w.panel(c+width*.12, z+.05, .06, top-z-.35, FRAME, .12)
        w.box(c, z-.13, width+.16, .3, .13, STONE, .12)
        w.box(c, z+.98, width+.06, .07, .07, FRAME, .24)
        w.box(c, z+.1, width+.06, .05, .05, FRAME, .24)
        for i in range(8):
            w.panel(a+width*(i+.5)/8, z+.12, .04, .87, FRAME, .24)
        if fin:
            self.fin(a, b, top-.05)

    def door(self, a, b, z, top, tint=GREEN):
        w, c, width = self.w, (a+b)/2, b-a
        w.panel(c, z, width, top-z, DARK, .05)
        if self.m.detail:
            w.panel(c, z+.05, width*.76, (top-z)*.76, tint, .1)
            w.panel(c, z+.95, width*.42, (top-z)*.38, self.pane(), .14)
            for x in (a-.07, b+.07):
                w.panel(x, z, .14, top-z, STONE, .1)

    def face(self, profile, paint, roof, base=FOOT, thick=.36, coping=STONE):
        """The full wall below a shaped parapet, with its top and inner face."""
        w, m = self.w, self.m
        for (a, h), (b, k) in zip(profile, profile[1:]):
            if b-a > .001:
                m.quad(w.pt(a, base), w.pt(b, base), w.pt(b, k), w.pt(a, h), paint)
                m.quad(w.pt(b, roof, -thick), w.pt(a, roof, -thick),
                       w.pt(a, h, -thick), w.pt(b, k, -thick), paint)
            m.quad(w.pt(a, h, .07), w.pt(b, k, .07),
                   w.pt(b, k, -thick), w.pt(a, h, -thick), coping)
            m.quad(w.pt(a, h-.16, .07), w.pt(b, k-.16, .07),
                   w.pt(b, k, .07), w.pt(a, h, .07), coping)

    def bands(self, a, b, zs, tint):
        if self.m.detail:
            for z in zs:
                self.w.box((a+b)/2, z, b-a, .12, .11, tint, .05)


def slab(m, x0, x1, y0, y1, z, tint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def fifth_street(m):
    # New corner block. Double-height lofts above the shop floor.
    f = Front(m, (E, N), (28, N), 1)
    f.face([(0, 17.4), (14, 17.4)], NEW, 17)
    f.bands(0, 14, (16.35, 16.62, 16.9), NEW)
    for z, top in ((4.75, 9.65), (10.75, 15.3)):
        mid = z+(top-z)*.58
        f.balcony(.85, 2.25, z, mid, top)
        f.window(2.75, 6.0, z, top, 3, 4)
        f.window(6.45, 8.05, z, top, 2, 4)
        f.balcony(8.8, 10.2, z, mid, top, fin=True)
        f.window(10.55, 13.25, z, top, 3, 4)
        if m.detail:
            for s in (2.5, 6.22, 10.38):
                f.w.panel(s, z, .28, top-z, STONE, .08)
    f.window(2.9, 6.35, .95, 3.7, 4, 3)
    f.door(7.0, 8.4, .05, 3.6, DARK)
    f.door(9.2, 10.5, .05, 3.6, DARK)
    f.window(10.95, 13.45, .95, 3.7, 3, 3)
    m.light(*f.w.pt(8.8, 2.9, .9), 4.2, "ffcf96")

    # Buff warehouse with a shallow peaked parapet.
    f = Front(m, (28, N), (12, N), 5)
    f.face([(0, 8.6), (5.0, 8.6), (5.0, 8.95), (8.2, 9.25), (11.5, 8.95),
            (11.5, 8.6), (16, 8.6)], GREY, 8)
    f.bands(0, 16, (8.05, 8.26), GREY)
    for z, top in ((1.0, 3.6), (4.7, 7.1)):
        f.window(1.2, 4.3, z, top, 3, 3)
        f.window(5.0, 7.2, z, top, 2, 3)
        f.window(12.2, 15.1, z, top, 3, 3)
    for a, b in ((7.8, 9.1), (10.0, 11.4)):
        f.door(a, b, .08, 3.45)
        f.balcony(a, b, 4.15, 7.1, fin=True)
    m.light(*f.w.pt(9.6, 2.8, .8), 3.6, "ffc98b")

    # Plain tan warehouse.
    f = Front(m, (12, N), (0, N), 15)
    f.face([(0, 8.9), (12, 8.9)], TAN, 8.15)
    f.bands(0, 12, (8.0, 8.24, 8.48), TAN)
    for z, top in ((1.0, 3.55), (4.7, 7.1)):
        f.window(1.1, 3.6, z, top, 2, 3)
        f.window(8.5, 11.0, z, top, 2, 3)
    for a, b in ((4.7, 5.95), (6.2, 7.45)):
        f.door(a, b, .05, 3.4)
        f.balcony(a, b, 4.15, 7.1, fin=True)

    # Red front with a curved centre, the liveliest silhouette in the row.
    f = Front(m, (0, N), (-14, N), 22)
    n = 12 if m.detail else 6
    curve = [(7-2.05*cos(pi*i/n), 9.85+.95*sin(pi*i/n)) for i in range(n+1)]
    f.face([(0, 9.3), (3.9, 9.3), (3.9, 9.55), (4.95, 9.85)]+curve[1:-1] +
           [(9.05, 9.85), (10.1, 9.55), (10.1, 9.3), (14, 9.3)], RED, 8.65,
           coping="ad7d68")
    f.bands(.4, 13.6, (7.75, 8.75), "ad7d68")
    for z, top in ((.9, 3.5), (4.6, 7.2)):
        f.window(1.2, 4.7, z, top, 3, 3)
        f.window(9.4, 12.9, z, top, 3, 3)
    for a, b in ((5.6, 6.9), (7.1, 8.4)):
        f.door(a, b, -.08, 3.35, "5a2527")
        f.balcony(a, b, 4.1, 7.2, fin=True)
    if m.detail:
        for j in range(6):
            f.w.box(.7+j*2.52, 7.95, .24, .1, .24, CREAM, .06)
            f.w.box(.7+j*2.52, 4.0, .24, .1, .24, CREAM, .06)
    m.light(*f.w.pt(7, 2.7, .8), 3.7, "ffc98b")

    # Painted Fifth Street side of the old corner showroom.
    f = Front(m, (-14, N), (W, N), 30)
    f.face([(0, 7.8), (28, 7.8)], CREAM, 7.2)
    f.bands(0, 28, (7.1, 7.32), CREAM)
    for a, b, cols in ((1.3, 4.1, 3), (10.4, 13.8, 3), (18.4, 21.6, 3), (23.8, 26.6, 2)):
        f.window(a, b, .75, 3.3, cols, 3)
        f.window(a, b, 4.05, 6.4, cols, 3)
    for a, b in ((4.9, 6.3), (8.5, 9.9), (16.5, 17.9)):
        f.door(a, b, -.2, 3.15)
        f.balcony(a, b, 3.75, 6.4, fin=True)
    f.awning(18.1, 27.0, 3.1, 1.35, .75, GREEN)


def brazos(m):
    f = Front(m, (W, N), (W, S), 41)
    f.face([(0, 8.4), (21, 8.4), (21, 7.8), (38.7, 7.8)], BUFF, 7.15)
    f.bands(0, 38.7, (6.95, 7.2, 7.45), BUFF)
    # Shop windows gathered below long green awnings, a tall recessed entry.
    for start in (2.4, 27.6):
        for i in range(3):
            f.window(start+i*2.9, start+i*2.9+2.35, .15, 2.75, 3, 1)
        f.awning(start-.3, start+8.45, 2.75, 1.45, .85, GREEN)
    f.w.panel(19.5, -.75, 3.1, 7.1, DARK, .05)
    f.w.panel(19.5, -.65, 2.1, 2.7, ROOM[0], .09)
    f.awning(17.8, 21.2, 2.35, 1.7, .8, GREEN)
    if m.detail:
        f.w.panel(19.5, -.65, .09, 2.7, FRAME, .13)
        f.w.panel(19.5, 3.5, 2.3, 2.35, PANES[1], .09)
        for x in (17.8, 21.2):
            f.w.box(x, -.75, .3, .22, 7.1, BUFF, .08)
        # Ramp guard rail alongside the pavement.
        for z in (.08, .43):
            f.w.box(24.0, z, 5.2, .06, .06, FRAME, 1.5)
        for i in range(6):
            f.w.box(21.45+i*1.02, -1.0, .06, .06, 1.47, FRAME, 1.5)
    m.light(*f.w.pt(19.5, 1.6, 1.3), 4.3, "ffd09a")
    for a, b in ((3.0, 5.7), (9.3, 11.7), (13.6, 15.8), (24.6, 26.8), (31.7, 34.4)):
        f.window(a, b, 3.85, 6.2, 2, 2)
        f.awning(a-.2, b+.2, 5.7, 1.05, .62, GREEN)
    f.balcony(36.3, 38.0, 3.55, 6.45)


def san_jacinto(m):
    f = Front(m, (E, S), (E, N), 55)
    at = 38.7
    f.face([(0, 17.4), (at, 17.4)], NEW, 17)
    f.bands(0, at, (16.35, 16.62, 16.9), NEW)
    for z, top in ((4.75, 9.65), (10.75, 15.3)):
        mid = z+(top-z)*.58
        # The pattern counts south from Fifth and repeats at the far corner.
        f.balcony(at-2.05, at-.75, z, mid, top)
        f.balcony(.75, 2.05, z, mid, top)
        for a, b in ((2.5, 5.0), (14.4, 16.7), (22.8, 25.1), (33.7, 36.2)):
            f.window(at-b, at-a, z, top, 2, 4, fin=True)
        for a, b in ((7.5, 9.0), (30.1, 31.4)):
            f.window(at-b, at-a, z+2.6, top-.35, 2, 2)
    f.window(at-20.8, at-18.9, 11.1, 14.3, 2, 3)
    for a, b in ((2.5, 5.0), (11.1, 12.7), (14.4, 16.7), (22.8, 25.1), (34.0, 36.0)):
        f.window(at-b, at-a, 1.0, 3.5, 2, 2, fin=a < 20)
    # Tall slot for the residents' entry, then the garage portal.
    f.w.panel(at-20, -.1, 2.2, 7.4, DARK, .05)
    f.w.panel(at-20, 0, 1.5, 2.6, ROOM[1], .09)
    f.w.panel(at-29.4, -.35, 6.2, 3.9, STONE, .05)
    f.w.panel(at-29.4, -.35, 5.0, 2.95, DARK, .09)
    if m.detail:
        for i in range(13):
            f.w.panel(at-29.4+(i-6)*.4, -.35, .06, 2.95, FRAME, .13)
        f.w.panel(at-29.4, 1.2, 5.0, .08, FRAME, .15)
    m.light(*f.w.pt(at-20, 2.5, 1), 4, "ffcf96")
    m.light(*f.w.pt(at-29.4, 2.3, 1), 4, "ffd8a8")


def alley(m):
    """The service side: brick bays, broad upper glazing and downpipes."""
    for x0, x1, roof, top, paint, seed in (
            (W, -14, 7.05, 7.8, BUFF, 70), (-14, 0, 8.6, 9.0, BUFF, 83),
            (0, 12, 7.9, 8.3, TAN, 90), (12, 28, 7.8, 8.2, GREY, 97)):
        f = Front(m, (x0, S), (x1, S), seed)
        span = x1-x0
        f.face([(0, top), (span, top)], paint, roof)
        n = round(span/7)
        for i in range(n):
            a = span*i/n
            u = span/n
            if x0 == W and i == 0:
                f.balcony(.7, 2.4, 3.55, 6.45)
                f.window(2.95, 6.3, 3.75, 6.3, 3, 2)
            else:
                f.window(a+.8, a+u*.61, 3.95, 6.5, 3, 2)
                f.balcony(a+u*.67, a+u*.86, 3.65, 6.5)
            f.window(a+u*.22, a+u*.4, .35, 1.85, 2, 1)
            if m.detail:
                ground = -1.3+(x0+a+42)*.0155
                f.w.panel(a+u*.7, ground, 1.0, 2.2, "77736a", .06)
                f.w.box(a+.14, -1.1, .16, .16, top+.7, metal("a7a49a"), .1)
    f = Front(m, (28, S), (E, S), 110)
    f.face([(0, 17.4), (14, 17.4)], NEW, 16.95)
    f.bands(0, 14, (16.35, 16.62, 16.9), NEW)
    for z, top in ((4.75, 9.65), (10.75, 15.3)):
        f.window(1.2, 4.0, z, top, 3, 4)
        f.window(5.8, 8.2, z, top, 2, 4)
        f.balcony(11.95, 13.25, z, z+(top-z)*.58, top)
        f.window(9.2, 11.5, z, top, 2, 4)


def unit(m, x, y, z, w, d, h):
    """Packaged roof plant with a dark fan, off the main roof deck."""
    m.box(x, y, z, w, d, h, "aaa99f", top="85877f", bottom=False)
    if m.detail and h > .8:
        m.column(x, y, z+h, min(w, d)*.34, .1, "45494a", 8)


def roofs(m):
    # The Chevrolet corner drains gently south. The red bay has a low ridge.
    for x0, x1, zs, zn in ((W, -14, 7.0, 7.27), (0, 12, 7.9, 8.2), (12, 28, 7.8, 8.1)):
        m.quad((x0, S, zs), (x1, S, zs), (x1, N, zn), (x0, N, zn), MEMBRANE)
    m.quad((-14, S, 8.55), (0, S, 8.55), (0, 1, 9.12), (-14, 1, 9.12), MEMBRANE)
    m.quad((-14, 1, 9.12), (0, 1, 9.12), (0, N, 8.58), (-14, N, 8.58), MEMBRANE)
    m.quad((28, S, 16.65), (E, S, 17.22), (E, N, 17.22), (28, N, 16.65), "cbcbc7")
    depth = N-S-.72
    for x, z, top in ((-13.9, 6.9, 9.5), (-.1, 7.8, 9.6), (12, 7.7, 8.6)):
        m.box(x, 0, z, .4, depth, top-z, BUFF, top="b9b5aa", bottom=False)
    # Exposed west flank of the new block and its inner parapet.
    m.quad((28, N, 7.7), (28, S, 7.7), (28, S, 17.4), (28, N, 17.4), NEW)
    m.quad((28.36, S, 16.6), (28.36, N, 16.6), (28.36, N, 17.4), (28.36, S, 17.4), NEW)
    m.quad((28, S, 17.4), (28.36, S, 17.4), (28.36, N, 17.4), (28, N, 17.4), STONE)
    # Raised service run down the middle of every warehouse roof.
    for x0, x1, z, top in ((-36.5, -14.1, 6.9, 7.65), (-13.7, -.3, 8.8, 9.6),
                           (.1, 11.8, 7.8, 8.45), (12.2, 28, 7.7, 8.42)):
        c, run = (x0+x1)/2, x1-x0
        m.box(c, -2.7, z, run, 1.15, top-z, "a69a86", top="b8ac97", bottom=False)
        if m.detail:
            for i in range(int(run/1.4)):
                m.box(x0+.7+i*1.4, -2.7, top, .12, 1.3, .07, "80766a", bottom=False)
    # Resident deck, plant and stair at the Brazos end.
    slab(m, W+.4, -34.7, S+.4, -12.7, 7.82, "a27b56")
    m.quad((-34.7, S+.4, 7), (-34.7, -12.7, 7), (-34.7, -12.7, 7.82), (-34.7, S+.4, 7.82), "8d6b4c")
    m.quad((-34.7, -12.7, 7), (W+.4, -12.7, 7), (W+.4, -12.7, 7.82), (-34.7, -12.7, 7.82), "8d6b4c")
    m.box(-31.2, -15.8, 6.95, 4.0, 4.1, 2.95, "d0c9b8", top="e0ded6", bottom=False)
    for x, y, w, d, h in ((-38.2, -1.0, 2.6, 2.7, 2.6), (-34.8, -.7, 3.0, 2.8, 2.9),
                          (-31.2, 2.0, 2.8, 2.0, 1.2)):
        unit(m, x, y, 7.1, w, d, h)
    if m.detail:
        path = [(-34.8, S+.12), (W+.12, S+.12), (W+.12, -12.8), (-34.8, -12.8)]
        for z in (8.0, 8.95):
            m.rail([(*p, z) for p in path], .035, FRAME, 4)
        for (x0, y0), (x1, y1) in zip(path, path[1:]):
            for i in range(5):
                x, y = x0+(x1-x0)*i/5, y0+(y1-y0)*i/5
                m.beam((x, y, 7.8), (x, y, 8.97), .03, FRAME, 4)
        # Bent hoops set the deck rail apart from the plain cornice.
        for i in range(4):
            y = -17.8+i*1.15
            m.rail([(W+.12, y+.72*cos(pi*j/6), 8.95+.62*sin(pi*j/6)) for j in range(7)],
                   .03, FRAME, 4)
        for x, y in ((-39.6, -17.4), (-37.0, -15.2)):
            m.column(x, y, 7.82, .55, .74, "c18e58", 8)
    # Curbed skylights, vents and small condensers, placed from raised returns.
    for x, y, z, h in ((-27, 12.5, 7.2, 1.55), (-15.7, 11.9, 7.2, 1.3), (-16, -14, 7.0, 1.2),
                       (-12.4, 12, 8.75, 1.0), (-1.7, 11.4, 8.8, 1.65), (-12.3, -13, 8.75, 1.6),
                       (-1.8, -14, 8.7, 1.6), (-9.8, .2, 9.1, 1.2), (2, 12.2, 8.1, 1.1),
                       (10.6, 12, 8.1, 1.6), (2, -13, 7.9, 1.5), (10.4, -14, 7.9, 1.3),
                       (2.2, .1, 8, 1.4), (13.9, 12.2, 8, 1.1), (26, 12.6, 8, 1.1),
                       (13.6, -13.2, 7.8, 1.5), (21.3, -13.7, 7.8, 1.5), (26, -13, 7.8, 1.6),
                       (16.2, .1, 8, 1.5)):
        unit(m, x, y, z-.05, 1.15, 1.2, h)
    for x, y in ((-23, 9), (-20, -11), (-32, 12), (-24, -16), (-7, 9), (-7, -11),
                 (6.4, 9), (4.4, -11), (16.4, 9), (22.4, 9), (18, -11), (24, 1)):
        z = 8.72 if -14 < x < 0 else 7.1 if x < -14 else 7.92
        if m.detail:
            m.box(x, y, z, 1.25, 1.0, .42, "c7c7c0", top=glass("60727a"), bottom=False)
    for x, y in ((34, 7), (36, 5.6), (34.4, 3), (38, 4.6), (32.4, -.8), (34.4, -1.6),
                 (36.2, .8), (38.1, .6), (34, -3.4), (35.8, -4), (32.4, -6.6), (36.4, -6.8)):
        z = 16.6+(x-28)*.041
        m.box(x, y, z, .95, .95, 1.05, "8d918f", top="4d5253", bottom=False)
    if m.detail:
        for x, y in ((31, 12), (39, 10), (31.5, -13), (38.8, -12.5), (35, 14.5)):
            m.column(x, y, 16.7, .12, .75, metal("b9bab5"), 6)


def build(m):
    fifth_street(m)
    brazos(m)
    san_jacinto(m)
    alley(m)
    roofs(m)
