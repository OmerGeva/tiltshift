"""Manulife Centre, 55 Bloor Street West, Toronto.

Local frame: +Y faces Bloor Street, -X faces Bay Street, -Y faces Charles Street.
"""
from zlib import crc32
from art import Wall, brick, glass, metal, warm

PLACE = dict(name="Manulife Centre", at=[-79.38838, 43.66915], angle=16.46,
             group="attraction", view=[-2, 2, 68, 17.3, 60, 140], detail=80,
             replace=[[(-49.5, -67.1), (-36.7, -67.1), (-36.7, -69.8), (31.7, -69.8), (31.7, -67),
                       (44.7, -67), (45.3, 40.5), (45.3, 59.5), (40.1, 67.3), (-44.2, 67.3),
                       (-49.4, 59.5)]],
             lot=dict(ground=[(-50.5, -68), (-37.5, -68), (-37.5, -70.4), (32.4, -70.4), (32.4, -67.8),
                              (45.6, -67.8), (46.8, 20), (46.8, 67), (42.4, 71.2), (6, 72.5), (-10, 72.5),
                              (-44.4, 71.2), (-50.6, 65.6)], surface="plaza"))

CONCRETE = "a59d90"
LIGHT = "b5ada0"
SHADE = "8c857a"
SLOT = "5d5a55"
DARK = glass("3a4650")
SHOP = glass("61747d")
FRAME = metal("c9cbc8")
STEEL = metal("4b4f52")
ROOF = "9d9c97"
TILE = "b3aa97"       # plain tint: the lot edge fades paving materials, even on a roof
PLANT = "7c8d58"
RED = metal("9a4a3c")

BASE = 11          # roof of the podium, where the slabs start to flare
FLARE = 2          # storeys that lean outward


def chance(*key):
    return crc32(repr(key).encode()) % 1000 / 1000


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


