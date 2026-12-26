"""Marina Bay Sands hotel. Three splayed towers under one curved roof garden.

Local +X runs south along the row, +Y faces the gardens, -Y faces Bayfront
Avenue. Most forms are laid out as (s, v): metres along and across the arc.
"""
from math import cos, sin, sqrt, tau
from art import (ashlar, curtain, glass, lit, metal, warm,
                 washed, water)

R = 600                                   # estimated radius of the row
LENGTH, WIDTH, OVERHANG = 340, 38, 66.5   # published SkyPark dimensions
TOWER, STEP = 62, 102
NORTH = -STEP-TOWER/2-OVERHANG
SOUTH = NORTH+LENGTH
EAVES, DECK, TOP = 180, 194, 206.9
LOBBY = 14
FLOORS = 52
PITCH = (EAVES-LOBBY)/FLOORS
# Centre along the arc, reach of the garden-side leg at the ground.
TOWERS = ((STEP, 32), (0, 24), (-STEP, 15))


def arc(s, v=0):
    a = s/R
    return ((R+v)*sin(a), (R+v)*cos(a)-R)


def strip(s0, s1, v0, v1, n=8):
    """A counterclockwise ring that follows the arc."""
    ss = [s0+(s1-s0)*i/n for i in range(n+1)]
    return [arc(s, v0) for s in ss]+[arc(s, v1) for s in reversed(ss)]


def base(margin=0):
    """Ground outline. The atrium narrows from the south tower to the north."""
    half = STEP+TOWER/2+margin
    east = [(half, 46), (71, 46), (31, 38), (-31, 38), (-71, 29), (-half, 29)]
    ss = [-half+2*half*i/10 for i in range(11)]
    return [arc(s, -18.5-margin) for s in ss]+[arc(s, v+margin) for s, v in east]


PLACE = dict(name="Marina Bay Sands Hotel and SkyPark", at=[103.8606054, 1.2833775], angle=244.7,
             group="attraction", view=[-16, 0, 96, 16.55, 63, 160], detail=150,
             replace=[base()], lot=dict(ground=base(.4), surface="plaza"))

WHITE = ashlar("e6e4dd")
SHADE = ashlar("c4c4bf")
BAY = glass("6a8496")
GARDEN = glass("6d7a7c")
ROOM = warm("6a8496")
BALCONY = warm("6d7a7c")
MULLION = metal("a7b4ba")
SLAB = ashlar("dcdad2")
DARK = glass("29353d")
LOUVER = metal("47525a")
HULL = metal("cfd3d3")
KEEL = metal("aeb5b8")
RIM = washed("efede6")
# Plain tints: the map treats flat paving as ground and fades it off the lot.
STONE = "c9c2b4"
TIMBER = "a98765"
POOL = water("4fb4cd")
ROOF = metal("dcdedb")
UMBRELLA = "a93546"
HEDGE = "4d7347"
LAMP = lit("ffd69a")


