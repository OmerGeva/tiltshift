"""Reach, 68 SE 6th Street, Miami. A slab of staggered balconies under a
folded roof frame, standing on its own garage and garden deck. The plain
retail wing on South Miami Avenue completes the same block. The mall canopy
between them belongs to the map.

Heights in the constants are survey elevations. G brings them to street level.
+Y points to SE 6th Street, turned 1.9 degrees with the block.
"""
from art import (clear_glass, glass, leaf, metal, pavers, rectangle, standing_seam,
                 warm, washed, water, window)

G = 1.85
DECK = 34.5-G
POD = [(-31.2, -43.5), (-8, -43.5), (-8, -45), (25.2, -44.3),
       (25.2, 41.4), (-7.6, 40.4), (-7.6, 39.3), (-31.2, 39.2)]
WING = [(-77.3, -44.1), (-57.2, -43.8), (-57.2, 39.4), (-64.6, 39.5), (-64.6, 40.5), (-77.3, 40.7)]
LOT = [(-77.7, -44.5), (-8.4, -43.9), (-8.4, -45.4), (25.6, -44.7),
       (25.6, 41.8), (-8, 40.8), (-8, 39.7), (-64.2, 39.9), (-64.2, 40.9), (-77.7, 41.1)]

PLACE = dict(name="Reach at Brickell City Centre", at=[-80.192494144, 25.767899231],
             angle=1.9, group="attraction", view=[0, 0, 72, 17.6, 60, -56], detail=62,
             replace=[POD, WING], lot=dict(ground=LOT, surface="plaza"))

SLAB = metal("d3d8da")
EDGE = metal("c2cacd")
FIN = metal("8d9ca5")
GLASS = glass("41596a")
BAY = glass("7596aa")
RAIL = clear_glass("b4cbd4")
SOFFIT = washed("a9b0b2")
PALE = washed("d9dad4")
CONCRETE = washed("b2b0a8")
ROOF = washed("b9bcb9")
UNIT = metal("979f9f")
DARK = metal("30383d")
PANEL = standing_seam("7d868a")
SILVER = [metal(c) for c in ("b7bec1", "a5adb1", "c4cacb", "98a1a6")]
WOOD = metal("8a5638")
PAVE = pavers("bdb8ac")
GREEN = leaf("5e8050")
POOL = water("4fb3bf")

X, Y = 14.35, 37.6          # balcony fronts
WX, WY = 12.45, 35.7        # glass behind the balconies
BX, BY = 13.15, 36.4        # glass in the open bays
FLOORS = [1.662+3.098*k-G for k in range(12, 45)] + [z-G for z in (141.7, 145.4, 149.1, 153.1, 156.8)]
BASE = FLOORS[0]
CREST = 160.1-G

# Fins, and the glazed bay beside each one: upper, middle, lower.
# (position, two heights where it changes side, then three spans)
EAST = [(-25.8, 122.5, 76, (-30, -25.8), (-25.8, -21), (-30, -25.8)),
        (-8.6, 100.8, 63.7, (-12.8, -8.6), (-8.6, -6.4), (-12.8, -8.6)),
        (0, 113.2, 69.8, (-2.8, 0), (0, 3.6), (-3, 0)),
        (13.1, 104, 69.8, (13.1, 16.8), (11, 13.1), (13.1, 16.8)),
        (25.8, 116.3, 82.2, (25.8, 30), (21.6, 25.8), (25.8, 30))]
WEST = [(25.9, 110, 72.9, (25.9, 30), (20.8, 25.9), (25.9, 30)),
        (13, 103.9, 66.7, (13, 15), (10.8, 13), (13, 15)),
        (2.9, 119.4, 79.1, (2.9, 5.9), (0, 2.9), (2.9, 5.9)),
        (-8.6, 100.8, 63.7, (-12.1, -8.6), (-8.6, -6.6), (-12.1, -8.6)),
        (-25.7, 131.8, 88.4, (-29.9, -25.7), (-25.7, -21.2), (-29.9, -25.7))]
