"""The Original Los Angeles Flower Market, from Wall Street to San Julian Street."""
from math import pi, sin
from art import Model, Paint, glass, metal, warm

# Survey coordinates run along the block. Wall Street is on the negative Y side.
OX, OY = -42, -11
HALL = [(-4.15, -62.4), (19.05, -62.4), (19.05, -22.1), (-4.15, -22.1)]
BARREL = [(-4.15, -21.95), (19.3, -21.95), (20.3, -10.8), (34.3, -10.8),
          (38.3, 29.3), (1.55, 31.4), (-2.85, -7), (-4.15, -7)]
ANNEX = [(19.45, -21.7), (38.6, -21.5), (40, -2.6), (35.25, -2.6), (34.45, -10.95), (20.45, -10.95)]
DECK = [(-124, -21.9), (-4.3, -21.9), (-4.3, -6.85), (-3, -6.85), (1.4, 31.75), (-46.9, 34.7),
        (-46.9, -1), (-72.8, 1.95), (-72.8, 36.8), (-124, 39.4)]
GROUND = [(-124.4, -22.2), (-4.5, -22.2), (-4.5, -63.2), (19.4, -63.2), (19.4, -22.2),
          (39, -22), (40.5, -2.2), (35.8, -2.2), (39, 30.1), (-47.2, 35.6), (-47.2, -.6),
          (-72.4, 2.4), (-72.4, 37.7), (-124.4, 40.3)]


def local(ring):
    return [(x-OX, y-OY) for x, y in ring]


PLACE = dict(name="Los Angeles Flower Market", at=[-118.24898784, 34.0406493],
             group="attraction", angle=228.5, view=[2, 6, 5, 18.12, 54, -14], detail=62,
             replace=[local(HALL), local(BARREL), local(ANNEX), local(DECK)],
             lot=dict(ground=local(GROUND), surface="plaza"))

STUCCO, TRIM, BASE = "e6dfd0", "f1ebde", "a99f8f"
CONCRETE, RIB, FLOOR = "d3c3a3", "dfd1b5", "bba98a"
ROOF, LOW_ROOF, RAMP = "dedbd2", "cfccc3", "a3967f"
SHUTTER, SHADE = metal("8d9896"), "3b3c3b"
SOLAR, STEEL = glass("202b3f"), metal("b9bdbc")
PANE, LAMP, SIGN = glass("46545c"), warm("a89679"), "58705f"


def deck_z(x, y):
    return 7.7-.0052*(x+122)-.0048*(y+16)


class Site:
    """Draw in survey coordinates, measured from the block's own axes."""
    def __init__(self, m):
        self.m = m

    def p(self, x, y, z):
        return x-OX, y-OY, z

    def quad(self, a, b, c, d, tint):
        self.m.quad(*(self.p(*v) for v in (a, b, c, d)), tint)

    def box(self, x0, y0, x1, y1, z, top, tint, cap=None):
        self.m.box((x0+x1)/2-OX, (y0+y1)/2-OY, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)

    def prism(self, ring, z, top, tint, cap=None):
        self.m.prism(local(ring), z, top, tint, cap)

    def wall(self, a, b):
        return self.m.wall(*local([a, b]))

    def slab(self, corners, tint, thick=.14, under=None):
        """A tilted sheet with visible edges, corners counterclockwise from above."""
        low = [(x, y, z-thick) for x, y, z in corners]
        self.quad(*corners, tint)
        for i in range(4):
            j = (i+1) % 4
            self.quad(low[i], low[j], corners[j], corners[i], STEEL)
        if under:
            self.quad(*low[::-1], under)

    def curb(self, a, b, height, tint, z=deck_z, base=None, width=.3):
        """A parapet whose top follows the roof. Its outer face can reach the ground."""
        (x, y), (u, v) = a, b
        n = ((u-x)**2+(v-y)**2)**.5
        i, j = -(v-y)/n*width, (u-x)/n*width
        za, zb = z(*a), z(*b)
        ta, tb = za+height, zb+height
        fa, fb = (za, zb) if base is None else (base, base)
        self.quad((x, y, fa), (u, v, fb), (u, v, tb), (x, y, ta), tint)
        self.quad((u+i, v+j, zb), (x+i, y+j, za), (x+i, y+j, ta), (u+i, v+j, tb), tint)
        self.quad((x, y, ta), (u, v, tb), (u+i, v+j, tb), (x+i, y+j, ta), TRIM)


