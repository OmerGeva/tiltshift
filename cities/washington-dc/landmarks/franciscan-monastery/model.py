"""Franciscan Monastery: Jerusalem-cross church, slate friary and Rosary Portico.

Local axes follow the survey outline. The church faces west (-X). Plan
coordinates come from the District footprint, heights are described in
source.json.
"""
from math import cos, sin, pi, hypot
from art import (rectangle, circle, edges, ashlar, brick, brass, ceramic, glass,
                 shingle, standing_seam, pavement, warm)
from details import hip, roundel, shrub

PLACE = dict(
    name='Franciscan Monastery of the Holy Land in America',
    at=[-76.98490321, 38.9374084],
    angle=4.57,
    group='landmark',
    order=78,
    detail=62,
    # Friary with church, Rosary Portico, Portiuncula chapel.
    replace=[[4.32, 6.58, 4, 4], [-49.98, 8.75, 4, 4], [-32.8, 45.3, 4, 4]],
    view=[-25.0, 9.0, 6.0, 17.95, 52, 58],
)

buff = brick("d9b57e")
trim = "ecd2a0"
niche = "c9a068"
slate = shingle("6f7780")
seam = standing_seam("5a5654")
bronze = "3b3a38"
dark = glass("3d4a55")
lamplit = warm("6a5a48")
gold = brass("dba93c")
tile = ceramic("b5593f")
stucco = "dcc295"
white = "d6d5ce"
rubble = ashlar("9b8468")
maroon = "8c3a3c"

EAVE, RIDGE = 13.4, 16.5       # church
FRIARY, CREST = 10.6, 14.1     # friary
X0, X1 = -35.43, -21.6         # transept
Y0, Y1 = 6.3, 19.7             # nave
CX, CY = -28.5, 13.0           # crossing


def pane(i, j, k):
    """The same few rooms stay lit at both levels of detail."""
    return lamplit if (i*7+j*5+k*11+k*k*3) % 13 < 2 else dark