class Front:
    """One grid of recessed windows, whose lowest storeys lean outward."""

    def __init__(self, m, a, b, floor, lean, start):
        self.m, self.w = m, Wall(m, a, b)
        self.floor, self.lean, self.start = floor, lean, start
        self.knee = BASE + FLARE*floor

    def out(self, z):
        return -self.lean*max(0, self.knee-z)/(self.knee-BASE)

    def sheet(self, s0, s1, z0, z1, depth, tint):
        p = self.w.pt
        self.m.quad(p(s0, z0, self.out(z0)-depth), p(s1, z0, self.out(z0)-depth),
                    p(s1, z1, self.out(z1)-depth), p(s0, z1, self.out(z1)-depth), tint)

    def ledge(self, s0, s1, z0, z1, depth, back, tint, soffit=True):
        p = self.w.pt
        self.sheet(s0, s1, z0, z1, depth, tint)
        if not self.m.detail and not soffit:
            return
        o = self.out(z1)
        self.m.quad(p(s0, z1, o-depth), p(s1, z1, o-depth),
                    p(s1, z1, o-back), p(s0, z1, o-back), tint)
        if soffit:
            o = self.out(z0)
            self.m.quad(p(s0, z0, o-back), p(s1, z0, o-back),
                        p(s1, z0, o-depth), p(s0, z0, o-depth), SHADE)

    def pier(self, s0, s1, z0, z1, depth, back, tint):
        p = self.w.pt
        for a, b in ([(z0, self.knee), (self.knee, z1)] if z0 < self.knee < z1 else [(z0, z1)]):
            oa, ob = self.out(a), self.out(b)
            self.sheet(s0, s1, a, b, depth, tint)
            self.m.quad(p(s0, a, oa-back), p(s0, a, oa-depth), p(s0, b, ob-depth), p(s0, b, ob-back), tint)
            self.m.quad(p(s1, a, oa-depth), p(s1, a, oa-back), p(s1, b, ob-back), p(s1, b, ob-depth), tint)

    def grid(self, name, bays, rows, top, pier, sill, panes, odds, back=1.05, band=()):
        """rows of windows from BASE up. `band` holds the plant storeys."""
        L, h = self.w.length, self.floor
        self.sheet(.12, L-.12, BASE, self.knee, back, DARK)
        self.sheet(.12, L-.12, self.knee, top, back, DARK)
        at = [pier + (L-2*pier)*i/bays for i in range(bays+1)]
        half = pier/2
        for i, s in enumerate(at):
            end = i in (0, bays)
            a = 0 if i == 0 else s-half
            b = L if i == bays else s+half
            # End piers reach past the glass to meet the solid wall behind.
            self.pier(a, b, BASE, top, 0, 1.11 if end else back, LIGHT if end else CONCRETE)
        for j in range(rows):
            z = BASE+j*h
            if j not in band:
                self.ledge(.12, L-.12, z, z+sill, .38, back, CONCRETE, self.m.detail or j < FLARE)
        for i in range(bays):
            a, b = at[i]+half, at[i+1]-half
            if band:
                self.plant(name, i, a, b, BASE+band[0]*h, len(band)*h, back)
            if self.m.detail and panes == 2:
                c = (a+b)/2
                self.pier(c-.19, c+.19, BASE, top, .3, back, CONCRETE)
            for j in range(rows):
                z = BASE+j*h
                if j in band:
                    continue
                n = panes
                w = (b-a)/n
                for k in range(n):
                    if chance(name, i, j, k) < odds:
                        inset = .28 if panes == 2 else .06
                        self.sheet(a+k*w+inset, a+(k+1)*w-inset, z+sill+.05, z+h-.05,
                                   back-.05, warm("5f615c"))
                if self.m.detail and panes == 2:
                    self.sheet((a+b)/2-1.7, (a+b)/2+1.7, z+sill*.63, z+sill*.63+.2, .34, SLOT)
                if self.m.detail and panes > 2:
                    self.sheet(a, b, z+sill*.55, z+sill*.55+.13, .34, SHADE)
        if self.m.detail and panes > 2:
            for i in range(bays):
                a, b = at[i]+half, at[i+1]-half
                for k in range(1, panes):
                    s = a+(b-a)*k/panes
                    self.sheet(s-.05, s+.05, self.knee, top, back-.09, STEEL)

    def plant(self, name, i, a, b, z, h, back):
        self.ledge(a, b, z, z+h*.42, .4, back, CONCRETE)
        self.ledge(a, b, z+h*.9, z+h, .4, back, CONCRETE)
        louvred = i % 4 != 1
        if louvred:
            self.sheet(a, b, z+h*.42, z+h*.9, .42, CONCRETE)
        if not self.m.detail:
            return
        n = 6 if louvred else 3
        for k in range(n):
            t = z+h*(.07+.13*k)
            self.sheet(a, b, t, t+.24, .36, SLOT)


def block(m, ring, z, top, tint, roof, lower=None):
    """Concrete body with an optional flared base."""
    if lower:
        m.sides(lower, BASE, ring, z, tint)
    m.prism(ring, z, top, tint, cap=roof)


def parapet(m, x0, y0, x1, y1, z, h, t, tint):
    for x, y, w, d in (((x0+x1)/2, y0+t/2, x1-x0, t), ((x0+x1)/2, y1-t/2, x1-x0, t),
                       (x0+t/2, (y0+y1)/2, t, y1-y0-2*t), (x1-t/2, (y0+y1)/2, t, y1-y0-2*t)):
        m.box(x, y, z, w, d, h, tint, bottom=False)