def wall_street(s):
    """The low hall behind the address, with a taller street parapet."""
    m = s.m
    s.prism(HALL, -.5, 4.2, STUCCO, ROOF)
    s.box(-4.15, -62.4, 19.05, -61.75, 4.2, 5.98, STUCCO, TRIM)
    front = s.wall((-4.15, -62.4), (19.05, -62.4))
    # The cart entrance falls near the middle on the market's own floor plan.
    front.panel(10.65, .02, 6.2, 3.35, SHADE, .05)
    front.panel(10.65, 2.62, 5.7, .55, LAMP, .09)
    front.box(10.65, 4.05, 8.6, .22, 1.22, SIGN, .12)
    for i, t in enumerate((3.1, 17.1, 20.9)):
        w = (4.1, 3.6, 2.3)[i]
        front.panel(t, .05, w, 2.95, SHUTTER, .06)
        if m.detail:
            front.box(t, 3.08, w+.5, .5, .16, TRIM, .2)
            for k in range(1, 7):
                front.panel(t, .05+k*.42, w, .045, "6d7675", .085)
    if m.detail:
        front.box(10.65, 3.5, 7.4, 1.15, .16, SIGN, .55)
        for t in (7.4, 13.9):
            front.box(t, -.4, .38, .3, 3.9, TRIM, .12)
        front.box(front.length/2, 5.98, front.length+.1, .82, .13, TRIM, -.3)
        for a, b in ((0, 7.1), (14.2, front.length)):
            front.panel((a+b)/2, -.4, b-a, .75, BASE, .03)
    s.box(15.2, -42.6, 16.3, -41.5, 4.2, 4.95, STEEL)
    m.light(*s.p(6.5, -64, 3), 6.5, "ffc985")
    for x0, x1, runs in ((-3.2, 0, ((-56.5, -49.5), (-48, -41), (-37.8, -32.5), (-30.5, -25.5))),
                         (2.5, 6.4, ((-56, -42), (-39.5, -25.8))), (8.5, 12.4, ((-56.8, -25),))):
        for y0, y1 in runs:
            s.slab([(x0, y0, 5.62), (x1, y0, 4.86), (x1, y1, 4.96), (x0, y1, 5.72)], SOLAR)


def crown(s, left, right, y0, y1, eave, top):
    """A bowstring truss roof, hipped at both ends."""
    n = 10 if s.m.detail else 6
    stops = [0, 1.7, 3.8, 7]
    rows = [(y0+t, sin(pi/2*t/7)) for t in stops]+[(y1-t, sin(pi/2*t/7)) for t in stops[::-1]]
    def at(row, i):
        y, k = row
        a, b = left(y), right(y)
        return a+(b-a)*i/n, y, eave+(top-eave)*k*sin(pi*i/n)**.8
    for a, b in zip(rows, rows[1:]):
        for i in range(n):
            s.quad(at(a, i), at(a, i+1), at(b, i+1), at(b, i), ROOF)