SOUTH = [(-.4, 122.5, 76, (-7, -.4), (-.4, 6.8), (-7, -.4))]
NORTH = [(-.8, 117, 82.2, (-6.8, -.8), (-.8, 7), (-6.8, -.8))]


def brim(y):
    """Survey line of the frame: level to the south, falling to the north."""
    return CREST-max(0, y-.8)*.389


def soffit(y):
    """The underside climbs toward the pool."""
    return BASE+max(0, -13-y)*.371


class Side:
    """Local s along a front, out from the tower centre."""

    def __init__(self, m, kind, sign, bays, seed):
        self.m, self.long, self.sign, self.bays, self.seed = m, kind == "long", sign, bays, seed
        self.front, self.wall, self.bay = (X, WX, BX) if self.long else (Y, WY, BY)

    def at(self, s, out, z):
        return (self.sign*out, s, z) if self.long else (s, self.sign*out, z)

    def quad(self, a, b, c, d, tint):
        # Keep every front counterclockwise from outside.
        if self.long == (self.sign > 0):
            self.m.quad(a, b, c, d, tint)
        else:
            self.m.quad(b, a, d, c, tint)

    def face(self, s0, s1, z0, z1, out, tint):
        self.quad(self.at(s0, out, z0), self.at(s1, out, z0), self.at(s1, out, z1), self.at(s0, out, z1), tint)

    def limits(self, z):
        """The run of one floor between the raking soffit and roof."""
        if not self.long:
            return -WX, WX
        low = -Y if z >= soffit(-Y)-.1 else -13-(z-BASE)/.371
        high = Y if z+1.2 <= brim(Y) else .8+(CREST-z-1.2)/.389
        return low, min(Y, high)

    def open_bays(self, z):
        z += G
        out = []
        for _, top, bottom, upper, middle, lower in self.bays:
            out.append(upper if z > top else middle if z > bottom else lower)
        return sorted(out)

    def runs(self, z):
        lo, hi = self.limits(z)
        start = lo
        for a, b in self.open_bays(z+.5):
            if a > start+.3 and start < hi:
                yield start, min(a, hi)
            start = max(start, b)
        if hi > start+.3:
            yield start, hi


def balconies(m, side):
    ends = [z for z in FLOORS if side.long or side.sign < 0 or z < brim(Y)-1]
    if not side.long and side.sign < 0:
        ends = [z for z in ends if z >= soffit(-Y)-.1]
    for f, z in enumerate(ends):
        for i, (a, b) in enumerate(side.runs(z)):
            t = .3 if m.detail else .42
            side.face(a, b, z-t, z, side.front, SLAB)
            side.quad(side.at(a, side.front, z), side.at(b, side.front, z),
                      side.at(b, side.wall, z), side.at(a, side.wall, z), EDGE)
            if m.detail:
                side.face(a, b, z, z+1.08, side.front-.04, RAIL)
                for s in (a, b):
                    if abs(s) > 37 and side.long:
                        sgn = 1 if s > 0 else -1
                        x0, x1 = sorted((side.sign*side.wall, side.sign*side.front))
                        if sgn > 0:
                            x0, x1 = x1, x0
                        m.quad((x0, s, z-t), (x1, s, z-t), (x1, s, z), (x0, s, z), SLAB)
                        m.quad((x0, s, z), (x1, s, z), (x1, s, z+1.08), (x0, s, z+1.08), RAIL)
            # A few occupied rooms, the same ones at both distances.
            n = max(1, round((b-a)/4.1))
            for k in range(n):
                h = (f*37+i*61+k*89+side.seed*131+f*f*7+k*i*17) % 101
                if h < 15 and z < 150:
                    w = (b-a)/n
                    s = a+(k+.5)*w
                    s0, s1 = max(-35.4, s-w*.36), min(35.4, s+w*.36)
                    if s1 > s0+.8 and z+2.7 < brim(s1 if side.long else side.sign*Y):
                        tint = window("596d78") if h % 3 else warm("6b716f")
                        side.face(s0, s1, z+.12, z+2.35, side.wall+.06, tint)