def slab(m, name, core, wing, floor, lean, wing_rows, core_rows, wing_top, core_top, end_bays, **grid):
    """A long slab between two lower wings. Its ends project beyond them."""
    x0, y0, x1, y1 = core
    u0, v0, u1, v1 = wing
    knee, d = BASE+FLARE*floor, 1.1
    k = lean
    block(m, rect(x0+d, y0, x1-d, y1), knee, core_top, LIGHT, ROOF, rect(x0+d+k, y0, x1-d-k, y1))
    block(m, rect(u0, v0+d, u1, y0), knee, wing_top, LIGHT, TILE, rect(u0, v0+d+k, u1, y0))
    block(m, rect(u0, y1, u1, v1-d), knee, wing_top, LIGHT, TILE, rect(u0, y1, u1, v1-d-k))
    tall = BASE+core_rows*floor
    low = BASE+wing_rows*floor
    for side, a, b in (("n", (u1, v1), (u0, v1)), ("s", (u0, v0), (u1, v0))):
        f = Front(m, a, b, floor, lean, BASE)
        f.grid(name+side, rows=wing_rows, top=low, **grid)
        f.ledge(0, f.w.length, low, wing_top, 0, d, LIGHT)
    for side, a, b in (("w", (x0, y1), (x0, y0)), ("e", (x1, y0), (x1, y1))):
        f = Front(m, a, b, floor, lean, BASE)
        f.grid(name+side, rows=core_rows, top=tall, **dict(grid, bays=end_bays))
        f.ledge(0, f.w.length, tall, core_top, 0, d, LIGHT)
        for s in (0, f.w.length):     # close the thin returns beside the frame
            f.w.model.quad(*[f.w.pt(s, z, o) for z, o in
                             ((tall, -d), (tall, 0), (core_top, 0), (core_top, -d))][::1 if s == 0 else -1], LIGHT)


def office(m):
    core, wing = (-49.4, 40.5, 45.3, 59.5), (-44.2, 32.7, 40.1, 67.3)
    slab(m, "office", core, wing, 3.75, 4.3, 15, 16, 68.4, 74, 2,
         bays=9, pier=.95, sill=1.75, panes=5, odds=.13)
    parapet(m, -49.4, 40.5, 45.3, 59.5, 74, .7, .45, LIGHT)
    # The Bloor Street wing steps up to the main roof along its middle bays.
    m.prism(rect(-15, 59.5, 16, 66.2), 68.4, 73.6, LIGHT, cap=ROOF)
    parapet(m, -15, 59.5, 16, 66.2, 73.6, .5, .4, LIGHT)
    # Cooling plant sits in a dark well at the Balmuto Street end.
    m.box(37.6, 50.2, 74, 12, 14.4, .12, STEEL, bottom=False)
    parapet(m, 31.6, 43, 43.6, 57.4, 74, 1.25, .3, LIGHT)
    m.box(38.6, 50.2, 74.12, 5.2, 9.4, 1.75, metal("8d9694"), bottom=False)
    for y in (47.9, 52.5):
        m.column(38.6, y, 75.87, 1.85, .35, STEEL, 12 if m.detail else 6)
    for x, y, w, d, h in ((15, 46.6, 6.2, 3, 1.6), (15, 53.4, 6.2, 3, 1.6),
                          (3.6, 49.4, 5, 5.4, 1.2), (-17, 49, 3.2, 3, 1.5)):
        m.box(x, y, 74, w, d, h, metal("b4b5b0"), bottom=False)
    if m.detail:
        for y in (46.6, 53.4):
            for i in range(4):
                m.column(12.8+1.5*i, y, 75.6, .55, .18, STEEL, 6)
        for x, y in ((-36, 63), (-20, 64.5), (26, 64), (31, 62), (-18, 37), (-6, 34.4), (-3, 34.4), (0, 34.4)):
            m.box(x, y, 68.4, 1.9, 1.5, 1.1, metal("d3d2cb"), bottom=False)


