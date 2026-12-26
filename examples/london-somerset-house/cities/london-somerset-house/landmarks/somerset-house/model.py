"""Somerset House, Strand, London. Chambers' quadrangle and Pennethorne's New Wing.

Site metres (u, v): u runs east along the river front from its west end, v runs
north from the terrace edge to the Strand. `P` turns them so the Strand lies on
the negative Y side. King's College, east of u = 153, is a separate building.
"""
from math import cos, hypot, pi, sin

from art import (ashlar, brick, edges, glass, leaf, masonry, metal, pavers,
                 setts, shingle, warm, washed, window)

AXIS, MID = 93, 76                 # dome and Strand arch, middle of the site


def P(u, v):
    return AXIS - u, MID - v


def R(u0, v0, u1, v1):
    return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


# Outlines, counterclockwise. The steps are the shallow pavilions.
SOUTH = [(3.8, 15), (20.6, 15), (20.6, 14.2), (46, 14.2), (46, 15), (82.7, 15), (82.7, 13.6),
         (103.3, 13.6), (103.3, 15), (140.6, 15), (140.6, 14.2), (153, 14.2), (153, 31),
         (102, 31), (102, 32), (84, 32), (84, 31), (3.8, 31)]
WEST = [(46, 30), (62.5, 30), (62.5, 66), (63.3, 66), (63.3, 82), (62.5, 82), (62.5, 112), (46, 112)]
EAST = [(2 * AXIS - u, v) for u, v in WEST[::-1]]
NEW = [(-6.6, 22), (3.8, 22), (3.8, 30), (24, 30), (24, 111), (-12.4, 111), (-12.4, 92.3),
       (7.5, 92.3), (7.5, 75), (6.3, 75), (6.3, 59), (7.5, 59), (7.5, 41.4), (-6.6, 41.4)]
FRONT = R(72.4, 139, 113.6, 153.2)
PAV_W, PAV_E = R(68, 121, 81, 140), R(105, 121, 118, 140)
LINK_W, LINK_E = R(46, 126, 68.5, 138), R(117.5, 126, 140, 138)
ANNEX = R(33, 42, 46.5, 97)
TERRACE = R(3.8, .2, 153, 15)      # inside the OS outline, level with the quadrangle

PLACE = dict(
    name="Somerset House", at=[-0.1171686, 51.5111085], angle=204.468,
    group="attraction", view=[6, 8, 9, 17.35, 53, -42], detail=100,
    replace=[[P(*q) for q in ring] for ring in
             (SOUTH, WEST, EAST, NEW, FRONT, PAV_W, PAV_E, LINK_W, LINK_E, ANNEX, TERRACE)],
    lot=dict(surface="plaza", ground=[P(*q) for q in (
        (-7.6, 21), (3, 21), (3, 0), (154, 0), (154, 32), (141, 32), (141, 139), (118.8, 139),
        (118.8, 141), (114.4, 141), (114.4, 154), (71.6, 154), (71.6, 141), (45, 141),
        (45, 112), (-13.4, 112), (-13.4, 91.3), (6, 91.3), (6, 42.4), (-7.6, 42.4))]),
)

STONE = ashlar("e2dccd")
BASE = ashlar("cfc8b8")
TRIM = "ece7da"
CARVED = "d8d1c1"
STOCK = brick("aca28f")
SLATE = shingle("5d646c")
LEAD = "81868a"
COPPER = metal("7ba58e")
BRONZE = metal("3c4841")
IRON = metal("2b3440")
PANE = glass("46525c")
LAMPLIT = window("46525c")          # the same glass by day, an occupied room at night
SHADE = "4a4c4e"
POT = "b08d72"

# Heights: base, principal window, attic window, cornice, parapet.
RANGE = dict(base=6.4, first=7.7, attic=12.4, top=15.6, rail=17.0)
STRAND = dict(base=7.2, first=8.8, attic=14.3, top=18.0, rail=19.6)
WING = dict(base=6.0, first=6.9, attic=10.7, top=17.0, rail=17.7)
LOW = dict(base=5.6, first=6.4, attic=10.6, top=13.4, rail=14.4)