def bays(m, side):
    """Tall glazed slots that change side twice, each led by a fin."""
    top_z = CREST-.5 if side.long or side.sign < 0 else brim(Y)-.5
    for s, top, bottom, *spans in side.bays:
        edges = [top_z, top-G, bottom-G, BASE]
        for (a, b), hi, lo in zip(spans, edges, edges[1:]):
            y = b if side.long else side.sign*Y
            hi = min(hi, brim(y)-.5)
            lo = max(lo, soffit(a if side.long else side.sign*Y))
            if hi <= lo:
                continue
            side.face(a, b, lo, hi, side.bay, BAY)
            if m.detail:
                for z in FLOORS:
                    if lo+.2 < z < hi-.3:
                        side.face(a, b, z-.2, z+.12, side.bay+.04, FIN)
        y = s if side.long else side.sign*Y
        lo, hi = soffit(y), brim(y)-.45
        depth = side.front+.16-side.wall
        mid = (side.front+.16+side.wall)/2
        x, y, _ = side.at(s, mid, 0)
        w, d = (depth, .5) if side.long else (.5, depth)
        m.box(x, y, lo, w, d, hi-lo, FIN, top=False, bottom=False)


def core(m):
    """Glass body with a raking foot and head."""
    for x in (WX, -WX):
        for a, b in ((-WY, -13), (-13, .8), (.8, WY)):
            p = [(x, a, soffit(a)), (x, b, soffit(b)), (x, b, brim(b)-.45), (x, a, brim(a)-.45)]
            m.quad(*(p if x > 0 else p[::-1]), GLASS)
    for y in (-WY, WY):
        x = WX if y < 0 else -WX
        m.quad((-x, y, soffit(y)), (x, y, soffit(y)), (x, y, brim(y)-.45), (-x, y, brim(y)-.45), GLASS)
    # The lifted south end is a clean folded plane above the pool terrace.
    a, b = soffit(-Y)-.3, BASE-.3
    for side in (-1, 1):
        x = side*X
        p = [(x, -Y, a), (x, -13, b), (x, -13, b+.55), (x, -Y, a+.55)]
        m.quad(*(p if side > 0 else p[::-1]), PALE)
    m.quad((-X, -Y, a), (X, -Y, a), (X, -Y, a+.55), (-X, -Y, a+.55), PALE)
    m.quad((-X, -13, b), (X, -13, b), (X, -Y, a), (-X, -Y, a), SOFFIT)
    m.box(0, 12.3, b, 2*X, 50.6, .3, SOFFIT, top=False)


def terrace_level(m):
    # Recessed club rooms at the garden deck.
    m.box(0, 4.6, DECK, 23.2, 60.8, BASE-.3-DECK, GLASS, top=False, bottom=False)
    for x in (-12.4, -4.2, 4.2, 12.4):
        m.box(x, -34.3, DECK, 1.25, 1.9, soffit(-34.3)-.3-DECK, CONCRETE, top=False, bottom=False)
    # Leaning concrete wall with slanted openings.
    foot, head, x = -28.4, -25.6, 11.5
    zt = soffit(head)-.3
    m.quad((-x, foot, DECK), (x, foot, DECK), (x, head, zt), (-x, head, zt), CONCRETE)
    for s in (-x, x):
        p = [(s, foot, DECK), (s, -20, DECK), (s, -20, BASE), (s, head, zt)]
        m.quad(*(p if s > 0 else p[::-1]), CONCRETE)
    if m.detail:
        for r in range(3):
            for i in range(9):
                u, v = -9.8+i*2.35+(r % 2)*.8, .24+r*.24
                w, t = .42, .11
                def at(du, dv):
                    q = v+dv
                    return u+du+dv*3.4, foot+(head-foot)*q-.07, DECK+(zt-DECK)*q
                m.quad(at(-w, -t), at(w, -t), at(w, t), at(-w, t), warm("4d4a44") if (i+r*4) % 7 == 0 else DARK)
        for y in range(-22, 34, 4):
            for x in (-11.68, 11.68):
                m.box(x, y, DECK, .16, .3, BASE-.3-DECK, FIN, top=False, bottom=False)
    for k, y in enumerate((-18, -6, 7, 19, 30)):
        for x in (-11.72, 11.72):
            p = [(x, y-2, DECK+.2), (x, y+2, DECK+.2), (x, y+2, DECK+2.9), (x, y-2, DECK+2.9)]
            m.quad(*(p if x > 0 else p[::-1]), window("5d6c70") if (k+(x > 0)) % 2 else GLASS)
    for x in (-8, 0, 8):
        m.light(x, -34, DECK+3.2, 7, "ffd49b")