def san_julian_hall(s):
    m = s.m
    s.prism(BARREL, -.5, 4.28, STUCCO, LOW_ROOF)
    s.prism(ANNEX, -.5, 3.8, STUCCO, LOW_ROOF)
    main_l, main_r = (lambda y: -3.4+(y+18)*.111), (lambda y: 19.1+(y+18)*.125)
    crown(s, main_l, main_r, -21.6, 30.6, 4.31, 7)
    crown(s, lambda y: main_r(y)+.15, lambda y: 33.3+(y+8)*.095, -10.5, 29.2, 4.31, 5.9)
    # Three long arrays lean southwest over the curved roofs.
    for (a, b, y0), (c, d, y1), hi, lo in (
            ((-1, 2.5, -17.4), (4.1, 7.5, 27), 8.1, 7.2),
            ((9.2, 18.2, -16.6), (13.8, 22.2, 24.8), 8.12, 5.62),
            ((25.4, 30.8, -8), (28.8, 34.2, 24), 6.98, 5.45)):
        s.slab([(a, y0, hi), (b, y0, lo), (d, y1, lo), (c, y1, hi)], SOLAR)
    s.curb((38.3, 29.3), (1.55, 31.4), .56, STUCCO, lambda x, y: 4.28)
    s.curb((35.1, -2.6), (38.3, 29.3), .28, STUCCO, lambda x, y: 4.28)
    s.curb((38.6, -21.5), (40, -2.6), .3, STUCCO, lambda x, y: 3.8)
    face = s.wall((38.3, 29.3), (1.55, 31.4))
    # Loading doors on San Julian, uneven like the stalls inside.
    for i, (t, w) in enumerate(((3.5, 3.8), (9.6, 4.6), (16.1, 3.5), (22.1, 4.6), (28.3, 3.8), (33.6, 3.1))):
        open_bay = i in (1, 3)
        face.panel(t, -.1, w, 3.22, SHADE if open_bay else SHUTTER, .06)
        if open_bay:
            face.panel(t, 2.45, w-.4, .5, LAMP, .1)
            m.light(*face.xy(t, 1.4), 2.9, 5.5, "ffc985")
        if m.detail:
            face.box(t, 3.18, w+.45, .4, .16, TRIM, .16)
            if not open_bay:
                for k in range(1, 7):
                    face.panel(t, k*.43-.1, w, .045, "6d7675", .085)
    if m.detail:
        for t in (.3, 6.5, 13, 19.1, 25.2, 31, face.length-.3):
            face.box(t, -.45, .42, .26, 5.1, TRIM, .08)
        side = s.wall((35.1, -2.6), (38.3, 29.3))
        for i, t in enumerate((5, 12.5, 20, 27)):
            side.panel(t, 0, 3.2, 3, SHUTTER, .06)
            side.box(t, 3.1, 3.6, .35, .14, TRIM, .14)
    for x, y in ((26.8, -18.7), (32.2, -12.8)):
        s.box(x, y, x+1.4, y+1.2, 3.8, 4.5, STEEL)


NORTH_RAMP = [(-123.6, -9), (-120, -9), (-120, 24), (-123.6, 24)]
SOUTH_RAMP = [(-7.6, -3.4), (-3, -3.4), (.05, 23.6), (-5.3, 23.6)]


def sheet(s, ring, holes, tint):
    """Triangulate the gently sloping parking deck, leaving the ramp wells open."""
    flat = Model()
    flat.cap(ring, 0, tint, holes)
    for a, b, c, _ in flat.faces:
        s.m.tri(*(s.p(x, y, deck_z(x, y)) for x, y, _ in (a, b, c)), tint)


def ramp(s, ring, low):
    a, b, c, d = ring
    za, zb = deck_z(*a), deck_z(*b)
    s.quad((*a, za), (*b, zb), (*c, low), (*d, low), RAMP)
    for (p, zp), (q, zq) in (((b, zb), (c, low)), ((c, low), (d, low)), ((d, low), (a, za))):
        s.quad((*q, zq), (*p, zp), (*p, deck_z(*p)), (*q, deck_z(*q)), CONCRETE)


def canopy(s, x0, x1, y0, y1, hi, lo):
    s.slab([(x0, y0, hi), (x1, y0, hi), (x1, y1, lo), (x0, y1, lo)], SOLAR, .24, "77797a")
    def z(y):
        return hi+(lo-hi)*(y-y0)/(y1-y0)-.24
    n = 4
    for i in range(n):
        x = x0+2.4+(x1-x0-4.8)*i/(n-1)
        for y in (y0+3.2, y1-3.2):
            base = deck_z(x, y)
            s.box(x-.19, y-.19, x+.19, y+.19, base, z(y), STEEL, False)
        if s.m.detail:
            s.m.beam(s.p(x, y0+.5, z(y0+.5)-.2), s.p(x, y1-.5, z(y1-.5)-.2), .17, STEEL, 4)
    if s.m.detail:
        k = round((x1-x0)/2.9)
        for i in range(1, k):
            x = x0+(x1-x0)*i/k
            s.quad((x-.04, y0, hi+.025), (x+.04, y0, hi+.025), (x+.04, y1, lo+.025), (x-.04, y1, lo+.025), STEEL)
        for j in range(1, 6):
            y = y0+(y1-y0)*j/6
            h = z(y)+.27
            s.quad((x0, y-.04, h), (x1, y-.04, h), (x1, y+.04, h), (x0, y+.04, h), STEEL)
    s.m.light(*s.p((x0+x1)/2, (y0+y1)/2, deck_z(x0, y0)+.6), 3.6, "ffe0b0")


