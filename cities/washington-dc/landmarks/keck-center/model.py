"""Keck Center: two vaulted office bars and an atrium behind older street fronts."""
from math import pi, cos, sin
from zlib import crc32
from art import (brick, ashlar, glass, window, metal, shingle,
                 standing_seam, clear_glass, circle)

PLACE = dict(
    name="Keck Center",
    at=[-77.0193939, 38.8965758],
    angle=0,
    group="landmark",
    detail=62,
    replace=[[0, 0, 24, 24]],
    view=[0, -2, 17, 17.75, 58, -40],
)

BASE = -1.6
CREAM, CREAM_TRIM = brick("eadcbb"), "e8dcc0"
RED, RED_DARK = brick("9c4536"), "70382f"
ROW_RED, PINK = brick("a9523f"), brick("cf9379")
LIME, GRANITE, GREY = ashlar("d3c8ae"), ashlar("bfc3c5"), ashlar("9d988b")
DARK, BLUE, SPANDREL = glass("405b66"), glass("6d9aa5"), "a3a59e"
WHITE, FRAME, SEAM = "dfe3e2", "84a5af", standing_seam("bcc7ce")
GRAVEL, SHADOW = "c3b594", "687074"
LIT = window("6d8587")

EAVE, RISE = 37.0, 4.0
WEST, EAST = (-23.3, -6.28), (4.61, 21.84)


class Face:
    """A wall addressed by its real east or north coordinate."""
    def __init__(self, m, side, at, lo, hi):
        self.m, self.side, self.lo, self.hi, self.at = m, side, lo, hi, at
        ends = {"S": ((lo, at), (hi, at)), "E": ((at, lo), (at, hi)),
                "N": ((hi, at), (lo, at)), "W": ((at, hi), (at, lo))}[side]
        self.wall = m.wall(*ends)

    def s(self, u):
        return u-self.lo if self.side in "SE" else self.hi-u

    def paint(self, u, z, dark=DARK, share=6):
        key = f"{self.side}{self.at:.1f}/{u:.1f}/{z:.1f}".encode()
        return LIT if crc32(key) % share == 0 else dark

    def panel(self, u, z, w, h, tint, out=.09):
        self.wall.panel(self.s(u), z, w, h, tint, out)

    def box(self, u, z, w, depth, h, tint, out=0):
        """A projection. Its hidden back is left out, and its underside at a distance."""
        s, front, back = self.s(u), out+depth/2, max(out-depth/2, -.3 if z < 20 else -9)
        p = self.wall.pt
        a, b, c, d = (s-w/2, front), (s+w/2, front), (s+w/2, back), (s-w/2, back)
        for (i, j), (k, l) in ((a, b), (b, c), (d, a)):
            self.m.quad(p(i, z, j), p(k, z, l), p(k, z+h, l), p(i, z+h, j), tint)
        self.m.quad(*[p(i, z+h, j) for i, j in (a, b, c, d)], tint)
        if out-depth/2 > 0 or z >= 29:
            self.m.quad(p(c[0], z, back), p(d[0], z, back), p(d[0], z+h, back), p(c[0], z+h, back), tint)
        if self.m.detail:
            self.m.quad(*[p(i, z, j) for i, j in (d, c, b, a)], tint)

    def pane(self, u, z, w, h, lites=3, spandrel=False, dark=DARK, share=6):
        """One opening. A tall opening holds two floors, lit independently."""
        if spandrel:
            part = h*.39
            low, high = self.paint(u, z, dark, share), self.paint(u, z+h, dark, share)
            if low == high == dark:
                self.panel(u, z, w, h, dark)
                self.panel(u, z+part, w, h*.22, SPANDREL, .125)
            else:
                self.panel(u, z, w, part, low)
                self.panel(u, z+part, w, h*.22, SPANDREL)
                self.panel(u, z+h-part, w, part, high)
        else:
            self.panel(u, z, w, h, self.paint(u, z, dark, share))
        if self.m.detail:
            for i in range(1, lites):
                self.panel(u-w/2+w*i/lites, z, .09, h, FRAME, .14)

    def arch(self, u, z, w, h, trim=RED_DARK, share=7):
        s = self.s(u)
        if not self.m.detail:
            self.panel(u, z, w, h-.12, self.paint(u, z, share=share), .12)
            return
        self.wall.arch(s, z-.1, w+.42, h+.32, trim, .07, 6)
        self.wall.arch(s, z, w, h, self.paint(u, z, share=share), .12, 6)

    def sash(self, u, z, w, h, trim, share=7):
        self.panel(u, z, w, h, self.paint(u, z, share=share), .1)
        if self.m.detail:
            self.box(u, z+h, w+.4, .22, .24, trim, .05)
            self.box(u, z-.14, w+.24, .22, .14, trim, .05)
            self.panel(u, z+h*.49, w, .08, trim, .13)