def roof(m):
    """Open frame with penthouse wells and plant inside it."""
    ox, ix, oy, iy = 15.3, 10.7, 38.6, 34.6
    n = 37.1
    for a, b in ((-oy, .8), (.8, oy)):
        for s in (-1, 1):
            p = [(s*ix, a, brim(a)), (s*ox, a, brim(a)), (s*ox, b, brim(b)), (s*ix, b, brim(b))]
            m.quad(*(p if s > 0 else p[::-1]), PALE)
            p = [(s*ox, a, brim(a)-.55), (s*ox, b, brim(b)-.55), (s*ox, b, brim(b)), (s*ox, a, brim(a))]
            m.quad(*(p if s > 0 else p[::-1]), SLAB)
            p = [(s*WX, a, brim(a)-.55), (s*WX, b, brim(b)-.55), (s*ox, b, brim(b)-.55), (s*ox, a, brim(a)-.55)]
            m.quad(*(p if s > 0 else p[::-1]), SOFFIT)
            # Raised inner kerb, the high line of the survey.
            c, d = max(a, -36.6), min(b, 37.6)
            for u0, u1, h0, h1 in ((12.1, 12.1, 0, 1), (12.1, 10.7, 1, 1)):
                p = [(s*u0, c, brim(c)+h0), (s*u0, d, brim(d)+h0), (s*u1, d, brim(d)+h1), (s*u1, c, brim(c)+h1)]
                m.quad(*(p if s > 0 else p[::-1]), SLAB if h0 == 0 else PALE)
    for y, inner in ((-oy, -iy), (oy, n)):
        z0, z1 = brim(y), brim(inner)
        q = [(-ix, y, z0), (ix, y, z0), (ix, inner, z1), (-ix, inner, z1)]
        m.quad(*(q if y < 0 else q[::-1]), PALE)
        q = [(-ox, y, z0-.55), (ox, y, z0-.55), (ox, y, z0), (-ox, y, z0)]
        m.quad(*(q if y < 0 else q[::-1]), SLAB)
    m.box(0, -35.6, CREST, 24.2, 2, 1, PALE, bottom=False)
    # Three terrace levels follow the falling frame.
    for y0, y1, z, back in ((-iy, 18, 153.1, 0), (18, 27.6, 149.05, 153.1), (27.6, n, 145.3, 149.05)):
        z -= G
        m.quad((-ix, y0, z), (ix, y0, z), (ix, y1, z), (-ix, y1, z), ROOF)
        for s in (-1, 1):
            cuts = [y0, .8, y1] if y0 < .8 < y1 else [y0, y1]
            for a, b in zip(cuts, cuts[1:]):
                p = [(s*ix, a, z), (s*ix, a, brim(a)+1), (s*ix, b, brim(b)+1), (s*ix, b, z)]
                m.quad(*(p if s > 0 else p[::-1]), PALE)
        if back:
            m.quad((ix, y0, z), (-ix, y0, z), (-ix, y0, back-G+.5), (ix, y0, back-G+.5), GLASS)
    m.quad((ix, -iy, 153.1-G), (-ix, -iy, 153.1-G), (-ix, -iy, CREST+1), (ix, -iy, CREST+1), PALE)
    # Central beam rides with the frame. Low plant rooms stay below it.
    for a, b in ((-12.6, .8), (.8, n)):
        lo = 144-G
        p = [(-1, a), (2.3, a), (2.3, b), (-1, b)]
        h = [brim(a)+.35, brim(a)+.35, brim(b)+.35, brim(b)+.35]
        m.quad(*[(*q, z) for q, z in zip(p, h)], PALE)
        for x, sgn in ((2.3, 1), (-1, -1)):
            f = [(x, a, max(lo, brim(a)-3)), (x, b, max(lo, brim(b)-3)), (x, b, brim(b)+.35), (x, a, brim(a)+.35)]
            m.quad(*(f if sgn > 0 else f[::-1]), UNIT)
    m.quad((-1, -12.6, 153.1-G), (2.3, -12.6, 153.1-G), (2.3, -12.6, CREST+.35), (-1, -12.6, CREST+.35), UNIT)
    f = 153.1-G
    m.box(0, -26.1, f, 21.3, .7, 7, PALE, bottom=False)
    m.box(-4.2, -20.8, f, 12.8, 9.2, 4.6, UNIT, top=ROOF, bottom=False)
    m.box(7, -21.6, f, 5.2, 5.9, 7.3, PALE, top=ROOF, bottom=False)
    m.box(7, -12.6, f, 5.2, 5.8, 7.4, PALE, top=ROOF, bottom=False)
    m.box(-6.6, -14, f, 6.4, 2.6, 3, UNIT, bottom=False)
    m.box(-4.2, 7.4, f, 2.8, 8.4, 3, UNIT, bottom=False)
    m.box(7.6, 5.4, f, 3, 5.6, 3, UNIT, bottom=False)
    if m.detail:
        for x, y in ((-8.6, -8), (-8.6, -4.5), (-5.2, -8), (-5.2, -4.5), (5.2, -6), (8.4, -6), (5.2, -2.4), (8.4, -2.4)):
            m.box(x, y, f, 2.2, 2.2, 1.7, UNIT, bottom=False)
            m.column(x, y, f+1.7, .8, .18, DARK, 8)
        for x in (-5.8, 6):
            m.box(x, 16.6, f, 7.4, 1.4, .7, GREEN, bottom=False)
            m.quad((x-2.8, 19.6, f-3.95), (x+2.8, 19.6, f-3.95), (x+2.8, 23, f-3.95), (x-2.8, 23, f-3.95), POOL)
            m.quad((x-2.8, 30, 143.55), (x+2.8, 30, 143.55), (x+2.8, 33.4, 143.55), (x-2.8, 33.4, 143.55), POOL)
        for y in (-32, -29):
            m.box(-5.4, y, f, 4.4, 1.1, .6, GREEN, bottom=False)
            m.box(5.4, y, f, 4.4, 1.1, .6, GREEN, bottom=False)


