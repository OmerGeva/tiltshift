"""L Tower, 8 The Esplanade, Toronto. A curved north face meets a skewed south wall."""
from math import hypot
import mapbox_earcut as earcut
import numpy as np
from art import glass, metal, warm


# City plan, turned so that the straight north edge follows +X.
SW, SE, NE, NW = (-14.6, -16.64), (14.38, -9.64), (14.35, 16.64), (-14.35, 16.64)
CUT_W, CUT_S = (-14.55, -9.14), (-8.93, -15.27)

PLACE = dict(name="L Tower", at=[-79.37628978, 43.64613604], angle=18.42, group="attraction",
             view=[0, 0, 98, 17.3, 58, 48], detail=60,
             # The mask runs 1.5 m past the overhang to clear the map's own copy of the north face.
             replace=[[CUT_S, SE, (14.35, 23.1), (-14.35, 23.1), CUT_W]],
             lot=dict(ground=[(-15.7, -9.6), (-9.4, -16.6), (15.5, -10.5), (15.5, 24.1), (-15.5, 24.1)],
                      surface="plaza"))

PEAK = 204.7                      # west end of the ridge
LOBBY, FLOOR = 6.0, 3.4
CUT = 26.0                        # apex of the cut corner at the base
BULGE = 5                         # overhang of the north face above its base line
BEND, STRAIGHT, LEAN = 97, 186, .606
SHORT = NE[1] - SE[1]          # plan depth of the east wall
DEEP = NW[1] - SW[1]

GLASS = glass("5b8590")
NORTH = glass("527f92")
BASE = glass("345563")
PANE = glass("7da3a9")
DEEP_PANE = glass("456b78")
BAND = metal("7a9fa8")
MULLION = metal("7399a2")
FROST = metal("bdd3d2")
STRIP = metal("cbdcdd")
VOID = glass("17262e")
LOUVRE = metal("26353c")
EDGE = metal("9dbbc7")
ROOM = warm("8e9c98")
WHITE = metal("e6e9e6")


def setback(z):
    """Distance south of the base line. Negative where the face swells outward."""
    if z < BEND:
        return BULGE*((1-z/BEND)**2-1)
    k = LEAN/(STRAIGHT-BEND)/2
    if z < STRAIGHT:
        return k*(z-BEND)**2-BULGE
    end = k*(STRAIGHT-BEND)**2-BULGE
    return end+(DEEP-end)*(z-STRAIGHT)/(PEAK-STRAIGHT)


def height(d):
    """Upper level at which the north face reaches this setback."""
    lo, hi = BEND, PEAK
    for _ in range(40):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if setback(mid) < d else (lo, mid)
    return lo


def underside(d):
    """Lower end of a mullion on the part of a side wall that overhangs."""
    return LOBBY if d >= 0 else max(LOBBY, BEND*(1-(1+d/BULGE)**.5))


TIP = height(SHORT)
KNOTS = [0, LOBBY] + [LOBBY+FLOOR*i for i in range(3, 55, 3)] + [TIP, PEAK]


def bent(z):
    """Setback on the drawn facets, so that details sit on the glass."""
    for a, b in zip(KNOTS, KNOTS[1:]):
        if z <= b:
            return setback(a)+(setback(b)-setback(a))*(z-a)/(b-a)
    return DEEP


def north(s, z, out=0):
    """Curved face, S in metres from its east edge. OUT follows its normal."""
    run = (bent(min(z+.5, PEAK))-bent(max(z-.5, 0)))/(min(z+.5, PEAK)-max(z-.5, 0))
    n = hypot(1, run)
    return (NE[0]-s, NE[1]-bent(z)+out/n, z+out*run/n)


def north_span(z):
    d = bent(z)
    west = NE[0]-NW[0]+(NW[0]-SW[0])*d/DEEP
    return max(0, west*(d-SHORT)/(DEEP-SHORT)), west


def sheet(m, side, ring, tint):
    ends = np.array([len(ring)], dtype=np.uint32)
    for t in earcut.triangulate_float64(np.array(ring, dtype=np.float64), ends).reshape(-1, 3):
        m.tri(*[side.pt(*ring[i]) for i in t], tint)


def noise(*v):
    n = 17
    for k in v:
        n = (n*131+int(k)*77+29) % 100003
    return (n*7919 % 100003)/100003


class Side:
    """One flat wall with a limit at each end for every height."""
    def __init__(self, m, a, b, kind):
        self.wall, self.kind = m.wall(a, b), kind
        self.length = self.wall.length

    def span(self, z):
        cut = max(0, 1-z/CUT)
        if self.kind == "west":
            return bent(z), self.length-7.5*cut
        if self.kind == "east":
            return 0, self.length-bent(z)
        east = self.length if z <= TIP else self.length*(PEAK-z)/(PEAK-TIP)
        return 5.83*cut, east

    def fits(self, s, w, z, h):
        spans = self.span(z), self.span(z+h)
        return all(a+.3 <= s-w/2 and s+w/2 <= b-.3 for a, b in spans)

    def put(self, s, z, w, h, tint, out):
        if self.fits(s, w, z, h):
            self.wall.panel(s, z, w, h, tint, out)

    def band(self, z, h, tint, out):
        (a, b), (c, d) = self.span(z), self.span(z+h)
        p = self.wall.pt
        self.wall.model.quad(p(a, z, out), p(b, z, out), p(d, z+h, out), p(c, z+h, out), tint)