def spread(lo, hi, n):
    return [lo+(hi-lo)*(i+.5)/n for i in range(n)]


def block(m, x0, x1, y0, y1, top, tint, cap=GRAVEL, z=BASE):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


# The new building ----------------------------------------------------------

def arc(span, x):
    t = (2*x-span[0]-span[1])/(span[1]-span[0])
    return EAVE+RISE*(1-t*t)


def vault(m, span, xa, xb, ya, yb, wall_y, outer):
    """Curved seamed roof over a recessed attic. 'wall_y' gives its two ends."""
    n = 10 if m.detail else 6
    # Shared stations keep the facets of adjoining lengths in line.
    grid = [span[0]+(span[1]-span[0])*i/n for i in range(n+1)]
    xs = [xa]+[x for x in grid if xa+.05 < x < xb-.05]+[xb]
    t = .38
    for a, b in zip(xs, xs[1:]):
        p, q = arc(span, a), arc(span, b)
        m.quad((a, ya, p), (b, ya, q), (b, yb, q), (a, yb, p), SEAM)
        m.quad((a, yb, p-t), (b, yb, q-t), (b, ya, q-t), (a, ya, p-t), "96a1a6")
        m.quad((a, ya, p-t), (b, ya, q-t), (b, ya, q), (a, ya, p), WHITE)
        m.quad((b, yb, q-t), (a, yb, p-t), (a, yb, p), (b, yb, q), WHITE)
        # Attic ends sit in the shadow of the overhang.
        c, d = max(a, xa+(1.9 if outer < 0 else .1)), min(b, xb-(1.9 if outer > 0 else .1))
        if d > c:
            r, s = arc(span, c)-t, arc(span, d)-t
            y0, y1 = wall_y
            m.quad((c, y0, 35.9), (d, y0, 35.9), (d, y0, s), (c, y0, r), SHADOW)
            m.quad((d, y1, 35.9), (c, y1, 35.9), (c, y1, r), (d, y1, s), SHADOW)
    for x, side in ((xa, -1), (xb, 1)):
        z = arc(span, x)
        lo, hi = (yb, ya) if side < 0 else (ya, yb)
        m.quad((x, lo, z-t), (x, hi, z-t), (x, hi, z), (x, lo, z), WHITE)
        u = x-side*(1.9 if side == outer else .1)
        lo, hi = wall_y[::-1] if side < 0 else wall_y
        m.quad((u, lo, 35.9), (u, hi, 35.9), (u, hi, arc(span, u)-t),
               (u, lo, arc(span, u)-t), SHADOW)


def bar_side(m, side, x, y0, y1, first, bays):
    """Long upper elevation: corner glass, single bay, joint, then a regular run."""
    f = Face(m, side, x, y0, y1)
    f.panel(y0+.95, 15, 1.8, 20.6, BLUE)
    for z in (15.7, 22.6, 29.5):
        f.pane(y0+4.6, z, 2.2, 5.7, spandrel=True)
    run0, run1 = first, y1-4.4
    pitch = (run1-run0)/bays
    for u in spread(run0, run1, bays):
        for z in (15.7, 22.6):
            f.pane(u, z, 2.15, 5.7, spandrel=True)
        f.pane(u, 29.6, 2.15, 2.25)
        f.pane(u, 32.75, 2.62, 3.0, dark=BLUE)
        if m.detail:
            f.box(u-pitch/2, 32.5, .4, .5, 3.7, WHITE, .1)
        else:
            f.panel(u-pitch/2, 32.5, .4, 3.4, WHITE, .2)
    for z in (15.7, 22.6, 29.5):
        f.pane(y1-2.2, z, 2.0, 5.7, spandrel=True)
    if m.detail:
        for z in (22.05, 29.02, 32.35):
            f.box((y0+y1)/2+.95, z, y1-y0-1.9, .22, .18, CREAM_TRIM, .04)
        f.panel(run0-.25, 15, .16, 20.6, SHADOW, .05)
        for z in range(18, 36, 3):
            f.panel(y0+.95, z, 1.8, .55, FRAME, .13)
        for u in spread(y0, y1, 11):
            f.wall.model.beam(f.wall.pt(f.s(u), 35.9, -.25), f.wall.pt(f.s(u), 37.0, .75), .11, WHITE, 4)