def apartments(m):
    core, wing = (-37.4, -61.4, 32.5, -47.2), (-34.9, -66.5, 30, -42.1)
    slab(m, "flats", core, wing, 2.95, 2.1, 48, 48, 153, 156.6, 2,
         bays=9, pier=.62, sill=1.3, panes=2, odds=.17, back=.8, band=(30, 31))
    # An open concrete rail on stub piers rims both long roofs.
    for y in (-66.15, -42.45):
        m.box(-2.45, y, 155.1, 64.9, .7, .8, LIGHT)
        for i in range(10):
            m.box(-34.5+7.12*i, y, 153, .75, .7, 2.1, LIGHT, top=False, bottom=False)
    parapet(m, -37.4, -61.4, 32.5, -47.2, 156.6, .4, .4, LIGHT)
    top = 162.2
    m.prism(rect(-28, -57.8, 23.1, -50.8), 156.6, 158.6, "c7c3ba", cap=ROOF)
    for x0, x1 in ((-28, -10), (14, 23.1)):
        m.prism(rect(x0, -57.8, x1, -50.8), 158.6, top, "c7c3ba", cap="d2d0c9")
    for y in (-57.6, -51):
        m.box(2, y, top-.5, 24, .4, .5, FRAME)
    n = 5 if m.detail else 3
    for i in range(4):
        x = -10+6*i
        for a, b in ((-57.6, -51), (-51, -57.6)):
            m.beam((x, a, top-.35), (x+6, b, top-.35), .17, RED, n)
        if i:
            for y in (-57.6, -51):
                m.beam((x, y, 158.6), (x, y, top-.5), .15, RED, n)
    # Three fans at the east end of the roof.
    m.box(28, -54.3, 156.62, 6.6, 12.2, .1, STEEL, bottom=False)
    for y in (-58.2, -54.6, -50.4):
        m.box(28, y, 156.7, 4, 3.3, 1.8, metal("8d9694"), bottom=False)
        m.column(28, y, 158.5, 1.35, .3, STEEL, 12 if m.detail else 6)
    if m.detail:
        for x in range(-6, 12, 3):
            for y in (-60, -48.7):
                m.box(x, y, 156.6, 1.5, .9, .75, "a4533f", bottom=False)


def storefront(m, a, b, height, name, solid=()):
    """Two tall glazed storeys. Sign panels stay blank."""
    f = Wall(m, a, b)
    n = max(1, round(f.length/4.2))
    w = f.length/n
    f.panel(f.length/2, .35, f.length, height-.95, SHOP, .03)
    for z, h in ((0, .35), (4.75, .5), (height-.6, .6)):
        f.panel(f.length/2, z, f.length, h, FRAME if z > 5 else STEEL, .16)
    for i in range(n):
        for z, h, odds in ((.5, 4.1, .58), (5.4, height-6.2, .42)):
            if i in solid:
                f.panel((i+.5)*w, z, w-.4, h, metal("50585c"), .1)
            elif chance(name, i, z) < odds:
                f.panel((i+.5)*w, z, w-.5, h, warm("80796b"), .07)
    for i in range(n+1 if m.detail else 0):
        s = min(max(i*w, .1), f.length-.1)
        f.box(s, 0, .2, .3, height, FRAME, .08, top=False)


def podium(m):
    # Bloor Street hall with cut corners, and the Bay and Balmuto returns.
    ring = [(-49.5, 20), (46, 20), (46, 66.5), (42, 70.2), (-44, 70.2), (-49.5, 65)]
    m.prism(ring, 0, 9.75, SHADE, cap=ROOF)
    for i in (1, 2, 3, 4, 5):
        a, b = ring[i], ring[(i+1) % 6]
        storefront(m, a, b, 9.75, "hall%d" % i, (0, 1, 2) if i == 1 else ())
    m.prism(rect(-43.5, 22, 40, 66), 9.75, BASE, CONCRETE, cap=TILE)
    # Two framed entrance bays.
    entry = rect(-9, 70.2, 5, 71.7)
    m.prism(entry, 0, 10.8, SHADE, cap=ROOF)
    storefront(m, entry[2], entry[3], 10.8, "door")
    side = rect(-50.4, 28, -49.5, 44)
    m.prism(side, 0, 10.7, SHADE, cap=ROOF)
    storefront(m, side[3], side[0], 10.7, "cafe")
    # Bay Street shops continue below the raised square garden.
    m.prism(rect(-49.5, -20.1, -43.5, 20), 0, 8.8, SHADE, cap=ROOF)
    storefront(m, (-49.5, 20), (-49.5, -20.1), 8.8, "bay", (3, 4))
    # Concrete southern podium, down to Charles Street.
    south = [(-49.5, -67.1), (-36.7, -67.1), (-36.7, -69.8), (31.7, -69.8), (31.7, -67),
             (44.7, -67), (44.7, 20), (-3.1, 20), (-3.1, -20.1), (-49.5, -20.1)]
    m.prism(south, 0, 10.4, CONCRETE, cap="a3907e")
    walls = m.walls(south)
    for k, n in ((0, 2), (2, 9), (5, 13)):
        f = walls[k]
        for i in range(n):
            s = f.length*(i+.5)/n
            f.panel(s, .3, f.length/n-1.1, 3.4, DARK, .05)
            if chance("base", k, i) < .3:
                f.panel(s, .5, f.length/n-2.2, 2.9, warm("a69a82"), .1)
            if m.detail:
                f.panel(s-f.length/n/2, 4.4, .12, 5.9, SHADE, .05)
    west = Wall(m, (-49.5, -20.1), (-49.5, -67.1))
    west.panel(23.5, 0, 47, 4.3, glass("4a4543"), .05)
    for i in range(6):
        s = 4+7.8*i
        west.panel(s, 5.2, 4.6, 1.9, DARK, .06)
        if chance("west", i) < .4:
            west.panel(s, .5, 3.8, 3.1, warm("a69a82"), .12)
        if m.detail:
            west.panel(s+3.9, 4.6, .12, 5.8, SHADE, .06)
    # Charles Street canopy.
    m.box(-2.5, -70.3, 4.4, 22.6, 1.1, .6, LIGHT)