class Tower:
    def __init__(self, m, s, reach):
        self.m, self.s, self.reach = m, s, reach
        self.o, self.a = arc(s), -s/R
        self.zs = ([0, LOBBY, 25, 36, 48, 60, 74, 90, 108, 130, EAVES] if m.detail else
                   [0, LOBBY, 36, 60, 90, 130, EAVES])

    def pt(self, x, y, z):
        c, n = cos(self.a), sin(self.a)
        return (self.o[0]+x*c-y*n, self.o[1]+x*n+y*c, z)

    def bend(self, z):
        """Share of the splay left at z. Straight between floors in `zs`, so
        rooms and balconies sit on the same facets as the wall."""
        a, b = next((a, b) for a, b in zip(self.zs, self.zs[1:]) if z <= b)
        qa, qb = (max(0, 1-t/130)**2 for t in (a, b))
        return qa+(qb-qa)*(z-a)/(b-a)

    def west(self, z): return -13-5*self.bend(z)

    def east(self, z): return 13+self.reach*self.bend(z)

    def face(self, side, x0, x1, z0, z1, tint, out=0.):
        """A sheet on a broad facade. Side -1 is the bay, 1 the gardens."""
        edge = self.west if side < 0 else self.east
        a, b = edge(z0)+side*out, edge(z1)+side*out
        q = [self.pt(x0, a, z0), self.pt(x1, a, z0), self.pt(x1, b, z1), self.pt(x0, b, z1)]
        self.m.quad(*(q if side < 0 else q[::-1]), tint)

    def end(self, side, y0, y1, y2, y3, z0, z1, x, tint):
        """Upright sheet across the tower. y0-y1 at the foot, y3-y2 on top."""
        q = [self.pt(side*x, y0, z0), self.pt(side*x, y1, z0),
             self.pt(side*x, y2, z1), self.pt(side*x, y3, z1)]
        self.m.quad(*(q if side > 0 else q[::-1]), tint)

    def build(self):
        m, h = self.m, TOWER/2
        zs = self.zs
        for z0, z1 in zip(zs, zs[1:]):
            w0, w1, e0, e1 = self.west(z0), self.west(z1), self.east(z0), self.east(z1)
            foot = z0 < LOBBY
            # Two thin slabs with pale end walls and a dark slot between them.
            if foot:
                self.face(-1, -h, h, z0, z1, DARK, -3)
            else:
                self.face(-1, -h, h, z0, z1, BAY)
            self.face(1, -h, h, z0, z1, GARDEN)
            for side in (-1, 1):
                inset = 3 if foot else 0
                self.end(side, w0+inset, w0+12, w1+12, w1+inset, z0, z1, h, WHITE)
                self.end(side, e0-12, e0, e1, e1-12, z0, z1, h, WHITE)
                self.end(side, w0+12, e0-12, e1-12, w1+12, z0, z1, h-2.6, DARK)
                # Returns beside the slot.
                for y0, y1, flip in ((w0+12, w1+12, side < 0), (e0-12, e1-12, side > 0)):
                    q = [self.pt(side*(h-2.6), y0, z0), self.pt(side*h, y0, z0),
                         self.pt(side*h, y1, z1), self.pt(side*(h-2.6), y1, z1)]
                    m.quad(*(q if flip else q[::-1]), SHADE)
        w = self.west(LOBBY)
        m.quad(*[self.pt(x, y, LOBBY) for x, y in ((-h, w), (-h, w+3), (h, w+3), (h, w))], SHADE)
        m.quad(*[self.pt(x, y, EAVES) for x, y in ((-h, -13), (h, -13), (h, 13), (-h, 13))], SHADE)
        # Fins carry the avenue facade down to the pavement.
        for i in range(9 if m.detail else 5):
            x = -h+1+(TOWER-2)*i/(8 if m.detail else 4)
            px, py, _ = self.pt(x, w+.6, 0)
            m.box(px, py, 0, 1.3, 1.6, LOBBY, WHITE, self.a, top=False, bottom=False)
            self.face(1, x-.65, x+.65, 0, LOBBY, WHITE, .3)
        # Plant level louvers, visible as short dark dashes from the bay.
        for x in (-22, -7, 8, 23):
            self.face(-1, x-5, x+5, 47.2, 49.2, LOUVER, .3)
        self.rooms(h)
        if m.detail:
            self.rhythm(zs, h)

    def rooms(self, h):
        """The same scattered occupied rooms at both levels of detail."""
        seed = round(self.s)//STEP+2
        for side, tint in ((-1, ROOM), (1, BALCONY)):
            for f in range(1, FLOORS-1):
                for b in range(14):
                    key = (f*7919+b*104729+seed*15485863+(side+1)*32452843) % 100003
                    if side < 0 and f in (10, 11):      # behind the louvers
                        continue
                    if key*48271 % 65537 % 100 < 11:
                        x, z = -h+TOWER*(b+.5)/14, LOBBY+f*PITCH
                        self.face(side, x-1.75, x+1.75, z+.55, z+2.65, tint, .1)

    def rhythm(self, zs, h):
        for i in range(1, FLOORS):
            z = LOBBY+i*PITCH
            self.face(1, -h, h, z-.42, z+.42, SLAB, .32)
            if i%2 == 0:
                self.face(-1, -h, h, z-.17, z+.17, MULLION, .14)
        for z0, z1 in zip(zs[1:], zs[2:]):
            for i in range(1, 14):
                x = -h+TOWER*i/14
                self.face(1, x-.3, x+.3, z0, z1, SLAB, .42)
                if i%2:
                    self.face(-1, x-.16, x+.16, z0, z1, MULLION, .2)