def bar_end(m, x0, x1, y, outer):
    """South elevation with a bowed glass bay between stepped piers."""
    f = Face(m, "S", y, x0, x1)
    c = (x0+x1)/2
    for u in (x0+.95, x1-.95):
        f.panel(u, 15, 1.8, 20.6, BLUE)
        for z in (range(18, 36, 3) if m.detail else ()):
            f.panel(u, z, 1.8, .55, FRAME, .13)
    f.pane(c, 29.9, 3.6, 5.6, 4, True, dark=BLUE)
    for d in (-3.4, 3.4):
        f.box(c+d, 15, 1.7, .8, 21.4, CREAM, .2)
        f.box(c+d*.93, 36.3, .75, .7, 1.1, CREAM, .2)
        m.column(c+d, y-.25, 36.3, .17, arc(WEST if x0 < 0 else EAST, c+d)-36.6, WHITE, 6 if m.detail else 3, cap=False)
    # Shallow bow, six facets wide.
    n = 6
    pts = [(c-2.55+5.1*i/n, y-.3-1.45*sin(pi*i/n)) for i in range(n+1)]
    ring = [(c-2.55, y)] + pts + [(c+2.55, y)]
    m.prism(ring, 14.5, 29.3, BLUE, WHITE)
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        w = m.wall(a, b)
        for j in range(4):
            z = 15.2+3.5*j
            if crc32(f"bow{x0}/{k}/{j}".encode()) % 7 == 0:
                w.panel(w.length/2, z+.2, w.length*.86, 1.9, LIT, .06)
            if m.detail:
                w.panel(w.length/2, z+2.35, w.length, .5, FRAME, .07)
        if m.detail:
            w.panel(.05, 14.5, .1, 14.8, WHITE, .09)
    f.box(c+2.75*(-1 if x0 < 0 else 1), 14.5, .3, 1.7, 15.2, WHITE, .75)


def trellis(m, x0, x1, y0, y1, outer):
    """Barrel of slats on arched ribs above a terrace tower."""
    def z(y):
        t = (2*y-y0-y1)/(y1-y0)
        return 32.0+2.3*(1-t*t)
    for y in spread(y0, y1, 17 if m.detail else 9):
        if m.detail:
            m.box((x0+x1)/2, y, z(y), x1-x0, .2, .16, WHITE)
        else:
            a, b, h = y-.19, y+.19, z(y)
            m.quad((x0, a, h), (x1, a, h), (x1, b, h), (x0, b, h), WHITE)
            m.quad((x0, b, h-.05), (x1, b, h-.05), (x1, a, h-.05), (x0, a, h-.05), WHITE)
    ribs = 8 if m.detail else 4
    for x in (x0+1.3, x1-1.3):
        path = [(x, y0+(y1-y0)*i/ribs, z(y0+(y1-y0)*i/ribs)-.12) for i in range(ribs+1)]
        m.rail(path, .15, WHITE, 4 if m.detail else 3)


def tower(m, side, face, inner, y0, y1):
    """Terrace tower on 5th or 6th Street, with corner glass and raised piers."""
    x0, x1 = sorted((face, inner))
    block(m, x0, x1, y0, y1, 29.4, CREAM)
    f = Face(m, side, face, y0, y1)
    c = (y0+y1)/2
    f.pane(c-2.9, 1, 2.1, 3.1)
    f.pane(c+2.9, 1, 2.1, 3.1)
    for z in (8.2, 15.2, 22.4):
        for d in (-2.9, 2.9):
            f.pane(c+d, z, 2.1, 5.6, spandrel=True)
    f.panel(c, 7.4, 1.55, 23.2, BLUE, .12)
    f.box(c, 29.4, 1.6, .5, 1.6, BLUE, -.1)
    for u in (y0+.75, c-1.35, c+1.35, y1-.75):
        f.box(u, 29.4, .95, 1.1, 2.7, CREAM, -.6)
    if m.detail:
        for z in range(9, 30, 3):
            f.panel(c, z, 1.55, .5, FRAME, .16)
        for z in (7.1, 14.6, 21.7):
            f.box(c, z, y1-y0, .2, .2, CREAM_TRIM, .04)
        for u, w in ((y0+2.5, 2.4), (y1-2.5, 2.4)):
            f.box(u, 29.4, w, .12, .95, WHITE, -.25)
    for end in ("S", "N"):
        g = Face(m, end, y0 if end == "S" else y1, x0, x1)
        for z in (22.4,):
            g.pane((x0+x1)/2, z, 2.3, 5.6, spandrel=True)
        g.box(x0+.6 if side == "W" else x1-.6, 29.4, 1.1, .9, 2.7, CREAM, -.55)
    sign = 1 if side == "E" else -1
    a, b = sorted((inner+sign*.9, face+sign*.45))
    trellis(m, a, b, y0-.2, y1+.2, sign)