def garage(m):
    """Folded grey base. Silver boards face the south street and the paseo."""
    m.prism(POD, 0, DECK, PANEL, cap=PAVE)
    walls = m.walls(POD)
    west_south, step, east_south, east, north, _, north_west, west = walls
    # Dark shopfront recesses at the pavement, with small irregular light.
    for wall, margin in ((west_south, .8), (east_south, .8), (north_west, .8), (north, .8), (east, 5)):
        s = wall.length
        wall.panel(s/2, .1, s-2*margin, 5.1, DARK, .06)
        n = max(3, round((s-2*margin)/4.7))
        for i in range(n):
            u = margin+(s-2*margin)*(i+.5)/n
            on = (i*7+int(s)) % 5 < 2 and wall is not east
            if on or m.detail:
                wall.panel(u, .45, (s-2*margin)/n-.6, 3.9, warm("69665d") if on else GLASS, .13)
        if m.detail:
            wall.box(s/2, 5.15, s-.4, .7, .35, FIN, .3)
    # Open garage levels behind staggered horizontal boards.
    for w, wall in enumerate((west_south, east_south)):
        s = wall.length
        wall.panel(s/2, 7, s-1, 23.6, DARK, .08)
        for r in range(8):
            z = 6.6+r*3.05
            shift = (0, 1.8, .6, 2.6)[(r+w) % 4]
            length = s-shift-(1.2 if r % 3 else 3.4)
            a = s-length/2-.1 if (r+w) % 2 else length/2+.1
            tint = SILVER[(r+w) % 4]
            if not m.detail:
                wall.panel(a, z, length, 1.85, tint, .44)
                continue
            wall.box(a, z, length, .32, 1.85, tint, .28, top=SILVER[2])
            for q in (.62, 1.24):
                wall.panel(a, z+q, length, .1, FIN, .53)
        if m.detail:
            for i in range(1, 6):
                wall.box(s*i/6, 6.6, .42, .16, 24, FIN, .12, top=False)
    # The metro side is nearly blank, broken by vertical returns.
    s = east.length
    for i, u in enumerate((s*.02, s*.235, s*.48, s*.735, s*.98)):
        east.box(u, 5.4, .55, .24, DECK-5.4, FIN, .12, top=False)
    for u, z in ((8, 11), (18, 9.5), (50, 11)):
        east.panel(u, z, 4.2, 2.6, DARK, .08)
    if m.detail:
        for z in range(9, 32, 4):
            east.panel(s/2, z, s-.8, .12, FIN, .14)
    # North front over the covered arrival court.
    s = north.length
    north.panel(s*.6, .12, 12.4, 5.6, warm("766b5d"), .2)
    north.box(s*.6, 5.65, 14.6, 1.7, .5, SILVER[2], .85)
    for u in (-6.6, -2.3, 2.3, 6.6):
        north.box(s*.6+u, 0, .85, .7, 5.65, WOOD, .5, top=False)
    m.light(*north.xy(s*.6, 1.4), 3.6, 7, "ffcf94")
    for wall in (north, north_west):
        s = wall.length
        for r, (z, h) in enumerate(((7.4, 3.6), (11.5, 5.2), (17.2, 3.4), (21.1, 6), (27.6, 4))):
            wall.box(s/2, z, s-(1, 3.2, .6, 2.4, 1.2)[r], .3, h, SILVER[(r*3+1) % 4], .2, top=SILVER[2])
            if m.detail:
                for q in range(1, int(h/.9)):
                    wall.panel(s/2, z+q*.9, s-3.2, .11, FIN, .46)
    west.panel(west.length/2, 7, west.length-2, 23, SILVER[1], .06)
    if m.detail:
        for r in range(1, 9):
            west.panel(west.length/2, 7+r*2.5, west.length-2, .13, FIN, .17)
        for a, b in zip(POD, POD[1:]+POD[:1]):
            wall = m.wall(a, b)
            wall.panel(wall.length/2, DECK, wall.length, 1.15, RAIL, -.18)


