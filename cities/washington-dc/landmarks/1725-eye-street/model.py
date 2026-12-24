"""1725 Eye Street. A concave glass atrium held between two open white frames."""
from math import hypot
from art import glass, clear_glass, warm, metal, ashlar, pavers, edges
from details import planter

PLACE = dict(
    name='1725 Eye Street',
    at=[-77.0404937, 38.9016484],
    angle=0,
    group='building',
    order=90,
    detail=56,
    replace=[[0, 0, 4, 4]],
    view=[1, -8, 18, 18.95, 43, -22],
)

ROOF, CROWN = 33.9, 39.7        # survey median; crown estimated below the survey maximum
FIRST, STOREY = 5.0, 28.9/9     # ten floors, division estimated
BASE = -2.5
WHITE = "e3e4e0"
STONE = ashlar("d6d4cc")
BLANK = "bfbbb1"
GRAVEL = "bdb3a2"
FRAME = metal("d9dddd")
DARK = [glass("536b77"), glass("4a626f"), glass("5b727c")]
ROOM = warm("4d5d66")

# Rounded survey roof line. The party walls stand 6 cm inside the shared line.
CURVE = [(.9, -20), (2.9, -19.22), (5, -18.5), (7.4, -17.75), (9.8, -17.15), (12.4, -17.05)]
PLAN = [(-31.1, -19.4), (-4.7, -19.4), (-4.7, -20.5), (.9, -20.5), *CURVE,
        (13.9, -18), (13.9, -19.8), (31.5, -19.8), (31.6, 3.5), (31.6, 14.6),
        (25.5, 19.65), (-31.44, 19.3), (-31.4, 10.4)]