def modern(m):
    # Two long bars, linked by lower pieces and the atrium.
    block(m, -22, -7.3, -28, 13.5, 36, CREAM)
    block(m, 5.7, 20.6, -28, 13.5, 36, CREAM)
    block(m, -22, -7.3, 22.5, 32.4, 36, CREAM)
    block(m, 5.7, 20.6, 22.5, 39, 36, CREAM)
    block(m, -20.1, 18.8, 13.5, 22.5, 36.2, CREAM)
    block(m, -7.3, 5.7, -26.6, -19.6, 34, CREAM)
    block(m, -7.3, 5.7, 22.5, 32.8, 33.2, CREAM)
    for span, outer in ((WEST, -1), (EAST, 1)):
        mid = (span[0], -10.3) if outer < 0 else (9.3, span[1])
        north = 33.5 if outer < 0 else 40.1
        vault(m, span, *span, -29.5, -20.2, (-26.8, -20.3), outer)
        vault(m, span, *mid, -20.2, 13.6, (-20.1, 12.7), outer)
        vault(m, span, *span, 22.4, north, (23.3, north-2.2), outer)

    bar_side(m, "W", -22, -28, 13.5, -20.7, 8)
    bar_side(m, "E", 20.6, -28, 13.5, -20.7, 8)
    bar_end(m, -22, -7.3, -28, -1)
    bar_end(m, 5.7, 20.6, -28, 1)

    # South link: masonry below, a finned glass attic and louvred canopy above.
    f = Face(m, "S", -26.6, -7.3, 5.7)
    for u in spread(-6.9, 5.3, 4):
        f.pane(u, 15.6, 2.0, 5.7, spandrel=True)
        f.pane(u, 22.5, 2.0, 5.0, spandrel=True)
        f.pane(u, 28.7, 2.6, 4.9, dark=BLUE, spandrel=True)
    for i in range(5):
        f.box(-6.9+12.2*i/4, 28.4, .22, .9, 5.8, WHITE, .45)
    if m.detail:
        f.box(-.8, 28.05, 13, .3, .25, CREAM_TRIM, .06)
        for j in range(5):
            f.box(-.8, 34.15, 12.8, .22, .13, WHITE, .1+j*.36)
    else:
        f.box(-.8, 34.15, 12.8, 1.8, .13, WHITE, .8)
    for x in (-5.2, -1.3, 3.4):
        m.box(x, -21.6, 34, .85, 2.3, 1.4, "c9cecc", bottom=False)
        m.box(x, -23.1, 34, .85, .9, 1.7, PINK, bottom=False)

    # Setback floors behind the terraces, and the north elevations.
    for side, x in (("W", -20.1), ("E", 18.8)):
        f = Face(m, side, x, 13.5, 22.5)
        for u in spread(13.9, 22.1, 3):
            f.pane(u, 29.8, 2.2, 5.5, spandrel=True, dark=BLUE)
    for x0, x1, y, zs in ((5.7, 20.6, 39, (1.8, 8.6, 15.6, 22.6, 29.6)),
                          (-22, -7.3, 32.4, (15.6, 22.6, 29.6)),
                          (-7.3, 5.7, 32.8, (15.6, 22.6))):
        f = Face(m, "N", y, x0, x1)
        for u in spread(x0+.6, x1-.6, 4):
            for z in zs:
                f.pane(u, z, 2.1, 5.6, spandrel=True)
    f = Face(m, "E", 20.6, 33.8, 39)
    for z in (1.8, 8.6, 15.6, 22.6, 29.6):
        f.pane(36.4, z, 2.6, 5.6, spandrel=True)

    # Terrace towers and entrance link.
    tower(m, "E", 27.7, 20.6, 2.1, 13.5)
    tower(m, "E", 27.3, 20.6, 23.6, 33.75)
    tower(m, "W", -29.35, -22, 23, 33.3)
    block(m, 18.8, 26.4, 13.5, 23.6, 29.2, CREAM, "b9b0a0")
    f = Face(m, "E", 26.4, 13.5, 23.6)
    f.panel(18.5, .1, 8.6, 4.5, glass("35464c"))
    f.pane(18.5, 5.7, 8.8, 2.8, 8, dark=BLUE, share=99)
    for u in spread(13.8, 23.3, 4):
        for z in (9.3, 15.9, 22.6):
            f.pane(u, z, 1.8, 5.4, spandrel=True)
    f.box(18.5, 29.2, 9.8, .15, .95, WHITE, -.15)
    m.box(28.3, 18.45, 4.85, 3.8, 8.9, .22, clear_glass("9fc4c4"))
    for y in (spread(14, 22.9, 9) if m.detail else (14.1, 22.8)):
        m.box(28.3, y, 5.07, 3.85, .16, .2, WHITE)
    m.light(28.5, 18.45, 4.2, 6, "ffd7a0")

    block(m, -29.35, -20.1, 10.59, 23, 22.2, CREAM, "8b8d89")
    f = Face(m, "W", -29.35, 10.59, 23)
    for u in spread(11.2, 22.6, 4):
        f.pane(u, 1, 2.1, 3.7)
        for z in (7.4, 14.6):
            f.pane(u, z, 2.0, 5.6, spandrel=True)
    f.box(16.8, 22.2, 12.4, .35, .5, CREAM_TRIM, -.1)

    roof(m)