def wing(m):
    """Low retail wing. Folded silver boards float over dark shop windows."""
    high, low = 38.0-G, 33.15-G
    m.prism(WING, 0, low, PANEL, cap=False)
    m.quad((-63.7, -20.4, low), (-57.2, -20.4, low), (-57.2, 39.4, low), (-63.7, 39.4, low), ROOF)
    top = [(-77.3, -44.1), (-57.2, -43.8), (-57.2, -20.4), (-63.7, -20.4), (-63.7, 39.5), (-64.6, 40.5), (-77.3, 40.7)]
    m.prism(top, low, high, PANEL, cap=ROOF)
    south, _, north_low, _, north, west = m.walls(WING)
    for w, (wall, roofline) in enumerate(((south, high), (north, high), (west, high), (north_low, low))):
        s = wall.length
        wall.panel(s/2, .1, s-.8, 5.4, DARK, .06)
        n = max(1, round(s/5.4))
        for i in range(n):
            on = (i*5+w*3) % 7 < 2
            if on or m.detail:
                wall.panel(.4+(s-.8)*(i+.5)/n, .45, (s-.8)/n-.6, 4.2, warm("69665d") if on else GLASS, .13)
        z = 6.4
        for r, h in enumerate((4.6, 3.3, 6.1, 2.8, 5.4, 3.7, 4)):
            h = min(h, roofline-z-.15)
            if h < .8:
                break
            cut = (0, 4.2, 1.3, 6.5, 0, 2.7, 0)[r]*min(1, s/40)
            u = s/2+(cut/2 if (r+w) % 2 else -cut/2)
            wall.box(u, z, s-cut, .4, h, SILVER[(r*3+w) % 4], (.2, .42, .26, .5, .3, .44, .24)[r], top=SILVER[2])
            if m.detail:
                for q in range(1, int(h/1.5)):
                    wall.panel(u, z+q*1.5, s-cut, .15, FIN, .8)
            z += h+.12
    # Planted roof, plant screen and stair head.
    for x, y, d in ((-73, 25, 25), (-73, -4, 26), (-67.2, 14, 40)):
        m.box(x, y, high, 4.8 if x < -70 else 3.6, d, .35, GREEN, bottom=False)
    m.box(-60.1, 18.2, low, 4.6, 4.4, 7.4, UNIT, top=ROOF, bottom=False)
    m.box(-63, -29.1, high, 11, 8, .5, DARK, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(-67.7+i*1.35, -29.1, high+.5, .3, 8, .5, PALE, bottom=False)


def garden(m):
    z = DECK
    m.box(-22.5, -38.1, z, 15.6, 5.2, .22, PALE, bottom=False)
    m.quad((-29.8, -40.2, z+.27), (-15.2, -40.2, z+.27), (-15.2, -36, z+.27), (-29.8, -36, z+.27), POOL)
    m.quad((-11.5, -41.6, z+.12), (11.5, -41.6, z+.12), (11.5, -39.3, z+.12), (-11.5, -39.3, z+.12), POOL)
    for x in (18.2, 21.8):
        m.quad(*[(*p, z+.12) for p in rectangle(x, -38.2, 2.6, 4.2)], POOL)
    for x, y, w, d in ((-23.4, 27, 11, 20), (-23.6, -1, 10.5, 13), (-22.4, -23.5, 13, 16.5),
                       (20.8, 26, 5.6, 25), (21, -9.5, 5.6, 34)):
        m.box(x, y, z, w, d, .55, GREEN, bottom=False)
    trees = [(-26, 33, 7), (-20.5, 34.5, 6), (-19, 27, 8), (-25.5, 22, 7), (-20, 20, 7),
             (-26.5, 3, 8), (-21.5, 1.5, 8), (-26, -5, 7), (-19.8, -4.6, 9.5),
             (-20.2, -17.5, 12), (-25.8, -19, 10), (-28, -25.5, 12.5), (-23, -28.5, 13), (-18.6, -26, 10.5),
             (20, 34, 7), (21.7, 26.5, 7), (20.4, 18, 7), (21.8, 3, 9), (20, -3, 12), (21.6, -9, 13),
             (20.4, -15, 12.5), (21.8, -21, 10), (19.8, -25, 7)]
    for x, y, h in trees:
        m.tree(x, y, z+.5, h, "palm" if h > 7.5 else "")
    if m.detail:
        for i in range(7):
            m.box(-28.8+i*2.2, -34.2, z, .75, 1.9, .42, PALE, bottom=False)
        for x, y in ((-22, 11), (-22, 14.4), (18, 7.5)):
            m.box(x, y, z, 2.8, 1.3, .8, UNIT, bottom=False)
        for x, y in ((-16.6, 8), (-16.6, -11), (17, 12), (17, -30)):
            m.light(x, y, z+1.4, 4.2, "ffd59c")


def build(m):
    garage(m)
    wing(m)
    garden(m)
    terrace_level(m)
    core(m)
    for side in (Side(m, "long", 1, EAST, 1), Side(m, "long", -1, WEST, 2),
                 Side(m, "end", -1, SOUTH, 3), Side(m, "end", 1, NORTH, 4)):
        balconies(m, side)
        bays(m, side)
    roof(m)