def shell(m, west, south, east):
    sheet(m, west.wall, [(west.length-7.5, 0), (west.length, CUT), (west.length, PEAK)] +
          [(setback(z), z) for z in KNOTS[-2::-1]], GLASS)
    sheet(m, south.wall, [(5.83, 0), (south.length, 0), (south.length, TIP), (0, PEAK), (0, CUT)], GLASS)
    sheet(m, east.wall, [(0, 0)] + [(east.length-setback(z), z) for z in KNOTS[:-1]], GLASS)
    for a, b in zip(KNOTS, KNOTS[1:]):
        (p, q), (r, s) = north_span(a), north_span(b)
        m.quad(north(p, a), north(q, a), north(s, b), north(r, b), NORTH)
    m.tri((*CUT_W, 0), (*CUT_S, 0), (*SW, CUT), BASE)


def balconies(m, side, columns, top, seed):
    """Alternating recesses and frosted guards. Runs step sideways up the wall."""
    for c, s in enumerate(columns):
        first = 2+c % 3
        while first < top:
            last = min(top, first+7+int(noise(seed, c, first)*7))
            shift = (-1.15, 0, 1.15)[int(noise(seed, first, c, 5)*3)]
            if not m.detail:
                z = LOBBY+first*FLOOR
                side.put(s+shift-.68, z, 1.25, (last-first)*FLOOR-.4, VOID, .12)
            for f in range(first, last):
                z = LOBBY+f*FLOOR
                if m.detail:
                    side.put(s+shift-.68, z+.36, 1.3, 2.8, VOID, .12)
                    side.put(s+shift+.68, z+.36, 1.3, 2.8, FROST, .12)
                elif (f-first) % 2 == 0:
                    side.put(s+shift+.68, z+.36, 1.3, 3.4, FROST, .12)
            first = last


def rooms(side, columns, top, seed):
    """The same occupied rooms at both scales, between balcony columns."""
    for c, s in enumerate(columns):
        for f in range(1, top):
            if noise(seed, f, c, 3) < .15:
                side.put(s, LOBBY+f*FLOOR+.55, 1.55, 2.2, ROOM, .16)


def north_strip(m, s, w, low, high, tint, out):
    levels = [low]+[z for z in KNOTS if low+.05 < z < high-.05]+[high]
    for a, b in zip(levels, levels[1:]):
        m.quad(north(s-w/2, a, out), north(s+w/2, a, out),
               north(s+w/2, b, out), north(s-w/2, b, out), tint)


def north_face(m):
    # Pale vertical strips. Their staggered ends give this face its rhythm.
    for s, low, high in ((3.1, 20, 74), (3.1, 98, 176), (6.6, 60, 118), (9.9, 30, 90),
                         (9.9, 112, 171), (13.4, 78, 142), (16.8, 16, 62), (16.8, 104, 180),
                         (20.2, 52, 126), (20.2, 150, 186), (24.6, 24, 84), (24.6, 122, 178)):
        north_strip(m, s, .95, low, high, STRIP, .16)
    for f in range(1, 53):
        z = LOBBY+f*FLOOR
        for c, s in enumerate((1.35, 4.85, 8.25, 11.65, 15.1, 18.5, 22.4, 26.5)):
            if noise(71, f, c, 9) < .11:
                north_strip(m, s, 1.55, z+.55, z+2.75, ROOM, .16)
    if m.detail:
        for f in range(56):
            z = LOBBY+f*FLOOR
            if z+.3 > PEAK-6:
                break
            (a, b), (c, d) = north_span(z), north_span(z+.3)
            m.quad(north(a, z, .06), north(b, z, .06), north(d, z+.3, .06), north(c, z+.3, .06), BAND)
        for i in range(1, 17):
            s = 28.7*i/17
            north_strip(m, s, .11, LOBBY, height(SHORT+(DEEP-SHORT)*s/28.95)-1, MULLION, .1)