def roof(m):
    # Glazed atrium with a low ridge, tucked between the two vaults.
    x0, x1, y0, y1 = -9.7, 8.7, -19.4, 6.8
    m.box(-.5, -6.3, 35.8, 19.4, 26.8, 1.0, WHITE, top=SHADOW, bottom=False)
    c, z, ridge = (x0+x1)/2, 37.0, 38.2
    pane = glass("6fa09c")
    m.quad((x0, y0, z), (c, y0, ridge), (c, y1, ridge), (x0, y1, z), pane)
    m.quad((c, y0, ridge), (x1, y0, z), (x1, y1, z), (c, y1, ridge), pane)
    m.tri((x0, y0, z), (x1, y0, z), (c, y0, ridge), pane)
    m.tri((x1, y1, z), (x0, y1, z), (c, y1, ridge), pane)
    for i in range(15 if m.detail else 6):
        y = y0+(y1-y0)*i/(14 if m.detail else 5)
        for a, b in (((x0, y, z+.06), (c, y, ridge+.06)), ((c, y, ridge+.06), (x1, y, z+.06))):
            m.beam(a, b, .09, WHITE, 3)
    for i in range(9 if m.detail else 3):
        x = x0+(x1-x0)*i/(8 if m.detail else 2)
        h = z+(ridge-z)*(1-abs(x-c)/(c-x0))+.07
        m.beam((x, y0, h), (x, y1, h), .08, WHITE, 3)

    # Notched plant house. Its flat roof is the highest surface in the survey.
    ring = [(-14.2, 7), (-8.1, 7), (-8.1, 11.2), (6.6, 11.2), (6.6, 7),
            (12.7, 7), (12.7, 26.6), (-14.2, 26.6)]
    m.prism(ring, 33, 42.1, "d3d2c8", GRAVEL)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 42.1, w.length, .32, .4, WHITE, -.16)
    m.box(-.8, 9.1, 36, 14.7, 4.2, .5, "9d998c", bottom=False)
    m.box(1.8, 9.3, 36.5, 6, 2.2, 1.8, metal("525b60"))
    m.box(11.6, 19, 42.1, 1.5, 7, .3, metal("42494d"), bottom=False)
    m.box(-12.8, 19.6, 42.1, 1.1, 1.1, .7, WHITE, bottom=False)
    m.beam((-12.5, 16.8, 42.1), (-12.5, 16.8, 45), .06, WHITE, 4)
    if m.detail:
        for a in (0, 2*pi/3, 4*pi/3):
            m.beam((-12.5, 16.8, 44), (-12.5+1.1*cos(a), 16.8+1.1*sin(a), 42.1), .05, WHITE, 3)

    # Four fans in a screened opening of the west vault.
    m.box(-14.6, -17.3, 39.2, 6.2, 14.6, 2.15, WHITE, top="9da6a8", bottom=False)
    for i in range(4):
        y = -22.6+3.05*i+(1.1 if i > 1 else 0)
        m.column(-14.6, y, 41.35, 1.32, .16, metal("353d41"), 14 if m.detail else 8)
        if m.detail:
            for a in range(3):
                m.box(-14.6, y, 41.53, 2.4, .3, .05, metal("cbd0cf"), a*pi/3, bottom=False)
            m.column(-14.6, y, 41.53, .3, .14, metal("a65c45"), 8)


# The older and lower street fronts ------------------------------------------

def cornice(f, lo, hi, z, h, tint, out=.45, teeth=0):
    if not f.m.detail:
        f.box((lo+hi)/2, z, hi-lo, out*2, h+.2, tint, 0)
        return
    f.box((lo+hi)/2, z, hi-lo, out*2, h, tint, 0)
    f.box((lo+hi)/2, z+h, hi-lo+.1, out*2+.35, .2, tint, 0)
    if teeth:
        for u in spread(lo, hi, teeth):
            f.box(u, z-.55, .26, out*1.3, .55, tint, out*.3)


def stoop(f, u, z, w=1.7, run=2.0):
    if not f.m.detail:
        return
    n = 5
    for i in range(n):
        d = run*(i+1)/n
        f.box(u, BASE, w, d, z*(1-i/n)-BASE, "a59c8e", d/2)


def rowhouse(m, lo, hi, top, paint, trim, bays, floors, crown, shutters=False):
    block(m, -29.4, -22, lo, hi, top, paint, "4e5a59")
    f = Face(m, "W", -29.4, lo, hi)
    us = spread(lo+.35, hi-.35, bays)
    for k, (z, h) in enumerate(floors):
        for i, u in enumerate(us):
            if k == 0 and i == bays//2+(bays == 3):
                f.box(u, z-.4, 1.6, .5, h+.85, trim, .1)
                f.panel(u, z-.4, 1.05, h+.4, "2b3338", .4)
                stoop(f, u, z-.4)
                continue
            f.sash(u, z, 1.08, h, trim)
            if shutters and m.detail:
                for d in (-.8, .8):
                    f.panel(u+d, z, .44, h, "34404d", .1)
    cornice(f, lo, hi, top-.75, .75, crown, .42, bays*2)