def inset(ring, d):
    """Mitred offset towards the inside of a counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        u, v = x-a, y-b
        p, q = c-x, e-y
        j, k = hypot(u, v), hypot(p, q)
        n, o = (-v/j, u/j), (-q/k, p/k)
        s = d/max(.35, 1+n[0]*o[0]+n[1]*o[1])
        out.append((x+(n[0]+o[0])*s, y+(n[1]+o[1])*s))
    return out


def rim(m, ring, z, floor, top, thick, side, cap, deck):
    """Outer wall, coping, inner upstand and the roof behind it."""
    inner = inset(ring, thick)
    m.sides(ring, z, ring, top, side)
    m.cap(ring, top, cap, [inner[::-1]])
    for a, b in edges(inner[::-1]):
        m.quad((*a, floor), (*b, floor), (*b, top), (*a, top), cap)
    m.cap(inner, floor, deck)


def occupied(face, floor, bay):
    return (face*7+floor*5+bay*11+floor*bay*3) % 13 in (0, 4, 6, 9)


def offices(m, w, face, bays, panes=3, start=0, end=None, white=False):
    """Ribbon windows between projecting spandrels and full-height piers."""
    end = w.length if end is None else end
    span, middle = end-start, (start+end)/2
    step = span/bays
    trim = WHITE if white else STONE
    pier = .62
    for j in range(10):
        z = .55 if j == 0 else FIRST+(j-1)*STOREY+.42
        h = 3.75 if j == 0 else STOREY-.9
        if m.detail:
            for k in range(bays):
                w.panel(start+(k+.5)*step, z, step, h, DARK[(j*2+k+face) % 3], .06)
        else:
            w.panel(middle, z, span, h, DARK[j % 3], .06)
        for k in range(bays):
            if j and occupied(face, j, k):
                size = (step-pier)/panes
                n = (j+k) % panes
                w.panel(start+k*step+pier/2+size*(n+.5), z+.04, size-.1, h-.08, ROOM, .1)
        # The spandrel stands above each row of glass.
        low = z+h
        high = ROOF if j == 9 else FIRST+j*STOREY+.42
        if m.detail:
            w.box(middle, low, span, .26, high-low, trim, .13)
            if j:
                w.panel(middle, z+h*.7, span, .07, FRAME, .14)
        else:
            w.panel(middle, low, span, high-low, trim, .2)
    for k in range(bays+1):
        s = start+k*step
        s = min(max(s, start+pier/2), end-pier/2)
        if m.detail:
            w.box(s, BASE, pier, .36, ROOF-BASE+.05, trim, .18)
        else:
            w.panel(s, BASE, pier, ROOF-BASE, trim, .25)
    if m.detail:
        for k in range(bays):
            for n in range(1, panes):
                w.panel(start+k*step+pier/2+(step-pier)*n/panes, .55, .09, ROOF-1, FRAME, .16)


def atrium(m):
    """Tall curved glazing, with the heavy rails set two storeys apart."""
    for i, (a, b) in enumerate(zip(CURVE, CURVE[1:])):
        w = m.wall(a, b)
        c = w.length/2
        w.panel(c, 5.2, w.length, ROOF-5.2, glass("7894a0" if i % 2 else "728e9b"), .05)
        w.panel(c, .3, w.length, 4.1, warm("776f61") if i in (1, 2, 3) else DARK[0], .05)
        w.panel(c, ROOF+.6, w.length, 3.8, clear_glass("aec6cd"), .05)
        for j in range(6):
            z = FIRST+STOREY*(1+2*j)-.2 if j < 5 else 38.2
            if m.detail:
                w.box(c, z, w.length+.06, .34, .42, WHITE, .2)
            else:
                w.panel(c, z, w.length, .42, WHITE, .2)
        if m.detail:
            for j in range(5):
                w.panel(c, FIRST+STOREY*2*j+1.4, w.length, .08, FRAME, .11)
            for s in (0, c):
                w.panel(s+.05, .3, .1, 37.9, FRAME, .13)
    # Braced arc and glazed lattice between the frames.
    pts = [(x, y-.35) for x, y in CURVE] + [(14.2, -17.3)]
    for a, b in zip(pts, pts[1:]):
        m.beam((*a, 39.4), (*b, 39.4), .15, FRAME, 4)
        if m.detail:
            mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)
            m.beam((*a, 38.55), (*mid, 39.4), .07, FRAME, 4)
            m.beam((*mid, 39.4), (*b, 38.55), .07, FRAME, 4)
    back = [(x, -13.6+.08*x) for x, _ in CURVE]
    for i in range(len(CURVE)-1):
        m.quad((*CURVE[i], 38.75), (*CURVE[i+1], 38.75), (*back[i+1], 38.1), (*back[i], 38.1),
               clear_glass("a4bdc5"))
    # Glazed atrium roof below the lattice, level with the terrace.
    front = inset(PLAN, .45)[4:10]
    m.prism(front + [(12.4, -14.05), (.9, -14.05)], ROOF, ROOF+.2, glass("708a95"), cap=glass("708a95"))
    if m.detail:
        for a, b in zip(CURVE, back):
            m.beam((*a, 38.8), (*b, 38.15), .08, FRAME, 4)
        for t in (.33, .66, 1):
            line = [(a[0], a[1]+(b[1]-a[1])*t, 38.8-.65*t) for a, b in zip(CURVE, back)]
            m.rail(line, .05, FRAME, 4)


def portal(m, west, east, south, north):
    """An open white cube continuing each entrance tower over the roof."""
    r = .8
    for x in (west+r/2, east-r/2):
        for y in (south+r/2, north-r/2):
            m.box(x, y, ROOF, r, r, CROWN-ROOF-r, WHITE, top=False, bottom=False)
    cx, cy = (west+east)/2, (south+north)/2
    for y in (south+r/2, north-r/2):
        m.box(cx, y, CROWN-r, east-west, r, r, WHITE)
    for x in (west+r/2, east-r/2):
        m.box(x, cy, CROWN-r, r, north-south-2*r, r, WHITE)
    # A broad cross member splits the opening into two unequal windows.
    m.box(cx, south+r/2, 36, east-west-2*r, r*.6, .55, WHITE)


def rooftop(m):
    house = [(-19, -4.5), (-3.5, -4.5), (-3.5, -8), (0, -8), (3.5, -6.8), (7.5, -5.7),
             (12, -5.1), (18.5, -5), (18.5, 5.5), (21, 5.5), (21, 13.5), (-.5, 13.5),
             (-.5, 8.5), (-19, 8.5)]
    rim(m, house, ROOF, 39.45, 39.8, .3, metal("b9bebd"), WHITE, GRAVEL)
    well = [(-25, 2.5), (-19, 2.5), (-19, 8.5), (-.5, 8.5), (-.5, 13.5), (-25, 13.5)]
    rim(m, well, ROOF, 35.4, 39.8, .3, metal("b2b8b8"), WHITE, "555b5d")
    # Low curved shoulder on the east side of the penthouse.
    m.prism([(18.5, -5.6), (20, -5.6), (21, -1), (21, 5.5), (18.5, 5.5)], ROOF, 37, metal("b9bebd"), WHITE)
    # Cooling plant sits below the rim of the open enclosure.
    for x, y, w, d in ((-21.8, 9.8, 3.6, 5.6), (-14.5, 11, 7.2, 3.2), (-5.4, 11, 7.2, 3.2), (-22, 4.3, 3.8, 1.8)):
        m.box(x, y, 35.4, w, d, 2.9, metal("8f9b9f"), bottom=False)
        if m.detail:
            for k in range(3 if w > 5 else 1):
                m.column(x+(k-1 if w > 5 else 0)*w/3, y, 38.3, .85, .3, "59666b", 10)
    m.box(4, 5, 39.45, 7, 3.6, .3, glass("414b50"), bottom=False)
    m.box(13.8, 5.3, 39.45, 2.4, 1.4, .6, "4a4f51", bottom=False)
    # Pale paving on the terraces, set apart from the gravel roof.
    deck = pavers("d2cec3")
    m.box(-18, -16.5, ROOF, 25.6, 5, .1, deck, bottom=False)
    m.box(-11.5, -11.5, ROOF, 12.6, 5, .1, deck, bottom=False)
    m.prism([(-5.2, -14), (18.7, -14), (18.7, -5.6), (12, -5.6), (7.5, -6.2), (3.5, -7.3),
             (0, -8.5), (-3.5, -8.5), (-5.2, -8.5)], ROOF, ROOF+.12, deck)
    # Terrace doors and the penthouse glazing behind them.
    for i, w in enumerate(m.walls(house)[:7]):
        w.panel(w.length/2, 34.3, w.length-.4, 3.4, DARK[i % 3], .06)
        if i in (3, 5):
            w.panel(w.length*.4, 34.35, 1.5, 3.3, ROOM, .1)
        if m.detail and i != 1:
            n = max(1, round(w.length/2))
            for k in range(n+1):
                w.panel(.2+(w.length-.4)*k/n, 34.3, .1, 3.4, FRAME, .12)
    if m.detail:
        for path in ([(-30.6, -18.9), (-5.1, -18.9)], [(-30.6, -13.9), (-18, -13.9), (-18, -4.7)],
                     [(18.9, -13), (18.9, -6), (21.4, -6), (21.4, 13)]):
            for z in (34.5, 35):
                m.rail([(*p, z) for p in path], .035, metal("6f777a"), 4)
            for (x, y), (u, v) in zip(path, path[1:]):
                n = max(1, round(hypot(u-x, v-y)/2.4))
                for k in range(n+1):
                    m.beam((x+(u-x)*k/n, y+(v-y)*k/n, ROOF), (x+(u-x)*k/n, y+(v-y)*k/n, 35), .035,
                           metal("6f777a"), 4)
        for x, y in ((-28.5, -16.8), (-24, -16.8), (-19.5, -16.8), (-15.5, -16.8), (-11, -16.8),
                     (4, -10.5), (8, -9), (12, -8.4)):
            planter(m, x, y, ROOF+.1, .72)
        for x, y in ((-17.2, -2.5), (16.8, 3.5)):
            m.box(x, y, 39.45, 1, 1, .7, FRAME, bottom=False)


def build(m):
    rim(m, PLAN, BASE, ROOF, 34.5, .4, BLANK, WHITE, GRAVEL)
    face = {(round(w.a[0], 1), round(w.a[1], 1)): w for w in m.walls(PLAN)}
    offices(m, face[-31.1, -19.4], 0, 5)
    offices(m, face[-4.7, -20.5], 1, 1, 2, white=True)
    east = face[13.9, -19.8]
    offices(m, east, 2, 1, 2, 0, 5.1, white=True)
    offices(m, east, 3, 2, 3, 5.1)
    offices(m, face[31.6, 3.5], 4, 2)
    offices(m, face[31.6, 14.6], 5, 1, 4)
    offices(m, face[25.5, 19.6] if (25.5, 19.6) in face else face[25.5, 19.7], 6, 9)
    offices(m, face[-31.4, 19.3], 7, 2, 2)
    atrium(m)
    portal(m, -4.7, .9, -20.5, -14)
    portal(m, 13.9, 19, -19.8, -13.6)
    # Entrance canopy from the separate survey outline. Its height is estimated.
    m.box(7.8, -21.75, 4.45, 22.2, 2.5, .55, WHITE)
    if m.detail:
        for x in (1.5, 4.5, 7.5, 10.5):
            m.box(x, -21.6, 4.41, .5, .5, .03, warm("ffe0ac"), top=False)
        m.box(6.9, -17.5, .3, .12, .12, 3.4, FRAME)
    m.light(5.5, -20.3, 1.2, 3, "ffcf94")
    rooftop(m)