def half_width(s):
    """Long rounded prow at the north, blunt stern at the south."""
    if s < -128:
        u = min(1, (-128-s)/(-128-NORTH))
        return 1.5+(WIDTH/2-1.5)*max(0, 1-u**2.4)**.62
    if s > SOUTH-22:
        u = min(1, (s-SOUTH+22)/22)
        return 9+(WIDTH/2-9)*sqrt(max(0, 1-u**2.6))
    return WIDTH/2


def keel(s):
    if s < -118:
        return 182+8.6*((-118-s)/(-118-NORTH))**1.7
    if s > SOUTH-26:
        return 182+6*((s-SOUTH+26)/26)**2
    return 182


def stations(m):
    if m.detail:
        return ([NORTH, NORTH+1.2, NORTH+4, NORTH+9, NORTH+17, NORTH+28, NORTH+42, NORTH+57, -128]
                + [-128+(SOUTH-22+128)*i/10 for i in range(1, 11)]
                + [SOUTH-14, SOUTH-8, SOUTH-3.5, SOUTH-1, SOUTH])
    return ([NORTH, NORTH+2, NORTH+9, NORTH+25, NORTH+48, -128]
            + [-128+(SOUTH-22+128)*i/5 for i in range(1, 6)] + [SOUTH-10, SOUTH-3, SOUTH])


def skypark(m):
    ss = stations(m)

    def ring(s):
        w, k = half_width(s), keel(s)
        side = [(1, DECK+1.1), (1, DECK-1.7), (.84, k+(DECK-1.7-k)*.38), (.45, k)]
        return [(*arc(s, -f*w), z) for f, z in side]+[(*arc(s, f*w), z) for f, z in side[::-1]]

    rings = [ring(s) for s in ss]
    tints = [RIM, HULL, KEEL, KEEL, KEEL, HULL, RIM]
    for a, b in zip(rings, rings[1:]):
        for i, tint in enumerate(tints):
            m.quad(a[i], a[i+1], b[i+1], b[i], tint)
    for r, flip in ((rings[0], False), (rings[-1], True)):
        for i in range(1, 7):
            t = (r[0], r[i], r[i+1])
            m.tri(*(t[::-1] if not flip else t), HULL)
    # Deck. Timber on the public lookout, stone on the hotel garden.
    for s, t in zip(ss, ss[1:]):
        w, u = half_width(s)-.35, half_width(t)-.35
        m.quad((*arc(s, -w), DECK), (*arc(t, -u), DECK), (*arc(t, u), DECK), (*arc(s, w), DECK),
               TIMBER if t <= -127.9 else STONE)
        for side, a, b in ((-1, w, u), (1, w, u)):      # inside of the parapet
            q = [(*arc(s, side*a), DECK), (*arc(t, side*b), DECK),
                 (*arc(t, side*b), DECK+1.1), (*arc(s, side*a), DECK+1.1)]
            m.quad(*(q if side > 0 else q[::-1]), RIM)
    # Three joined basins along the bay edge, 146 m in all.
    for a, b in ((-61, -13), (-12, 36), (37, 85)):
        m.prism(strip(a, b, -18.5, -10.5, 4 if m.detail else 2), DECK, DECK+.75, RIM, POOL)


def drum(s, v, rs, rv, n):
    return [arc(s+rs*cos(tau*i/n), v+rv*sin(tau*i/n)) for i in range(n)]