def sixth_street(m):
    rowhouse(m, 2.13, 10.59, 13.1, ROW_RED, "ddd2b8", 3,
             [(1.8, 2.2), (5.5, 2.1), (9.0, 1.9)], "d6cbb0", True)
    rowhouse(m, -5.35, 2.13, 14.5, RED, "594a45", 3,
             [(1.7, 2.1), (4.9, 2.4), (8.3, 1.9), (11.3, 1.7)], "4c3a35")
    rowhouse(m, -11.5, -5.35, 13.4, GREY, "aca797", 3,
             [(1.2, 1.9), (4.1, 2.7), (7.9, 1.9), (10.7, 1.6)], "cfc8ac")
    rowhouse(m, -21.5, -11.5, 14.5, RED, "d8ceb7", 5,
             [(1.0, 2.0), (4.2, 2.8), (8.0, 2.0), (11.1, 1.8)], "68302a")
    f = Face(m, "W", -29.4, -21.5, -11.5)
    f.wall.arch(f.s(-16.5), 14.5, 3.0, 1.5, "68302a", .5, 8)
    g = Face(m, "E", -28.9, -21.5, -11.5)
    g.wall.arch(g.s(-16.5), 14.5, 3.0, 1.5, "68302a", .02, 8)

    # Granite science museum corner and its round glass entrance.
    block(m, -29.4, -22, -31.3, -21.5, 16.6, GRANITE)
    block(m, -25.5, -16.5, -35.1, -28, 16.6, GRANITE)
    for f, us in ((Face(m, "W", -29.4, -31.3, -21.5), (-22.7, -24.6, -26.5)),
                  (Face(m, "S", -35.1, -25.5, -16.5), (-20.7, -19.0, -17.4))):
        for i, u in enumerate(us):
            w = 1.9 if i == 1 else .95
            for z in (.7, 4.6, 8.5, 12.4):
                f.pane(u, z, w, 3.1, 3 if i == 1 else 1)
        if m.detail:
            for z in (4.0, 8.0, 12.0, 16.0):
                f.panel((f.lo+f.hi)/2, z, f.hi-f.lo, .06, "8f9698", .05)
    x, y, r = -25.25, -31.05, 4.15
    ring = circle(x, y, r, 16, pi/16)
    m.prism(ring, BASE, 19.6, BLUE, GRAVEL)
    for k, w in enumerate(m.walls(ring)):
        mid = (2*k+2)*pi/16
        if not .9*pi < mid < 1.65*pi:
            continue
        for j in range(5):
            z = .6+3.85*j
            h = 2.7
            if z+h > 19.4:
                continue
            if crc32(f"drum{k}/{j}".encode()) % 5 == 0:
                w.panel(w.length/2, z, w.length*.88, h*.8, LIT, .05)
            w.panel(w.length/2, z+h, w.length, .75, "c5cccd", .06)
        if m.detail:
            w.panel(.06, 0, .12, 19.6, WHITE, .09)
    m.box(x-2.98, y-2.98, 0, 2.3, .35, 3.2, WHITE, -pi/4)
    n = 24 if m.detail else 12
    for i, q in enumerate((4.5, 4.95, 5.4) if m.detail else (4.55, 5.2)):
        outer, inner = circle(x, y, q+.13, n), circle(x, y, q-.13, n)
        z = 19.75+.32*i
        for j in range(n):
            k = (j+1) % n
            a, b, c, d = outer[j], outer[k], inner[k], inner[j]
            m.quad((*a, z+.12), (*b, z+.12), (*c, z+.12), (*d, z+.12), WHITE)
            m.quad((*a, z-.08), (*b, z-.08), (*b, z+.12), (*a, z+.12), WHITE)
            if m.detail:
                m.quad((*d, z-.08), (*c, z-.08), (*b, z-.08), (*a, z-.08), WHITE)
                m.quad((*c, z-.08), (*d, z-.08), (*d, z+.12), (*c, z+.12), WHITE)
    for i in range(8 if m.detail else 0):
        a = pi*i/4
        m.beam((x+4*cos(a), y+4*sin(a), 19.5), (x+5.5*cos(a), y+5.5*sin(a), 20.4), .08, WHITE, 3)