def crown(m, south):
    """Dark slot behind the ridge with the pale roof-access gantry."""
    def at(s, back, up=0):
        x, y = south.wall.xy(s, -back)
        z = height(NE[1]-y)
        return north(NE[0]-x, z, up)
    n = 6 if m.detail else 3
    for i in range(n):
        a, b = 2+24.5*i/n, 2+24.5*(i+1)/n
        m.quad(at(b, 3.5, .14), at(a, 3.5, .14), at(a, 1, .14), at(b, 1, .14), LOUVRE)
    sides = 5 if m.detail else 3
    m.beam(at(13, 2.1, .6), at(25.6, 2.1, .6), .58, WHITE, sides)
    m.beam(at(6.2, 1.5, .5), at(9, 3.4, .5), .26, WHITE, sides)
    if m.detail:
        for s in (14, 18, 22, 25):
            m.beam(at(s, 1.2, .3), at(s, 3.3, .3), .15, EDGE, 4)
    # Pale metal corners, following the full outline.
    n = 4 if m.detail else 3
    m.beam((*SW, CUT), (*SW, PEAK), .26, EDGE, n)
    m.beam((*SE, 0), (*SE, TIP), .26, EDGE, n)
    m.beam((*SW, PEAK), (*SE, TIP), .3, EDGE, n)
    m.beam((*CUT_W, 0), (*SW, CUT), .22, EDGE, n)
    m.beam((*CUT_S, 0), (*SW, CUT), .22, EDGE, n)
    for east in (True, False):
        path = [north(north_span(z)[0 if east else 1], z) for z in (KNOTS[:-1] if east else KNOTS)]
        m.rail(path, .26, EDGE, n)


def street(m, west, south, east):
    for side in (west, south, east):
        side.band(.3, 4.9, BASE, .06)
        side.band(5.2, .75, EDGE, .1)
        if m.detail:
            for i in range(1, 12):
                side.put(side.length*i/12, .3, .16, 4.9, EDGE, .1)
    # Occupied lobby bays and the glazed entrance in the cut corner.
    for s in (12.4, 14.8, 19.6):
        south.put(s, .6, 1.9, 3.5, ROOM, .13)
    corner = m.wall(CUT_W, CUT_S)
    def lean(s, z, out):
        t = z/CUT
        x, y = corner.xy(s, out)
        return (x+(SW[0]-x)*t, y+(SW[1]-y)*t, z)
    m.quad(lean(2.4, .2, .14), lean(5.9, .2, .14), lean(5.9, 4, .14), lean(2.4, 4, .14), ROOM)
    if m.detail:
        for f in range(1, 7):
            z = f*FLOOR
            m.quad(lean(0, z, .1), lean(corner.length, z, .1),
                   lean(corner.length, z+.25, .1), lean(0, z+.25, .1), BAND)
    south.wall.box(18.2, 4.55, 17, 1.9, .22, DEEP_PANE, .95)
    m.light(*south.wall.xy(18, 1.4), 3.4, 7, "ffd6a0")
    m.light(*corner.xy(4.1, 1), 3, 6, "ffd6a0")


def build(m):
    west, south, east = Side(m, NW, SW, "west"), Side(m, SW, SE, "south"), Side(m, SE, NE, "east")
    shell(m, west, south, east)
    balconies(m, west, (2.2, 9.4, 16.8, 24.6), 52, 1)
    balconies(m, south, (6.2, 14.4, 22.6), 46, 2)
    balconies(m, east, (5.2, 12.8, 20.6), 48, 3)
    rooms(west, (-1.7, 5.9, 13.1, 20.6, 28.2, 30.8), 50, 11)
    rooms(south, (2.4, 9.4, 11.4, 17.6, 19.6, 26.2), 46, 12)
    rooms(east, (2, 8.1, 9.9, 15.7, 17.6, 24.2, 27.7), 48, 13)
    # Louvres on the mechanical storeys, below the slanted parapet.
    for z in (176.6, 180, 183.4):
        south.band(z, 2.25, LOUVRE, .13)
    south.put(14, 167.4, 7.5, 1.7, LOUVRE, .18)
    if m.detail:
        for side in (west, south, east):
            for f in range(56):
                z = LOBBY+f*FLOOR
                a, b = side.span(z+.34)
                if b-a > 1.2:
                    side.band(z, .34, BAND, .06)
            n = round(side.length/2.05)
            for i in range({"west": -2}.get(side.kind, 1), n+(3 if side.kind == "east" else 0)):
                s = side.length*i/n
                low = LOBBY
                if side.kind == "west":
                    low = max(underside(s), CUT*(1-(side.length-s)/7.5))
                    top = height(s)
                elif side.kind == "south":
                    low = max(low, CUT*(1-s/5.83))
                    top = PEAK-(PEAK-TIP)*s/side.length
                else:
                    low = underside(side.length-s)
                    top = height(side.length-s)
                side.wall.panel(s, low, .1, top-low-.6, MULLION, .09)
        # Slight changes of tint between panes, as neighbouring blinds and skies differ.
        for k, side in enumerate((west, south, east)):
            n = round(side.length/2.05)
            for f in range(1, 50):
                for i in range(-3, n+3):
                    v = noise(k, f, i, 41)
                    if v < .2:
                        side.put(side.length*(i+.5)/n, LOBBY+f*FLOOR+.4, 1.85, 2.9, PANE if v < .12 else DEEP_PANE, .045)
    north_face(m)
    crown(m, south)
    street(m, west, south, east)