def roofscape(m):
    n = 24 if m.detail else 12
    # North restaurant under an oval canopy, with the lift house above it.
    m.prism(drum(-113, 1, 23, 11.5, n), DECK, DECK+4.4, curtain("8a8375"), cap=False)
    m.prism(drum(-113, 1, 26, 14, n), DECK+4.4, DECK+5.3, ROOF, bottom=True)
    # South restaurants and club.
    m.prism(strip(72, 122, -7, 12, 2), DECK, DECK+4.4, curtain("8a8375"), cap=False)
    m.prism(strip(70, 124, -9, 14, 2), DECK+4.4, DECK+5.2, ROOF, bottom=True)
    # Pool bar over the middle tower.
    m.prism(strip(-12, 12, 6, 14, 1), DECK, DECK+3.6, WHITE, ROOF)
    for s in (-108, 98):
        x, y = arc(s, 1)
        m.box(x, y, DECK+5.2, 21, 14, 6.4, WHITE, -s/R, ROOF, bottom=False)
        for d in (-6, 0, 6):
            px, py = arc(s+d, 1)
            m.box(px, py, DECK+11.6, 3.6, 5, TOP-DECK-11.6 if d == 0 else .8, LOUVER, -s/R, bottom=False)
    # Terrace umbrellas, then the slender ringed mast on the lookout.
    for i in range(12 if m.detail else 5):
        a = tau*(.27+.46*i/(11 if m.detail else 4))
        x, y = arc(-116+29*cos(a), 1+14.4*sin(a))
        m.box(x, y, DECK+2.6, 3.3, 3.3, .3, UMBRELLA, a)
    x, y = arc(-163)
    m.beam((x, y, DECK), (x, y, DECK+8.4), .22, ROOF, 5 if m.detail else 3)
    k = 12 if m.detail else 6
    hoop = [(x+2.2*cos(tau*i/k), y+2.2*sin(tau*i/k), DECK+8.4) for i in range(k)]
    m.rail(hoop, .2, LAMP, 4 if m.detail else 3, True)
    # Planting between the pavilions. Palms line the pools.
    for i in range(18):
        m.tree(*arc(-60+8.4*i, -7.6), DECK, 6.6+i*7%4*.5, "palm")
    for i in range(22):
        s = -78+6.9*i
        if abs(s) > 15:
            m.tree(*arc(s, 9+i*5%7), DECK, 5.2+i*3%5*.6)
    for a, b in ((-82, -16), (16, 66)):
        m.prism(strip(a, b, 15.2, 17.8, 4 if m.detail else 2), DECK, DECK+1.5, HEDGE)
    for s in (-185, -150, -80, -40, 0, 40, 80, 125):
        m.light(*arc(s, 3), DECK+1.4, 13, "ffc98a")
    if m.detail:
        for s in range(-190, 136, 13):              # rail posts double as path lamps
            for side in (-1, 1):
                if side > 0 or s < -66 or s > 90:
                    x, y = arc(s, side*(half_width(s)-1))
                    m.box(x, y, DECK, .22, .22, 1.7, LAMP, bottom=False)
        for i in range(26):
            s = -59+5.6*i
            x, y = arc(s, -9.4)
            m.box(x, y, DECK+.2, .8, 1.9, .35, WHITE, -s/R, bottom=False)


def supports(m):
    """Splayed steel legs in the shadow gap below the hull."""
    for s, _ in TOWERS:
        m.prism(strip(s-25, s+25, -9, 9, 1), EAVES, 182.4, LOUVER, cap=False)
        for d in ((-28, -10, 10, 28) if m.detail else (-28, 28)):
            for v in (-9, 9):
                m.beam((*arc(s+d, v), EAVES), (*arc(s+d*1.06, v*1.35), 185.6), .6, WHITE, 4)


def atrium(m):
    """Glazed hall that joins the three feet along the internal street."""
    for a, b, east in ((31, 71, 34), (-71, -31, 26)):
        ring = strip(a, b, -11, east, 3 if m.detail else 1)
        m.prism(ring, 0, 21, curtain("7c8a8d"), cap=False)
        m.prism(strip(a, b, -13, east+2, 3 if m.detail else 1), 21, 22.4, WHITE, ROOF, bottom=True)
        if m.detail:
            for i in range(1, 9):
                s = a+(b-a)*i/9
                for v in (-11.4, east+.4):
                    m.box(*arc(s, v), 0, .5, .8, 21, WHITE, -s/R, top=False, bottom=False)
        m.light(*arc((a+b)/2, -14), 5, 17, "ffd39a")
    for s, _ in TOWERS:
        m.light(*arc(s, -17), 4, 16, "ffd39a")


def build(m):
    for s, reach in TOWERS:
        Tower(m, s, reach).build()
    supports(m)
    skypark(m)
    roofscape(m)
    atrium(m)