def e_street(m):
    y = -35.7
    block(m, -16.5, -10.44, y, -28, 14.0, ROW_RED)
    f = Face(m, "S", y, -16.5, -10.44)
    f.panel(-13.45, .4, 5.1, 3.3, DARK)
    for u in spread(-16.2, -10.7, 3):
        for z in (5.3, 9.3):
            f.sash(u, z, 1.0, 2.3, "4d302b")
    cornice(f, -16.5, -10.44, 13.0, .8, "3f3431", .4, 7)
    f.box(-13.47, 4.0, 6, .5, .4, "3f3431")

    block(m, -10.44, -2.2, y, -28, 13.6, GREY)
    f = Face(m, "S", y, -10.44, -2.2)
    f.panel(-6.3, .4, 7.2, 3.2, DARK)
    for u in spread(-10.1, -2.5, 3):
        f.sash(u, 5.1, 1.35, 2.5, "8d8778")
        f.sash(u, 9.2, 1.35, 2.1, "8d8778")
    cornice(f, -10.44, -2.2, 12.4, .8, "8f897a", .4, 9)

    block(m, -2.2, 8.9, -35.05, -26.6, 15.8, GRANITE)
    f = Face(m, "S", -35.05, -2.2, 8.9)
    for u, w, n in ((-.9, 1.3, 1), (3.35, 5.2, 6), (7.6, 1.3, 1)):
        for z in (.5, 4.3, 8.0, 11.6):
            f.pane(u, z, w, 3.2, n, share=99 if n > 1 else 6)
    for u in (.25, 6.45):
        f.box(u, BASE, .7, .5, 17.4, GRANITE, .1)

    # Limestone bank with fluted order reduced to four broad pilasters.
    lo, hi = 8.9, 21.7
    y = -35.45
    block(m, lo, hi, y, -28, 18.5, LIME)
    f = Face(m, "S", y, lo, hi)
    f.box((lo+hi)/2, BASE, hi-lo, .5, 7.0, LIME, .1)
    f.box((lo+hi)/2, 5.4, hi-lo, .9, .35, CREAM_TRIM, .1)
    for i in range(4):
        u = lo+.85+(hi-lo-1.7)*i/3
        f.box(u, 5.75, 1.05, .8, 8.6, LIME, .1)
        if m.detail:
            f.box(u, 5.75, 1.3, .95, .4, CREAM_TRIM, .12)
            f.box(u, 13.7, 1.35, 1.0, .65, CREAM_TRIM, .12)
            for d in (-.3, 0, .3):
                f.panel(u+d, 6.3, .1, 7.2, "aaa089", .53)
    for i in range(3):
        u = lo+.85+(hi-lo-1.7)*(i+.5)/3
        f.pane(u, 6.3, 2.2, 3.1)
        f.panel(u, 9.7, 2.2, .75, CREAM_TRIM)
        f.pane(u, 10.7, 2.2, 3.0)
        f.panel(u, 1.0, 1.35, 3.2, "2f3a3f" if i == 0 else DARK, .4)
        f.panel(u, 17.0, 2.1, .95, DARK)
    cornice(f, lo, hi, 14.35, 1.3, LIME, .55, 22)