def street_bays(s, a, b, kinds):
    """San Julian frontage of the parking structure. One character for each bay."""
    m, face = s.m, s.wall(a, b)
    n, w = len(kinds), face.length/len(kinds)
    for i, kind in enumerate(kinds):
        t = w*(i+.5)
        if kind == "P":
            face.panel(t, .05, w-1.1, 4.1, SHADE, .06)
            face.box(t, 4.3, w-.8, .24, .7, SIGN, .12)
            m.light(*face.xy(t, 1.5), 3.6, 6.5, "ffd09a")
        else:
            face.panel(t, .1, w-1.5, 3.35, SHADE if kind == "O" else SHUTTER, .06)
            if kind == "O":
                face.panel(t, 2.75, w-2, .5, LAMP, .1)
                m.light(*face.xy(t, 1.4), 3, 5.5, "ffc985")
            elif m.detail:
                for k in range(1, 8):
                    face.panel(t, .1+k*.42, w-1.5, .045, "6d7675", .085)
        # Clerestory panes. The same few are occupied at each distance.
        for k in range(3):
            u, on = t+(k-1)*(w-1.5)/3, (i*5+k*3) % 11 == 2
            if m.detail or on:
                face.panel(u, 5.25, (w-1.5)/3-.16, .95, LAMP if on else PANE, .09)
        if not m.detail:
            face.panel(t, 5.25, w-1.5, .95, PANE, .05)
        if m.detail:
            face.box(t, 3.55, w-1, .7, .15, TRIM, .3) if kind != "P" else None
    if m.detail:
        for i in range(n+1):
            t = min(max(w*i, .3), face.length-.3)
            face.box(t, -.45, .5, .34, 7.35, RIB, .1)
        face.panel(face.length/2, 6.75, face.length, .16, RIB, .12)


def parking(s):
    m = s.m
    sheet(s, DECK, [NORTH_RAMP, SOUTH_RAMP], FLOOR)
    for a, b in zip(DECK, DECK[1:]+DECK[:1]):
        s.curb(a, b, 1.06, CONCRETE, base=-.5)
    ramp(s, NORTH_RAMP, 4.75)
    ramp(s, SOUTH_RAMP, 3.85)
    s.curb(NORTH_RAMP[2], NORTH_RAMP[1], .95, RIB, width=.22)
    s.curb(SOUTH_RAMP[0], SOUTH_RAMP[3], .95, RIB, width=.22)
    street_bays(s, (-72.8, 36.8), (-124, 39.4), "SOSSSOSP")
    street_bays(s, (1.4, 31.75), (-46.9, 34.7), "PSSOSSO")
    canopy(s, -111.8, -77.1, 9.2, 22.2, 12.87, 10.62)
    canopy(s, -111.8, -77, -11, 1.8, 12.86, 10.65)
    canopy(s, -43.6, -15.5, 9.25, 22.1, 12.3, 10.1)
    canopy(s, -43.6, -15.4, -11.1, 1.7, 12.7, 10.4)
    # Stair and elevator enclosures, with their higher equipment rooms.
    for x0, y0, x1, y1, h in ((-10.7, 21.5, -5.55, 24.7, 9.75), (-9.9, 17, -6.25, 21.5, 11.3),
                              (-52.2, -7.6, -47.4, -2.1, 10), (-49.8, -5, -47.6, -2.6, 11.42),
                              (-78.8, 26.2, -73.3, 29.2, 10)):
        s.box(x0, y0, x1, y1, 6.9, h, CONCRETE, ROOF)
    for x, y in ((-50.6, -7.6), (-76.5, 26.2)):
        w = s.wall((x-.7, y), (x+.7, y))
        w.panel(.7, deck_z(x, y)+.05, 1.1, 2.1, LAMP, .06)
    if m.detail:
        side = s.wall((-124, 39.4), (-124, -21.9))
        for i in range(1, 9):
            side.box(side.length*i/9, -.45, .42, .26, 7.6, RIB, .08)
        # Flat stall markings beside the Wall Street parapet and between the canopies.
        for row, first, last, depth in ((-21.3, -118, -8, 5), (3.2, -112, -77, 4.7), (3.2, -43, -16, 4.7)):
            x = first
            while x <= last:
                if not -54 < x < -45:
                    a, b = deck_z(x, row)+.035, deck_z(x, row+depth)+.035
                    s.quad((x, row, a), (x+.11, row, a), (x+.11, row+depth, b), (x, row+depth, b), "ece5d2")
                x += 2.75


def build(m):
    s = Site(m)
    wall_street(s)
    san_julian_hall(s)
    parking(s)