def gardens(m):
    # Raised garden: brick walks around four lawns, with fins along the wall.
    m.prism(rect(-43.5, -20.1, -3.1, 21), 0, 13, CONCRETE, cap=brick("9c6c58"))
    lawn = PLANT
    for x in (-31.2, -15.4):
        for y in (-8.6, 9.5):
            m.box(x, y, 13, 12.6, 14.6, .09, lawn, bottom=False)
    for x, y, w, d in ((-41.7, .4, 2.6, 40), (-4.6, .4, 2, 40), (-23.2, 19.6, 33, 1.8), (-23.2, -18.9, 33, 1.8)) if m.detail else ():
        m.box(x, y, 13, w, d, .09, lawn, bottom=False)
    fins = Wall(m, (-43.5, 21), (-43.5, -20.1))
    for i in range(10 if m.detail else 0):
        fins.box(1.2+4.3*i, 8.8, .5, .9, 4.3, LIGHT, .4)
    # Theatre roof and stair house.
    m.prism(rect(6, -20, 30.5, 19), 10.4, 14.6, CONCRETE, cap=ROOF)
    m.prism(rect(-2, 21.5, 7.5, 31.5), BASE, 16, LIGHT, cap="aeb0a9")
    # Lower garden beneath the apartments, and planting toward Balmuto Street.
    m.box(-17, -30.6, 10.4, 47, 17, .1, PLANT, bottom=False)
    m.box(27, -30, 10.4, 27, 15, .1, PLANT, bottom=False)
    m.box(38, 0, 10.4, 9, 38, .1, PLANT, bottom=False)
    for x in (16.5, 19.5, 24.5, 27.5) if m.detail else ():
        for y in (-29, -25.6):
            m.box(x, y, 10.5, 1.8, 1.8, .55, "d8d5cc", top=DARK, bottom=False)
    for i, (x, y) in enumerate(((34, 4), (39, -3), (35, -10), (40, -15), (34, -20), (39, -26), (35, -32),
                                (-36, -28), (-28, -34), (-14, -30), (-3, -34), (-40, -36))):
        m.tree(x, y, 10.5, (7.5 if x > 0 else 4.5)+i % 3)
    for x, y in ((-36, 26.5), (-29, 27.5), (24, 27), (31, 27)) if m.detail else ():
        m.box(x, y, BASE, 5, 4, 1.9, metal("a9aca8"), bottom=False)
    for x in (-18, -10, 15) if m.detail else ():
        m.box(x, 26.5, BASE, 6, 7, .35, lawn, bottom=False)


def build(m):
    podium(m)
    gardens(m)
    office(m)
    apartments(m)
    for x in (-34, -17, 15, 32):
        m.light(x, 71.3, 4.5, 6, "ffd9a6")
    for y in (-12, 8, 36, 56):
        m.light(-50.6, y, 4.5, 6, "ffd9a6")