def grow(ring, d):
    """Offset a ring whose corners are square."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        for (a, b), (c, e) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % n])):
            s = hypot(c-a, e-b)
            x, y = x + d*(e-b)/s, y - d*(c-a)/s
        out.append((x, y))
    return out


def lit_room(seed, i, floor):
    return (seed*7919 + i*2741 + floor*6143 + i*i*389 + seed*i*97) % 101 < 17


def mass(m, ring, h, walls=STONE, base=BASE, cornice=.55, bottom=0):
    pts = [P(*q) for q in ring]
    if bottom < h["base"]:
        m.prism(pts, bottom, h["base"], base, cap=False)
    m.prism(pts, max(bottom, h["base"]), h["top"], walls, cap=False, bottom=bottom > 0)
    m.prism([P(*q) for q in grow(ring, cornice)], h["top"], h["top"]+.55, TRIM, LEAD, bottom=m.detail)


def parapet(m, a, b, h, solid=False):
    w = m.wall(P(*a), P(*b))
    z = h["top"] + .55
    m.box(*w.xy(w.length/2, -.2), z, w.length, .4, h["rail"]-z, TRIM, w.angle, bottom=False)
    if m.detail and not solid:         # dark gaps read as a balustrade
        n = max(1, round(w.length/4.13))
        for i in range(n):
            w.panel(w.length*(i+.5)/n, z+.3, w.length/n-1.1, h["rail"]-z-.55, "a9a497", .03)


def hip(m, u0, v0, u1, v1, z, rise, tint=SLATE, inset=None):
    d = min(u1-u0, v1-v0)/2 - .3
    k = d if inset is None else inset
    m.prism([P(*q) for q in R(u0, v0, u1, v1)], z, z+rise, tint, LEAD,
            [P(*q) for q in R(u0+k, v0+k, u1-k, v1-k)])


def stack(m, u, v, z, h, w=2.6, d=1.2):
    x, y = P(u, v)
    m.box(x, y, z, w, d, h, CARVED, bottom=False)
    if m.detail:
        m.box(x, y, z+h, w-.4, d*.45, .5, POT, bottom=False)


def facade(m, a, b, n, h, seed, order=False, plain=False, ground=True, four=False, skip=()):
    """One elevation from a to b with the outside on the right."""
    w = m.wall(P(*a), P(*b))
    bay = w.length/n
    if plain:
        w.panel(w.length/2, 0, w.length, h["top"], STOCK, .03)
    for i in range(n):
        if i in skip:
            continue
        s = (i+.5)*bay

        def pane(z, width, height, floor, arch=False):
            tint = LAMPLIT if lit_room(seed, i, floor) else PANE
            if arch and m.detail:
                w.arch(s, z, width, height, tint, .06, 6)
            else:
                w.panel(s, z, width, height, tint, .06)

        if plain:                      # stock brick backs and light wells
            for f, z in enumerate((1.5, 5.4, 9.3, 12.8)):
                # From afar the light wells keep every lit room and two dark rows.
                if not m.detail and f in (0, 3) and not lit_room(seed, i, f):
                    continue
                pane(z, 1.35, 2.3 if f < 3 else 1.6, f)
            continue
        if ground:
            pane(1.1, 1.75, 3.8, 0, True)
        pane(h["first"], 1.5, 2.8, 1)
        pane(h["attic"], 1.4, 2.1 if four else 1.5, 2)
        if four:
            pane(h["top"]-2.6, 1.3, 1.7, 3)
        if m.detail:
            z = h["first"] + 3.0
            w.box(s, z, 2.3, .4, .28, TRIM, .2)
            if order:
                w.model.tri(w.pt(s-1.15, z+.28, .36), w.pt(s+1.15, z+.28, .36), w.pt(s, z+.85, .36), TRIM)
    if plain:
        return w
    if m.detail:
        w.box(w.length/2, h["base"]-.25, w.length, .35, .5, TRIM, .17)
        if four:
            w.box(w.length/2, h["top"]-3.3, w.length, .4, .4, TRIM, .2)
    if order:
        top = h["top"] - .9
        for i in range(n+1):
            s = min(max(i*bay, .5), w.length-.5)
            w.panel(s, h["base"]+.25, .85, top-h["base"]-.25, TRIM, .14)
            if m.detail:
                w.box(s, top-.9, 1.15, .4, .9, CARVED, .2)
    return w


def colonnade(m, a, b, n, h, out=.55, r=.48):
    """Free-standing giant columns in front of a wall."""
    w = m.wall(P(*a), P(*b))
    z0, z1 = h["base"]+.2, h["top"]-.9
    for i in range(n+1):
        s = min(max(w.length*i/n, .6), w.length-.6)
        x, y = w.xy(s, out)
        m.column(x, y, z0, r, z1-z0-(.9 if m.detail else 0), TRIM, 8 if m.detail else 4, r*.86, cap=False)
        if m.detail:
            m.box(x, y, z1-.9, 1.15, 1.15, .9, CARVED, w.angle, bottom=False)
    w.box(w.length/2, z1, w.length, out+.5, h["top"]-z1, TRIM, (out+.5)/2)
    w.box(w.length/2, h["base"]-.4, w.length, out+.6, .6, TRIM, (out+.6)/2)


def pediment(m, a, b, z, rise, depth, roof, face=TRIM):
    """A gable facing outwards, running back over the roof behind it."""
    w = m.wall(P(*a), P(*b))
    s, top = w.length/2, z+rise
    m.tri(w.pt(0, z, .1), w.pt(2*s, z, .1), w.pt(s, top, .1), face)
    m.tri(w.pt(2*s, z, -depth), w.pt(0, z, -depth), w.pt(s, top, -depth), face)
    m.quad(w.pt(0, z, .4), w.pt(s, top, .4), w.pt(s, top, -depth), w.pt(0, z, -depth), roof)
    m.quad(w.pt(s, top, .4), w.pt(2*s, z, .4), w.pt(2*s, z, -depth), w.pt(s, top, -depth), roof)
    if m.detail:
        for q in (0, 2*s):
            m.beam(w.pt(q, z+.1, .3), w.pt(s, top+.1, .3), .24, TRIM, 4)
        w.box(s, z-.1, 2*s, .5, .35, TRIM, .25)
        w.panel(s, z+rise*.22, rise*1.3, rise*.36, CARVED, .16)


def figure(m, u, v, z, h, tint=CARVED):
    x, y = P(u, v)
    m.column(x, y, z, h*.2, h*.8, tint, 6 if m.detail else 4, h*.11)
    if m.detail:
        m.ellipsoid(x, y, z+h*.89, h*.09, h*.09, h*.12, tint, 6, 4)


def archway(m, w, s, bay, width, spring, top, tint, n):
    """A wall panel one bay wide with a real round-headed opening."""
    r = width/2
    for q in (-1, 1):
        w.panel(s+q*(bay/2+r)/2, 0, bay/2-r, top, tint, 0)
    pts = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (s0, z0), (s1, z1) in zip(pts, pts[1:]):
        m.quad(w.pt(s0, z0), w.pt(s1, z1), w.pt(s1, top), w.pt(s0, top), tint)


def south(m):
    h = RANGE
    mass(m, SOUTH, h)
    # River front, west to east. Bays follow the 4.13 m rhythm of the 45-bay elevation.
    facade(m, (3.8, 15), (20.6, 15), 4, h, 1)
    facade(m, (20.6, 14.2), (46, 14.2), 6, h, 2, skip=(1, 2, 3))
    facade(m, (46, 15), (82.7, 15), 9, h, 3)
    facade(m, (82.7, 13.6), (103.3, 13.6), 5, h, 4)
    facade(m, (103.3, 15), (140.6, 15), 9, h, 5)
    facade(m, (140.6, 14.2), (153, 14.2), 3, h, 6, order=True)
    colonnade(m, (82.7, 13.6), (103.3, 13.6), 5, h)
    # The flank accent: a giant arch below a column screen and a pediment.
    w = m.wall(P(20.6, 14.2), P(46, 14.2))
    s = 25.4*2.5/6
    w.arch(s, .1, 8.6, 6.2, SHADE, .1, 10 if m.detail else 5)
    w.panel(s, h["base"]+.4, 11.4, h["top"]-h["base"]-1.4, SHADE, .1)
    colonnade(m, (20.6+s-6.2, 14.2), (20.6+s+6.2, 14.2), 3, h, .75)
    pediment(m, (20.6+s-6.6, 14.2), (20.6+s+6.6, 14.2), h["rail"], 2.3, 8, SLATE)
    # Quadrangle front and the west court.
    facade(m, (84, 31), (62.5, 31), 5, h, 7)
    facade(m, (123.5, 31), (102, 31), 5, h, 8)
    facade(m, (102, 32), (84, 32), 5, h, 9, order=True)
    facade(m, (46, 31), (24, 31), 5, h, 10, plain=True)
    for a, b in (((3.8, 15), (20.6, 15)), ((20.6, 14.2), (46, 14.2)), ((46, 15), (82.7, 15)),
                 ((82.7, 13.6), (103.3, 13.6)), ((103.3, 15), (140.6, 15)), ((140.6, 14.2), (153, 14.2)),
                 ((153, 14.2), (153, 31)), ((123.5, 31), (102, 31)), ((102, 32), (84, 32)),
                 ((84, 31), (62.5, 31))):
        parapet(m, a, b, h)
    z = h["top"] + .55
    hip(m, 5, 16.6, 86, 26, z, 3.0)
    hip(m, 100, 16.6, 151.6, 26, z, 3.0)
    for u in (55, 62, 69, 76, 110, 117, 124, 131):
        stack(m, u, 28.4, z, 3.3)
    # Pedimented attic, copper roofs, drum, dome and flagstaff.
    x, y = P(AXIS, 21.2)
    m.box(x, y, z, 12.6, 13.4, 20.2-z, STONE, top=COPPER, bottom=False)
    pediment(m, (86.7, 14.5), (99.3, 14.5), 20.2, 2.5, 13.4, COPPER)
    for q, v in ((1, 14.5), (-1, 27.9)):
        w = m.wall(P(AXIS-6.3*q, v), P(AXIS+6.3*q, v))
        w.row(3, 17.7, 1.6, 1.3, PANE, 1.6, .06)
    n = 28 if m.detail else 12
    m.column(x, y, 20.2, 5.0, 3.2, STONE, n, cap=COPPER)
    m.column(x, y, 23.4, 5.3, .4, TRIM, n)
    m.dome(x, y, 23.8, 4.75, 4.3, COPPER, n, 7 if m.detail else 4)
    m.column(x, y, 28.0, .9, .9, TRIM, 8, .7)
    m.beam((x, y, 28.8), (x, y, 38), .11 if m.detail else .16, "e9e9e4", 5 if m.detail else 3)
    for side in (.02, -.02):            # the flag, seen from both sides
        f = m.wall((x+.1, y), (x+3.1, y)) if side > 0 else m.wall((x+3.1, y), (x+.1, y))
        f.panel(1.5, 36.2, 3, 1.6, "2f4377", .02)
        f.panel(1.5, 36.72, 3, .56, "f1efe8", .04)
        f.panel(1.5, 36.2, .56, 1.6, "f1efe8", .05)
        f.panel(1.5, 36.84, 3, .32, "b8343b", .06)
        f.panel(1.5, 36.2, .32, 1.6, "b8343b", .07)


def side(m, ring, sign, seed):
    """West range, or the east range as its mirror image."""
    h = RANGE
    mass(m, ring, h)
    X = lambda u: AXIS + sign*(u-AXIS)

    def run(a, b, n, k, back=False, order=False, rail=True):
        a, b = (X(a[0]), a[1]), (X(b[0]), b[1])
        if sign < 0:
            a, b = b, a
        facade(m, a, b, n, h, seed+k, plain=back, order=order)
        if rail:
            parapet(m, a, b, h)

    run((62.5, 32), (62.5, 66), 8, 0)
    run((63.3, 66), (63.3, 82), 5, 1, order=True)
    run((62.5, 82), (62.5, 112), 7, 2)
    run((62.5, 112), (46, 112), 4, 3)
    run((46, 112), (46, 31), 18, 4, back=True)
    z = h["top"] + .55
    lo, hi = sorted((X(47.4), X(61.2)))
    hip(m, lo, 24, hi, 110.6, z, 3.0, inset=4.8)
    for i in range(9):
        v = 39 + i*8.4
        if abs(v-74) > 3:
            stack(m, X(54.3), v, z+2, 2.5, 1.3, 2.8)
        if m.detail and i < 8:
            x, y = P(X(56.8), v+4.2)
            m.box(x, y, z+2.2, 1.5, 2.6, 1.0, glass("4a6a72"), bottom=False)
    # The small round cupola over the middle of each range.
    x, y = P(X(60.4), 74)
    m.box(x, y, z, 4.2, 4.2, 2.2, STONE, bottom=False)
    n = 12 if m.detail else 6
    m.column(x, y, z+2.2, 1.6, 2.7, TRIM, n, cap=False)
    m.column(x, y, z+4.9, 1.85, .25, TRIM, n)
    m.dome(x, y, z+5.15, 1.6, 1.3, washed("dcd9cd"), n, 3 if m.detail else 2)
    if m.detail:
        for i in range(8):
            a = pi*i/4
            m.box(x+1.6*cos(a), y+1.6*sin(a), z+2.7, .06, .55, 1.6, SHADE, a, bottom=False)


def new_wing(m):
    h = WING
    mass(m, NEW, h)
    fronts = [((7.5, 92.3), (7.5, 75), 4), ((6.3, 75), (6.3, 59), 5), ((7.5, 59), (7.5, 41.4), 4),
              ((-12.4, 111), (-12.4, 92.3), 4), ((-6.6, 41.4), (-6.6, 22), 4),
              ((-12.4, 92.3), (7.5, 92.3), 4), ((7.5, 41.4), (-6.6, 41.4), 3),
              ((-6.6, 22), (3.8, 22), 3)]
    for i, (a, b, n) in enumerate(fronts):
        facade(m, a, b, n, h, 40+i, order=i in (1, 3, 4, 7), four=True)
        parapet(m, a, b, h, solid=i < 3)
    facade(m, (24, 31), (24, 111), 19, h, 50, plain=True)
    facade(m, (24, 111), (-12.4, 111), 8, h, 51, plain=True)
    parapet(m, (24, 31), (24, 111), h, True)
    parapet(m, (24, 111), (-12.4, 111), h, True)
    colonnade(m, (6.3, 73.5), (6.3, 60.5), 3, WING | dict(top=13.8))
    z = h["top"] + .55
    # Britannia stands on the entrance pediment.
    x, y = P(10.5, 67)
    m.box(x, y, z, 8.4, 15.4, 20.0-z, STONE, bottom=False)
    pediment(m, (6.3, 74.7), (6.3, 59.3), 20.0, 3.0, 8.4, SLATE)
    figure(m, 7, 67, 22.9, 3.6)
    for v in (60, 74):
        figure(m, 6.9, v, 20.0, 2.1)
    hip(m, 15.2, 32, 23, 109.6, z, 2.4)
    hip(m, 8.4, 77, 14.6, 92, z, 1.8)
    hip(m, 8.4, 42.6, 14.6, 57, z, 1.8)
    hip(m, -11, 93.8, 14, 109.6, z, 2.6, inset=6)
    hip(m, -5.3, 23.4, 3.2, 40, z, 2.4)
    for v in (36, 47, 55, 80, 88, 98, 105):
        stack(m, 15, v, z+.2, 3.0, 1.3, 3.0)
    # Low buildings in the court behind the New Wing.
    m.prism([P(*q) for q in ANNEX], 0, 6.5, STOCK, LEAD)
    hip(m, 33.4, 42.4, 45.8, 96.6, 6.5, 2.4, inset=5.4)


def north(m):
    h = STRAND
    west, east = 72.4, 113.6
    bay = (east-west)/9
    g0, g1 = west+3*bay, east-3*bay       # the open carriageway
    for u0, u1 in ((west, g0), (g1, east)):
        m.prism([P(*q) for q in R(u0, 139, u1, 153.2)], 0, h["base"], BASE, cap=False)
    mass(m, FRONT, h, bottom=h["base"])
    for a, b, k in (((east, 153.2), (west, 153.2), 0), ((west, 139), (east, 139), 1)):
        w = facade(m, a, b, 9, h, 60+k, order=not k, ground=False)
        parapet(m, a, b, h)
        for i in range(9):
            s = (i+.5)*bay
            if i in (3, 4, 5):
                archway(m, w, s, bay, 3.3, 4.6, h["base"], BASE, 10 if m.detail else 5)
            elif m.detail:
                if not k:
                    w.arch(s, .5, 3.3, 5.75, "aaa395", .04, 8)
                w.panel(s, 1.2, 1.8, 3.0, LAMPLIT if i in (1, 8) else PANE, .08)
                w.box(s, 4.35, 2.5, .3, .25, TRIM, .15)
            else:
                w.panel(s, 1.2, 1.8, 3.0, LAMPLIT if i in (1, 8) else PANE, .08)
        if not k:
            colonnade(m, a, b, 9, h, .35, .46)
    if m.detail:                          # paired columns inside the vestibule
        for i in (1, 2):
            for v in (142.5, 146, 149.5):
                x, y = P(g0+i*bay, v)
                m.column(x, y, .1, .35, h["base"]-.1, TRIM, 8, .3, cap=False)
    # Attic with round windows, statues and a carved crest.
    z = h["top"] + .55
    x, y = P(AXIS, 146.1)
    m.box(x, y, z, 3*bay+.8, 13.6, 22.6-z, STONE, top=LEAD, bottom=False)
    m.box(x, y, 22.6, 3*bay+1.4, 14.2, .4, TRIM, top=LEAD)
    hip(m, 87, 140.5, 99, 151.7, 23.0, 2.1, COPPER, 3.5)
    for q, v in ((-1, 152.9), (1, 139.3)):
        w = m.wall(P(AXIS-q*7.27, v), P(AXIS+q*7.27, v))
        for i in range(3):
            if i == 1 and q < 0:
                continue
            c = w.pt(7.27+(i-1)*bay, 21.0, .07)
            pts = [w.pt(7.27+(i-1)*bay+.75*cos(pi*j/5), 21.0+.75*sin(pi*j/5), .07) for j in range(10)]
            for d, e in edges(pts):
                m.tri(c, d, e, PANE)
    for i in range(4):
        figure(m, AXIS+(i-1.5)*bay, 153.6, z, 2.7)
    x, y = P(AXIS, 152.6)
    m.box(x, y, 23.0, 3.2, 1.0, 1.4, CARVED, bottom=False)
    m.box(x, y, 24.4, 1.5, .8, .9, CARVED, bottom=False)
    hip(m, 73.6, 140.4, 84.6, 151.6, z, 2.6)
    hip(m, 101.4, 140.4, 112.4, 151.6, z, 2.6)

    # Twin pavilions facing the quadrangle, with lower links to either side.
    for sign, ring, link in ((1, PAV_W, LINK_W), (-1, PAV_E, LINK_E)):
        mass(m, ring, h)
        mass(m, link, LOW)
        u0, u1 = ring[0][0], ring[1][0]
        facade(m, (u0, 121), (u1, 121), 3, h, 70+sign, order=True)
        parapet(m, (u0, 121), (u1, 121), h)
        for a, b in (((u1, 121), (u1, 139)), ((u0, 139), (u0, 121))):
            inner = (a[0] == u1) == (sign > 0)
            if inner:
                facade(m, a, b, 4, h, 74+sign, order=True)
            parapet(m, a, b, h)
        hip(m, u0+1, 122.2, u1-1, 138, z, 3.0, inset=4.8)
        mid = (u0+u1)/2
        stack(m, mid, 130, z+2.2, 3.0, 3.4, 1.8)
        for q in (-1, 1):
            stack(m, mid+q*5.2, 134, z, 3.6, 1.2, 2.4)
        l0, l1 = (46, 68) if sign > 0 else (118, 140)
        facade(m, (l0, 126), (l1, 126), 5, LOW, 78+sign)
        parapet(m, (l0, 126), (l1, 126), LOW)
        facade(m, (l1, 138), (l0, 138), 5, LOW, 82+sign, plain=True, skip=range(5) if not m.detail else ())
        hip(m, l0+1, 127.2, l1-1, 137.2, LOW["top"]+.55, 2.0)


def grounds(m):
    def flat(ring, z, tint):
        m.cap([P(*q) for q in ring], z, tint)

    flat(R(62.5, 31, 123.5, 139), .12, setts("b4afa4"))
    flat(R(24, 31, 46, 112), .12, setts("8f8d87"))
    flat(R(3.8, 0, 153, 15), .12, pavers("cdc6b6"))
    flat(R(86.1, 138, 99.9, 153.2), .13, setts("95918a"))
    flat(R(79, 54, 107, 100), .14, setts("c6c0b4"))
    # The sunken light wells beside the ranges, drawn as dark strips.
    for u0, u1 in ((62.9, 65.6), (120.4, 123.1)):
        flat(R(u0, 33, u1, 111), .14, "5d5c58")
    # Balustrades: terrace edge, light wells and the north approach.
    rails = [((4, .4), (152.8, .4)), ((66, 111), (66, 35)), ((120, 35), (120, 111)),
             ((66, 113), (84, 113)), ((102, 113), (120, 113))]
    for a, b in rails:
        w = m.wall(P(*a), P(*b))
        w.box(w.length/2, 0, w.length, .35, 1.1, TRIM)
        if m.detail:
            n = round(w.length/4.5)
            for i in range(n):
                for wall in (w, m.wall(w.b, w.a)):
                    wall.panel(w.length*(i+.5)/n, .3, w.length/n-.8, .5, "a9a497", .2)
    # George III and Father Thames, John Bacon, 1789. A simple massing only.
    x, y = P(AXIS, 112.5)
    m.box(x, y, 0, 6.4, 3.2, 1.2, CARVED, bottom=False)
    m.box(x, y, 1.2, 2.6, 2.4, 2.8, TRIM, bottom=False)
    figure(m, AXIS, 112.5, 4.0, 3.1, BRONZE)
    if m.detail:
        x, y = P(AXIS, 110.4)
        m.ellipsoid(x, y, 1.9, 1.5, .7, .8, BRONZE, 7, 4)
        for i in range(5):                # the 55 fountain jets
            for j in range(11):
                x, y = P(AXIS+(i-2)*5, 59+j*3.7)
                m.column(x, y, .1, .07, 1.1+.5*((i+j) % 3), washed("dfeaec"), 3, .02, cap=False)
    for u in (68, 118):
        for v in (44, 66, 88, 109):
            x, y = P(u, v)
            if m.detail:
                m.beam((x, y, 0), (x, y, 3.6), .09, IRON, 4)
            m.light(x, y, 3.9, 7, "ffbf84", True)
    for u in (78, 108):
        x, y = P(u, 154.0-.3)
        m.light(x, y, 3.6, 5, "ffbf84")


def build(m):
    grounds(m)
    south(m)
    side(m, WEST, 1, 20)
    side(m, EAST, -1, 30)
    new_wing(m)
    north(m)