def band(m, ring, z, h, out, tint=trim, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip and w.length > .5:
            w.box(w.length/2, z, w.length+out, out, h, tint, out*.3)


def bounds(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def arcade(w, first, size, n, r, spring, top, thick, tint):
    """A wall pierced by round arches. Openings really are open."""
    m = w.model
    seg = 4 if n > 2 else 8
    for k in range(n):
        s = first+size*(k+.5)
        def at(j):
            a = pi-pi*j/seg
            return s+r*cos(a), spring+r*sin(a)
        for a, b in ((s-size/2, s-r), (s+r, s+size/2)):
            m.quad(w.pt(a, spring), w.pt(b, spring), w.pt(b, top), w.pt(a, top), tint)
        for j in range(seg):
            (a, h), (b, g) = at(j), at(j+1)
            m.quad(w.pt(a, h), w.pt(b, g), w.pt(b, top), w.pt(a, top), tint)
            m.quad(w.pt(a, h), w.pt(a, h, -thick), w.pt(b, g, -thick), w.pt(b, g), trim)


def ridge_roof(m, a, b, half, z, rise, paint):
    """Straight gabled roof between two centre points."""
    w = m.wall(a, b)
    n = w.length
    m.quad(w.pt(0, z, half), w.pt(n, z, half), w.pt(n, z+rise), w.pt(0, z+rise), paint)
    m.quad(w.pt(n, z, -half), w.pt(0, z, -half), w.pt(0, z+rise), w.pt(n, z+rise), paint)
    for s, sign in ((0, -1), (n, 1)):
        m.tri(w.pt(s, z, -half*sign), w.pt(s, z+rise), w.pt(s, z, half*sign), paint) if sign < 0 else \
            m.tri(w.pt(s, z, half), w.pt(s, z, -half), w.pt(s, z+rise), paint)


# --- Rosary Portico -------------------------------------------------------

def walk(m, a, b):
    """One open ambulatory between two chapels."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    n = max(1, round(length/1.52))
    size = length/n
    mid = m.wall(a, b)
    mid.box(length/2, -.8, length, 2.9, .95, "cbb995")
    for flip, (p, q) in enumerate(((a, b), (b, a))):
        line = m.wall(p, q)
        w = m.wall(line.xy(0, 1.28), line.xy(length, 1.28))
        if m.detail:
            arcade(w, 0, size, n, size*.5-.15, 2.2, 3.4, .3, stucco)
            # Inner face of the wall head, seen through the opposite arches.
            m.quad(w.pt(length, 2.95, -.3), w.pt(0, 2.95, -.3),
                   w.pt(0, 3.4, -.3), w.pt(length, 3.4, -.3), stucco)
            for k in range(1, n):
                tint = ("d9d2c4", "b98d72", "a9ab93")[(k+flip) % 3]
                m.column(*w.xy(size*k, -.15), .1, .13, 2.1, tint, 4, cap=False, phase=pi/4)
        else:
            w.panel(length/2, 2.6, length, .8, stucco, 0)
            for k in range(0, n+1, 2):
                w.panel(min(max(size*k, .3), length-.3), .1, .5, 2.5, stucco, 0)
    ridge_roof(m, a, b, 1.72, 3.4, .85, tile)


def pavilion(m, x, y, arches):
    """Tile-capped mystery chapel. 'arches' lists the wall indices to open."""
    plan = rectangle(x, y, 3.3, 3.3)
    m.prism(plan, -1.2, 4.3, stucco, cap=False)
    hip(m, x, y, 4.3, 4.1, 4.1, 1.3, tile)
    for i, w in enumerate(m.walls(plan)):
        if i in arches:
            w.arch(1.65, .12, 1.5, 3.0, "5b5044", .05, 6 if m.detail else 3)
        if m.detail:
            w.box(1.65, 4.02, 3.5, .2, .26, trim, .04)
    if m.detail:
        m.column(x, y, 5.5, .2, .3, tile, 6, .05)


def gatehouse(m):
    """Twin carriage arches on the axis of Quincy Street."""
    y0, y1, x, half = -14.35, -5.1, -83.65, 1.7
    top, r, spring = 6.5, 1.9, 2.75
    size = 4.25
    edge = (y1-y0-2*size)/2
    for p, q in (((x-half, y1), (x-half, y0)), ((x+half, y0), (x+half, y1))):
        w = m.wall(p, q)
        arcade(w, edge, size, 2, r, spring, top, half, stucco)
        for s, wide in ((edge/2, edge), (w.length-edge/2, edge)):
            w.panel(s, -1, wide, top+1, stucco, 0)
        for s, wide in ((edge+size/2-r-.12, .24), (w.length/2, size-2*r),
                        (w.length-edge-size/2+r+.12, .24)):
            w.panel(s, -1, wide, spring+1, stucco, 0)
        w.box(w.length/2, top, w.length+.5, .9, .28, tile, -.2)
        if not m.detail:
            continue
        w.panel(w.length/2, top-.75, w.length-1.4, .16, trim, .05)
        for k in range(16):
            w.panel(.95+(w.length-1.9)*k/15, top-1.05, .2, .3, trim, .05)
        for s in (.42, w.length-.42):
            w.panel(s, 3, .18, 2.3, trim, .06)
        w.arch(w.length/2, 3.35, .62, 1.75, niche, .05, 6)
        w.panel(w.length/2, spring+.02, .7, .16, maroon, .04)
    # Inner cheeks and the central pier beneath the vault.
    for y, s in ((y0+edge+size/2-r, 1), (y0+edge+size/2+r, -1),
                 (y0+edge+size*1.5-r, 1), (y0+edge+size*1.5+r, -1)):
        a, b = (x+half, y), (x-half, y)
        w = m.wall(a, b) if s > 0 else m.wall(b, a)
        w.panel(half, -1, 2*half, spring+1, stucco, 0)
    for p, q in (((x-half, y0), (x+half, y0)), ((x+half, y1), (x-half, y1))):
        w = m.wall(p, q)
        w.panel(half, -1, 2*half, top+1, stucco, 0)
    m.cap(bounds(x-half, y0, x+half, y1), top+.02, "8d9296")
    m.light(x, (y0+y1)/2, 3.4, 5.5, "f7bd7a")


def rosary(m):
    north, south, west, h = 59.5, -32.0, -83.65, 1.65
    tops = [-6.0, -21.55, -37.1, -52.65, -68.2, west]
    lows = [west, -67.95, -52.4, -36.85, -21.35]
    side = [north, 43.9, 28.4, 12.9, -2.05]
    with m.drape():
        for x in tops:
            pavilion(m, x, north, (0,) if x != west else (0, 1))
        for x in lows:
            pavilion(m, x, south, (2,) if x != west else (1, 2))
        for y in side[1:]+[-17.1]:
            pavilion(m, west, y, (1,))
        for a, b in zip(tops, tops[1:]):
            walk(m, (b+h, north), (a-h, north))
        for a, b in zip(lows, lows[1:]):
            walk(m, (a+h, south), (b-h, south))
        for a, b in zip(side, side[1:]):
            walk(m, (west, b+h), (west, a-h))
        walk(m, (west, -5.1), (west, side[-1]-h))
        walk(m, (west, -17.1+h), (west, -14.35))
        walk(m, (west, south+h), (west, -17.1-h))
        walk(m, (lows[-1]+h, south), (-4.6, south))
        walk(m, (-6.0, 44.6), (-6.0, north-h))
        walk(m, (-5.9, south+1.75), (-5.9, -20.4))
        walk(m, (-22.8, -18.95), (-4.5, -18.95))
        gatehouse(m)
        if m.detail:
            for x in tops[1::2]:
                m.light(x, north-2.4, 1.8, 3.4, "f7bd7a")
            for x in lows[1::2]:
                m.light(x, south+2.4, 1.8, 3.4, "f7bd7a")
            for y in side[1::2]:
                m.light(west+2.4, y, 1.8, 3.4, "f7bd7a")


def drive(m):
    """Paved oval from Quincy Street, laid over the survey lawn."""
    oval = [(-86.0, -13.37), (-82.02, -13.39), (-79.0, -14.21), (-73.7, -18.35),
            (-72.04, -19.5), (-68.88, -20.71), (-61.52, -21.32), (-38.37, -23.05),
            (-35.82, -22.39), (-33.87, -20.84), (-32.67, -18.82), (-32.21, -16.27),
            (-33.06, -12.37), (-34.19, -10.87), (-36.61, -9.29), (-52.4, -8.01),
            (-82.03, -5.94), (-86.0, -5.75)]
    island = [(-69.56, -13.95), (-69.3, -12.57), (-68.7, -12.34), (-46.05, -13.96),
              (-45.56, -14.41), (-46.08, -16.0), (-46.87, -16.11), (-68.83, -14.47)]
    with m.drape():
        m.cap(oval, .13, pavement("a4abb1"), holes=[island])
        m.cap(island, .16, "86b861")


# --- Memorial Church ------------------------------------------------------

def group(w, s, z, n, width, h, key):
    """Adjacent arched lights with dark bronze surrounds."""
    step = width*1.24
    if w.model.detail:
        w.panel(s, z-.2, n*step+.3, .2, trim, .12)
    for k in range(n):
        u = s+step*(k-(n-1)/2)
        w.arch(u, z, width*1.14, h+.1, bronze, .04, 6 if w.model.detail else 3)
        if w.model.detail:
            w.arch(u, z+.08, width*.84, h-.14, pane(key, 3, k), .08, 6)


def cross(m, x, y, z, h):
    m.box(x, y, z, .16, .16, h, gold)
    m.box(x, y, z+h*.6, .16, h*.62, .16, gold)


def front(m):
    w = m.wall((-52.44, 19.51), (-52.44, 6.47))
    c = w.length/2
    seg = 10 if m.detail else 5
    piers = (.55, 3.75, w.length-3.75, w.length-.55)
    # Palladian window under a stepped bronze lintel.
    for s in (-1, 1):
        w.panel(c+s*2.02, 8.95, 1.45, 2.75, bronze, .08)
    w.arch(c, 8.95, 2.6, 4.0-.15, bronze, .1, seg)
    w.panel(c, 8.95, .1, .1, bronze, .1)
    # Door, blue lunette and brick hood.
    hood = m.wall(w.xy(c-2.1, 1.0), w.xy(c+2.1, 1.0))
    m.prism([w.xy(c-2.1, 0), w.xy(c-2.1, 1.0), w.xy(c+2.1, 1.0), w.xy(c+2.1, 0)],
            -.8, 5.9, buff, cap=False)
    m.tri(hood.pt(0, 5.9), hood.pt(4.2, 5.9), hood.pt(2.1, 7.1), buff)
    for s, e in ((0, 2.1), (4.2, 2.1)):
        a, b, p, q = hood.pt(s, 5.9, .2), hood.pt(s, 5.9, -1), hood.pt(e, 7.12, -1), hood.pt(e, 7.12, .2)
        m.quad(*((b, a, q, p) if s == 0 else (a, b, p, q)), slate)
    hood.arch(2.1, .5, 2.5, 5.0, niche, .05, seg)
    hood.arch(2.1, 4.05, 2.2, 1.35, "4f7fa6", .09, seg)
    hood.panel(2.1, .5, 1.9, 3.4, "33302d", .09)
    if m.detail:
        for s in (-1, 1):
            w.panel(c+s*2.02, 9.1, 1.05, 2.4, dark, .13)
            w.box(c+s*2.02, 11.7, 1.75, .3, .3, bronze, .1)
            for z in (9.9, 10.7):
                w.panel(c+s*2.02, z, 1.05, .06, bronze, .16)
        w.arch(c, 9.1, 2.15, 3.45, lamplit, .15, seg)
        for s in (-.5, .5):
            w.panel(c+s, 9.1, .07, 2.9, bronze, .18)
        for z in (10, 10.9, 11.7):
            w.panel(c, z, 2.1, .07, bronze, .18)
        for s in (-1, 1):
            w.arch(c+s*4.35, 1.6, 1.75, 3.9, niche, .05, 8)
            w.panel(c+s*4.35, 1.35, 2.1, .22, trim, .14)
            w.arch(c+s*4.35, 8.9, 1.75, 3.35, niche, .05, 8)
            w.panel(c+s*4.35, 8.65, 2.1, .22, trim, .14)
            m.column(*hood.xy(2.1+s*1.6, .22), .5, .2, 3.6, trim, 8)
            hood.box(2.1+s*1.6, 4.1, .55, .55, .3, trim, .2)
        hood.panel(2.1, 3.9, 1.95, .16, trim, .12)
        hood.panel(2.1, .5, .06, 3.4, gold, .11)
        for j in range(3):
            hood.box(2.1, -.6, 3.4, .4, 1.05-.17*j, trim, .25+.4*j)
        for z, h in ((.9, 6.1), (8.5, 4.0)):
            for s in piers:
                w.box(s, z, .72, .22, h, buff, .06)
                w.box(s, z+h-.62, .95, .42, .62, trim, .1)
        for s, e in ((0, c), (w.length, c)):
            m.beam(w.pt(s, EAVE+.05, .25), w.pt(e, RIDGE+.05, .25), .24, trim, 4)
        roundel(w, c, 14.72, .95, "f0e2bd", maroon, .1, .16, 18)
        w.panel(c, 14.05, .17, 1.34, maroon, .16)
        w.panel(c, 14.64, 1.34, .17, maroon, .16)
        cross(m, *hood.xy(2.1), 7.1, .8)
    else:
        w.panel(c, 14.3, 1.5, 1.5, "c08a78", .1)
    m.light(*w.xy(c, 3), 3.6, 6.5, "efb978")
    cross(m, -52.3, CY, RIDGE, 1.9)


def apse(m, y, sign):
    """Half-round transept end: ribbon window below, blind arches above."""
    n = 12
    def arc(r):
        base = 0 if sign > 0 else pi
        return [(CX+r*cos(base+pi*j/n), y+r*sin(base+pi*j/n)) for j in range(n+1)]
    low, high, lip = arc(5.5), arc(5.25), arc(5.75)
    m.sides(low, -1.5, low, 7.3, buff)
    m.sides(lip, 7.3, high, 7.75, trim)
    m.sides(low, 7.1, lip, 7.3, trim)
    m.sides(high, 7.7, high, 11.7, buff)
    eave = arc(5.65)
    m.sides(high, 11.5, eave, 11.7, trim)
    for a, b in zip(eave, eave[1:]):
        m.tri((*a, 11.7), (*b, 11.7), (CX, y, 13.1), slate)
    for j, (a, b) in enumerate(zip(low, low[1:])):
        w = m.wall(a, b)
        if 2 <= j < n-2:
            w.arch(w.length/2, 4.3, 1.18, 2.3, bronze, .04, 5 if m.detail else 3)
            if m.detail:
                w.arch(w.length/2, 4.4, .88, 2.05, pane(5, 1, j), .08, 5)
    if m.detail:
        for a, b in list(zip(high, high[1:]))[1:-1]:
            w = m.wall(a, b)
            w.arch(w.length/2, 8.5, .92, 2.5, niche, .04, 5)


def church(m):
    nave = bounds(-52.44, Y0, -8.0, Y1)
    front_block = bounds(-52.44, 6.47, -47.6, 19.51)
    m.prism(front_block, -1.5, EAVE, buff, cap=False)
    m.prism(bounds(-47.6, Y0, -8.0, Y1), -1.5, EAVE, buff, cap=False)
    m.prism(bounds(X0, -3.2, X1, 29.1), -1.5, EAVE, buff, cap=False)
    # Four gables of the great cross. Brick ends, slate slopes.
    half, over = (Y1-Y0)/2, .38
    def gable(a, b, h, ends):
        w = m.wall(a, b)
        n = w.length
        drop = (RIDGE-EAVE)*over/h
        for s in (1, -1):
            p = [w.pt(0, EAVE-drop+.12, s*(h+over)), w.pt(n, EAVE-drop+.12, s*(h+over)),
                 w.pt(n, RIDGE+.12), w.pt(0, RIDGE+.12)]
            m.quad(*(p if s > 0 else p[::-1]), slate)
        for s in ends:
            u, v = (w.pt(s, EAVE, h), w.pt(s, EAVE, -h))
            m.tri(*((v, u) if s == 0 else (u, v)), w.pt(s, RIDGE), buff)
            if m.detail and s:
                for q in (h, -h):
                    m.beam(w.pt(s+.1, EAVE, q), w.pt(s+.1, RIDGE, 0), .2, trim, 4)
    gable((-52.44, CY), (-12.5, CY), half, (0,))
    m.tri((-12.5, Y0-over, EAVE), (-6.5, CY, EAVE), (-12.5, CY, RIDGE+.12), slate)
    m.tri((-6.5, CY, EAVE), (-12.5, Y1+over, EAVE), (-12.5, CY, RIDGE+.12), slate)
    middle = (-3.2+29.1)/2
    gable((CX, middle), (CX, 29.1), (X1-X0)/2, (29.1-middle,))
    gable((CX, middle), (CX, -3.2), (X1-X0)/2, (middle+3.2,))
    front(m)
    apse(m, 28.85, 1)
    apse(m, -2.6, -1)
    # Main and mid-height cornices, plus the water table.
    levels = [(EAVE-.55, .5, .55)]
    if m.detail:
        levels += [(12.3, .16, .18), (7.35, .55, .5), (6.95, .14, .18), (.35, .35, .3)]
    for z, h, out in levels:
        band(m, front_block, z, h, out, skip=(1,))
        band(m, bounds(-47.6, Y0, -8, Y1), z, h, out, skip=(1, 3))
        band(m, bounds(X0, -3.2, X1, 29.1), z, h, out)
    # Paired clerestory lights, in the arms above the corner chapels.
    for k, (a, b) in enumerate((((X0, 29.1), (X0, Y1)), ((X0, Y0), (X0, -3.2)),
                                ((X1, Y1), (X1, 29.1)), ((X1, -3.2), (X1, Y0)),
                                ((X0, Y1), (-47.6, Y1)), ((-47.6, Y0), (X0, Y0)),
                                ((-10, Y1), (X1, Y1)), ((X1, Y0), (-10, Y0)))):
        w = m.wall(a, b)
        for j, s in enumerate((w.length*.3, w.length*.7)):
            if m.detail:
                w.arch(s, 9.85, 2.5, 2.35, niche, .03, 6)
            group(w, s, 9.9, 2, .85, 1.8, k+j)
    # One-storey corner chapels complete the Jerusalem cross.
    for k, (x0, y0, x1, y1) in enumerate(((-44.75, Y1, X0, 29.0), (-44.75, -3.05, X0, Y0),
                                          (X1, Y1, -13.22, 29.0), (X1, -3.05, -13.22, Y0))):
        x, y, wide, deep = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
        plan = bounds(x0, y0, x1, y1)
        m.prism(plan, -1.5, 7.3, buff, cap=False)
        hip(m, x, y, 7.3, wide+.9, deep+.9, 2.0, slate)
        walls = m.walls(plan)
        outer = (2 if y > CY else 0, 3 if x < CX else 1)
        for i in outer:
            w = walls[i]
            w.box(w.length/2, 6.95, w.length+.5, .5, .35, trim, .15)
            group(w, w.length/2, 4.4, 4, 1.12, 2.2, k+i)
            if m.detail:
                w.panel(w.length/2, 3.4, w.length, .16, trim, .06)
                w.panel(w.length/2, .4, w.length, .3, trim, .08)
    # Later west vestibules with shallow gables.
    for y0, y1 in ((20.81, 26.5), (-.52, 5.23)):
        y = (y0+y1)/2
        m.prism(bounds(-46.47, y0, -44.7, y1), -1.2, 3.55, buff, cap=False)
        ridge_roof(m, (-46.6, y), (-44.7, y), (y1-y0)/2+.15, 3.55, .85, buff)
        w = m.wall((-46.47, y1), (-46.47, y0))
        w.arch(w.length/2, .2, 1.6, 2.95, bronze, .06, 6 if m.detail else 3)
        if m.detail:
            for s in (-1.7, 1.7):
                w.arch(w.length/2+s, 1.1, .6, 1.5, "7f8ea0", .06, 5)
            m.light(*w.xy(w.length/2, .8), 2.6, 2.6, "f7bd7a")
    # Low ribbed dome with the windowed lantern and gilded cap.
    n = 32 if m.detail else 16
    m.column(CX, CY, 13.6, 7.75, 1.6, seam, n, cap=False)
    m.dome(CX, CY, 15.2, 7.7, 4.3, seam, n, 7 if m.detail else 4)
    if m.detail:
        for j in range(16):
            a = 2*pi*j/16
            path = [(CX+7.74*cos(t)*cos(a), CY+7.74*cos(t)*sin(a), 15.23+4.33*sin(t))
                    for t in (pi*i/14 for i in range(7))]
            m.rail(path, .06, "6d6966", 3)
    m.column(CX, CY, 19.1, 1.75, .5, trim, 12, 1.6)
    m.column(CX, CY, 19.6, 1.45, 2.2, trim, 8, cap=False)
    for k, w in enumerate(m.walls(circle(CX, CY, 1.45, 8))):
        w.arch(w.length/2, 19.75, .8, 1.8, lamplit if k % 2 else dark, .05, 5 if m.detail else 2)
    m.column(CX, CY, 21.7, 1.5, .35, trim, 12, 1.85)
    m.dome(CX, CY, 22.05, 1.8, 1.65, gold, 14 if m.detail else 8, 5 if m.detail else 3)
    cross(m, CX, CY, 23.65, 1.25)


# --- Friary and later wings -----------------------------------------------

def rooms(m, wall, key, rows, bay=3.7):
    """Rows of (sill, width, height, arched). Same bays near and far."""
    if wall.length < 2.4:
        return
    n = max(1, round((wall.length-1)/bay))
    for j, (z, width, h, arched) in enumerate(rows):
        for k in range(n):
            s = wall.length*(k+.5)/n
            tint = pane(key, j, k)
            if arched and m.detail:
                wall.arch(s, z, width, h, tint, .07, 6)
            else:
                wall.panel(s, z, width, h, tint, .07)
            if m.detail:
                wall.panel(s, z-.18, width+.35, .18, trim, .11)
                wall.panel(s, z, .08, h-.05, trim, .11)
                wall.panel(s, z+h*.52, width, .08, trim, .11)


def friary(m):
    outer = [(-8.47, -17.7), (4.45, -17.7), (4.45, -16.55), (37.74, -16.55),
             (37.74, -17.71), (50.77, -17.71), (50.77, -.78), (52.45, -.78),
             (52.45, 27.39), (50.57, 27.39), (50.57, 44.61), (37.56, 44.61),
             (37.56, 43.28), (4.45, 43.28), (4.45, 44.42), (-8.47, 44.42)]
    court = bounds(4.55, -3.2, 37.57, 29.9)[::-1]
    rows = [(1.5, 1.45, 2.7, True), (6.2, 1.35, 2.2, False)]
    for ring, extra in ((outer, [(-1.1, 1.2, 1.0, False)]), (court, [])):
        m.sides(ring, -6.2, ring, FRIARY, buff)
        for i, w in enumerate(m.walls(ring)):
            hidden = ring is outer and i == 15
            if not hidden:
                rooms(m, w, i+(3 if ring is court else 0), rows+(extra if m.detail else []))
            if w.length > 2:
                w.box(w.length/2, FRIARY-.42, w.length+.3, .42, .42, trim, .12)
                if m.detail:
                    w.panel(w.length/2, .75, w.length, .22, trim, .08)
                    w.panel(w.length/2, 5.3, w.length, .16, trim, .06)
    # The ridge runs in one ring, so shared hips and valleys have one owner.
    eave = bounds(-8.95, -17.0, 51.1, 43.75)
    crest = bounds(-2.0, -9.95, 44.15, 36.65)
    drip = bounds(4.95, -2.8, 37.17, 29.5)
    m.sides(eave, FRIARY, crest, CREST, slate)
    m.sides(crest, CREST, drip, FRIARY, slate)
    # Projecting corner pavilions and the broad centre of the east wing.
    for x, y, w, d in ((-2.0, 38.0, 13.8, 13.7), (44.1, 38.1, 13.9, 13.9),
                       (44.25, -11.2, 13.9, 13.9), (-2.0, -11.2, 13.8, 13.9)):
        hip(m, x, y, FRIARY+.08, w, d, CREST-FRIARY+.12, slate)
    hip(m, 45.0, 13.3, FRIARY+.06, 15.8, 29.1, CREST-FRIARY+.1, slate)
    # Hipped blocks joining the church to the west range.
    for key, (y0, y1) in enumerate(((20.3, 35.34), (-9.35, 5.9))):
        plan = bounds(-13.22, y0, -8.0, y1)
        m.prism(plan, -3, FRIARY, buff, cap=False)
        hip(m, -8.6, (y0+y1)/2, FRIARY+.04, 10.1, y1-y0+.9, 3.0, slate)
        w = m.walls(plan)[3]
        rooms(m, w, key+4, rows)
        w.box(w.length/2, FRIARY-.42, w.length+.3, .42, .42, trim, .12)
    m.box(-14.1, 32.5, -3, 2.0, 4.54, 6.6, buff, top=white)
    # Square slate vents on the east ridge, and two chimneys.
    for y in (33.5, 13.3, -7.3):
        m.box(42.6, y, 12.6, 2.6, 2.3, 1.9, "6a7078", top="7c848b")
    for x, y in ((46.7, 31.5), (47.6, 23.4)):
        m.box(x, y, 12, 1.0, 1.0, 3.3, buff, top="77675a")
    if m.detail:
        for x in (8, 16, 24, 32):
            for y in (36.65-3.1, -9.95+3.1):
                m.column(x, y, 12.2, .22, .8, "aeb4b6", 6)


def flat(m, x0, y0, x1, y1, top, base, key, dressed, rows):
    """Buff 1940s wing with a pale roof behind a low parapet."""
    plan = bounds(x0, y0, x1, y1)
    m.prism(plan, base, top, buff, white)
    for i, w in enumerate(m.walls(plan)):
        if i in dressed:
            rooms(m, w, key+i, rows)
            w.box(w.length/2, top-.1, w.length, .34, .5, trim, -.1)
            if m.detail:
                w.panel(w.length/2, top-.75, w.length, .16, trim, .06)


def additions(m):
    tall = [(-1.9, 1.3, 1.7, False), (1.6, 1.3, 1.8, False)]
    flat(m, -28.44, -17.65, -8.47, -3.0, 5.0, -3, 1, (0, 3), [(1.3, 1.3, 2.2, True)])
    flat(m, -4.37, -34.48, 4.43, -17.8, 4.6, -7, 2, (0, 1, 3), tall)
    flat(m, 4.43, -34.48, 17.49, -22.5, 4.6, -7, 3, (0, 2), tall)
    flat(m, 17.49, -44.55, 29.68, -16.6, 5.4, -8.5, 5, (0, 1, 3), tall)
    m.box(20.2, -27.0, 5.4, 4.9, 6.2, 1.7, buff, top=white)
    m.box(22.6, -20.6, 5.4, 2.6, 2.6, 1.3, "b9bdbd", top="d3d5d3")
    m.box(30.6, -31.4, -.2, 1.8, 8.3, .3, tile)
    west = m.wall((-28.44, -9.5), (-28.44, -17.65))
    west.arch(4.1, -.2, 2.0, 3.6, "46403a", .1, 6 if m.detail else 3)


def portiuncula(m):
    """Small rubble chapel with a tile roof and bell gable facing west."""
    x0, x1, y0, y1 = -38.4, -27.13, 41.96, 48.56
    y = (y0+y1)/2
    with m.drape():
        m.prism(bounds(x0, y0, x1, y1), -1, 3.7, rubble, cap=False)
        ridge_roof(m, (x0+.35, y), (x1+.2, y), 3.65, 3.62, 2.5, tile)
        w = m.wall((x0, y1), (x0, y0))
        c = w.length/2
        m.tri(w.pt(0, 3.7), w.pt(w.length, 3.7), w.pt(c, 6.3), rubble)
        w.arch(c, .05, 1.9, 2.9, "4a4038", .06, 7 if m.detail else 3)
        for s in (-.62, .62):
            w.box(c+s, 5.5, .42, .6, 1.75, rubble, -.3)
        w.box(c, 5.4, 1.66, .6, .55, rubble, -.3)
        w.box(c, 7.05, 1.66, .6, .25, rubble, -.3)
        ridge_roof(m, w.xy(c, .1), w.xy(c, -.7), 1.05, 7.3, .5, slate)
        if m.detail:
            m.column(*w.xy(c, -.3), 6.15, .3, .55, "6f5a35", 8, .14)
            for wall in (m.wall((x0, y0), (x1, y0)), m.wall((x1, y1), (x0, y1))):
                for s in (3.4, 7.9):
                    wall.arch(s, 1.7, .6, 1.3, dark, .05, 5)
            m.light(*w.xy(c, 1), 2.2, 3, "f7bd7a")


def build(m):
    drive(m)
    rosary(m)
    church(m)
    friary(m)
    additions(m)
    portiuncula(m)
    if not m.detail:
        return
    # Cistern at the crossing of the court paths, with border planting.
    with m.drape():
        m.column(21.1, 13.3, 0, 1.15, .8, stucco, 10, cap="6b6a60")
        for k in range(9):
            shrub(m, 6.3, .2+3.2*k, .02, .8+.12*(k % 3), n=6)
        for k in range(7):
            shrub(m, 10+3.9*k, 28.3, .02, .75+.12*(k % 3), n=6)