def brownstone(m):
    """The 1886 red brick building, with its corner turret, bay and gable."""
    top = 17.0
    block(m, 21.7, 28.0, -35.2, -7.67, top, RED)
    block(m, 28.0, 29.2, -19.7, -7.67, top, RED)
    fronts = [(Face(m, "S", -35.2, 21.7, 25.2), [23.3]),
              (Face(m, "E", 28.0, -32.6, -19.7), [-31.3, -29.4, -22.5, -20.9]),
              (Face(m, "E", 29.2, -19.7, -7.67), [-18.6, -17.0, -10.3, -8.8])]
    for f, us in fronts:
        for u in us:
            if m.detail:
                f.panel(u, .1, .95, 1.05, "303234")
            f.arch(u, 3.0, 1.05, 3.1)
            f.sash(u, 7.8, 1.05, 2.9, RED_DARK)
            f.arch(u, 12.2, 1.0, 2.8)
        mid, width = (f.lo+f.hi)/2, f.hi-f.lo
        f.box(mid, 1.35, width, .24, .4, "b7705c", .02)
        cornice(f, f.lo, f.hi, 16.0, .8, RED_DARK, .27, int(width*1.4))
        if m.detail:
            for z in (7.1, 11.5):
                f.box(mid, z, width, .2, .26, "b7705c", .02)
    f = fronts[2][0]
    f.wall.arch(f.s(-13.65), 7.7, 3.3, 7.6, RED_DARK, .08, 8)
    f.wall.arch(f.s(-13.65), 7.7, 2.7, 7.2, "302c2c", .13, 8)
    f.wall.arch(f.s(-13.65), 2.0, 2.7, 4.2, DARK, .13, 6)
    f.box(-10.53, BASE, 4.3, .9, 2.9, "a86754", .45)
    f.box(-10.53, 6.35, 4.1, .9, .3, RED_DARK, .45)
    # Dated gable, left without lettering.
    a, b, z = -16.4, -10.9, 17.0
    for x, flip in ((29.25, False), (28.35, True)):
        tri = [(x, a, z), (x, b, z), (x, (a+b)/2, z+3.3)]
        m.tri(*(tri[::-1] if flip else tri), RED_DARK)
    c = (a+b)/2
    m.quad((28.35, a, z), (29.25, a, z), (29.25, c, z+3.3), (28.35, c, z+3.3), "594440")
    m.quad((29.25, b, z), (28.35, b, z), (28.35, c, z+3.3), (29.25, c, z+3.3), "594440")
    m.beam((28.8, c, z+3.2), (28.8, c, z+4.5), .13, RED_DARK, 4)

    # Canted bay.
    ring = [(27.6, -28.3), (28.0, -28.3), (29.24, -27.1), (29.24, -24.9), (28.0, -23.7), (27.6, -23.7)]
    m.prism(ring, BASE, 18.0, RED, cap=False)
    for a, b in zip(ring[1:4], ring[2:5]):
        w = m.wall(a, b)
        for s in ((.6, 1.6) if w.length > 2 else (w.length/2,)):
            for z, h, curved in ((3, 3.1, True), (7.8, 2.9, False), (12.2, 2.9, True)):
                tint = LIT if crc32(f"bay{a}{s:.1f}{z}".encode()) % 7 == 0 else DARK
                if curved and m.detail:
                    w.arch(s, z, .82, h, tint, .1, 5)
                else:
                    w.panel(s, z, .82, h, tint, .1)
        w.box(w.length/2, 17.2, w.length+.15, .5, .8, RED_DARK)
    peak = (27.9, -26, 20.5)
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        m.tri((*a, 18), (*b, 18), peak, shingle("9b8a83"))
    m.column(27.9, -26, 20.4, .22, .6, RED_DARK, 6, .08)

    # Corner turret with banded slate cone.
    x, y, r = 27.0, -34.65, 2.3
    ring = circle(x, y, r, 12, pi/12)
    m.prism(ring, BASE, 19.9, RED, cap=False)
    for k, w in enumerate(m.walls(ring)):
        angle = (k+1)*30 % 360
        if not (angle >= 210 or angle <= 60):
            continue
        if m.detail:
            w.panel(w.length/2, .1, .78, 1.05, "303234", .06)
        if k % 2 == 0:
            for z, h, curved in ((3, 3.3, True), (7.7, 3.1, False), (12.3, 3.2, True)):
                tint = LIT if crc32(f"turret{k}/{z}".encode()) % 6 == 0 else DARK
                if curved and m.detail:
                    w.arch(w.length/2, z, .95, h, tint, .1, 6)
                else:
                    w.panel(w.length/2, z, .95, h, tint, .1)
    bands = ((1.35, .4, 2.42, "b7705c"), (7.0, .3, 2.4, "b7705c"),
                          (11.4, .3, 2.4, "b7705c"), (17.1, .35, 2.45, "b7705c"),
                          (18.9, 1.0, 2.55, RED_DARK), (19.9, .25, 2.8, "4b4644"))
    for z, h, q, tint in bands if m.detail else bands[-2:]:
        m.column(x, y, z, q, h, tint, 12, phase=pi/12)
    cone = [(2.7, 20.15), (2.02, 21.35), (1.55, 22.45), (1.12, 23.55), (.68, 24.75), (.08, 26.3)]
    for i, (a, b) in enumerate(zip(cone, cone[1:])):
        m.column(x, y, a[1], a[0], b[1]-a[1], shingle(("a3a39c", "a25a4d")[i % 2]), 14 if m.detail else 9, b[0], cap=False)
    m.beam((x, y, 26.2), (x, y, 27.7), .07, "45403e", 4)

    # Rose brick infill. Its round base is left empty: the artwork is not modelled.
    block(m, 20.6, 27.7, -7.67, 2.1, 16.6, PINK)
    f = Face(m, "E", 27.7, -7.67, 2.1)
    for u in spread(-7.3, 1.8, 4):
        for z in (1.4, 5.3, 9.1, 12.9):
            f.pane(u, z, 1.35, 2.5, 2)
    if m.detail:
        for z in (4.5, 8.4, 12.2, 16.1):
            f.box(-2.8, z, 9.7, .22, .25, "dfb29c", .03)
    m.column(24.6, -2.6, 16.6, 2.9, 2.4, PINK, 18 if m.detail else 10, cap=GRAVEL)
    if m.detail:
        m.column(24.6, -2.6, 18.6, 3.05, .3, "dfb29c", 18, cap=GRAVEL)


def build(m):
    modern(m)
    sixth_street(m)
    e_street(m)
    brownstone(m)
